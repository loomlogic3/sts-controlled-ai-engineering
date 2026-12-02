#!/usr/bin/env python3
"""Tests for OKCI command record validator."""

import subprocess
import sys
from pathlib import Path

VALIDATOR = Path(__file__).resolve().parent.parent / "okci" / "validate.py"
TEMPLATE = Path(__file__).resolve().parent.parent / "okci" / "registry-template.yaml"


def test_okci_validator_template():
    res = subprocess.run([sys.executable, str(VALIDATOR), str(TEMPLATE)], capture_output=True, text=True)
    assert res.returncode == 0, f"OKCI validator failed on template: {res.stderr}"
    assert "OKCI validation passed" in res.stdout


def test_okci_validator_invalid_record(tmp_path):
    bad_record = tmp_path / "bad-record.yaml"
    bad_record.write_text("identity:\n  command_id: 123\n", encoding="utf-8")
    res = subprocess.run([sys.executable, str(VALIDATOR), str(bad_record)], capture_output=True, text=True)
    assert res.returncode != 0
    assert "OKCI validation failed" in res.stderr
