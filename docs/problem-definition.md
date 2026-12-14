# Problem definition

When a similar ticket arrives, what evidence exists from previous cases, and under which conditions could a solution be considered for reuse?

A keyword match is only a way to find candidates. Two incidents may share a symptom while differing in topology, software version, recent changes, dependencies, permissions, or failure mode. Repeating an old intervention without checking those differences can add risk or obscure the actual cause.

An operational knowledge record should let a reviewer distinguish:

- **Fact:** a directly recorded observation with time and source.
- **Evidence:** an artifact or event that supports or challenges a claim, with provenance and scope.
- **Hypothesis:** a possible explanation that remains open to testing.
- **Intervention:** a change performed, by whom or which role, and under what conditions.
- **Outcome:** what was observed after the intervention, including the observation window and what was not measured.
- **Conclusion:** a bounded interpretation that cites evidence and retains uncertainty.

The central question is not “did this fix work once?” but “what was observed, in a sufficiently comparable context, and what remains unknown before considering reuse?”

This repository frames a problem and a review method. It does not establish that any software solves it generally.
