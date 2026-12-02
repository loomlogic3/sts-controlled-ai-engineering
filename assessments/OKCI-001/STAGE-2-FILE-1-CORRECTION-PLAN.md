# STS-OKCI-001 — Stage 2 File 1 Correction Plan

Status: Human-approved Stage 2 design correction; implementation remains unauthorized.

Date: 2026-11-21

Repository: `sts-controlled-ai-engineering`

## 1. Purpose and boundary

This report incorporates the five human-approved design decisions, resolves the
conditions in `STAGE-2-FILE-1-DESIGN-REVIEW.md`, and prepares a reviewable design
for the future human-readable contract at
`okci/command-record-contract.md`.

This report creates no contract, schema, registry template, command record,
validator, AI execution protocol, environment profile, or project profile. It
does not approve Stage 2 implementation, authorize execution, or change any
Control Desk record. A human must approve the proposed design and the exact
implementation boundary before File 1 is created.

Evidence labels used here:

- **Observed** — directly established by the current repository or Git state.
- **Historical** — preserved by an existing record but not re-executed here.
- **Proposed** — design content for human approval; not an approved fact.
- **Unknown** — not established by the inspected authorities.

## 2. Authority and terminology correction

The following distinctions are normative for the future contract.

| Concern | Authority or status | Contract treatment |
|---|---|---|
| OKCI responsibility boundaries and Stage 1 classification values | Approved architecture in `okci/architecture-and-classification.md` | Reuse exactly; do not add, rename, narrow, or broaden values. |
| Stage 2 File 1 scope and implementation boundary | `STAGE-2-SCOPE-PROPOSAL.md`, a proposal for human review | Reference as proposed scope, not approved scope. Explicit approval is still required. |
| Proposed field definitions and nesting in this report | This correction plan | Proposed design only. It becomes normative only if the human reviewer approves it. |
| Verification/status vocabulary and compatibility vocabulary | Human-approved Stage 2 design decisions recorded in this report | Use as OKCI metadata classifications only; they do not replace, create, or override Control Desk authority. |
| Human approval and exact authorization | STS method and applicable Control Desk approval record | Never represented as granted by a command record, classification, status, schema pass, or compatibility result. |
| Approval records, verification records, evidence records, scope, freshness, invalidation, and Control Desk lifecycle decisions | STS Control Desk authoritative Markdown records | OKCI may reference and summarize; it must not duplicate, create, override, or reinterpret these facts. The command catalog's own lifecycle is independent and is represented only by `lifecycle`. |
| OKCI metadata and projections | The command record | Describes reusable command knowledge and bounded projections. It is informational and non-authoritative for Control Desk facts. |

`IMPLEMENTATION-SPECIFICATION.md` is a design authority for the proposed
roadmap and semantics, but its status says implementation is not authorized.
The future contract must preserve that distinction.

## 2.1 Human-approved Stage 2 design decisions

The following decisions are approved for incorporation into the File 1 design:

1. The command record uses the logical groups `identity`,
   `command_definition`, `classification`, `execution_context`,
   `target_constraints`, `environment_compatibility`,
   `verification_projection`, `references`, `provenance`, `lifecycle`, and
   `limitations`. The matrix in Section 4 is the one authoritative field map.
2. `verification_status` uses `VERIFIED`, `PROJECT-DOCUMENTED`, `HISTORICAL`,
   `PROPOSED`, `DEPRECATED`, and `BLOCKED`. Environment compatibility uses
   `SUPPORTED`, `CONDITIONAL`, `UNSUPPORTED`, and `NOT_ASSESSED`. These are
   OKCI metadata classifications only; they do not replace, create, or
   override Control Desk verification, approval, milestone, or lifecycle
   authority.
3. Control Desk remains authoritative for verification freshness and validity.
   OKCI introduces no arbitrary evidence-expiration period. If freshness or
   validity cannot be established, the record must not claim `VERIFIED`.
4. `VERIFIED` requires authoritative verification and linked supporting
   evidence. Other statuses require appropriate provenance and must not imply
   verification. No fictional identifiers, records, evidence, or claims may
   be created.
5. Command-catalog lifecycle is independent from verification status. A
   deprecated command may retain historically valid evidence, but it is not a
   current recommendation.

These approvals authorize correction of the design plan only. They do not
authorize creation of the future contract, schema, registry, records, tools,
profiles, or Control Desk entries.

## 3. Proposed contract shape

The future contract should use one root command record with the following
logical groups. This is the human-approved field map, not an implemented
schema.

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

The group names and placements below are the single authoritative field map for
File 1. A future schema must map to this structure without inventing semantics.
Changing the map is a new design decision requiring explicit human approval
before schema implementation.

## 4. Authoritative field matrix

The matrix defines the proposed contract for every field identified by the
preparation report and implementation specification.

### 4.1 Identity and command definition

| Field and exact group | Purpose | Type; requiredness | Allowed values or format | Conditional requirements | Provenance | Sensitivity; validation limitations |
|---|---|---|---|---|---|---|
| `identity.command_id` | Stable identity for one reusable command variant. | String; required. | Proposed format `CMD-` followed by a stable identifier; uniqueness is registry-wide. | Must not be reused for a materially different command. | Originating OKCI maintainer and review history must be recorded in `provenance`. | Do not include secrets or host-specific credentials. Structural validation cannot establish uniqueness outside the registry. |
| `identity.record_version` | Revision of this command record. | Positive integer; required. | Integer `>= 1`; increments for semantic record changes. | Must not be confused with schema version. | Revision reason belongs in `provenance.review_history`. | Structural validation cannot prove that the increment or change history is truthful. |
| `identity.schema_version` | Contract/schema compatibility identifier. | Positive integer; required. | Integer `>= 1`; exact meaning is governed by the approved contract/schema pair. | A schema-version change does not prove consumer compatibility. | Record the contract/schema source used to produce the record. | No execution or safety claim; a number alone cannot validate migration correctness. |
| `command_definition.name` | Human-readable short name. | String; required; non-empty. | Stable descriptive name; no prescribed enum. | Must identify the command intent without implying authorization. | Source and provenance must support the description. | Do not embed credentials, tokens, or sensitive target identifiers. |
| `command_definition.purpose` | Intended operational outcome. | String; required; non-empty. | Plain language, bounded to the command variant. | Must state what the command is for and not claim that it was executed or verified. | `source` may support the meaning; evidence is not required merely to describe intended behavior. | A purpose is not proof of behavior, safety, approval, or success. |
| `command_definition.syntax` | Exact or constrained invocation semantics. | Object; required. | `kind` is proposed as `exact`, `constrained`, or `template`; includes command text, executable, arguments, shell/interpreter, and invocation constraints. | Must state quoting, redirection, pipelines, globbing, substitution, and retry/substitution limits when relevant. Executable name alone is insufficient. | Behavior claims require source documentation or appropriately scoped evidence references. | Redact secrets and sensitive target values. Schema can check shape, not shell semantics or actual effects. |
| `command_definition.expected_results` | Observable intended outcomes. | Non-empty array of strings; required. | Each item is an observable result, not a status assertion. | Must not be used as execution evidence. | May be supported by documentation or verification references, but the list itself is not authoritative evidence. | Redact sensitive output. Structural validity cannot prove observability or correctness. |
| `command_definition.verification_procedure` | Safe method for checking the outcome and obtaining authoritative verification. | Non-empty array of strings; required. | Plain-language checks; no automatic execution instructions are created by this field. | Must identify relevant target, scope, evidence, and Control Desk handoff where applicable. | The result belongs to Control Desk verification/evidence records, not this field. | Do not put secrets or claim a result that has not occurred. It is not an execution protocol. |
| `command_definition.failure_conditions` | Conditions requiring stop, escalation, or reassessment. | Non-empty array of strings; required. | Must include unknown/ambiguous target and material compatibility, approval, permission, or side-effect failures when relevant. | Must be consistent with classification and target rules. | Derived from command analysis and authoritative limitations; actual failures require evidence. | Schema cannot detect every operational failure. |

### 4.2 Classification

| Field and exact group | Purpose | Type; requiredness | Allowed values or format | Conditional requirements | Provenance | Sensitivity; validation limitations |
|---|---|---|---|---|---|---|
| `classification.operation` | Applicable operation dimensions. | Non-empty array of strings; required. | Exactly: `OBSERVE`, `INSPECT`, `ANALYZE`, `PREPARE`, `MODIFY`, `EXECUTE`. | Assess the actual syntax and context; `PREPARE` is not automatically safe. | Must be justified by command-definition analysis. | Classification is not permission; schema cannot infer behavior from an executable name. |
| `classification.effects` | All applicable effects. | Non-empty array of strings; required. | Exactly: `FILESYSTEM_READ`, `FILESYSTEM_WRITE`, `NETWORK_ACCESS`, `PRIVILEGED_ACCESS`, `PROCESS_CREATION`, `EXTERNAL_STATE_CHANGE`. | Include every applicable effect; effects may coexist. | Support with source analysis and, where claimed, scoped evidence. | Do not treat absence of an effect as proof that it cannot occur. |
| `classification.risk_flags` | Contextual risks. | Array of strings; required, may be empty only when justified. | Exactly: `DESTRUCTIVE`, `SECRET_EXPOSURE`, `DATA_LOSS`, `EXTERNAL_PUBLICATION`, `SERVICE_DISRUPTION`. | `DATA_LOSS` requires contextual target/recovery/consequence analysis; database writing alone is insufficient. | Reason and limitations must be recorded in `limitations` or source notes. | Schema validates enum membership, not risk judgment. |
| `classification.approval_requirement` | Minimum control classification. | String; required. | Exactly: `NONE`, `HUMAN_APPROVAL_REQUIRED`, `EXPLICIT_HIGH_RISK_APPROVAL`. | Must reflect the exact operation and scope. It is never an approval. | Applicable STS/Control Desk policy is the authority; no approval record is copied here. | A classification does not establish human approval or authorization. |
| `classification.reversibility` | Consequence and recovery category for the stated target/scope. | String; required. | Exactly: `REVERSIBLE`, `RECOVERABLE`, `PARTIALLY_REVERSIBLE`, `IRREVERSIBLE`. | Must be based on actual target and recovery boundary, not command form alone. | Recovery claims require source/evidence support or an explicit limitation. | Schema cannot prove recoverability. |
| `classification.secret_handling` | Secret and sensitive-data handling boundary. | String; required. | Exactly: `NONE`, `INDIRECT_ONLY`, `SENSITIVE_OUTPUT_POSSIBLE`, `PROHIBITED`. | Must be explicit whenever input, output, environment, or target may expose sensitive data. | Record the basis and redaction limits; do not reproduce secret values. | Schema cannot detect secrets hidden in arbitrary strings. |
| `classification.service_impact` | Possible service effect. | String; required. | Exactly: `NONE`, `LOCAL_ONLY`, `DEGRADED`, `OUTAGE_POSSIBLE`. | Must be explicit for service-impacting operations. | Support with operational analysis and evidence where available. | Compatibility or verification does not remove service risk. |

### 4.3 Execution context and target constraints

| Field and exact group | Purpose | Type; requiredness | Allowed values or format | Conditional requirements | Provenance | Sensitivity; validation limitations |
|---|---|---|---|---|---|---|
| `execution_context.prerequisites` | Required tools, versions, files/state, permissions, authentication, and human checks. | Non-empty array of objects or structured strings; required. | Each prerequisite identifies the requirement and, when known, its version/condition. | Unknown critical prerequisites must remain unknown and block selection. | Facts must be supported by source, profile references when later approved, or evidence. | Avoid credentials; schema cannot establish the live environment. |
| `execution_context.working_directory` | Invocation location and path constraints. | Object; required. | Proposed fields: `required` boolean, `rule` string, optional typed path constraint. | Must be precise enough to distinguish repositories, subdirectories, and external contexts. | Project-specific paths belong to a project profile; do not generalize them into reusable metadata. | Redact sensitive absolute paths. Structural validation cannot prove the current directory. |
| `target_constraints.target_scope` | Defines what the command may affect and the recovery boundary. | Object; required for every record. | Proposed fields: `kind`, `target`, `constraints`, `exclusions`, `permissions`, `authentication_boundary`, `recovery_boundary`. | Exact-target eligibility is mandatory for filesystem writes, destructive operations, external state changes, privileged operations, service-impacting operations, high-risk operations, and potentially irreversible operations. | Target facts must be established for the actual operation; references may support reusable constraints but do not approve a live target. | Redact sensitive identifiers while preserving identity precision. Schema cannot decide whether a target is actually authoritative or eligible. |

### 4.4 Environment compatibility

| Field and exact group | Purpose | Type; requiredness | Allowed values or format | Conditional requirements | Provenance | Sensitivity; validation limitations |
|---|---|---|---|---|---|---|
| `environment_compatibility` | Per-environment compatibility projection. | Object/map; required. | One entry per declared environment; entry fields proposed as `profile_ref`, `status`, `shell`, `executable`, `version_constraints`, `conditions`, `references`. | `status` uses the approved OKCI metadata vocabulary: `SUPPORTED`, `CONDITIONAL`, `UNSUPPORTED`, `NOT_ASSESSED`. `CONDITIONAL` names all material conditions; `UNSUPPORTED` explains why; `NOT_ASSESSED` means insufficient evidence. | Compatibility evidence is environment-specific and may reference approved environment/profile records when they exist. | Do not include a separate universal `supported_environments` list. Schema cannot prove a host matches the entry. |
| `environment_compatibility.<environment>.status` | Compatibility state for one named environment. | String; required per entry. | Approved OKCI metadata values above; not Stage 1 architecture vocabulary. | Never use `SUPPORTED` without environment-scoped support. | Must be supported by environment-specific evidence or remain `NOT_ASSESSED`. | Compatibility is not verification, target eligibility, or authorization. |
| `environment_compatibility.<environment>.references` | References supporting that environment claim. | Array of typed references; required per entry, may be empty only for `NOT_ASSESSED`. | References must resolve and support the exact environment claim. | A Linux claim does not establish macOS, Windows, Android/Termux, a different shell, runtime/tool version, or project configuration. | Evidence authority remains Control Desk or the explicitly identified source. | Do not invent identifiers or infer support from a different environment. |

### 4.5 Verification projection

| Field and exact group | Purpose | Type; requiredness | Allowed values or format | Conditional requirements | Provenance | Sensitivity; validation limitations |
|---|---|---|---|---|---|---|
| `verification_projection.verification_status` | Concise OKCI projection of current authoritative support status. | String; required. | Approved OKCI metadata values: `VERIFIED`, `PROJECT-DOCUMENTED`, `HISTORICAL`, `PROPOSED`, `DEPRECATED`, `BLOCKED`. | `VERIFIED` requires authoritative verification plus linked supporting evidence. `DEPRECATED` in this approved status vocabulary is a metadata classification indicating that the command is not recommended for new selection; it does not define catalog lifecycle. The separate `lifecycle` group independently records catalog deprecation and lineage. Missing, stale, invalid, conflicting, or scope-mismatched support cannot be `VERIFIED`. | Control Desk verification/evidence records remain authoritative; this field cannot create or override them. | A status string is not proof and does not grant approval, authorization, or lifecycle authority. |
| `verification_projection.last_verified` | Date/time of the authoritative verification represented by the projection. | Nullable timestamp; required field with `null` allowed. | ISO 8601 timestamp with timezone when present. | Non-null only when a resolving authoritative verification record supports it; never use registry edit time or documentation time. | Must match the authoritative record's verification date. | Schema cannot prove freshness or invalidation. |
| `verification_projection.review_due` | Optional review date projected from an authoritative policy or decision. | Nullable date; required field with `null` allowed. | ISO 8601 date when present. | Do not invent a review window or expiration period. A non-null value requires a source/authority that establishes it. | Control Desk policy/decision is authoritative. | Unknown policy must remain `null` with an explanation in `stale_reason` or `limitations`. |
| `verification_projection.stale_reason` | Explains stale, historical, invalidated, unresolved, or limited support. | Nullable string; required field with `null` allowed. | Plain-language reason. | Required when status is `HISTORICAL`, `BLOCKED`, or evidence is stale/invalidated/scope-mismatched; exact policy is pending approval. | Must describe the authoritative limitation without replacing it. | Do not use it to conceal missing evidence or declare a new authoritative state. |

### 4.6 References and provenance

| Field and exact group | Purpose | Type; requiredness | Allowed values or format | Conditional requirements | Provenance | Sensitivity; validation limitations |
|---|---|---|---|---|---|---|
| `references` | Claim-support index, not an evidence store. | Object; required. | Typed collections: `control_desk_records`, `repository_files`, `project_documentation`, `external_documentation`, and `okci_records`. | `control_desk_records` is required for `VERIFIED` and must include authoritative verification plus linked supporting evidence. Other statuses require appropriate provenance but must not imply verification. External documentation remains deferred for machine-readable resolution. | Each reference retains the authority of the source it identifies; OKCI stores only the pointer and bounded claim scope. | Store IDs/paths or deferred external locators, not copied output or secrets. Reference shape alone is not evidence. |
| `references.control_desk_records` | Identifies authoritative STS Control Desk approval, evidence, verification, risk, decision, milestone, or related records used for a claim. | Array of typed reference objects; required, may be empty except where conditional rules require entries. | Conceptual fields: `type`, `record_id`, optional `section_or_claim`, and `support_scope`; IDs use the record's established type, such as `A-...`, `E-...`, `V-...`, `R-...`, `D-...`, or `M-...`. | No fictional IDs. `VERIFIED` requires resolving an authoritative verification and linked supporting evidence for the exact claim. A Control Desk reference may support only the facts its record establishes; it does not broaden scope or imply authorization. | Control Desk Markdown is authoritative; OKCI stores only the reference and bounded summary. | A valid ID does not prove that the record body supports the claim; schema cannot resolve freshness or invalidation. |
| `references.repository_files` | Identifies repository-relative files or paths that support source inspection, intended behavior, constraints, or implementation context. | Array of typed reference objects; required, may be empty. | Conceptual fields: `type: repository_file`, `path`, optional `section_or_claim`, and `support_scope`; paths are repository-relative. | Cannot by itself establish execution, current verification, freshness, authorization, or live environment compatibility. | The repository file is authoritative only for its own content and observed state. | Do not expose secrets or sensitive absolute paths; syntax validation cannot prove file existence or claim truth. |
| `references.project_documentation` | Identifies project-owned documentation describing project workflows, environment assumptions, entry points, or constraints. | Array of typed reference objects; required, may be empty. | Conceptual fields: `type: project_documentation`, `path_or_locator`, optional `section_or_claim`, and `support_scope`. | A project-documentation reference is scoped to the project and context it names; it cannot generalize to another project or establish execution verification. | The project documentation is authoritative only for its declared project context. | Do not treat project documentation as a Control Desk record or live compatibility proof. |
| `references.external_documentation` | Identifies documentation outside the repository or Control Desk that informs command meaning or constraints. | Array of typed reference objects; required, may be empty. | Conceptual fields: `type: external_documentation`, `locator`, optional `title_or_publisher`, `section_or_claim`, and `support_scope`; exact URI/locator syntax is deferred to File 2. | May support only the explicitly bounded informational claim. It cannot establish approval, execution evidence, current verification, or authorization. | Authority is limited to the external publisher/source and does not replace STS authority. | Resolution, trust, version pinning, and machine-readable syntax are not defined in File 1. |
| `references.okci_records` | Identifies other OKCI records used for reusable command knowledge, related variants, or lineage. | Array of typed reference objects; required, may be empty. | Conceptual fields: `type: okci_record`, `record_id`, optional `section_or_claim`, and `support_scope`; exact identifier syntax is deferred if no approved registry exists. | May provide contextual or historical OKCI information only; it cannot establish Control Desk approval, evidence, verification, freshness, or authorization. | The referenced OKCI record is authoritative only for its own recorded content and status. | Do not invent IDs or imply transitive authority from a referenced OKCI record. |
| `provenance.source` | Origin of reusable command knowledge and descriptive behavior claims. | Object; required. | Proposed fields: `kind`, `references`, `source_commit`, `source_note`; `references` points to the typed reference collections above. | Must distinguish documentation/source inspection from executed evidence. It must not duplicate the claim-support index or represent verification. | Source identifies origin; it does not replace `references` or Control Desk authority. | Do not copy source content, secrets, or unredacted output. |
| `provenance` | Record stewardship and lineage, including the nested source origin, not claim evidence. | Object; required. | Proposed fields: `source`, `recorded_by`, `recorded_at`, `review_history`, `replacement_command_id`. | `recorded_at` is record-entry time, not verification time. `review_history` appends rather than erases. Other statuses require provenance appropriate to their basis. | Identifies who/when recorded and how the record changed. | Do not use provenance timestamps to fabricate `last_verified`; avoid personal or credential data. |

The relationship is therefore: `provenance.source` explains where the
knowledge came from; `references` identifies bounded support for particular
claims; and the rest of `provenance` explains who recorded/reviewed the OKCI
record and its lineage. `source` is not a twelfth root group and is not a
second copy of `references`. None of the three is a replacement for
authoritative Control Desk records.

### 4.7 Lifecycle and limitations

| Field and exact group | Purpose | Type; requiredness | Allowed values or format | Conditional requirements | Provenance | Sensitivity; validation limitations |
|---|---|---|---|---|---|---|
| `lifecycle` | Retains command-catalog deprecation and replacement lineage independently from verification status and Control Desk lifecycle. | Object; required. | Proposed fields: `deprecated_at`, `deprecation_reason`, `replacement_command_id`, `migration_limitations`; nullable/empty when not deprecated. | When the catalog lifecycle is deprecated, reason, date, and migration limitation are required; replacement may be null only when none exists and that absence is explained. A deprecated command may retain historically valid evidence but is not a current recommendation. | Record lineage in `provenance.review_history` as well; do not erase old identity. | Do not conflate catalog lifecycle with `verification_status` or Control Desk milestone/lifecycle state. |
| `limitations` | Explicit unknowns, exclusions, unsupported targets, redaction limits, stale/conflicting evidence, and non-guarantees. | Non-empty array of strings; required. | Plain-language bounded limitations. | Must include material unknowns and environment/target restrictions; cannot be used to silently waive a stop condition. | Derived from source, evidence scope, and review. | Do not include secrets. Schema cannot judge whether limitations are complete. |

## 5. Exact-target eligibility rules

Target eligibility is a precondition for selection, separate from approval and
separate from execution authorization.

For each of the following, `target_scope` must identify the exact target or a
bounded target set precise enough for the specific operation:

- filesystem writes, including generated files, databases, caches, logs, and redirection targets;
- destructive operations;
- external state changes, including publication, remote mutation, or service control;
- privileged operations;
- service-impacting operations;
- high-risk operations; and
- potentially irreversible operations.

The record must state target kind, identity, scope, explicit exclusions,
permissions/authentication boundary, and recovery boundary. An unknown,
ambiguous, unresolved, or out-of-boundary target blocks selection. A
backup, confirmation prompt, or dry run does not grant eligibility or
authorization to an otherwise ineligible target. Those controls apply only
after eligibility is established.

Target expansion, target substitution, command drift, or changed scope
requires reassessment and the applicable new approval. No automatic target
selection, fallback, recovery, retry, or substitution mechanism is defined by
this contract. Record eligibility is informational; it is not execution
authorization.

## 6. Verification and status authority

Verification fields are projections and references only. Control Desk remains
authoritative for verification records, evidence records, approval records,
scope, freshness, invalidation, and lifecycle decisions. The contract must
not independently create, override, or reconcile those facts.

The approved OKCI metadata vocabulary must distinguish:

- `VERIFIED`: OKCI projection only; authoritative, valid, appropriately scoped Control Desk verification and linked supporting evidence exist.
- `HISTORICAL`: prior support exists but is outside current scope/window, tied to an earlier context, or explicitly retained as history.
- `PROJECT-DOCUMENTED`: current project documentation supports the command, without adequate current verification.
- `PROPOSED`: candidate knowledge lacks sufficient authoritative support.
- `BLOCKED`: a known failure, prohibited behavior, missing critical prerequisite, invalid reference, unresolved safety conflict, or contradiction prevents safe recommendation.
- `DEPRECATED`: an OKCI status projection that is not recommended for new selection; historical verification may remain visible. It does not define or replace the separate command-catalog `lifecycle` field.
- **Unknown**: missing or unresolved facts must remain unknown and must not be converted to a positive status.
- **Stale or invalidated evidence**: must be represented through the applicable projected status and explicit reason; it cannot establish `VERIFIED`.

These values are approved OKCI metadata classifications, not Stage 1
architecture values and not Control Desk authority. The future contract must
project freshness and validity only from Control Desk authority, without
inventing an expiration period. Catalog lifecycle is a separate dimension:
its deprecation state controls current recommendation and lineage, while
verification status describes the support projection. Therefore a deprecated
command is not automatically unverified, and a historically verified command
is not automatically current. A status, reference, schema pass, compatibility
claim, approval classification, or verification summary never constitutes
human approval or authorization.

## 7. Evidence and provenance rules

Reference types have bounded support:

| Reference type | May support | May not establish by itself |
|---|---|---|
| Repository files or paths | Source-level meaning, documented constraints, method, or implementation context | Execution success, current verification, freshness, authorization, or live environment compatibility |
| Project documentation | Project-scoped workflows, environment assumptions, entry points, or constraints | General claims about another project, live execution, current verification, freshness, or authorization |
| Control Desk `E-...` evidence | The exact historical/current observation documented by that evidence record, within its scope | Broader claims, a different target/environment, current validity after invalidation, or approval |
| Control Desk `V-...` verification | The verification result and scope recorded by that verification record | A new verification, authorization, or compatibility outside its recorded environment/context |
| Control Desk `A-...` approval | The exact approval scope and conditions recorded by the approval record | Broader scope, future approval, execution success, or verification |
| Control Desk `R-...`, `M-...`, `D-...` records | The risk, milestone, or decision facts they explicitly contain | Replacement of approval/evidence/verification authority or facts outside their scope |
| External documentation | The explicitly bounded informational claim from the identified publisher/source | Approval, execution evidence, current verification, freshness, authorization, or any claim outside its scope; machine-readable syntax is deferred |
| Other OKCI record | Contextual or historical reusable knowledge explicitly recorded by that OKCI record | Control Desk approval, evidence, verification, freshness, authorization, or transitive authority |

No identifier may be invented. Every claimed Control Desk reference must be
resolved by exact path/front-matter ID and checked for record type, scope,
freshness, invalidation, and claim support. The contract must not copy full
approval, evidence, or verification records into OKCI.

## 8. AI selection boundary

File 1 should retain only record-level constraints needed for safe
interpretation and selection: exact/constrained syntax, prerequisites,
environment conditions, target boundaries, effects, risks, secret handling,
service impact, reversibility, limitations, status projection, references,
and stop conditions.

It must not reproduce the full future AI execution protocol. A command record
is informational. Schema validation is not safety validation. Compatibility is
not authorization. Verification is not authorization. Approval classifications
do not constitute approval. Human authorization must be obtained through the
applicable STS/Control Desk process for the exact operation and target.

## 9. Portability rules

Compatibility is an environment-specific claim. An entry for Linux does not
establish compatibility or verification for macOS, Windows, Android/Termux,
another shell, a different runtime/tool version, or a different project
configuration. Each such context is separate and may be `NOT_ASSESSED`.

Unknown environment facts must remain unknown; they must not be represented as
`SUPPORTED`. A project profile may narrow a generally compatible environment,
but cannot broaden the claim without evidence. Version, shell, path,
permission, platform, or project changes require reassessment.

## 10. Proposed document headings for `command-record-contract.md`

1. Document status, authority, and non-goals
2. Contract model and responsibility boundaries
3. Record structure and field groups
4. Identity and command definition
5. Classification vocabulary
6. Execution context and exact target constraints
7. Environment-specific compatibility
8. Verification projection and Control Desk authority
9. References, source, and provenance
10. Lifecycle and limitations
11. Selection constraints and stop conditions
12. Validation boundaries and schema relationship
13. Open decisions and change control

The AI section should be a short selection-boundary section, not a mandatory
execution workflow.

## 11. Unresolved decisions

| Question | Impact | Recommended decision | Blocks implementation? |
|---|---|---|---|
| Are the approved root groups and exact field placements final for the paired implementation? | Determines field names, schema mapping, and migration stability. | Use the Section 3 map as authoritative; any change requires explicit human approval before schema work. | Yes for implementation of a normative contract/schema pair. |
| How will the future schema encode the approved OKCI metadata classifications without implying Control Desk authority? | Determines enum descriptions, conditional rules, and consumer-facing documentation. | Preserve the exact approved values and explicitly state their metadata-only scope. | Yes for schema implementation; no semantic change may be inferred. |
| Which Control Desk rule establishes freshness or validity in each deployment context? | Determines status projection, `last_verified`, `review_due`, and stale handling. | Do not invent a duration. Reference the applicable Control Desk authority and leave fields null or non-`VERIFIED` when freshness/validity cannot be established. | Yes for any implementation that computes freshness automatically. |
| Does the authoritative Control Desk model require a particular linked-record shape beyond the approved minimum? | Determines reference resolution and schema condition details. | Preserve the approved minimum: authoritative verification plus linked supporting evidence for `VERIFIED`; resolve exact record types and claim scope. | Yes if schema validation is to enforce more than that minimum. |
| What exact typed syntax is approved for repository paths, sections, and future external sources? | Affects reference resolution and portability. | Use repository-relative documentation references and stable Control Desk IDs initially; defer external references until separately specified. | Yes for external-reference validation; no for an initial contract limited to the two approved types. |
| How should the independent command-catalog lifecycle be represented when a command is deprecated but evidence remains historically valid? | Avoids conflating catalog recommendation state with verification status or Control Desk lifecycle. | Keep `lifecycle` independent; retain historical references, but prevent current recommendation for `DEPRECATED`. | Yes for final selection semantics and schema mapping. |
| Which JSON Schema dialect and validator are approved for the paired Stage 2 implementation? | Affects expressible conditional rules and verification strategy. | Keep this contract validator-neutral; approve the dialect before schema creation. | No for File 1 alone; yes for schema implementation. |
| Are unrestricted extensions prohibited? | Affects typo detection and future evolution. | Prohibit unnamespaced extensions; allow only separately approved namespaced extensions. | No for the contract if recorded as policy, yes for schema enforcement if not decided. |

No unresolved question authorizes a new enum, arbitrary freshness period,
automatic target selection, authority duplication, or execution behavior.

## 11.1 Explicit File 2 and later deferrals

The following are intentionally deferred and are not assumptions of this File
1 contract:

- JSON Schema dialect, `$defs` strategy, extension policy, and validator
  implementation belong to File 2.
- Validator implementation, versioning, fixtures, and repository/tool
  integration belong to File 2 or a later implementation task.
- Automatic freshness computation, review windows, and expiration rules are
  deferred to the applicable Control Desk authority and later implementation;
  File 1 defines no local timer or automatic invalidation rule.
- Exact machine-readable syntax for external documentation references is
  deferred to File 2 or a later approved reference policy. File 1 defines the
  conceptual type and bounded authority only.

These deferrals cannot be used to infer a validator, freshness rule, external
reference trust policy, or new authority boundary.

## 11.2 Lifecycle and verification decision

The earlier proposed wording placed `DEPRECATED` in the verification-status
vocabulary and then described it as independent of verification status. That
wording was logically contradictory: a value inside `verification_status`
cannot also be described as outside that dimension.

The human-approved status vocabulary is retained without silently changing its
enum. In that vocabulary, `DEPRECATED` means an OKCI metadata projection that
the command is not recommended for new selection; it does not mean
unverified, invalid, or lacking historical evidence. Catalog lifecycle is a
separate, independent dimension in the root `lifecycle` group, using
`deprecated_at`, `deprecation_reason`, `replacement_command_id`, and
`migration_limitations` to record catalog state and lineage. The lifecycle
fields determine whether the catalog presents a command as current or
deprecated; the verification projection describes the support available for
the command. No new lifecycle enum is introduced by File 1.

Accordingly, a command may have historically valid authoritative verification
and still be deprecated in the catalog, and a command with a positive
verification projection is not automatically current. The future contract must
evaluate both dimensions explicitly and must not derive one from the other.

## 12. Acceptance criteria for human approval of the design

The human reviewer should approve the contract design only when:

1. The exact File 1 path and implementation boundary are approved separately from this report.
2. The proposed nesting map and every field in the matrix are accepted or explicitly revised.
3. Stage 1 values exactly match the approved architecture.
4. Approved status and compatibility values are explicitly labeled as OKCI metadata classifications and are not used as Control Desk authority.
5. Exact-target eligibility is mandatory for every listed consequential class, with ambiguity blocking selection.
6. Backup and dry run are expressly non-authorizing and non-eligibility-granting.
7. Control Desk authority for approvals, evidence, verification, scope, freshness, invalidation, and lifecycle is preserved.
8. Current, historical, proposed, unknown, stale, and invalidated evidence cannot be confused.
9. `references`, `source`, and `provenance` have non-overlapping purposes and typed reference limits.
10. Compatibility is environment-specific, including shells, versions, platforms, and project configuration.
11. The AI section is limited to selection constraints and does not implement an execution protocol.
12. Structural validity, semantic correctness, evidence-backed verification, human safety review, and authorization are explicitly separated.
13. Remaining decisions have an approved disposition before schema or registry implementation.

## 13. Verification and stopping point

After human approval, verification of the future contract should include a
read-only field-coverage review against this matrix and the authoritative
documents, exact enum comparison, reference/authority review, redaction and
invented-evidence inspection, and `git diff --check`.

This report stops before implementation. No `okci/command-record-contract.md`
or other implementation artifact has been created. Human approval is required
before proceeding.
