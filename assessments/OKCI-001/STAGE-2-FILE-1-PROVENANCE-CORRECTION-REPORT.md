# STS-OKCI-001 — Stage 2 File 1 Provenance Correction Report

Status: Correction complete; stopped for human review.

Date: 2026-11-21

## 1. Independent review finding

The independent acceptance review found that File 1 preserved the provenance
boundary but did not preserve the approved provenance field map precisely. In
particular, `provenance.source` was underspecified and alternate fields were
used without an approved mapping.

## 2. Original defect

The contract defined `provenance.source` as a singular, undefined origin and
used `author`, `owner`, `created_at`, `reviewed_at`, and `review_basis`. That
left the source shape and provenance metadata ambiguous for future work and
did not define how multiple origins of command-record knowledge are recorded.

## 3. Approved correction

Only `okci/command-record-contract.md` was corrected. `provenance.source` is
now a required collection of source-origin records. Each record requires:

- `origin_type`: descriptive, extensible source-origin classification; no new
  enum was introduced.
- `description`: what information was obtained from the origin.
- `scope`: which knowledge or claims the origin contributed.
- `locator`: optional or nullable source location.
- `revision`: optional or nullable version, commit, date, or other revision
  identifier where available.

The map also retains `provenance.recorded_by`, `provenance.recorded_at`, and
`provenance.review_history`. Replacement lineage remains only at
`lifecycle.replacement_command_id`; it was not duplicated in provenance.

## 4. Resulting provenance field map

| Field | Result |
|---|---|
| `provenance.source` | Required collection of source-origin records. |
| `provenance.source[].origin_type` | Required descriptive classification; illustrative values are not an enum. |
| `provenance.source[].description` | Required explanation of information obtained. |
| `provenance.source[].scope` | Required explanation of contributed knowledge or claims. |
| `provenance.source[].locator` | Optional or nullable source location. |
| `provenance.source[].revision` | Optional or nullable source revision identifier. |
| `provenance.recorded_by` | Required non-secret recorder attribution. |
| `provenance.recorded_at` | Required recording timestamp with timezone. |
| `provenance.review_history` | Required non-secret record-lineage collection; does not duplicate Control Desk history. |

## 5. Provenance, references, and verification

`provenance.source` records the origin and lineage of knowledge used to create
the record. `references` identifies sources supporting bounded claims and does
not store copied evidence. `verification_projection` projects authoritative
verification and evidence; it does not create either.

A source-origin record does not establish verification, approval, freshness,
compatibility, safety, or execution success. Observed execution may be an
`origin_type`, but it does not automatically imply `VERIFIED`. `VERIFIED`
still requires authoritative Control Desk verification and supporting evidence
for the exact claim, target, scope, and context.

## 6. Verification results

- Inspected the corrected provenance section and exact contract diff.
- Confirmed the eleven root groups remain unchanged and `provenance.source`
  remains nested under `provenance`.
- Confirmed the five approved design decisions remain intact: the approved
  root structure; approved metadata vocabularies; Control Desk authority for
  freshness and validity; authoritative verification plus linked evidence for
  `VERIFIED`; and lifecycle independence from verification status.
- Confirmed no new enum or scope expansion was introduced. The illustrative
  `origin_type` values are explicitly non-enumerated.
- Confirmed `references`, `verification_projection`, evidence, and
  authoritative Control Desk history are not duplicated or redefined.
- Confirmed exact-target, approval, and File 2 deferral boundaries remain
  unchanged.
- `git diff --check`: passed.
- No staging, commit, push, tag, publication, deployment, or execution was
  performed.

## 7. Exact Git status

```text
## main...origin/main
?? assessments/OKCI-001/FINAL-CLEAN-CHECKPOINT-REPORT.md
?? assessments/OKCI-001/STAGE-2-FILE-1-APPROVAL-CONDITIONS-BRIEF.md
?? assessments/OKCI-001/STAGE-2-FILE-1-APPROVAL-READINESS-REVIEW.md
?? assessments/OKCI-001/STAGE-2-FILE-1-APPROVED-DECISIONS-REPORT.md
?? assessments/OKCI-001/STAGE-2-FILE-1-CORRECTION-PLAN.md
?? assessments/OKCI-001/STAGE-2-FILE-1-DESIGN-REVIEW.md
?? assessments/OKCI-001/STAGE-2-FILE-1-FINAL-CORRECTION-REPORT.md
?? assessments/OKCI-001/STAGE-2-FILE-1-FINAL-REVIEW.md
?? assessments/OKCI-001/STAGE-2-FILE-1-IMPLEMENTATION-REPORT.md
?? assessments/OKCI-001/STAGE-2-FILE-1-INDEPENDENT-ACCEPTANCE-REVIEW.md
?? assessments/OKCI-001/STAGE-2-FILE-1-PROVENANCE-CORRECTION-REPORT.md
?? assessments/OKCI-001/STAGE-2-FILE-1-PREPARATION-REPORT.md
?? okci/command-record-contract.md
```

The pre-existing untracked files were preserved. Only the authorized contract
was modified and this specified correction report was created.

## 8. Unresolved issues

No unresolved issue remains within the authorized provenance correction.
JSON Schema, registry, validator, project profiles, automation, execution
tooling, external-locator resolution, and other File 2 or later work remain
deferred and were not created or modified.

This correction stops for human review.
