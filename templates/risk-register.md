# Risk Register

## Purpose

Use this register to identify, evaluate, control, monitor, and close risks throughout a project.

A risk is not resolved merely because it has been documented. Every material risk requires an owner, control, evidence, and review decision.

## Project Information

- Project:
- Repository:
- Register owner:
- Date created:
- Last reviewed:
- Review frequency:
- Status:

## Risk Classification

### Likelihood

- Rare — Not expected under normal conditions
- Unlikely — Possible but not anticipated
- Possible — Could occur
- Likely — Expected in some conditions
- Almost certain — Expected without additional control

### Impact

- Minor — Limited inconvenience or easily reversible effect
- Moderate — Meaningful disruption requiring correction
- Major — Serious operational, data, financial, or security effect
- Severe — Broad damage, loss, or prolonged outage
- Critical — Irreversible, safety-sensitive, or system-wide consequence

### Control priority

- Low — Monitor through normal engineering checks
- Medium — Add defined controls and verification
- High — Require explicit approval, recovery planning, and strong evidence
- Critical — Block execution until separately approved and preflight verified

### Undo-Cost Gating Tiers (Level 6)

- **One-Click Undo** (docs, tests, single pure functions) -> Ships on green test evidence.
- **Cleanup Undo** (shared helpers, internal schemas, refactoring) -> Requires green test evidence + trace inspection + second opinion.
- **No Undo** (migrations, destructive actions, external messaging, payments, production changes) -> Requires separate explicit human approval and pre-flight verification.

## Active Risks

| ID | Risk | Category | Likelihood | Impact | Priority | Owner | Status |
|---|---|---|---|---|---|---|---|
| R-001 |  |  |  |  |  |  | Open |

## Detailed Risk Record

Copy this section for each material risk.

### Risk ID and title

- Risk ID:
- Title:
- Category:
- Date identified:
- Identified by:
- Owner:
- Status: Open

### Description

Describe the uncertain event or condition.

### Cause

-

### Potential consequences

-

### Affected components or users

-

### Existing controls

-

### Control gaps

-

### Proposed treatment

Select one:

- [ ] Avoid
- [ ] Reduce
- [ ] Transfer
- [ ] Accept with evidence
- [ ] Escalate
- [ ] Block the related action

### Planned controls

| Control | Owner | Due date | Evidence required | Status |
|---|---|---|---|---|
|  |  |  |  | Pending |

### Recovery or contingency plan

-

### Approval requirement

- Approval required: Yes / No
- Risk level requiring approval:
- Approval record:
- Approver:

### Verification

- Verification method:
- Verification record:
- Last result:
- Last verified:
- Verified by:

### Residual risk

Describe the risk remaining after controls are applied.

- Residual likelihood:
- Residual impact:
- Residual priority:
- Accepted by:
- Acceptance date:
- Acceptance conditions:
- Acceptance expiry:

### Monitoring

- Indicator:
- Warning threshold:
- Stop threshold:
- Review frequency:
- Last reviewed:
- Next review:
- Escalation path:

### Closure

A risk may close only when it no longer applies or its closure condition has been proven.

- Closure status: Open
- Closure condition:
- Closure evidence:
- Closed by:
- Closure date:
- Reopen condition:

## Risk Review

### Review summary

- Review date:
- Reviewed by:
- New risks identified:
- Risks escalated:
- Risks reduced:
- Risks accepted:
- Risks closed:
- Overdue controls:

### Decisions

-

### Required follow-up

-

## Register Health Check

- [ ] Every material risk has an owner.
- [ ] Every High or Critical risk has an approval boundary.
- [ ] Controls have evidence requirements.
- [ ] Recovery plans exist where required.
- [ ] Residual risks are explicitly accepted.
- [ ] Acceptance decisions have expiry conditions.
- [ ] Closed risks include closure evidence.
- [ ] Review dates are current.
- [ ] Overdue controls have been escalated.

> An undocumented risk is invisible; an uncontrolled risk remains active.
