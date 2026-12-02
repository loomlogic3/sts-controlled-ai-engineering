# STS Harness Scripts

This directory contains harness enforcement scripts designed to replace prompt-based instructions with physical architectural walls (Level 2) and pre-execution gates (Level 6) under the STS Controlled AI Engineering method.

## Git Guard (`git-guard.py`)

The `git-guard.py` wrapper intercepts Git commands to prevent unapproved state-mutating operations (`commit`, `push`, `rebase`, `reset`, etc.) by AI assistants or automated loops.

### How It Works

1. **Read-Only Commands Allowed Unconditionally**:
   - `status`, `diff`, `log`, `branch`, `show`, `remote`, `config`, `rev-parse`, `describe`, `stash`, `help`, `grep`, `blame`, `shortlog`.
2. **State-Mutating Commands Blocked by Default**:
   - `commit`, `push`, `rebase`, `reset`, `tag`, `clean`.
3. **Approval Override**:
   - Mutating commands are permitted only when the environment variable `STS_APPROVED_CHANGE=1` is explicitly set by an authorized human operator or verification harness.

### Usage Example

```bash
# Allowed (read-only):
python3 scripts/git-guard.py status

# Blocked (without approval token):
python3 scripts/git-guard.py commit -m "unapproved change"

# Allowed (with human approval token):
STS_APPROVED_CHANGE=1 python3 scripts/git-guard.py commit -m "approved change"
```

## Running Tests

To verify the git guard enforcement rules:

```bash
python3 tests/test_git_guard.py
```
