# STS Agent Control Domains

**Status:** Authoritative documentation for the four foundational STS agent control domains.

**Scope:** Architecture definitions, responsibility boundaries, conceptual relationships, and an evidence-based implementation assessment.

**Not in scope:** Runtime implementation, autonomous execution, orchestration changes, or changes to existing enforcement mechanisms.

---

## 1. Architectural position

STS defines four foundational agent control domains:

1. Harness & Walls
2. Loops & Checks
3. Graphs & Gates
4. Learning

Together, these domains describe the responsibilities required to keep agent-assisted engineering controlled, bounded, verifiable, and capable of learning from evidence.

They are complementary domains, not seven architectural layers and not a sequential task lifecycle.

This document is the canonical reference for these four domains. It does not claim that every responsibility described here is fully implemented or enforced by software.

## 2. Domain definitions and boundaries

### 2.1 Harness & Walls

**Responsibility:** Define and maintain the boundaries within which work may occur.

This domain includes:

- Execution environment and permitted tools.
- Repository and filesystem boundaries.
- Permission and approval requirements.
- Restrictions on sensitive or irreversible operations.
- Persistence and state-change boundaries.
- Guard mechanisms that prevent or detect out-of-scope actions.

**Boundary:** A documented rule is not automatically an enforced restriction. Enforcement depends on the actual execution path and whether that path can be bypassed.

### 2.2 Loops & Checks

**Responsibility:** Keep work cycles bounded and make progress subject to verification.

This domain includes:

- Defined inputs and expected outcomes.
- Small, controlled execution steps.
- Deterministic checks where feasible.
- Failure handling and explicit stop conditions.
- Comparison of expected and observed results.
- Retesting after corrective changes.

**Boundary:** A verification template or checklist does not establish an integrated agent-loop controller. The execution system must actually invoke the checks and respect their results.

### 2.3 Graphs & Gates

**Responsibility:** Represent dependencies and control progression between related work items.

This domain includes:

- Explicit work-item identities.
- Dependency relationships.
- Valid execution ordering.
- Human approval gates.
- Conditions for progression or blocking.
- Recovery-aware planning and consideration of undo cost.

**Boundary:** A graph schema or planning tool does not itself execute a graph, authorize an action, or prove that a runtime respects approval gates.

### 2.4 Learning

**Responsibility:** Convert verified experience into improvements to future work.

This domain includes:

- Recording observed failures and successful remedies.
- Separating evidence from assumptions.
- Updating reusable procedures and command knowledge.
- Improving checks and constraints based on verified lessons.
- Preserving historical records and traceability.

**Boundary:** Recording a lesson does not automatically change runtime behaviour. Any proposed change to a control, policy, or execution mechanism remains subject to its applicable review and approval process.

## 3. Conceptual relationship

The following is a conceptual relationship, not a runtime execution specification:

    STS CONTROLLED ENGINEERING
                 |
       +---------+---------+
       |         |         |
    Harness   Loops &   Graphs &
    & Walls   Checks     Gates
       |         |         |
       +---------+---------+
                 |
              Learning
                 |
       Verified improvements to
       future constraints and procedures

The domains can interact throughout a task. This diagram does not prescribe a fixed execution sequence or imply that the current software automatically coordinates them.

## 4. Distinction from the STS lifecycle

The STS controlled engineering lifecycle is a separate 13-stage process:

1. Mission
2. Current State — Observe
3. Problem — Understand
4. Goal and Scope
5. Out of Scope
6. Risks
7. Acceptance Criteria
8. Human Approval
9. Execute in Small Steps
10. Verify with Evidence
11. Git Checkpoint
12. Lessons Learned
13. Next Milestone

The lifecycle governs the progression of an engineering task.

The four control domains describe the responsibilities that constrain and support that progression.

They must not be combined into a single numbered architecture.

## 5. Distinction from OKCI

The OKCI architecture defines three responsibility layers:

1. **OKCI** — reusable command knowledge and command-selection guidance.
2. **Project operational profiles** — project-specific operational context.
3. **STS Control Desk** — authority for approvals, milestones, risks, execution evidence, verification, freshness and invalidation, decisions, checkpoints, and history.

These are OKCI responsibility layers, not additional STS agent control domains.

The three OKCI layers and four control domains describe different architectural dimensions. Neither count should be used to infer the other.

See `okci/architecture-and-classification.md` for the canonical OKCI classification.

## 6. Historical seven-layer terminology

Historical records refer to a “7-layer agent architecture” or “7-layer agent control architecture,” including:

- `control-desk/approvals/A-2026-026.md`
- `control-desk/milestones/M-2026-028.md`
- `control-desk/milestones/M-2026-029.md`

Those records are historical evidence and must remain unchanged.

The original seven-layer specification has not been recovered or established as the canonical architecture. The historical records themselves describe the four domains listed in this document.

Accordingly:

- The canonical STS agent control model is four foundational control domains.
- Historical seven-layer wording is retained as an unresolved historical reference.
- No additional three domains or layers are inferred.
- Historical milestone and approval records are not rewritten merely to make their terminology match the current canonical documentation.

Any future proposal to establish a seven-layer model must recover or explicitly define its source specification, explain its relationship to the four domains, and pass a separate review and approval process.

## 7. Responsibility and implementation matrix

| Domain | Primary responsibility | Relevant implementation examples | Current assessment |
|---|---|---|---|
| Harness & Walls | Execution boundaries, permissions, and controlled state changes | Git Guard, `scripts/controlled-git`, approval records | Partial |
| Loops & Checks | Bounded work and evidence-based verification | Verification templates, deterministic validators and checks | Partial |
| Graphs & Gates | Dependencies, planning, ordering, and approval gates | Graph contract, JSON schema, example graph, `scripts/graph-plan.py` | Planning foundation implemented |
| Learning | Verified lessons and improvements to reusable controls | Lessons learned, remediation records, OKCI command knowledge | Partial |

These assessments describe the documented repository state and must not be interpreted as proof of complete runtime enforcement.

### 7.1 Harness & Walls — limitations

The Git Guard and controlled Git wrapper provide useful safeguards. However, a caller can bypass the wrapper by invoking Git directly unless the surrounding execution environment routes operations through the controlled path.

Approval-field checks do not, by themselves, establish independent identity authentication or single-use approval consumption.

### 7.2 Loops & Checks — limitations

Templates and deterministic validators support disciplined verification. They do not establish that every agent work cycle is automatically bounded, that every action is checked, or that all failures block progression.

### 7.3 Graphs & Gates — limitations

The graph contract, schema, example, and planner provide a planning foundation. Planning is distinct from execution.

A complete execution system would additionally need enforced approval checks, an execution boundary, failure and recovery behaviour, and persistent execution evidence. A planned approval requirement must never be treated as an approved action.

### 7.4 Learning — limitations

Lessons and reusable command knowledge provide a foundation for learning. Automatic conversion of lessons into enforced runtime constraints has not been established by the presence of records or documentation alone.

## 8. Authority boundaries

This architecture document defines terminology and responsibilities. It does not grant operational authority.

The following boundaries remain in force:

- A milestone or plan does not authorize work beyond its approved scope.
- Human approval is required where the applicable process or risk classification requires it.
- A graph dependency does not constitute approval.
- A successful planning or validation command does not authorize execution.
- A Git commit is a checkpoint, not approval for a subsequent stage.
- Documentation changes do not authorize runtime changes.
- Claims of enforcement require evidence from the actual execution path.

The STS Control Desk remains the governance authority for approvals, milestones, risks, evidence, verification, and checkpoints.

## 9. Change control

Changes to these domain definitions require:

1. A stated reason for the proposed change.
2. Evidence or an explicit architectural rationale.
3. Analysis of effects on the lifecycle, OKCI, and existing implementation.
4. Review of terminology and responsibility boundaries.
5. Explicit approval before implementation.

Historical records must remain traceable. A new canonical definition must not silently rewrite historical evidence.

## 10. Governing principle

**Before you add power, add more control.**

The four domains exist to keep capability within explicit boundaries, work subject to verification, progression subject to gates, and learning grounded in evidence.
