# STS-OKCI-001 — Stage 2, File 1 Preparation Report

Status: Preparation artifact only; implementation of the command-record contract is not authorized by this report.

Date: 2026-11-20

## 1. Mission and preparation boundary

Prepare the implementation boundary and reviewable outline for the first Stage 2 deliverable:

`okci/command-record-contract.md`

This task is read-only preparation except for creating this report. The contract itself, the JSON Schema, the registry template, command records, validators, profiles, examples, and automation are excluded. No command was executed on behalf of OKCI, and no approval or authorization is created by this report.

## 2. Authority and documents inspected

The following were inspected:

- `AGENTS.md`
- `okci/architecture-and-classification.md`
- `assessments/OKCI-001/STAGE-2-SCOPE-PROPOSAL.md`
- `assessments/OKCI-001/IMPLEMENTATION-SPECIFICATION.md`

The contract should use these as follows:

- `okci/architecture-and-classification.md` is authoritative for OKCI responsibility boundaries and the exact Stage 1 classification vocabulary.
- `METHOD.md` remains authoritative for the STS lifecycle, approval, evidence, verification, and completion requirements.
- `CONTROL-DESK.md`, `control-desk/README.md`, and `control-desk/schema.md` remain authoritative for approvals, evidence, verification, freshness, invalidation, history, and Control Desk records.
- `STAGE-2-SCOPE-PROPOSAL.md` is the approved-scope proposal and implementation-boundary reference for this preparation.
- `IMPLEMENTATION-SPECIFICATION.md` supplies the proposed field semantics, verification model, AI selection requirements, and staged roadmap.

The contract should explain these authorities and link to them rather than duplicate their lifecycle or Control Desk rules.

## 3. Current Git state and synchronization

Observed before this report was created:

- Branch: `main`.
- `HEAD`: `85a3485` (`docs(okci): checkpoint review report`).
- Tracking relationship: `main...origin/main` with local `HEAD` and `origin/main` at the same commit.
- Remote: `origin` at `https://github.com/loomlogic3/sts-controlled-ai-engineering.git`.
- Direct read-only remote check: `origin` `refs/heads/main` resolved to `85a34851310acbc8eb2dce3508805e1a20d7b3b1`, matching local `HEAD`.
- Recent commits observed: `85a3485`, `3f11ffc`, `12c8b8c`, `028570d`, and `0182114`.

The repository was **not clean** at the start of this task. The only pre-existing status item observed was:

```text
?? assessments/OKCI-001/FINAL-CLEAN-CHECKPOINT-REPORT.md
```

That file was preserved and not inspected as a required authority for this task. No existing file was modified by this preparation. The non-clean starting state means a clean-worktree prerequisite was not met; final verification must distinguish the pre-existing item from this report.

## 4. Proposed implementation path

Exact proposed file path:

`okci/command-record-contract.md`

The document should be a human-readable, normative field contract. It should define meaning, requiredness, conditional behavior, provenance expectations, limitations, and validation boundaries. It should not be a command registry, execution guide, approval record, evidence record, or authorization list.

## 5. Proposed section-by-section outline

### 1. Document status, authority, and non-goals

State that this is the human-readable command-record contract, identify its authority, versioning relationship, review status, and explicit non-goals. State that a record is knowledge and guidance, not permission.

### 2. Contract model and responsibility boundaries

Describe the OKCI, project operational profile, and STS Control Desk layers. State what OKCI owns and what it may only reference. Link to the architecture and Control Desk authorities.

### 3. Command-record identity

Define the stable immutable `command_id`, naming constraints, uniqueness, and non-reuse after deprecation. Distinguish identity from a record revision and from registry membership.

### 4. Record versioning and schema relationship

Define `record_version` and `schema_version` as separate concepts, compatibility expectations, migration/replacement lineage, and the rule that a newer schema is not proof that an older consumer understands newer semantics.

### 5. Command name and syntax

Define the command name and exact, constrained, or template syntax. Cover executable, arguments, shell/interpreter, quoting, redirection, pipelines, globbing, substitution, working directory, and invocation constraints. State that an executable name alone is insufficient for classification.

### 6. Description and intended use

Define the plain-language purpose, intended outcome, prerequisites, and use boundary. Clarify that purpose describes intent and does not establish safety, verification, approval, or authorization.

### 7. Operation classification

Reuse exactly: `OBSERVE`, `INSPECT`, `ANALYZE`, `PREPARE`, `MODIFY`, and `EXECUTE`. Explain that one or more may apply and that `PREPARE` does not automatically mean safe.

### 8. Effects

Reuse exactly: `FILESYSTEM_READ`, `FILESYSTEM_WRITE`, `NETWORK_ACCESS`, `PRIVILEGED_ACCESS`, `PROCESS_CREATION`, and `EXTERNAL_STATE_CHANGE`. Explain that effects are independent and may coexist.

### 9. Risk flags

Reuse exactly: `DESTRUCTIVE`, `SECRET_EXPOSURE`, `DATA_LOSS`, `EXTERNAL_PUBLICATION`, and `SERVICE_DISRUPTION`. Define contextual assessment and state that database writes do not automatically mean `DATA_LOSS`.

### 10. Approval requirements

Reuse exactly: `NONE`, `HUMAN_APPROVAL_REQUIRED`, and `EXPLICIT_HIGH_RISK_APPROVAL`. Define these as minimum-control descriptions only. State that the field is never an approval, permission, or authorization and that exact-scope approval remains with the STS process and Control Desk.

### 11. Reversibility

Reuse exactly: `REVERSIBLE`, `RECOVERABLE`, `PARTIALLY_REVERSIBLE`, and `IRREVERSIBLE`. Require the value to be grounded in target, recovery, and consequence analysis rather than assumed from command form.

### 12. Target scope and constraints

Define target kind, exact target, constraints, exclusions, working directory, permissions, authentication boundary, recovery boundary, and unknown-target stop conditions. Consequential operations must not rely on an ambiguous target.

### 13. Secret handling

Reuse exactly: `NONE`, `INDIRECT_ONLY`, `SENSITIVE_OUTPUT_POSSIBLE`, and `PROHIBITED`. Prohibit secret values, credentials, tokens, private keys, and unnecessary sensitive output. Define safe redaction and indirect-reference expectations without creating a new enum.

### 14. Service impact

Reuse exactly: `NONE`, `LOCAL_ONLY`, `DEGRADED`, and `OUTAGE_POSSIBLE`. Define when explicit service-impact treatment is required and keep it independent from operation, effects, risk, and approval.

### 15. Environment compatibility

Define the per-record compatibility map and exactly: `SUPPORTED`, `CONDITIONAL`, `UNSUPPORTED`, and `NOT_ASSESSED` as specified by the implementation specification. Explain that compatibility is independent of verification status and never substitutes for target eligibility or approval.

### 16. Prerequisites and execution context

Define required tools and versions, files or state, permissions, human checks, working-directory requirements, shell/runtime assumptions, and failure conditions. Unknown prerequisites must remain unknown and may block selection.

### 17. Verification status

Define the approved status model from the implementation specification: `VERIFIED`, `PROJECT-DOCUMENTED`, `HISTORICAL`, `PROPOSED`, `DEPRECATED`, and `BLOCKED`. Explain precedence and limitations, including that `VERIFIED` requires a valid, current, appropriately scoped Control Desk verification reference.

### 18. Verification evidence and provenance

Separate the OKCI summary from authoritative Control Desk verification and evidence. Define references, scope, freshness, invalidation, current versus historical evidence, `last_verified`, source lineage, reviewer information, and the prohibition on inventing evidence or inferring verification from documentation alone.

### 19. Documentation references

Define typed repository and stable Control Desk references, resolution expectations, source authority, and link conventions. Prefer stable IDs for Control Desk records and avoid ambiguous bare filenames where an authoritative ID is available.

### 20. Limitations and uncertainty

Require explicit unknowns, exclusions, unsupported targets, failure conditions, stale or conflicting evidence, redaction limitations, and non-guarantees. State that uncertainty must not be converted into an optimistic classification, compatibility claim, verification result, or authorization.

### 21. Deprecation and lifecycle

Define lifecycle traceability, immutable identity, replacement/superseding references, reason and date, migration limitations, and preservation of historical records. Deprecation must not erase history or silently authorize a replacement.

### 22. AI command-selection requirements

Summarize the required selection sequence from the implementation specification: observe the actual environment; read instructions; inspect state; understand the requested outcome; consult the project profile and exact OKCI record; check prerequisites, compatibility, scope, risks, approval, and recovery; obtain exact human approval; execute only the approved operation; capture safe evidence; and verify proportionately. Include stop conditions and prohibit automatic retry, command substitution, target expansion, and scope expansion.

### 23. Validation boundaries

Distinguish these five outcomes explicitly:

1. **Structural validity** — types, required fields, nesting, formats where supported, exact approved enum values, and property policy. This does not establish meaning or safety.
2. **Semantic correctness** — whether the record matches the exact command, arguments, shell, target, permissions, effects, risks, compatibility conditions, and internal relationships. This requires semantic/repository checks.
3. **Evidence-backed verification** — whether authoritative Control Desk records exist, resolve, are correctly typed, current, scoped, non-invalidated, and support the claim. A status string or reference shape alone is insufficient.
4. **Human safety review** — whether uncertainty, consequences, recovery, redaction, conflicts, and appropriateness warrant acceptance, blocking, or further investigation. This cannot be delegated entirely to schema validation.
5. **Authorization to perform an action** — exact-scope human approval and applicable Control Desk authority. No command record, classification, schema pass, compatibility claim, or verification status grants authorization.

State that a structurally valid record may still be semantically incorrect, unsupported, unverified, unsafe to select, or unauthorized to execute.

### 24. Relationship to the machine-readable schema and registry template

Define the contract as the explanatory authority for field meaning and limitations, the future schema as structural enforcement, and the future registry template as an empty organization boundary. Require paired review and prohibit silent contract/schema divergence. Do not create either future artifact in this task.

### 25. Open questions and change control

Record unresolved decisions, their effect on implementation, and the process for changing vocabulary, field names, authority boundaries, or validation semantics. Do not silently resolve a policy question by adding a new classification value.

## 6. Existing definitions to reuse

The implementation must import, without adding, renaming, narrowing, or broadening, the exact Stage 1 values for:

- operation;
- effects;
- risk flags;
- approval requirements;
- reversibility;
- secret handling; and
- service impact.

It should also reuse the implementation specification's status values, compatibility states, stable ID conventions, verification rules, AI stop conditions, and structural/semantic/evidence boundary analysis. Any new enum or materially changed meaning is a separate change request requiring explicit review and approval.

## 7. Unresolved design decisions

The following questions materially affect the contract. Recommendations are bounded to the contract task and do not authorize implementation.

| Question | Why it matters | Recommended resolution | Can implementation proceed without resolving it? |
|---|---|---|---|
| Should fields be nested under groups such as `identity`, `syntax`, `context`, `classification`, `compatibility`, `verification`, `provenance`, and `limitations`, or remain top-level? | The field names, cross-references, schema mapping, and future migration depend on this choice. | Use the nested group model proposed in the Stage 2 scope, subject to human approval; document the mapping clearly. | No for the final paired Stage 2 set. A contract draft can be prepared only as a clearly marked proposal. |
| What exact lifecycle/status semantics and precedence should apply when a record is both deprecated and historically verified? | Status ambiguity could cause unsafe AI selection or confuse OKCI summaries with Control Desk state. | Adopt the six statuses and the specification's rule that `DEPRECATED` takes precedence for new selection; document historical verification separately. | No for a normative final contract; implementation can proceed after explicit approval of this interpretation. |
| What exact reference syntax should represent repository paths, Control Desk IDs, and future external sources? | Ambiguous references undermine provenance and evidence resolution. | Use typed repository-relative references and stable Control Desk IDs; defer unsupported external URI policy until needed. | Yes for a contract outline; no for a final contract unless the convention is approved. |
| What review/freshness window applies to verification claims? | `VERIFIED`, `HISTORICAL`, `last_verified`, and invalidation behavior depend on it. | Do not invent a window. State that freshness is determined by the authoritative Control Desk rules and record scope; leave any missing policy as an explicit open item. | Yes, if the contract does not invent a value and clearly marks the boundary. |
| Should every `VERIFIED` claim require both a V- verification record and linked E- evidence? | This affects the minimum provenance needed for an evidence-backed claim. | Use the specification recommendation: require both where the authoritative Control Desk model requires linked evidence; confirm through human review rather than creating a new rule silently. | Yes for preparation; no for a final normative rule if the existing authority does not settle it. |
| Which schema dialect and validator will the future paired deliverable use? | The contract/schema relationship and conditional rules depend on supported features. | Keep the contract validator-neutral, state structural rules in plain language, and resolve the schema dialect separately before schema implementation. | Yes for File 1 alone; no for final paired Stage 2 acceptance. |
| What extension policy is needed for future consumers? | Unrestricted extensions could hide typos or unofficial classifications; overly strict policy could block legitimate future evolution. | Prefer no unrestricted catch-all; if extensions are needed, use explicit namespaced fields and separately review them. | Yes for the initial contract if this recommendation is recorded as provisional. |

No unresolved question authorizes adding a new classification value or weakening the authority boundary.

## 8. Acceptance criteria for the future contract implementation

The future approved implementation should satisfy all of the following:

1. It creates only `okci/command-record-contract.md` for this File 1 task.
2. It defines every proposed field's meaning, type, requiredness, allowed values, conditional behavior, provenance expectation, sensitivity rule, and limitation, or explicitly marks the field as deferred by approved scope.
3. It reproduces the exact Stage 1 vocabulary with no unapproved values.
4. It distinguishes structural validity, semantic correctness, evidence-backed verification, human safety review, and authorization.
5. It states that a record, schema pass, status, classification, compatibility claim, or evidence reference does not authorize execution.
6. It separates current and historical verification and does not infer `last_verified` from a registry edit or historical source.
7. It defines target, recovery, secret, service, compatibility, provenance, deprecation, and uncertainty boundaries.
8. It explains the AI selection stop conditions without implementing an execution protocol or validator.
9. It references canonical STS and Control Desk documents instead of duplicating their authority.
10. It contains no executable command record, real target, secret, evidence claim, approval record, schema, registry template, or implementation artifact outside the approved path.
11. Its links, headings, terminology, and references pass read-only documentation review and `git diff --check`.

## 9. Verification plan after approval

Verification should be read-only and proportionate:

- inspect the final diff and confirm only the approved contract path was added;
- compare every classification value against `okci/architecture-and-classification.md` and the implementation specification;
- perform contract-to-scope field coverage review;
- inspect all links and stable-ID/reference conventions against canonical Control Desk documents;
- review the five validation boundaries and the non-authorization statement for consistency;
- inspect for invented enums, embedded secrets, real target details, executable examples, duplicated authority, and unsupported verification claims;
- run `git diff --check`; and
- record the final Git status, preserving and separately identifying the pre-existing untracked checkpoint report.

No schema validator, dependency installation, project script, command execution, staging, commit, push, tag, publication, deployment, or external state change is part of File 1 preparation or the verification plan unless separately approved.

## 10. Explicit exclusions

This preparation does not create or modify:

- `okci/command-record-contract.md`;
- `okci/schema/command-record.schema.json`;
- `okci/registry-template.yaml`;
- any command record or populated registry;
- a validator or schema fixtures;
- environment or project operational profiles;
- an AI execution or selection implementation;
- Control Desk records;
- canonical STS documentation; or
- commits, tags, publication, deployment, or external state.

## 11. Preparation verification and final report status

This report is the only file created by this task. The pre-existing untracked file `assessments/OKCI-001/FINAL-CLEAN-CHECKPOINT-REPORT.md` was not created, modified, staged, or deleted. No existing file was modified, and no implementation was performed.

The repository remains not clean because that pre-existing untracked file remains. Local `main` and remote `origin/main` are synchronized at `85a3485`; no fetch, staging, commit, push, or other history-changing operation was performed.

Human approval is required before creating `okci/command-record-contract.md`. This report stops at preparation as requested.
