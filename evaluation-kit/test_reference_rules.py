import json
import unittest
from pathlib import Path

from reference_rules import (
    assessment_temporally_eligible,
    compatible_preconditions_documented,
    evidence_eligible,
    incident_visible,
    parse_instant,
)


ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"


def load_json(name):
    return json.loads((EXAMPLES / name).read_text(encoding="utf-8"))


class AsOfCutoffRegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dataset = load_json("synthetic-incidents.json")
        cls.interventions = load_json("synthetic-interventions.json")
        cls.expected = load_json("expected-evaluation-results.json")
        cls.incidents = {item["incident_id"]: item for item in cls.dataset["incidents"]}
        cls.evidence = {item["evidence_id"]: item for item in cls.dataset["evidence"]}

    def test_target_before_cutoff_is_visible(self):
        self.assertTrue(incident_visible(self.incidents["SYN-INC-102"], "2025-02-03T08:05:00Z"))

    def test_target_exactly_at_cutoff_is_included(self):
        boundary_target = {"incident_id": "SYN-TEST-BOUNDARY", "created_at": "2025-02-03T08:05:00Z"}
        self.assertTrue(incident_visible(boundary_target, "2025-02-03T08:05:00Z"))

    def test_targets_after_cutoff_are_excluded_and_enter_at_their_boundary(self):
        cutoff = "2025-02-03T08:05:00Z"
        self.assertFalse(incident_visible(self.incidents["SYN-INC-103"], cutoff))
        self.assertFalse(incident_visible(self.incidents["SYN-INC-104"], cutoff))
        self.assertTrue(incident_visible(self.incidents["SYN-INC-103"], "2025-02-03T08:10:00Z"))
        self.assertTrue(incident_visible(self.incidents["SYN-INC-104"], "2025-02-03T09:00:00Z"))

    def test_every_expected_assessment_and_citation_is_available_at_its_cutoff(self):
        for evaluation in self.expected["evaluations"]:
            cutoff = evaluation["cutoff"]
            for assessment in evaluation["candidate_assessments"]:
                with self.subTest(target=assessment["target_incident_id"], cutoff=cutoff):
                    self.assertTrue(
                        assessment_temporally_eligible(assessment, self.incidents, self.evidence, cutoff)
                    )

    def test_published_included_and_excluded_target_lists_match_cutoffs(self):
        target_ids = {
            item["incident_id"] for item in self.dataset["incidents"] if item["role"] == "target"
        }
        for evaluation in self.expected["evaluations"]:
            cutoff = evaluation["cutoff"]
            check = evaluation["temporal_check"]
            included = {
                incident_id
                for incident_id in target_ids
                if incident_visible(self.incidents[incident_id], cutoff)
            }
            self.assertEqual(set(check["included_target_ids"]), included)
            self.assertEqual(set(check["excluded_target_ids"]), target_ids - included)

    def test_all_fixture_timestamps_are_timezone_aware_iso_instants(self):
        values = [item["created_at"] for item in self.dataset["incidents"]]
        for item in self.dataset["evidence"]:
            values.extend([item["occurred_at"], item["available_at"]])
        values.extend(item["performed_at"] for item in self.interventions["interventions"])
        for evaluation in self.expected["evaluations"]:
            values.append(evaluation["cutoff"])
        for value in values:
            with self.subTest(timestamp=value):
                self.assertIsNotNone(parse_instant(value).tzinfo)

    def test_fixture_and_answer_key_references_resolve(self):
        incident_ids = set(self.incidents)
        evidence_ids = set(self.evidence)
        for incident in self.dataset["incidents"]:
            self.assertTrue(set(incident.get("evidence_refs", [])) <= evidence_ids)
        for action in self.interventions["interventions"]:
            self.assertIn(action["incident_id"], incident_ids)
            self.assertTrue(set(action["evidence_refs"] + action["outcome_refs"]) <= evidence_ids)
        for evaluation in self.expected["evaluations"]:
            for assessment in evaluation["candidate_assessments"]:
                self.assertIn(assessment["target_incident_id"], incident_ids)
                self.assertIn(assessment["precedent_incident_id"], incident_ids)
                self.assertIn(assessment["classification"], {"compatible", "incompatible", "indeterminate"})

    def test_retrospective_evidence_is_excluded_until_available(self):
        follow_up = self.evidence["SYN-EV-101-C"]
        self.assertFalse(evidence_eligible(follow_up, "2025-02-01T10:20:00Z"))
        self.assertTrue(evidence_eligible(follow_up, "2025-02-01T10:40:00Z"))


class MaintenancePreconditionRegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dataset = load_json("synthetic-incidents.json")
        cls.interventions = load_json("synthetic-interventions.json")
        cls.expected = load_json("expected-evaluation-results.json")
        cls.incidents = {item["incident_id"]: item for item in cls.dataset["incidents"]}
        cls.evidence = {item["evidence_id"]: item for item in cls.dataset["evidence"]}
        cls.all_assessments = [
            assessment
            for evaluation in cls.expected["evaluations"]
            for assessment in evaluation["candidate_assessments"]
        ]

    def test_missing_maintenance_approval_is_indeterminate(self):
        target_case = next(a for a in self.all_assessments if a["target_incident_id"] == "SYN-INC-102")
        self.assertEqual(target_case["classification"], "indeterminate")
        self.assertEqual(target_case["missing_preconditions"], ["maintenance window approved"])
        check = target_case["precondition_checks"][0]
        self.assertEqual(check["condition"], "maintenance window approved")
        self.assertEqual(check["status"], "unknown")
        self.assertEqual(check["evidence_refs"], [])

    def test_unknown_precondition_is_declared_by_the_intervention(self):
        action_preconditions = {
            condition
            for action in self.interventions["interventions"]
            for condition in action["preconditions"]
        }
        for assessment in self.all_assessments:
            checks = assessment.get("precondition_checks", [])
            unknown = {check["condition"] for check in checks if check["status"] == "unknown"}
            missing = set(assessment.get("missing_preconditions", []))
            self.assertEqual(unknown, missing)
            self.assertTrue(missing <= action_preconditions)

    def test_no_compatible_answer_can_lack_evidenced_preconditions(self):
        for evaluation in self.expected["evaluations"]:
            for assessment in evaluation["candidate_assessments"]:
                if assessment["classification"] == "compatible":
                    self.assertTrue(
                        compatible_preconditions_documented(
                            assessment, self.evidence, evaluation["cutoff"]
                        )
                    )

    def test_compatible_gate_rejects_unknown_approval_without_inventing_fixture_data(self):
        candidate = {
            "precondition_checks": [
                {"condition": "maintenance window approved", "status": "unknown", "evidence_refs": []}
            ]
        }
        self.assertFalse(
            compatible_preconditions_documented(candidate, self.evidence, "2025-02-03T08:05:00Z")
        )

if __name__ == "__main__":
    unittest.main()
