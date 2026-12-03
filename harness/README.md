# Local Harness Graph Plan

This folder defines a small, reviewable graph format for planning controlled
work. The first version validates a graph and prints its deterministic
topological order. It does not execute graph commands, enforce approvals at
runtime, snapshot repositories, retry failed steps, or integrate with an AI
agent.

## Graph contract

A graph contains a unique `graph_id`, a short description, and one or more
nodes. Each node declares:

- a unique `id` and human-readable `purpose`;
- `depends_on` node IDs, which define execution order;
- `command`, an argument array rather than a shell string;
- a repository-relative `working_directory`;
- `approval_class` and optional `approval_ref`;
- an `expected_result`;
- a non-empty `verify` argument array; and
- non-empty `stop_conditions`.

The JSON Schema defines the data shape. `scripts/graph-plan.py` also checks
unique node IDs, dependency references, cycles, and working-directory
boundaries. Independent nodes retain their declaration order in the printed
plan. The plan shows command arguments in shell-readable quoting for review;
the command is never passed to a shell or started by this tool.

`example-graph.yaml` is illustrative planning data. Its commands are not
approval or evidence that the commands were run.

## Usage

```sh
python3 scripts/graph-plan.py harness/example-graph.yaml
```

Use `--format json` for a machine-readable plan. A non-zero exit means the
input could not be safely represented as a valid graph plan.

## Current boundary

This is a graph contract and dry-run planner only. Runtime approval checks,
execution adapters, state snapshots, interruption recovery, and agent
integration require separate milestones and verification.
