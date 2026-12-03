# STS Harness Scripts

This directory contains harness enforcement scripts designed to replace prompt-based instructions with physical architectural walls (Level 2) and pre-execution gates (Level 6) under the STS Controlled AI Engineering method.

## Git Guard (`git-guard.py`)

The `git-guard.py` wrapper intercepts Git commands to prevent unapproved state-mutating operations (`commit`, `push`, `rebase`, `reset`, etc.) by AI assistants or automated loops. It is a wrapper boundary: callers must invoke it explicitly or install it as the controlled `git` entry point in their harness.

### How It Works

1. **Read-Only Commands Allowed Unconditionally**:
   - `status`, `diff`, `log`, `show`, `rev-parse`, `describe`, `help`, `grep`, `blame`, `shortlog`, `ls-files`, `ls-tree`, `cat-file`, `for-each-ref`.
2. **State-Mutating Commands Blocked by Default**:
   - `commit`, `push`, `rebase`, `reset`, `tag`, `clean`, and other known write commands.
3. **Scoped Approval Required**:
   - Mutating commands require a JSON approval document identified by `STS_APPROVAL_ID`, supplied through `STS_APPROVAL_FILE`, and unlocked with its nonce in `STS_APPROVAL_NONCE`.
   - The document must name the approver, exact repository, operation, exact arguments, expiry, and approval status.

### Usage Example

```bash
# Allowed (read-only):
python3 scripts/git-guard.py status

# Blocked (without approval token):
python3 scripts/git-guard.py commit -m "unapproved change"

# Allowed only with a matching scoped approval document:
STS_APPROVAL_FILE=/path/to/approval.json \
STS_APPROVAL_ID=A-2026-028 \
STS_APPROVAL_NONCE=approval-value \
python3 scripts/git-guard.py commit -m "approved change"
```

The guard does not make direct `git` invocations safe by itself. A harness that
requires this boundary must route its Git executable or command tool through
`git-guard.py` or the `controlled-git` entry point, and set `STS_APPROVAL_FILE`
only for the approved operation.

Harnesses can use the repository entry point directly:

```bash
scripts/controlled-git status
```

The nonce value is checked against the approval document but is not consumed;
the document remains reusable until it expires. The harness must provide these
values only for the approved call.

See [`approval-example.json`](approval-example.json) for the approval document
shape. The example is illustrative and is not an authorization.

## Running Tests

To verify the git guard enforcement rules:

```bash
python3 tests/test_git_guard.py
```
