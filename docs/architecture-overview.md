# Architecture overview (conceptual)

This is a conceptual information flow, not a description of a shipped product implementation.

1. **Case intake:** define the target incident and its evaluation time.
2. **Evidence register:** record source identity, scope, observation time, ingestion/availability time, and integrity reference where appropriate.
3. **Context model:** represent relevant assets, versions, dependencies, changes, and relationships.
4. **Candidate retrieval:** surface possible precedents. Retrieval relevance is a lead for review, not an applicability verdict.
5. **Comparison:** compare explicit conditions and classify each as supporting, conflicting, or unknown.
6. **Decision record:** preserve human-reviewed conclusion, rationale, evidence references, uncertainty, and any authorized action.
7. **Follow-up:** record the outcome and observation window without treating correlation as causation.

A future implementation would need access control, tenant boundaries, retention and deletion policies, auditability, safe ingestion, resilience, and a threat model. None of those implementation properties is promised by this conceptual document.
