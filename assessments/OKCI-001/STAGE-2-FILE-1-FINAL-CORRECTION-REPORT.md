# STS-OKCI-001 — Stage 2 File 1 Final Correction Report

Status: Correction complete; stopped for human review. Implementation remains unstarted.

Date: 2026-11-21

## 1. Findings addressed

The final review identified three blockers. The correction plan now:

1. places `source` under the approved `provenance` root group as
   `provenance.source`, with no twelfth root group;
2. defines conceptual typed references for Control Desk records, repository
   files or paths, project documentation, external documentation, and other
   OKCI records; and
3. separates catalog lifecycle from the verification projection, including a
   clear explanation of the `DEPRECATED` wording and its bounded meaning.

## 2. Changes made to the correction plan

Updated `STAGE-2-FILE-1-CORRECTION-PLAN.md` to provide:

- one authoritative 11-root-group field map;
- complete field-level definitions with purpose, type/requiredness, format or
  values, conditions, provenance, sensitivity, and validation limits;
- nested `provenance.source` placement and non-duplication rules;
- typed conceptual reference shapes and bounded authority semantics;
- exact-target eligibility, authority boundaries, evidence rules, and
  portability requirements;
- explicit File 2 or later deferrals for JSON Schema dialect and validator,
  automatic freshness rules, and machine-readable external-reference syntax;
  and
- acceptance criteria preserving all five human-approved decisions.

No implementation file was created or changed.

## 3. Final root-group structure

```text
root
├── identity
├── command_definition
├── classification
├── execution_context
├── target_constraints
├── environment_compatibility
├── verification_projection
├── references
├── provenance
├── lifecycle
└── limitations
```

`source` is `provenance.source`; it is not a root group. The five approved
decisions remain represented: nested structure; approved OKCI verification and
compatibility classifications; Control Desk authority for freshness and
validity; evidence-backed `VERIFIED`; and lifecycle independence.

## 4. Reference semantics

The correction plan distinguishes these conceptual reference types:

- Control Desk records: stable record type and ID, optional section/claim, and
  bounded support scope. They retain Control Desk authority but do not broaden
  scope or imply authorization.
- Repository files or paths: repository-relative source locations supporting
  documented meaning or constraints, not execution proof or current
  verification.
- Project documentation: project-scoped workflow, environment, or constraint
  context that cannot be generalized to another project.
- External documentation: bounded informational support from an identified
  publisher/source; exact machine-readable locator syntax is deferred.
- Other OKCI records: contextual or historical reusable knowledge only; no
  transitive Control Desk authority.

References point to claims and do not store copied evidence, secrets, or
authority. `VERIFIED` still requires an authoritative verification and linked
supporting evidence.

## 5. Lifecycle/status recommendation

The previous wording described `DEPRECATED` inside `verification_status` as
independent of verification status, which was contradictory. The approved
status vocabulary is retained, but `DEPRECATED` is defined there only as an
OKCI metadata projection that the command is not recommended for new
selection. It does not mean unverified or invalid.

Catalog deprecation and replacement lineage remain independent in `lifecycle`.
A command may retain historically valid verification while being deprecated,
and a positive or historical verification projection does not make it current.
No new lifecycle enum was introduced.

## 6. Deferred decisions

Deferred to File 2 or later implementation work:

- JSON Schema dialect, schema encoding details, and validator implementation;
- validator versioning, fixtures, and tool integration;
- automatic freshness computation, review windows, and expiration rules; and
- exact machine-readable syntax and resolution policy for external references.

These deferrals are documented as boundaries, not assumptions.

## 7. Remaining blockers

No correction-plan blocker remains from the final review. Human approval is
still required before creating the File 1 contract or any paired schema,
registry template, records, profiles, validators, or Control Desk artifacts.
File 2 decisions remain implementation gates as listed above.

## 8. Verification results

- Read all six required authority and review documents before editing.
- Confirmed every matrix field is assigned to exactly one approved root group.
- Confirmed `source` is nested under `provenance` and is not duplicated as a
  root field.
- Confirmed all requested reference types have bounded semantics.
- Confirmed `VERIFIED` requires authoritative verification and linked evidence.
- Confirmed freshness and validity remain Control Desk responsibilities with
  no local expiration rule.
- Confirmed lifecycle and verification status are explicitly independent.
- Confirmed exact-target, evidence, authority, portability, and acceptance
  requirements remain present.
- `git diff --check`: passed.
- No staging, commit, push, tag, publication, deployment, or synchronization
  write was performed.

## 9. Git status

Branch synchronization is unchanged: `main...origin/main`.

Observed status:

```text
## main...origin/main
?? assessments/OKCI-001/FINAL-CLEAN-CHECKPOINT-REPORT.md
?? assessments/OKCI-001/STAGE-2-FILE-1-APPROVED-DECISIONS-REPORT.md
?? assessments/OKCI-001/STAGE-2-FILE-1-CORRECTION-PLAN.md
?? assessments/OKCI-001/STAGE-2-FILE-1-DESIGN-REVIEW.md
?? assessments/OKCI-001/STAGE-2-FILE-1-FINAL-CORRECTION-REPORT.md
?? assessments/OKCI-001/STAGE-2-FILE-1-FINAL-REVIEW.md
?? assessments/OKCI-001/STAGE-2-FILE-1-PREPARATION-REPORT.md
```

The authorized correction plan and this report are untracked because the
assessment files were already untracked in the repository state. Other
pre-existing untracked assessment files were preserved. No unrelated file was
modified or created by this task.

## 10. Implementation status

Implementation remains unstarted. No command-record contract, JSON Schema,
registry template, command record, validator, project profile, or Control Desk
record was created or modified. This task stops for human review.
