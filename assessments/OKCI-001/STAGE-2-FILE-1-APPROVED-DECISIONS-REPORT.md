# STS-OKCI-001 — Stage 2 File 1 Approved Decisions Report

Status: Review handoff; implementation remains unstarted.

Date: 2026-11-21

## 1. Scope and authorization

This report records incorporation of the five human-approved design decisions
into:

`assessments/OKCI-001/STAGE-2-FILE-1-CORRECTION-PLAN.md`

Only the correction plan was updated for this task. This report is the one
additional report requested by the mission. No contract, schema, registry
template, command record, project profile, validation tool, or Control Desk
record was created or modified. Nothing was staged, committed, or pushed.

## 2. Five decisions incorporated

1. The command record uses the approved logical groups: `identity`,
   `command_definition`, `classification`, `execution_context`,
   `target_constraints`, `environment_compatibility`,
   `verification_projection`, `references`, `provenance`, `lifecycle`, and
   `limitations`. The correction plan retains one authoritative field-level
   matrix.
2. The approved OKCI metadata vocabularies are used for verification status
   (`VERIFIED`, `PROJECT-DOCUMENTED`, `HISTORICAL`, `PROPOSED`, `DEPRECATED`,
   `BLOCKED`) and compatibility (`SUPPORTED`, `CONDITIONAL`, `UNSUPPORTED`,
   `NOT_ASSESSED`). The plan states that these do not replace, create, or
   override Control Desk authority.
3. Freshness and validity remain authoritative to Control Desk. The plan
   prohibits arbitrary evidence-expiration periods and prohibits `VERIFIED`
   when freshness or validity cannot be established.
4. `VERIFIED` now explicitly requires authoritative verification and linked
   supporting evidence. Other statuses require appropriate provenance without
   implying verification; fictional records, identifiers, evidence, and
   claims are prohibited.
5. Command-catalog lifecycle is explicitly independent from verification
   status. A deprecated command may retain historically valid evidence but is
   not a current recommendation.

## 3. Sections changed

- Authority and terminology: changed status/compatibility wording from
  proposed vocabulary to human-approved OKCI metadata classifications and
  separated catalog lifecycle from Control Desk lifecycle authority.
- Contract shape: replaced `evidence_references` with the approved
  `references` group and made the field map authoritative.
- Field matrix: updated compatibility, verification, references, provenance,
  lifecycle, and freshness conditions while preserving the complete matrix
  columns for name/nesting, purpose, type/requiredness, constraints,
  conditional requirements, provenance, sensitivity, and validation limits.
- Verification and status authority: made the approved vocabularies explicit,
  retained Control Desk authority, and removed any implied local freshness
  window.
- Unresolved decisions and acceptance criteria: retained only decisions that
  still affect safety, authority, or schema compatibility, with explicit
  dispositions and no silent policy invention.

## 4. Remaining unresolved decisions

The following remain implementation gates and were not silently resolved:

- final paired contract/schema acceptance of the approved field map;
- exact Control Desk rule and record-resolution details for freshness and
  validity in each deployment context;
- schema encoding of the metadata-only status and compatibility vocabularies;
- typed reference syntax for repository sections and any future external
  sources;
- JSON Schema dialect, validator, and extension policy; and
- any additional linked-record requirements beyond the approved minimum for a
  `VERIFIED` projection.

None of these unresolved items authorizes a new enum, an arbitrary freshness
period, authority duplication, automatic target selection, or execution.

## 5. Verification results

- Read `AGENTS.md`, the current correction plan, the original design review,
  and the preparation report.
- Confirmed all five approved decisions are represented in the correction
  plan.
- Confirmed the field matrix remains present and includes all required
  field-level dimensions.
- Confirmed the plan distinguishes approved architectural decisions,
  human-approved Stage 2 decisions, proposed implementation details, and
  remaining unresolved decisions.
- Confirmed no implementation artifact was created.
- Confirmed the only intended task changes are the correction plan and this
  report; pre-existing untracked assessment files were preserved.
- `git diff --check`: passed.
- No staging, commit, push, tag, publication, deployment, or synchronization
  write was attempted.

## 6. Exact Git status and synchronization

At final inspection:

```text
## main...origin/main
?? assessments/OKCI-001/FINAL-CLEAN-CHECKPOINT-REPORT.md
?? assessments/OKCI-001/STAGE-2-FILE-1-APPROVED-DECISIONS-REPORT.md
?? assessments/OKCI-001/STAGE-2-FILE-1-CORRECTION-PLAN.md
?? assessments/OKCI-001/STAGE-2-FILE-1-DESIGN-REVIEW.md
?? assessments/OKCI-001/STAGE-2-FILE-1-PREPARATION-REPORT.md
```

The branch is `main` and reports `main...origin/main`; no push was attempted.
The untracked correction plan and source assessment files predated this task.

## 7. Implementation status

Implementation remains unstarted. The future
`okci/command-record-contract.md`, JSON Schema, registry template, command
records, project profiles, validation tools, and Control Desk changes remain
uncreated. This report stops for human review.
