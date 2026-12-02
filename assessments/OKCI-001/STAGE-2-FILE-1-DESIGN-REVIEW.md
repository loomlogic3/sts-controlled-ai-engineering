# STS-OKCI-001 — Stage 2 File 1 Design Review

Status: Read-only design review; implementation remains unauthorized.

Date: 2026-11-20

## 1. Review Objective

Evaluate the proposed OKCI command-record contract before implementation approval. This review covers scope, structure, fields, classifications, safety boundaries, provenance, verification, AI selection, portability, and unresolved design decisions.

No implementation artifact, command record, schema, registry, validator, profile, or Control Desk record is created or approved by this review.

## 2. Documents Reviewed

- `assessments/OKCI-001/STAGE-2-FILE-1-PREPARATION-REPORT.md`
- `okci/architecture-and-classification.md`
- `assessments/OKCI-001/STAGE-2-SCOPE-PROPOSAL.md`
- `assessments/OKCI-001/IMPLEMENTATION-SPECIFICATION.md`

The current Git state was also inspected read-only. `main` and `origin/main` remain at `85a34851310acbc8eb2dce3508805e1a20d7b3b1`.

## 3. Proposed Contract Structure

The preparation report proposes a human-readable normative contract covering:

1. Status, authority, scope, and non-goals.
2. OKCI, project-profile, and Control Desk responsibility boundaries.
3. Command identity, record versioning, and schema relationship.
4. Syntax, intended use, target scope, prerequisites, and execution context.
5. Operation, effects, risks, approval class, reversibility, secret handling, and service impact.
6. Environment compatibility.
7. Verification status, evidence, provenance, references, limitations, uncertainty, and lifecycle.
8. AI selection constraints and stop conditions.
9. Structural, semantic, evidence, human-review, and authorization boundaries.
10. Relationship to the future schema and registry template.

This is substantively complete, but the proposed 25-section outline is larger than necessary for File 1. AI-selection protocol detail and Control Desk lifecycle detail should be limited to contract-relevant constraints and references.

## 4. Proposed Fields and Their Purposes

The design identifies the following fields or field groups:

| Field or group | Purpose |
|---|---|
| `command_id` | Stable, immutable identity; never silently reused. |
| `record_version`, `schema_version` | Separate record revision from contract/schema compatibility. |
| `name`, `purpose` | Human-readable identity and intended operational outcome. |
| `syntax` | Exact, constrained, or templated command form, arguments, shell, quoting, and invocation limits. |
| `operation` | One or more approved operation classifications. |
| `effects` | Applicable filesystem, network, privilege, process, and external-state effects. |
| `risk_flags` | Contextual destructive, secret, data-loss, publication, and service-disruption risks. |
| `approval_requirement` | Minimum control requirement; never an approval or authorization. |
| `reversibility` | Recovery and consequence classification for the stated target and scope. |
| `target_scope` | Target kind, exact target constraints, exclusions, permissions, authentication, and recovery boundary. |
| `secret_handling` | Whether secret or sensitive input/output is absent, indirect, possible, or prohibited. |
| `service_impact` | Local, degraded, outage-possible, or no service impact. |
| `environment_compatibility` | Per-environment compatibility state and conditions, independent of verification status. |
| `prerequisites`, `working_directory` | Preconditions, tools, versions, permissions, state, and invocation location. |
| `expected_results` | Observable intended outcomes, not proof that execution succeeded. |
| `verification_procedure` | Safe method for checking results and obtaining authoritative verification. |
| `failure_conditions` | Conditions requiring a stop, escalation, or reassessment. |
| `limitations` | Unknowns, exclusions, unsupported targets, stale evidence, redaction limits, and non-guarantees. |
| `evidence_references` | Typed documentation and Control Desk references supporting specific claims. |
| `verification_status`, `last_verified`, `review_due`, `stale_reason` | Concise status projection and its freshness/history limitations. |
| `source`, `provenance` | Origin, authority, recorder, review history, timestamps, and replacement lineage. |

The preparation report does not yet provide the required field-by-field contract. Before implementation, each field needs an explicit type, nesting, requiredness, allowed values or format, conditional rules, provenance expectation, sensitivity rule, and limitation.

## 5. Architecture Consistency

The design is consistent with the approved architecture in the following respects:

- It preserves the three-layer model: OKCI, project operational profiles, and STS Control Desk.
- It uses the exact Stage 1 values for operation, effects, risk flags, approval requirements, reversibility, secret handling, and service impact.
- It treats classification dimensions as independent and contextual.
- It does not make an executable name sufficient for classification.
- It records unknown behavior instead of assigning optimistic values.
- It prevents OKCI from executing commands, approving actions, creating evidence by assertion, or changing Control Desk state.

The compatibility states and verification-status values are later-stage specification values, not Stage 1 architecture values. They may be proposed for Stage 2, but must not be described as already approved architecture vocabulary.

## 6. Safety and Authorization Review

The design adequately represents destructive, external, privileged, secret-exposing, service-impacting, and potentially irreversible operations through independent classifications plus target, recovery, prerequisite, and failure-condition fields.

The strongest safety controls are:

- exact or constrained syntax rather than executable-name-only records;
- explicit target scope and exclusions;
- recovery and reversibility analysis;
- separate secret and service-impact dimensions;
- blocking on unknown or ambiguous targets and side effects;
- explicit high-risk approval classification; and
- a clear statement that a record, schema pass, classification, compatibility result, evidence reference, or verification status never authorizes execution.

The contract should make the exact-target requirement explicit for filesystem writes, external state changes, privileged operations, service-impacting operations, and high-risk operations. It should also state that a backup or dry run cannot make an otherwise ineligible target eligible.

## 7. Verification and Evidence Review

The design correctly separates:

- registry metadata and intended behavior;
- compatibility with an environment;
- OKCI verification-status summary;
- authoritative Control Desk verification and evidence; and
- human safety review and authorization.

It correctly requires current, valid, appropriately scoped Control Desk support for `VERIFIED`, preserves historical evidence as historical, and prohibits inferring `last_verified` from a registry edit or documentation alone.

The contract must avoid becoming a second verification authority. Freshness, invalidation, approval scope, evidence results, and lifecycle authority remain Control Desk concerns. OKCI should define how it references and projects those facts, not reproduce their authoritative records.

## 8. AI Selection Protocol Review

The proposed sequence is clear: observe the actual environment; read instructions; inspect state; understand the requested outcome; consult project context and the exact OKCI record; check prerequisites, compatibility, permissions, target, risks, approval, and recovery; obtain exact human approval; execute only the approved operation; capture safe evidence; and verify proportionately.

The stop conditions are adequate. They cover missing or conflicting instructions, missing or stale project context, missing or unsuitable records, `NOT_ASSESSED` compatibility, unknown behavior or target, approval mismatch, target expansion, unexpected side effects, secret exposure, service impact, and failed or stale verification.

The contract should retain only the record-level selection constraints. A complete mandatory AI execution protocol should remain a later, separately approved artifact so File 1 does not become an execution implementation.

## 9. Issues and Contradictions

1. **Scope authority wording:** The preparation report calls the Stage 2 scope proposal an “approved-scope proposal,” although the source document identifies itself as a proposal requiring human review.

2. **Status authority wording:** The report calls the six verification statuses an “approved status model” while also listing status semantics and precedence as unresolved.

3. **Incomplete field contract:** The outline names the field concepts but does not define every field’s exact type, requiredness, nesting, conditional behavior, or reference semantics.

4. **Unresolved nesting:** The report recommends nested groups but describes many fields as if they are top-level. This creates a foreseeable contract/schema mapping problem.

5. **Authority duplication risk:** The proposed treatment of freshness, invalidation, verification scope, and approval could duplicate Control Desk authority unless explicitly limited to references and summaries.

6. **Scope and maintainability:** Twenty-five sections, including a substantial AI-selection protocol, may make the contract harder to maintain and blur the boundary between File 1 and later protocol work.

7. **Conditional target rule needs precision:** “Consequential operation” should be replaced or supplemented with an explicit list of operation classes requiring exact target eligibility.

## 10. Unresolved Questions

- Are the proposed nested groups and exact field placements approved?
- Are `record_version` and `schema_version` required at the same level or in separate groups?
- What is the final command-record lifecycle/status vocabulary, distinct from Control Desk milestone states?
- What exact precedence applies when a record is deprecated but historically verified?
- What typed reference syntax will be used for repository paths, Control Desk IDs, and future external sources?
- What authoritative freshness and review-window rules apply to `VERIFIED` and `HISTORICAL`?
- Must every current verification reference a V- record and linked E- evidence?
- What are the exact conditional requirements for `review_due` and `stale_reason`?
- Which schema dialect and validation method will be approved for the paired implementation?
- Will extensions be prohibited or limited to explicitly namespaced fields?
- How will environment-profile identifiers and compatibility evidence remain portable across Android/Termux, Linux, macOS, Windows, shells, runtimes, versions, and project-specific restrictions?

## 11. Recommended Corrections

Before implementation approval:

1. Replace “approved-scope proposal” with “proposed scope reference.”
2. Label compatibility and verification statuses as proposed pending explicit approval.
3. Add a complete field matrix covering name, nesting, type, requiredness, allowed values, conditions, provenance, sensitivity, and limitations.
4. Resolve or explicitly defer the nested-versus-flat structure and publish one authoritative field map.
5. Define `verification_status` as an OKCI projection only; keep Control Desk verification, freshness, invalidation, and approval authoritative there.
6. Make exact-target eligibility mandatory for writes, external changes, privileged actions, service-impacting actions, and high-risk actions.
7. Reduce the AI-selection section to contract-level constraints and link to future protocol work.
8. Specify the relationship among `evidence_references`, `source`, and `provenance` so the same authority is not recorded redundantly.
9. Define portability conditions as environment-specific claims, never as universal command support.
10. Preserve all unresolved policy decisions as explicit review gates rather than silently encoding them in the future schema.

## 12. Acceptance Criteria

The design should not proceed to implementation approval until:

- the exact File 1 path and implementation boundary are explicitly approved;
- every proposed field has a complete contract definition;
- field nesting and names are settled or explicitly deferred;
- all Stage 1 enum values match the architecture exactly;
- later-stage status and compatibility values are clearly identified as approved or pending;
- structural validity, semantic correctness, evidence-backed verification, human review, and authorization are explicitly separated;
- current, historical, stale, invalidated, and unknown states cannot be confused;
- exact-target, recovery, secret, privilege, service, external-state, and irreversible-operation controls are explicit;
- Control Desk authority is referenced without duplication or replacement;
- portability is defined per environment and does not imply cross-platform verification;
- the AI section does not implement or authorize execution; and
- all unresolved questions affecting safety, authority, or schema compatibility have an approved disposition.

## 13. Final Recommendation

**APPROVE WITH CONDITIONS**

The proposed design is substantively sound and preserves the central control boundary: command knowledge can guide selection, but it cannot grant authorization. Approval should be conditional on correcting the authority/status wording, completing the field-level contract, resolving the structure mapping, tightening exact-target rules, and reducing duplication with the Control Desk and future AI-selection protocol.

Implementation remains unstarted and requires separate human approval of the exact implementation boundary.
