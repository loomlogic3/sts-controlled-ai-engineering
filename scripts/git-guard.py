#!/usr/bin/env python3
"""Harness Git Guard: enforce scoped approval for state-changing Git commands."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


READ_ONLY_COMMANDS = {
    "status", "diff", "log", "show", "rev-parse", "describe", "help",
    "grep", "blame", "shortlog", "ls-files", "ls-tree", "cat-file",
    "for-each-ref",
}

MUTATING_COMMANDS = {
    "add", "am", "apply", "checkout", "cherry-pick", "clean", "commit",
    "fetch", "gc", "merge", "pull", "push", "rebase", "reflog", "remote",
    "reset", "restore", "rm", "stash", "submodule", "switch", "tag",
    "update-index", "worktree",
}

GLOBAL_OPTIONS_WITH_VALUES = {"-C", "--git-dir", "--work-tree", "--namespace", "-c"}


def extract_subcommand(args: list[str]) -> tuple[str | None, int]:
    """Return the Git subcommand and its index after common global options."""
    index = 0
    while index < len(args):
        argument = args[index]
        if argument in GLOBAL_OPTIONS_WITH_VALUES:
            index += 2
            continue
        if argument.startswith("-"):
            index += 1
            continue
        return argument, index
    return None, len(args)


def classify_command(args: list[str]) -> tuple[str | None, str, int]:
    """Classify a command as read-only, mutating, or unknown."""
    subcommand, subcommand_index = extract_subcommand(args)
    if subcommand is None:
        return None, "unknown", subcommand_index

    if subcommand in READ_ONLY_COMMANDS:
        return subcommand, "read-only", subcommand_index

    if subcommand == "branch":
        mutating_flags = {"-d", "-D", "-m", "-M", "-c", "-C", "--delete", "--move", "--copy", "--edit-description"}
        if any(flag in args[1:] for flag in mutating_flags):
            return subcommand, "mutating", subcommand_index
        read_only_flags = {
            "-a", "-r", "-v", "-vv", "--all", "--remotes", "--list",
            "--contains", "--merged", "--no-merged", "--points-at",
            "--sort", "--format", "--column", "--no-column",
            "--show-current", "--verbose",
        }
        if len(args) == 1 or all(
            argument.startswith("-") and argument.split("=", 1)[0] in read_only_flags
            for argument in args[1:]
        ):
            return subcommand, "read-only", subcommand_index
        return subcommand, "mutating", subcommand_index

    if subcommand == "remote":
        read_only_subcommands = {"-v", "--verbose", "show", "get-url"}
        first_argument = args[1] if len(args) > 1 else None
        if len(args) == 1 or first_argument in read_only_subcommands:
            return subcommand, "read-only", subcommand_index
        return subcommand, "mutating", subcommand_index

    if subcommand == "stash":
        if len(args) > 1 and args[1] in {"list", "show"}:
            return subcommand, "read-only", subcommand_index
        return subcommand, "mutating", subcommand_index

    if subcommand in MUTATING_COMMANDS:
        return subcommand, "mutating", subcommand_index

    return subcommand, "unknown", subcommand_index


def load_approval(
    path: Path,
    approval_id: str,
    operation: str,
    arguments: list[str],
    global_options: list[str],
    repository: Path,
) -> tuple[bool, str]:
    """Validate a short-lived approval bound to one repository and exact argv."""
    try:
        approval = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        return False, f"Approval file could not be read: {error}"

    if not isinstance(approval, dict):
        return False, "Approval document must contain a JSON object."
    if approval.get("approval_id") != approval_id:
        return False, "Approval ID does not match STS_APPROVAL_ID."
    if approval.get("status") != "approved":
        return False, "Approval status is not approved."
    if not isinstance(approval.get("approver"), str) or not approval["approver"].strip():
        return False, "Approval does not identify an approver."
    operations = approval.get("operations")
    if not isinstance(operations, list) or operation not in operations:
        return False, f"Approval does not authorize Git operation '{operation}'."
    approved_arguments = approval.get("arguments")
    if not isinstance(approved_arguments, list) or approved_arguments != arguments:
        return False, "Git arguments do not exactly match the approved argument list."
    approved_global_options = approval.get("global_options")
    if not isinstance(approved_global_options, list) or approved_global_options != global_options:
        return False, "Git global options do not exactly match the approved list."

    approved_repository = approval.get("repository")
    if not isinstance(approved_repository, str):
        return False, "Approval does not identify a repository."
    if Path(approved_repository).resolve() != repository.resolve():
        return False, "Approval repository does not match the current repository."

    expires_at = approval.get("expires_at")
    try:
        expiry = datetime.fromisoformat(str(expires_at).replace("Z", "+00:00"))
    except ValueError:
        return False, "Approval expiry is not a valid ISO 8601 timestamp."
    if expiry.tzinfo is None:
        return False, "Approval expiry must include a timezone."
    if expiry <= datetime.now(timezone.utc):
        return False, "Approval has expired."

    nonce = approval.get("nonce")
    if not nonce or os.environ.get("STS_APPROVAL_NONCE") != nonce:
        return False, "Approval nonce does not match STS_APPROVAL_NONCE."

    return True, ""


def require_approval(
    operation: str,
    arguments: list[str],
    global_options: list[str],
) -> tuple[bool, str]:
    approval_file = os.environ.get("STS_APPROVAL_FILE")
    approval_id = os.environ.get("STS_APPROVAL_ID")
    if not approval_file or not approval_id:
        return False, "Scoped approval requires STS_APPROVAL_FILE and STS_APPROVAL_ID."

    try:
        repository = Path(
            subprocess.check_output(
                ["git", *global_options, "rev-parse", "--show-toplevel"],
                text=True,
                stderr=subprocess.STDOUT,
            ).strip()
        )
    except (OSError, subprocess.CalledProcessError) as error:
        return False, f"Cannot resolve repository for approval: {error}"

    return load_approval(
        Path(approval_file), approval_id, operation, arguments, global_options, repository
    )


def main() -> int:
    args = sys.argv[1:]
    if not args:
        print("[STS HARNESS GUARD] BLOCKED: no Git subcommand was provided.", file=sys.stderr)
        return 1

    subcommand, classification, subcommand_index = classify_command(args)
    if classification == "unknown":
        print(
            f"[STS HARNESS GUARD] BLOCKED: unknown Git command '{subcommand or args[0]}'.",
            file=sys.stderr,
        )
        return 1

    if classification == "mutating":
        approved, reason = require_approval(
            subcommand or args[0],
            args[subcommand_index + 1 :],
            args[:subcommand_index],
        )
        if not approved:
            print(
                f"[STS HARNESS GUARD] BLOCKED: Git mutation '{subcommand}' is not approved.",
                file=sys.stderr,
            )
            print(f"[STS HARNESS GUARD] Reason: {reason}", file=sys.stderr)
            return 1

    try:
        result = subprocess.run(["git"] + args, check=False)
        return result.returncode
    except OSError as error:
        print(f"[STS HARNESS GUARD] Error executing git: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
