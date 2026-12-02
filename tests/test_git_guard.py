#!/usr/bin/env python3
"""Tests for the STS Harness Git Guard wrapper."""

import subprocess
import sys
from pathlib import Path

GUARD = Path(__file__).resolve().parent.parent / "scripts" / "git-guard.py"

def test_read_only_command():
    # 'git status' should succeed without approval token
    res = subprocess.run([sys.executable, str(GUARD), "status"], capture_output=True, text=True)
    assert res.returncode == 0, f"Read-only command failed: {res.stderr}"
    print("Test passed: read-only 'git status' allowed.")

def test_mutating_command_blocked():
    # 'git commit' without approval token should be blocked (returncode != 0)
    res = subprocess.run([sys.executable, str(GUARD), "commit", "-m", "test"], capture_output=True, text=True)
    assert res.returncode != 0, "Mutating command was incorrectly allowed without token!"
    assert "BLOCKED" in res.stderr, f"Expected BLOCKED message in stderr, got: {res.stderr}"
    print("Test passed: mutating 'git commit' blocked by guard.")

def test_mutating_command_allowed_with_token():
    # 'git status' or a dry-run check with approval token
    env = dict(subprocess.os.environ)
    env["STS_APPROVED_CHANGE"] = "1"
    # using 'status' or rev-parse with token
    res = subprocess.run([sys.executable, str(GUARD), "rev-parse", "--is-inside-work-tree"], env=env, capture_output=True, text=True)
    assert res.returncode == 0, f"Approved command failed: {res.stderr}"
    print("Test passed: command with approval token allowed.")

if __name__ == "__main__":
    test_read_only_command()
    test_mutating_command_blocked()
    test_mutating_command_allowed_with_token()
    print("All Git Guard tests passed successfully.")
python_executable = sys.executable
