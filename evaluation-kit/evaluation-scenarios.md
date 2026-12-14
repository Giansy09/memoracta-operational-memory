# Evaluation scenarios

All names, systems, events, measurements, and thresholds below are invented for this exercise.

## Scenario A: matching conditions

At cutoff `2025-02-03T08:05:00Z`, compare target `SYN-INC-102` with precedent `SYN-INC-101`. Both list version 4.2, one relay node, and a local queue. The target has an elevated-depth observation and an over-age worker lease available before cutoff. The precedent records the same condition and a short follow-up after lease renewal. The action also required an approved maintenance window, but no evidence of that approval is present for the target. Classify applicability using the checklist; explain why technical similarity does not establish that missing precondition, and why the prior outcome is bounded.

## Scenario B: known conflict

At cutoff `2025-02-03T08:10:00Z`, compare `SYN-INC-103` with `SYN-INC-101`. The target was created exactly at the cutoff, so it is included. It runs version 5.0 across three nodes with a shared queue, and a queue migration is active. The old action required a single node and local queue. Identify which conditions conflict. Do not infer the target's cause from the shared symptom.

## Scenario C: insufficient evidence

At cutoff `2025-02-03T09:00:00Z`, compare `SYN-INC-104` with `SYN-INC-101`. The target was created exactly at the cutoff, so it is included. Only a general delay report is available; queue depth and worker state were not captured. Decide whether the similarity supports reuse, then list the next observations that would reduce uncertainty.

## Scenario D: retrospective cutoff

For `SYN-EV-101-C`, set retrospective cutoff to `2025-02-01T10:20:00Z`. Its event time is earlier, but its `available_at` is `2025-02-01T10:40:00Z`. Exclude it from what a reviewer could know at that cutoff. This prevents hindsight from making the action appear better supported than it was. At exactly `available_at`, it becomes eligible under the inclusive boundary rule.

Compare your answers with the answer key. Disagreement is useful when it identifies an unstated condition or ambiguous evidence.
