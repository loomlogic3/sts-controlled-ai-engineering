# STS Controlled AI Engineering

A practical, platform-independent method for planning, building, testing, and shipping software with AI while keeping humans in control.

## Purpose

AI can increase the speed and power of software development, but greater power also increases the need for deliberate control.

STS Controlled AI Engineering provides a repeatable workflow for using AI coding assistants without surrendering human judgment, security boundaries, verification, or accountability.

The method can be used with Codex, ChatGPT, terminal-based tools, local AI systems, or other engineering assistants.

## Core Principle

> Before you add power, add more control.

AI may help observe, explain, plan, implement, test, and document work. A human remains responsible for approving sensitive actions, evaluating evidence, and deciding when a milestone is complete.

## Controlled Engineering Lifecycle

The canonical lifecycle is:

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

Each stage creates a control boundary. Work should not advance merely because an AI system is capable of continuing.

### Agent Control Architecture

To ensure assistants operate safely, the method incorporates four foundational control layers:
- **Harness & Walls**: Environments, least-privilege permissions, sandboxing, and persistent session memory (`PROGRESS.md`, disk checkpoints).
- **Loops & Checks**: Deterministic checks that can fail (Level 3) and structured feedback loops (Level 4: expected vs. saw, fences, dead ends).
- **Graphs & Gates**: Bounded nodes with data dependencies, frozen read-only past states, and **Undo-Cost Gating** (One-Click Undo, Cleanup Undo, No Undo).
- **Learning**: Translating every failure into structural constraints so mistakes never cost twice.

## Operating Principles

- Research first, build second, deploy third.
- Observe the existing system before changing it.
- Define scope before implementation.
- Keep changes small, reviewable, and reversible.
- Require explicit human approval for sensitive actions.
- Use deterministic tools and tests wherever possible.
- Treat AI output as a proposal until verified.
- Never expose secrets, credentials, private keys, or production data.
- Do not enable live execution by implication.
- Preserve offline operation where the product requires it.
- Use Git checkpoints as controlled recovery boundaries.
- Record lessons before beginning the next milestone.

## What This Repository Contains

This repository provides:

- The canonical STS Controlled AI Engineering method
- Reusable milestone and approval templates
- Verification and deployment checklists
- Risk-classification guidance
- Worked examples from real STS projects
- A versioned record of how the method evolves
- A read-only, evidence-backed Control Desk for project records
- The initial OKCI command-record contract and structural schema

## Documentation and Toolkit

### Canonical method

- [Controlled AI Engineering Method](METHOD.md)
- [STS Control Desk Specification](CONTROL-DESK.md)
- [File-Based Control Desk](control-desk/README.md)
- [Control Desk Record Schema](control-desk/schema.md)
- [Control Desk Validator](control-desk/validate.py)
- [Control Desk Read-Only Index](control-desk/index.py)
- [Control Desk Presentation Contract](control-desk/presentation.md)
- [Control Desk HTML Renderer](control-desk/render.py)
- [SQLite Cross-Project Evaluation](control-desk/sqlite-evaluation.md)
- [SQLite Project Registry](control-desk/projects.json)
- [SQLite Read-Only Indexer](control-desk/index_sqlite.py)
- [STS Project Discovery](control-desk/discover_projects.py)
- [OKCI Architecture and Classification](okci/architecture-and-classification.md)
- [OKCI Command-Record Contract](okci/command-record-contract.md)
- [OKCI Command-Record Schema](okci/schema/command-record.schema.json)
- [OKCI Registry Template](okci/registry-template.yaml)
- [OKCI Record Validator](okci/validate.py)

### Harness and automation scripts

- [Harness Scripts Overview](scripts/README.md)
- [Git Guard Wrapper](scripts/git-guard.py)
- [Controlled Git Entry Point](scripts/controlled-git)
- [Git Guard Unit Tests](tests/test_git_guard.py)
- [Python Verification Dependencies](requirements.txt)
- [Harness Graph Contract and Dry-Run Planner](harness/README.md)
- [Example Harness Graph](harness/example-graph.yaml)
- [Graph Plan Validator](scripts/graph-plan.py)

### Reusable templates

- [Milestone Record](templates/milestone.md)
- [Human Approval Record](templates/approval-record.md)
- [Verification Record](templates/verification-record.md)
- [Project Status Record](templates/project-status.md)
- [Risk Register](templates/risk-register.md)

### Operational checklists

- [Before-Commit Checklist](checklists/before-commit.md)
- [Before-Deployment Checklist](checklists/before-deployment.md)
- [High-Risk-Action Checklist](checklists/high-risk-actions.md)

### Worked examples

- [STS AI Lab: Per-Agent Tool Permissions](examples/sts-ai-lab/per-agent-tool-permissions.md)

## Who This Is For

This method is designed for:

- Solo developers working with AI coding assistants
- Small teams that need traceable human approval
- Builders learning software engineering through real projects
- Systems involving payments, examinations, infrastructure, automation, AI, or trading
- Projects where safety and recovery matter as much as development speed

## Example Projects

The method is being developed through practical use across SynthThinkingSystems projects, including:

- STS AI Lab
- STS Exam Control System
- STS CivicOS
- SynthThinking POS
- STS AlertHub
- SynthQuant control systems


## Current Status

Version `v0.1.0` established:

- The project introduction
- The canonical controlled engineering method
- A reusable milestone template
- One worked example from STS AI Lab

Version `v0.2.0` adds the reusable control toolkit:

- Human approval records
- Verification records
- Project-status records
- Risk registers
- Before-commit checks
- Before-deployment checks
- High-risk-action controls

This toolkit release is complete only after it is reviewed, verified, checkpointed, published, and tagged as `v0.2.0`.

Version `v0.3.0` adds the advanced control and harness foundation:

- The evidence-backed Control Desk and SQLite integration
- The OKCI command-record contract and structural schema (`OKCI-001`)
- The 7-layer agent control architecture and undo-cost gating (`M-2026-028`)
- Least-privilege harness automation scripts and git guard unit tests (`M-2026-030`, `M-2026-031`)


## Licence

This project is available under the MIT License.
