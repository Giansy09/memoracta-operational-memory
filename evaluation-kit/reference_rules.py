"""Small standard-library rules used to regression-test the paper fixtures.

This is not product code or a general incident evaluator. It enforces only the
documented inclusive as-of boundary and checks that a compatible answer has
explicit, time-eligible evidence references for every declared precondition.
Evidence entailment still requires human review.
"""

from datetime import datetime, timezone


def parse_instant(value: str) -> datetime:
    """Parse an ISO-8601 instant and normalize it to UTC."""
    instant = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if instant.tzinfo is None:
        raise ValueError(f"Timestamp must include a timezone: {value}")
    return instant.astimezone(timezone.utc)


def is_at_or_before(value: str, cutoff: str) -> bool:
    """The as-of boundary is inclusive: equality is visible/eligible."""
    return parse_instant(value) <= parse_instant(cutoff)


def incident_visible(incident: dict, cutoff: str) -> bool:
    return is_at_or_before(incident["created_at"], cutoff)


def evidence_eligible(evidence: dict, cutoff: str) -> bool:
    return is_at_or_before(evidence["available_at"], cutoff)


def assessment_temporally_eligible(
    assessment: dict, incidents: dict, evidence: dict, cutoff: str
) -> bool:
    """Require both incidents and every cited evidence item to exist by cutoff."""
    target = incidents.get(assessment["target_incident_id"])
    precedent = incidents.get(assessment["precedent_incident_id"])
    if target is None or precedent is None:
        return False
    if not incident_visible(target, cutoff) or not incident_visible(precedent, cutoff):
        return False
    for evidence_id in assessment.get("evidence_refs", []):
        item = evidence.get(evidence_id)
        if item is None or not evidence_eligible(item, cutoff):
            return False
    return True


def compatible_preconditions_documented(
    assessment: dict, evidence: dict, cutoff: str
) -> bool:
    """A compatible label needs an evidence-backed check for every precondition."""
    checks = assessment.get("precondition_checks", [])
    if not checks:
        return False
    for check in checks:
        refs = check.get("evidence_refs", [])
        if check.get("status") != "supported" or not refs:
            return False
        if any(ref not in evidence or not evidence_eligible(evidence[ref], cutoff) for ref in refs):
            return False
    return True
