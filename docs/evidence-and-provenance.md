# Evidence and provenance

A claim should point to the evidence that supports it and preserve enough context for another reviewer to assess that support.

## Minimum provenance questions

- What produced the evidence (system, human observation, or synthetic fixture)?
- What object and scope does it describe?
- When did the event occur, and when did the evidence become available to the reviewer?
- Was it transformed, summarized, or redacted?
- Which claim does it support or contradict, and what does it not establish?

The fixture schema uses fictional source IDs, UTC timestamps, and explicit `occurred_at` and `available_at` values. At cutoff `T`, evidence is eligible when `available_at <= T`; equality is included. Incident records are visible when `created_at <= T`, also inclusive. A record created after `T` must not leak into a retrospective assessment, even if it describes an earlier event. A target created exactly at `T` is included because it is available at the boundary under this convention. This distinction is essential to prevent hindsight bias.

A hash can help detect byte changes relative to a known reference; by itself it does not prove that content is true, complete, correctly attributed, or trustworthy. Likewise, a cited source ID proves only that a reference exists in the exercise, not that it entails a conclusion.
