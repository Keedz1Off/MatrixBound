# MatrixBound format 0.1

[Русский](README.md) · **English**

[Home](../README.en.md) · [JSON schema](matrix.schema.json) · [Example matrix](../examples/burger/matrix.json)

This is the project's own documentation and evidence format. Existing portfolio matrices retain their original schemas and pinned evidence. Readable views adapt their fields without rewriting historical records.

A new-format matrix records the target and tested revision, its trust boundary, the invariant and the reason for it. Each row describes a scenario, an oracle, an observed result or explicit absence of one, evidence references, and limits.

## Result and provenance are separate

| Field | Values | Meaning |
| --- | --- | --- |
| result | pass, fail, inconclusive, not_run | Whether the observations satisfied the stated rule. |
| evidence_kind | runtime, saved_evidence, source_review, plan | How the row is supported. |
| provenance | original_finding, known_bug_reproduction, fix_verification, seeded_exercise, control, planned | What kind of work the row represents. |

A negative scenario can have `result: pass` when the forbidden effect is prevented. A known-bug reproduction can demonstrate a failing invariant without becoming an original vulnerability discovery. A planned scenario has `result: not_run`.

## Updating the record

Changes to application behavior require review of the affected rules, scenarios and oracle. Bind measurements to the revision actually tested. Do not copy a previous runtime result into a new revision merely because the documentation renders successfully.

The schema describes structure. It cannot prove the evidence is genuine, the oracle is correct, the scenario is complete, or a result is exploitable. The project checker also verifies unique row IDs and internal documentation consistency.
