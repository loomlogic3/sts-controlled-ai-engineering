#!/usr/bin/env python3
"""Tests for the STS Harness Git Guard wrapper."""

import json
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

GUARD = Path(__file__).resolve().parent.parent / "scripts" / "git-guard.py"
REPOSITORY = GUARD.parents[1]


def run_guard(*args, env=None):
    return subprocess.run(
        [sys.executable, str(GUARD), *args],
        cwd=REPOSITORY,
        env=env,
        capture_output=True,
        text=True,
    )


def approval_environment(tmp_path, operations, *, status="approved", repository=REPOSITORY):
    nonce = "test-nonce"
    approval_path = tmp_path / "approval.json"
    approval_path.write_text(
        json.dumps(
            {
                "approval_id": "A-TEST-001",
                "status": status,
                "approver": "test operator",
                "repository": str(repository),
                "operations": operations,
                "arguments": ["-n"],
                "global_options": [],
                "expires_at": (datetime.now(timezone.utc) + timedelta(minutes=5)).isoformat(),
                "nonce": nonce,
            }
        ),
        encoding="utf-8",
    )
    env = dict(os.environ)
    env.update(
        {
            "STS_APPROVAL_FILE": str(approval_path),
            "STS_APPROVAL_ID": "A-TEST-001",
            "STS_APPROVAL_NONCE": nonce,
        }
    )
    return env


def test_read_only_commands_are_allowed():
    for command in (("status",), ("diff", "--stat"), ("log", "-1"), ("branch",)):
        result = run_guard(*command)
        assert result.returncode == 0, f"Read-only command failed: {command}: {result.stderr}"


def test_read_only_argument_is_not_misclassified():
    result = run_guard("log", "--grep=commit", "-1")
    assert result.returncode == 0, result.stderr


def test_mutations_are_blocked_without_scoped_approval():
    for command in (("commit", "--dry-run"), ("push", "--dry-run"), ("reset", "--soft", "HEAD"), ("clean", "-n"), ("branch", "-D", "temporary")):
        result = run_guard(*command)
        assert result.returncode != 0, f"Mutation was allowed: {command}"
        assert "BLOCKED" in result.stderr


def test_approved_operation_is_scoped_and_allowed(tmp_path):
    env = approval_environment(tmp_path, ["clean"])
    result = run_guard("clean", "-n", env=env)
    assert result.returncode == 0, result.stderr


def test_approval_for_different_operation_is_rejected(tmp_path):
    env = approval_environment(tmp_path, ["push"])
    result = run_guard("clean", "-n", env=env)
    assert result.returncode != 0
    assert "does not authorize" in result.stderr


def test_approval_for_different_arguments_is_rejected(tmp_path):
    env = approval_environment(tmp_path, ["clean"])
    result = run_guard("clean", "-fdx", env=env)
    assert result.returncode != 0
    assert "exactly match" in result.stderr


def test_expired_approval_is_rejected(tmp_path):
    env = approval_environment(tmp_path, ["clean"])
    approval_path = Path(env["STS_APPROVAL_FILE"])
    approval = json.loads(approval_path.read_text(encoding="utf-8"))
    approval["expires_at"] = "2000-01-01T00:00:00+00:00"
    approval_path.write_text(json.dumps(approval), encoding="utf-8")
    result = run_guard("clean", "-n", env=env)
    assert result.returncode != 0
    assert "expired" in result.stderr


def test_repository_mismatch_and_nonce_mismatch_are_rejected(tmp_path):
    env = approval_environment(tmp_path, ["clean"], repository=tmp_path)
    result = run_guard("clean", "-n", env=env)
    assert result.returncode != 0
    assert "repository" in result.stderr

    env = approval_environment(tmp_path, ["clean"])
    env["STS_APPROVAL_NONCE"] = "wrong-nonce"
    result = run_guard("clean", "-n", env=env)
    assert result.returncode != 0
    assert "nonce" in result.stderr


def test_unknown_command_fails_closed():
    result = run_guard("not-a-real-git-command")
    assert result.returncode != 0
    assert "unknown Git command" in result.stderr


if __name__ == "__main__":
    raise SystemExit(subprocess.call([sys.executable, "-m", "pytest", __file__]))
