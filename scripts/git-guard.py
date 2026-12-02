#!/usr/bin/env python3
"""Harness Git Guard: Enforce hard walls against unapproved state-mutating Git operations."""

from __future__ import annotations

import sys
import os
import subprocess

READ_ONLY_COMMANDS = {
    "status", "diff", "log", "branch", "show", "remote", "config",
    "rev-parse", "describe", "stash", "help", "grep", "blame", "shortlog"
}

MUTATING_COMMANDS = {
    "commit", "push", "rebase", "reset", "tag", "clean", "branch -D", "rm"
}

def main() -> int:
    args = sys.argv[1:]
    if not args:
        # Running bare git without args
        os.execvp("git", ["git"] + args)

    subcommand = args[0]

    # Check if this is a mutating command
    is_mutating = subcommand in MUTATING_COMMANDS or any(mut in " ".join(args) for mut in MUTATING_COMMANDS)

    if is_mutating:
        # Require explicit harness approval token environment variable
        approval_token = os.environ.get("STS_APPROVED_CHANGE", "")
        if approval_token != "1":
            print(f"[STS HARNESS GUARD] BLOCKED: Git mutation '{subcommand}' is blocked by the harness.", file=sys.stderr)
            print("[STS HARNESS GUARD] Reason: No explicit STS approval token (STS_APPROVED_CHANGE=1) provided.", file=sys.stderr)
            print("[STS HARNESS GUARD] Per STS Method (Level 6: Undo-Cost Gating), state-mutating git actions require explicit human authorization.", file=sys.stderr)
            return 1

    # Execute underlying git command
    try:
        result = subprocess.run(["git"] + args, check=False)
        return result.returncode
    except Exception as e:
        print(f"[STS HARNESS GUARD] Error executing git: {e}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
