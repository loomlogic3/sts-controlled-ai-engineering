#!/usr/bin/env python3
"""Validate a harness graph and print its plan without executing commands."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Any

import jsonschema
import yaml


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SCHEMA = ROOT / "harness" / "graph.schema.json"


def load_graph(graph_path: Path) -> Any:
    text = graph_path.read_text(encoding="utf-8")
    if graph_path.suffix.lower() == ".json":
        return json.loads(text)
    return yaml.safe_load(text)


def validate_graph(graph: Any, schema: dict[str, Any]) -> tuple[list[str], list[dict[str, Any]]]:
    errors = [error.message for error in jsonschema.Draft202012Validator(schema).iter_errors(graph)]
    if errors:
        return errors, []

    nodes = graph["nodes"]
    ids = [node["id"] for node in nodes]
    if len(ids) != len(set(ids)):
        errors.append("node IDs must be unique")

    known_ids = set(ids)
    node_by_id = {node["id"]: node for node in nodes}
    for node in nodes:
        for dependency in node["depends_on"]:
            if dependency not in known_ids:
                errors.append(f"node '{node['id']}' depends on unknown node '{dependency}'")
            elif dependency == node["id"]:
                errors.append(f"node '{node['id']}' cannot depend on itself")

        directory_text = node["working_directory"]
        posix_directory = PurePosixPath(directory_text)
        windows_directory = PureWindowsPath(directory_text)
        if (
            posix_directory.is_absolute()
            or windows_directory.is_absolute()
            or windows_directory.drive
            or ".." in posix_directory.parts
            or ".." in windows_directory.parts
        ):
            errors.append(f"node '{node['id']}' working_directory must stay within the repository")

    if errors:
        return errors, []

    # Stable Kahn ordering: among ready nodes, preserve graph declaration order.
    declaration_order = {node_id: index for index, node_id in enumerate(ids)}
    remaining = {node_id: set(node_by_id[node_id]["depends_on"]) for node_id in ids}
    ordered: list[dict[str, Any]] = []
    emitted: set[str] = set()
    while len(ordered) < len(nodes):
        ready = [node_id for node_id in ids if node_id not in emitted and remaining[node_id] <= emitted]
        if not ready:
            cycle_nodes = [node_id for node_id in ids if node_id not in emitted]
            errors.append(f"dependency cycle prevents ordering nodes: {', '.join(cycle_nodes)}")
            return errors, []
        ready.sort(key=declaration_order.__getitem__)
        for node_id in ready:
            emitted.add(node_id)
            ordered.append(node_by_id[node_id])

    return errors, ordered


def render_text(graph_id: str, ordered: list[dict[str, Any]]) -> str:
    from shlex import join

    lines = [f"DRY RUN — graph {graph_id}", "Commands are displayed for review and were not executed."]
    for number, node in enumerate(ordered, start=1):
        dependencies = ", ".join(node["depends_on"]) or "none"
        approval = node["approval_class"]
        approval_ref = node["approval_ref"] or "no approval record linked"
        lines.extend(
            [
                f"{number}. {node['id']}: {node['purpose']}",
                f"   Depends on: {dependencies}",
                f"   Directory: {node['working_directory']}",
                f"   Approval: {approval} ({approval_ref})",
                f"   Command: {join(node['command'])}",
                f"   Expected: {node['expected_result']}",
                f"   Verify: {join(node['verify'])}",
                f"   Stop if: {'; '.join(node['stop_conditions'])}",
            ]
        )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path, help="YAML or JSON graph file")
    parser.add_argument("--schema", type=Path, default=DEFAULT_SCHEMA, help="JSON Schema path")
    parser.add_argument("--format", choices=("text", "json"), default="text", help="dry-run output format")
    args = parser.parse_args()

    try:
        graph = load_graph(args.graph)
        schema = json.loads(args.schema.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError, yaml.YAMLError) as error:
        print(f"Graph plan could not be loaded: {error}", file=sys.stderr)
        return 2

    errors, ordered = validate_graph(graph, schema)
    if errors:
        print("Graph plan invalid:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    if args.format == "json":
        print(json.dumps({"graph_id": graph["graph_id"], "execution_order": [node["id"] for node in ordered], "executed": False}, indent=2))
    else:
        print(render_text(graph["graph_id"], ordered))
    return 0


if __name__ == "__main__":
    sys.exit(main())
