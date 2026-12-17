"""``REDKITE_RECURSION_LIMIT`` — the operator-tunable step budget.

Issue #1145: an operator rebuilt from source after editing the constant and
saw no effect. The env var flows through the launcher's ``env_file`` so the
budget is tunable without touching code.
"""

from __future__ import annotations

import importlib

import pytest


def test_env_override_values(monkeypatch: pytest.MonkeyPatch) -> None:
    import redkite.agents.standard.redkite as redkite_module

    monkeypatch.setenv("REDKITE_RECURSION_LIMIT", "600")
    assert redkite_module._recursion_limit_from_env() == 600

    monkeypatch.setenv("REDKITE_RECURSION_LIMIT", "10")
    assert redkite_module._recursion_limit_from_env() == 25

    monkeypatch.setenv("REDKITE_RECURSION_LIMIT", "not-a-number")
    assert redkite_module._recursion_limit_from_env() == 2000

    monkeypatch.delenv("REDKITE_RECURSION_LIMIT", raising=False)
    assert redkite_module._recursion_limit_from_env() == 2000


def test_module_constant_reflects_env(monkeypatch: pytest.MonkeyPatch) -> None:
    import redkite.agents.standard.redkite as redkite_module

    monkeypatch.setenv("REDKITE_RECURSION_LIMIT", "555")
    importlib.reload(redkite_module)
    try:
        assert redkite_module._RECURSION_LIMIT == 555
    finally:
        monkeypatch.delenv("REDKITE_RECURSION_LIMIT", raising=False)
        importlib.reload(redkite_module)
    assert redkite_module._RECURSION_LIMIT == 2000
