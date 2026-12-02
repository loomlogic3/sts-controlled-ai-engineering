# STS-OKCI-001 — File 1 Final Approval Conditions Brief

Source: `assessments/OKCI-001/STAGE-2-FILE-1-APPROVAL-READINESS-REVIEW.md`

## Decision

**APPROVE WITH CONDITIONS.** The corrected File 1 design is ready for human
approval and narrowly bounded contract implementation. No prior-review blocker
remains. Approval is conditional because human approval has not yet been
granted and implementation must preserve the approved design and authority
boundaries exactly.

## Reasons for the conditional decision

- Prior findings on `provenance.source` placement, typed reference minimums,
  and lifecycle wording are resolved.
- All five human-approved design decisions remain intact.
- The 11-root structure, field map, authority boundaries, exact-target rules,
  portability rules, and lifecycle/verification separation are coherent and
  implementation-ready at the File 1 contract level.
- The future contract must preserve those decisions and must not turn deferred
  File 2 details into new semantics or execution capability.
- Human approval is explicitly still pending; this review itself creates no
  authorization.

## Conditions

1. **Human approval must explicitly authorize the exact File 1 path**
   `okci/command-record-contract.md` and the boundary in this brief.
   **Classification: HUMAN DECISION REQUIRED.**

2. **The contract must contain the approved nested 11-root structure and assign
   every field to exactly one root group.**
   **Classification: IMPLEMENTATION REQUIREMENT.**

3. **`provenance.source` must remain nested, nonduplicative, and distinct from
   `references` and the other provenance fields.** It must not become a
   verification record, copied evidence store, or substitute for Control Desk
   authority.
   **Classification: DESIGN CORRECTION REQUIRED.**

4. **All Stage 1 vocabularies and approved OKCI metadata values must remain
   unchanged and metadata-only where applicable.** No new enum or local
   freshness rule may be introduced.
   **Classification: IMPLEMENTATION REQUIREMENT.**

5. **`VERIFIED` must remain conditional on authoritative verification and
   linked supporting evidence.** Fictional identifiers, evidence, and claims
   are prohibited; stale, invalidated, conflicting, or scope-mismatched
   support cannot establish `VERIFIED`.
   **Classification: IMPLEMENTATION REQUIREMENT.**

6. **Control Desk must remain authoritative** for approval, evidence,
   verification, freshness, invalidation, scope, risks, milestones, decisions,
   checkpoints, and history. The contract may project and reference these
   facts but must not duplicate, reconcile, broaden, or replace them.
   **Classification: DESIGN CORRECTION REQUIRED.**

7. **Typed references must retain five separate domains:** Control Desk
   records, repository files, project documentation, external documentation,
   and other OKCI records. The Control Desk and repository-reference minimum
   shapes must remain normative, with bounded claim/authority scope; the
   implementation must not collapse them into an untyped locator.
   **Classification: IMPLEMENTATION REQUIREMENT.**

8. **Exact-target rules and unknown-target stop conditions must remain
   explicit.** Backup, confirmation, and dry-run controls do not create
   eligibility or authorization; target expansion, substitution, command
   drift, or changed scope requires reassessment and new applicable approval.
   **Classification: DESIGN CORRECTION REQUIRED.**

9. **Lifecycle and verification must remain independent**, including the
   bounded metadata meaning of `DEPRECATED`; catalog deprecation must not erase
   historically valid verification.
   **Classification: DESIGN CORRECTION REQUIRED.**

10. **Compatibility must remain environment-specific** and must not imply
    authorization or verification. Unknown compatibility remains
    `NOT_ASSESSED`; support in one environment must not establish support in
    another.
    **Classification: IMPLEMENTATION REQUIREMENT.**

11. **The File 1 contract must contain no command record, executable example,
    copied evidence, secret, registry, schema, validator, profile, or Control
    Desk artifact.**
    **Classification: IMPLEMENTATION REQUIREMENT.**

12. **Verification must confirm the final contract preserves the approved
    field map, typed reference domains, authority boundaries, exact-target
    rules, lifecycle/verification separation, and deferred scope.** Use
    read-only documentation inspection and proportionate documentation checks.
    **Classification: VERIFICATION REQUIREMENT.**

13. **Deferred implementation details must remain deferred:** JSON Schema
    dialect and encoding, validator and fixtures, dependency/tool integration,
    schema tests, automatic freshness/invalidation behavior, and exact
    machine-readable external-documentation locator/resolution policy.
    **Classification: IMPLEMENTATION REQUIREMENT.**

14. **No implementation may infer freshness, validity, or authorization from
    timestamps, schema validity, status strings, or reference shape.**
    **Classification: IMPLEMENTATION REQUIREMENT.**

## Does any condition block implementation from starting?

**Yes.** Implementation must not start until a human explicitly approves the
exact File 1 path and boundary. After that approval, no remaining condition is
a design blocker; the conditions are mandatory constraints and verification
gates for the authorized implementation.

## Can the conditions be satisfied within the approved File 1 scope?

**Yes.** They can be satisfied within File 1 by creating only the human-readable
contract at `okci/command-record-contract.md`, documenting the approved
structure, fields, typed references, authority boundaries, target controls,
portability rules, and validation boundaries. The review does not authorize
File 2 or later implementation details.

## Exact recommended implementation boundary

If human approval is granted, implementation may:

- create only `okci/command-record-contract.md`;
- document the 11-root structure and all matrix fields;
- document the five typed reference domains, including the minimum typed
  Control Desk and repository-reference shapes and bounded authority;
- document `provenance.source`, lifecycle/verification independence,
  exact-target controls, portability rules, and validation boundaries; and
- use read-only documentation inspection and proportionate documentation
  checks.

## Explicit exclusions

The implementation may not create or modify the JSON Schema, registry, command
records, profiles, validator, execution protocol, Control Desk records, or
canonical STS files. It may not execute proposed registry commands or perform
staging, commit, push, tag, publication, deployment, or synchronization. Any
material boundary change requires renewed human approval.

## Final recommended action

Record a separate human approval decision for this exact boundary. If approved,
implement only `okci/command-record-contract.md`, then verify the conditions
with evidence and stop for the next human review. Until that approval is
recorded, do not begin implementation.

