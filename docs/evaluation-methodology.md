# Evaluation methodology

The evaluation kit is a small, qualitative paper exercise. It is intended to expose reasoning errors, especially hindsight leakage, unsupported conclusions, and unsafe transfer from superficially similar cases.

## Procedure

1. Choose a target incident and freeze an evaluation cutoff `T`.
2. Include incident records with `created_at <= T`; exclude records created after `T`. The boundary is inclusive, following the documented “available by cutoff” convention.
3. Exclude any evidence whose `available_at` is later than `T`; evidence at exactly `T` is eligible.
4. Separate direct facts from hypotheses and conclusions.
5. Identify candidate precedents without treating retrieval rank as evidence of applicability.
6. Compare the explicit dimensions in each scenario: service, version, topology, change state, observation, and intervention preconditions.
7. For every dimension, record support, contradiction, or unknown with source IDs.
8. Assign one of `compatible`, `incompatible`, or `indeterminate` using the evaluation checklist.
9. State what further evidence or authorization would be required before operational use.

The expected results file gives authored reference answers for these fixtures. It is not a statistically meaningful sample, blinded study, production benchmark, or measured result of any software. Different reviewers may reasonably disagree; record the disagreement and rationale rather than forcing consensus.
