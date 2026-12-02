# STS-OKCI-001 — Stage 2 File 1 Approval-Readiness Review

Status: Final read-only review; human approval has not been granted.

Date: 2026-11-21

## 1. Review scope

This review evaluates the corrected File 1 design for readiness for human
approval and the narrowly bounded implementation of the human-readable command
record contract. It does not approve implementation, create authorization, or
establish any Control Desk state.

The review covers the ten requested questions: resolution of prior findings,
preservation of approved decisions, the 11-root structure, field completeness,
source/provenance, typed references, lifecycle and verification independence,
exact-target and authority boundaries, portability, and File 2 deferrals.

## 2. Evidence inspected

- `AGENTS.md`
- `okci/architecture-and-classification.md`
- `assessments/OKCI-001/STAGE-2-SCOPE-PROPOSAL.md`
- `assessments/OKCI-001/STAGE-2-FILE-1-CORRECTION-PLAN.md`
- `assessments/OKCI-001/STAGE-2-FILE-1-FINAL-REVIEW.md`
- `assessments/OKCI-001/STAGE-2-FILE-1-APPROVED-DECISIONS-REPORT.md`
- `assessments/OKCI-001/STAGE-2-FILE-1-FINAL-CORRECTION-REPORT.md`

The review also inspected the current Git status, untracked-file inventory,
and the final `git diff --check` result. No command, registry operation,
project script, network action, Control Desk mutation, staging, commit, push,
tag, publication, or synchronization was performed.

## 3. Findings against every previous review condition

### 3.1 `source` placement and field-map consistency — RESOLVED

`source` is explicitly placed at `provenance.source`. The correction plan
states that it is not a twelfth root group and is not a duplicate of
`references`. Every matrix field is assigned to one of the 11 approved root
groups.

### 3.2 Typed reference minimum shape — RESOLVED FOR FILE 1, WITH A CONTRACT CONDITION

The corrected plan distinguishes typed collections for:

- STS Control Desk records: `type`, stable `record_id`, optional
  `section_or_claim`, and `support_scope`, with record-type boundaries for
  approvals, evidence, verification, risks, decisions, and milestones.
- Repository files: `type: repository_file`, repository-relative `path`, and
  bounded claim scope.
- Project documentation: `type: project_documentation`, project-scoped
  `path_or_locator`, and bounded claim scope.
- External documentation: `type: external_documentation`, identified
  locator/source, and bounded informational scope; machine-readable locator
  syntax is expressly deferred.
- Other OKCI records: `type: okci_record`, record identity, and contextual or
  historical scope without transitive Control Desk authority.

These shapes adequately distinguish the five domains for the File 1 design.
The implementation of `okci/command-record-contract.md` must preserve these
typed distinctions and make the repository-relative and Control Desk shapes
normative. It must not invent external URI policy or treat conceptual shape
alone as resolved evidence.

### 3.3 Lifecycle wording — RESOLVED

The corrected wording no longer claims that a value inside
`verification_status` is itself independent of verification status.
`DEPRECATED` remains an approved OKCI metadata projection indicating that a
command is not recommended for new selection. The separate `lifecycle` group
records catalog deprecation and replacement lineage. A command may retain
historically valid verification while being catalog-deprecated.

## 4. Approved-decision compliance

All five human-approved design decisions remain intact:

1. The nested 11-group structure and single authoritative field matrix remain
   explicit.
2. The approved verification values (`VERIFIED`, `PROJECT-DOCUMENTED`,
   `HISTORICAL`, `PROPOSED`, `DEPRECATED`, `BLOCKED`) and compatibility values
   (`SUPPORTED`, `CONDITIONAL`, `UNSUPPORTED`, `NOT_ASSESSED`) remain
   metadata-only OKCI classifications.
3. Control Desk remains authoritative for freshness and validity; no local
   expiration period is introduced.
4. `VERIFIED` requires authoritative verification and linked supporting
   evidence; fictional identifiers, evidence, and claims are prohibited.
5. Catalog lifecycle remains independent from verification status.

## 5. Final proposed 11-root structure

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

The proposed placement is coherent and nonduplicative. In particular,
`provenance.source` explains origin, `references` points to bounded support for
claims, and the remaining provenance fields describe stewardship and lineage.

## 6. Field-definition and control review

The matrix gives each proposed field a definition, purpose, type or
requiredness, format or allowed values, conditional rules, provenance basis,
sensitivity guidance, and validation limitation. The Stage 1 operation,
effect, risk, approval, reversibility, secret-handling, and service-impact
vocabularies match the architecture exactly.

The authority boundaries are appropriate:

- reusable command meaning belongs to OKCI;
- project-specific applicability belongs to project documentation or a future
  project profile;
- approvals, evidence, verification, freshness, invalidation, scope, risks,
  milestones, decisions, checkpoints, and history remain Control Desk
  authority; and
- the record contains projections and references, not copied authoritative
  records or authorization.

Evidence requirements are appropriately conditional. `VERIFIED` requires
resolving authoritative verification and supporting evidence. Compatibility
claims require environment-scoped support or remain `NOT_ASSESSED`.
Descriptive fields may use source references without pretending that source
description is execution evidence. Stale, invalidated, conflicting, or
scope-mismatched support cannot establish `VERIFIED`.

The design is implementation-ready at the File 1 contract level, subject to
the exact preservation condition in Section 10. Some nested shapes remain
described as proposed or conceptual because JSON Schema encoding and external
locator syntax are intentionally deferred; this does not change the approved
semantic boundary.

## 7. Specific control findings

### Provenance source

`provenance.source` is correctly positioned. It identifies the origin of
reusable knowledge and descriptive behavior claims, while `references`
identifies bounded support for particular claims. It must not be used as a
verification record, copied evidence store, or substitute for Control Desk
authority.

### Lifecycle and verification independence

The dimensions are genuinely independent. Verification projects available
authoritative support; lifecycle controls catalog recommendation and lineage.
`DEPRECATED` is correctly handled as a value in the approved verification
metadata vocabulary with a bounded recommendation meaning, while catalog
deprecation is represented independently in `lifecycle`.

### Exact target and approval boundaries

The requirements are sufficiently clear: exact or bounded target identity is
required for writes, destructive operations, external state changes,
privileged and service-impacting operations, high-risk operations, and
potentially irreversible operations. Unknown, ambiguous, unresolved, or
out-of-boundary targets block selection. Backup, confirmation, and dry-run
controls do not create eligibility or authorization. Target expansion,
substitution, command drift, or changed scope requires reassessment and new
applicable approval.

### Control Desk duplication

The contract does not duplicate Control Desk authority. It references and
projects Control Desk facts but does not create, reconcile, broaden, or
replace approval, evidence, verification, freshness, invalidation, risk,
milestone, decision, checkpoint, or history records.

### Portability

The design is portable as a documentation contract because compatibility is
scoped by environment, shell, executable, version, conditions, and project
configuration. It makes no unsupported claim that Termux, macOS, Linux, or a
future environment are interchangeable. Unknown compatibility remains
`NOT_ASSESSED`; one environment's support does not establish another's.

## 8. Remaining issues

No prior-review blocker remains. The following are implementation safeguards,
not reasons to revise the File 1 design:

- The future contract must retain the typed reference domains and bounded
  authority statements exactly; schema convenience must not collapse them
  into an untyped locator.
- External documentation locator syntax, resolution, trust, and version
  pinning remain unspecified by design.
- A future implementation must not infer freshness, validity, or authorization
  from timestamps, schema validity, status strings, or reference shape.
- The future contract should preserve the stated distinction between
  `provenance.source`, `references`, and the rest of `provenance`.

## 9. Deferred decisions

The following are genuinely File 2 or later implementation details, provided
they do not alter the approved semantics:

- JSON Schema dialect, `$defs` strategy, conditional encoding, and validator;
- validator versioning, fixtures, dependency/tool integration, and schema
  tests;
- automatic freshness computation, review windows, expiration, or
  invalidation automation, which remain Control Desk matters; and
- exact machine-readable syntax and resolution policy for external
  documentation references.

These deferrals do not authorize a new enum, local freshness rule, automatic
target selection, transitive reference authority, or execution behavior.

## 10. Acceptance criteria for human approval and implementation

Human approval should be recorded separately and should confirm that:

1. the exact File 1 implementation path is `okci/command-record-contract.md`;
2. the contract contains the approved 11-root structure and assigns every
   field to exactly one root group;
3. `provenance.source` remains nested and nonduplicative;
4. all Stage 1 values and approved OKCI metadata values remain unchanged and
   metadata-only where applicable;
5. `VERIFIED` remains conditional on authoritative verification and linked
   supporting evidence;
6. Control Desk remains authoritative for approval, evidence, verification,
   freshness, invalidation, scope, risks, milestones, decisions, checkpoints,
   and history;
7. typed references retain separate semantics for Control Desk records,
   repository files, project documentation, external documentation, and other
   OKCI records;
8. exact-target rules and unknown-target stop conditions remain explicit;
9. lifecycle and verification remain independent, including the bounded
   meaning of `DEPRECATED`;
10. compatibility remains environment-specific and does not imply
    authorization or verification; and
11. the contract contains no command record, executable example, copied
    evidence, secret, registry, schema, validator, profile, or Control Desk
    artifact.

## 11. Final recommendation

**APPROVE WITH CONDITIONS**

The corrected File 1 design is ready for human approval and for the narrowly
defined contract implementation, but approval must be conditional on the
implementation preserving the approved field map, typed reference domains,
authority boundaries, exact-target rules, and lifecycle/verification
separation described above. This report does not claim that human approval has
occurred.

## 12. Exact implementation boundary if approved

If a human explicitly approves this exact boundary, implementation may:

- create only `okci/command-record-contract.md`;
- document the 11-root structure and all matrix fields;
- document the five typed reference domains, including the minimum typed
  Control Desk and repository-reference shapes and their bounded authority;
- document `provenance.source`, lifecycle/verification independence, exact
  target controls, portability rules, and validation boundaries; and
- use read-only documentation inspection and proportionate documentation
  checks.

Implementation may not create or modify the JSON Schema, registry, command
records, profiles, validator, execution protocol, Control Desk records, or
canonical STS files. It may not execute proposed registry commands or perform
staging, commit, push, tag, publication, deployment, or synchronization.
Any material change to this boundary requires renewed human approval.

## 13. Git status and verification

`git diff --check`: passed.

Final observed status:

```text
## main...origin/main
?? assessments/OKCI-001/FINAL-CLEAN-CHECKPOINT-REPORT.md
?? assessments/OKCI-001/STAGE-2-FILE-1-APPROVED-DECISIONS-REPORT.md
?? assessments/OKCI-001/STAGE-2-FILE-1-CORRECTION-PLAN.md
?? assessments/OKCI-001/STAGE-2-FILE-1-DESIGN-REVIEW.md
?? assessments/OKCI-001/STAGE-2-FILE-1-FINAL-CORRECTION-REPORT.md
?? assessments/OKCI-001/STAGE-2-FILE-1-FINAL-REVIEW.md
?? assessments/OKCI-001/STAGE-2-FILE-1-PREPARATION-REPORT.md
?? assessments/OKCI-001/STAGE-2-FILE-1-APPROVAL-READINESS-REVIEW.md
```

The approval-readiness report is the only file created by this review. All
other untracked assessment files were preserved. This review stops and awaits
human review.
