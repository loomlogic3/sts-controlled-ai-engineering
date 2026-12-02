# STS-OKCI-001 — Stage 2 File 1 Final Review

Recommendation: **REVISE**

Status: Read-only review; implementation remains unstarted.

Date: 2026-11-21

## 1. Documents reviewed

- `AGENTS.md`
- `assessments/OKCI-001/STAGE-2-FILE-1-CORRECTION-PLAN.md`
- `assessments/OKCI-001/STAGE-2-FILE-1-DESIGN-REVIEW.md`
- `assessments/OKCI-001/STAGE-2-FILE-1-APPROVED-DECISIONS-REPORT.md`
- `okci/architecture-and-classification.md`
- `assessments/OKCI-001/STAGE-2-SCOPE-PROPOSAL.md`

The review inspected the actual current documents. No existing file was
modified.

## 2. Approved-decision compliance matrix

| Approved decision | Result | Review finding |
|---|---|---|
| Nested command-record structure with one authoritative field map | Partial | The 11 approved root groups and a complete matrix are present. However, `source` appears as a matrix field without placement under one of those groups, so the map is not fully nesting-consistent. |
| Approved OKCI verification and compatibility classifications | Pass | All six verification values and four compatibility values are present and explicitly limited to OKCI metadata. They are not presented as Control Desk authority. |
| Control Desk authority for freshness and validity; no arbitrary expiration | Pass | The plan assigns freshness and validity to Control Desk, prohibits arbitrary expiration periods, and blocks `VERIFIED` when freshness or validity cannot be established. |
| `VERIFIED` requires authoritative verification and supporting evidence | Pass | The plan requires authoritative verification plus linked supporting evidence, prohibits fictional references, and distinguishes other statuses from verification. |
| Catalog lifecycle independent from verification status | Pass with wording condition | The separate `lifecycle` group and deprecated-command behavior are correctly described. One matrix sentence says `DEPRECATED` is “independent of verification status” while describing a value inside `verification_status`; it should instead state that catalog lifecycle is independent from the status projection. |

Overall, the five decisions are substantively incorporated, but the first and
fifth require a small wording/nesting correction before implementation
approval.

## 3. Field-matrix completeness

The correction plan contains seven matrix subsections covering identity and
command definition, classification, execution context and target constraints,
environment compatibility, verification projection, references/source/
provenance, and lifecycle/limitations.

Each matrix row includes the requested dimensions: field name and stated group,
purpose, type and requiredness, allowed values or format, conditional
requirements, provenance, sensitivity considerations, and validation
limitations. The Stage 1 classification values match the architecture exactly.

The matrix is therefore substantially complete, but not yet implementation
ready for two reasons:

1. `source` is defined as a required object but is absent from the authoritative
   11-group root map. Its placement must be explicitly assigned, most naturally
   under `provenance` or `references`, without creating an additional root
   group.
2. Reference collections are named and their authority boundaries are clear,
   but the initial typed object syntax for repository references and Control
   Desk IDs is not fully defined. The future schema cannot map an underspecified
   reference shape without inventing policy.

## 4. Review of safety and authority controls

The design is consistent with the Stage 1 architecture on the substantive
controls:

- exact or constrained syntax is required;
- the approved operation, effect, risk, approval, reversibility, secret, and
  service vocabularies are preserved;
- exact-target eligibility is required for filesystem writes, destructive and
  external changes, privileged and service-impacting operations, high-risk
  operations, and potentially irreversible operations;
- unknown or ambiguous targets block selection;
- backup, confirmation, and dry-run behavior do not grant eligibility or
  authorization;
- compatibility is environment-specific and does not imply verification or
  authorization; and
- schema validity, classification, compatibility, evidence references, and
  verification status do not grant execution authority.

The plan preserves the three-layer boundary and does not create a second
Control Desk. Control Desk remains authoritative for approval, evidence,
verification, freshness, invalidation, scope, and its own lifecycle records.

## 5. Verification, evidence, provenance, lifecycle, and portability

Verification semantics are appropriately bounded: `VERIFIED` requires current,
valid, appropriately scoped authoritative support and linked evidence; stale,
invalidated, conflicting, or scope-mismatched support cannot establish it.
`last_verified` is sourced from an authoritative record, not registry time.

The separation among `references`, `source`, and `provenance` is conceptually
sound, but `source` placement and reference syntax must be fixed before a
normative contract can map directly to a schema. No fictional identifiers or
copied evidence are allowed.

The independent `lifecycle` group preserves identity and historical evidence
while preventing deprecated commands from being current recommendations. The
wording correction noted in Section 2 is required to avoid confusing lifecycle
with the verification-status enum.

Compatibility is correctly modeled per environment, shell, executable,
version, and project condition. A claim for one platform or shell does not
establish another, and insufficient assessment remains `NOT_ASSESSED`.

## 6. Decisions that can be deferred to File 2

These do not block approval of the human-readable contract, provided the
contract records their boundaries and does not invent policy:

- JSON Schema dialect, validator, and validator-version details;
- schema-specific conditional encoding, `$defs`, property policy, and test
  fixtures;
- automatic freshness computation or a review/expiration window, because the
  contract correctly delegates freshness and validity to Control Desk;
- external-source URI syntax, until an external-source authority is actually
  in scope; and
- validator implementation and repository/tool integration.

The contract may state that `review_due` is null unless an authoritative
Control Desk policy supplies it. Deferring these items does not permit a
future schema or tool to create a local freshness rule or treat structural
validity as verification.

## 7. Decisions that block implementation approval

The following must be corrected or explicitly resolved before File 1 can be
approved for implementation:

1. Place `source` under one approved root group and update the field map so no
   field is effectively top-level outside the 11 groups.
2. Define the minimum initial typed reference shape for repository-relative
   documentation references and Control Desk IDs, including how a reference
   identifies its type and optional section/claim. External references may
   remain explicitly deferred.
3. Correct the lifecycle wording so `DEPRECATED` in the status vocabulary is
   not described as if it were itself the independent lifecycle field.

These are contract-level nesting and semantic decisions, not merely schema
implementation details. Resolving them does not require creating the contract,
schema, registry, validator, profiles, records, or Control Desk artifacts in
this review.

## 8. Acceptance criteria

File 1 should be approved for implementation only when:

- all five approved decisions remain explicit and accurate;
- every matrix field is assigned to exactly one approved root group;
- every field retains the complete required definition dimensions;
- all Stage 1 enum values match `okci/architecture-and-classification.md`;
- the approved OKCI status and compatibility values remain metadata-only;
- `VERIFIED` requires authoritative verification and linked supporting
  evidence;
- freshness and validity remain delegated to Control Desk with no arbitrary
  expiration period;
- exact-target, recovery, secret, service, privilege, and external-state
  controls remain explicit;
- initial reference syntax is sufficiently defined for direct future schema
  mapping, while external-source policy may remain deferred;
- lifecycle is independent from verification status and deprecated commands
  cannot be current recommendations;
- structural validity, semantic correctness, evidence-backed verification,
  human review, and authorization remain separate; and
- no implementation artifact or Control Desk record is created before explicit
  implementation approval.

## 9. Final recommendation

**REVISE**

The correction plan successfully incorporates the five approved decisions and
is substantively aligned with the architecture. The remaining schema dialect,
validator, automatic freshness, and external-reference questions can safely be
deferred to File 2. However, File 1 is not yet implementation-ready because
the field map has one unplaced field (`source`) and the initial reference
syntax is not precise enough for direct schema mapping. The lifecycle wording
also needs a small clarification. After those conditions are corrected and
reviewed, File 1 can be reconsidered for implementation approval.

## 10. Verification and Git status

- Review was read-only except for creating this report.
- No existing file was modified.
- No contract, schema, registry template, validator, profile, command record,
  or Control Desk record was created.
- `git diff --check`: passed.
- No staging, commit, push, tag, publication, deployment, or synchronization
  write was attempted.

Final status after creating this report:

```text
## main...origin/main
?? assessments/OKCI-001/FINAL-CLEAN-CHECKPOINT-REPORT.md
?? assessments/OKCI-001/STAGE-2-FILE-1-APPROVED-DECISIONS-REPORT.md
?? assessments/OKCI-001/STAGE-2-FILE-1-CORRECTION-PLAN.md
?? assessments/OKCI-001/STAGE-2-FILE-1-DESIGN-REVIEW.md
?? assessments/OKCI-001/STAGE-2-FILE-1-FINAL-REVIEW.md
?? assessments/OKCI-001/STAGE-2-FILE-1-PREPARATION-REPORT.md
```

Git synchronization is unchanged: local `main` still reports
`main...origin/main`, and no push was attempted. Implementation remains
unstarted. This review stops for human direction.
