# Evaluation checklist

For each target and candidate precedent:

- [ ] Freeze and record the evaluation cutoff in UTC.
- [ ] Include incident records created at or before the cutoff (`created_at <= T`); exclude targets created later. Equality is included.
- [ ] Include evidence available at or before the cutoff (`available_at <= T`); exclude later evidence even if its event time is earlier. Equality is included.
- [ ] Verify each referenced evidence ID exists and belongs to the stated incident.
- [ ] Label direct observations as facts; do not restate hypotheses as established causes.
- [ ] Record source type, scope, event time, availability time, and known transformations.
- [ ] Compare service/version, topology, dependencies, change state, and action preconditions.
- [ ] Mark each comparison dimension as supported, conflicting, or unknown.
- [ ] Check whether outcome follows the intervention and record the observation window and scope.
- [ ] Do not infer causation from sequence or a short-term improvement.
- [ ] Choose `compatible` only when no material conflict is known, relevant conditions are evidenced, and every action precondition has explicit supporting evidence available by the cutoff; it remains a review label, not authorization.
- [ ] Choose `incompatible` when a relevant known condition conflicts with the action's stated preconditions.
- [ ] Choose `indeterminate` when required evidence is missing, ambiguous, stale, or unavailable.
- [ ] State what evidence, approval, and safeguards would be needed before any real action.
- [ ] Record reviewer disagreement instead of hiding it in a forced single score.

This checklist is not a safety certification or operational procedure.
