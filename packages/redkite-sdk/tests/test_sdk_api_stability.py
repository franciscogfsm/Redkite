"""Stability snapshot — every public ``redkite-sdk`` name imports.

Spec §6.3 lists the SDK single-import surface that plugin authors
rely on. This test locks in the plugin-author symbols, the testing fakes and the
``redkite_sdk.host`` integration surface so a removed re-export fails CI.

See ``packages/redkite-core/tests/test_public_api_stability.py``
for the corresponding core-layer snapshot.
"""

from __future__ import annotations

import importlib
from typing import Any

import pytest

SDK_PUBLIC_API: tuple[tuple[str, str], ...] = (
    # Protocols (7)
    ("redkite_sdk", "BackendProtocol"),
    ("redkite_sdk", "MiddlewareProtocol"),
    ("redkite_sdk", "ToolProtocol"),
    ("redkite_sdk", "CallbackProtocol"),
    ("redkite_sdk", "LLMProtocol"),
    ("redkite_sdk", "SandboxProtocol"),
    ("redkite_sdk", "AgentProtocol"),
    # Slot enum + constants (3)
    ("redkite_sdk", "MiddlewareSlot"),
    ("redkite_sdk", "SAFETY_CRITICAL_SLOTS"),
    ("redkite_sdk", "SLOTS_PER_ROLE"),
    # Focused contributions (5)
    ("redkite_sdk", "ToolContribution"),
    ("redkite_sdk", "MiddlewareContribution"),
    ("redkite_sdk", "PromptContribution"),
    ("redkite_sdk", "SubAgentContribution"),
    ("redkite_sdk", "SafetyDeclaration"),
    # Plugin loader (3)
    ("redkite_sdk", "PluginBundle"),
    ("redkite_sdk", "SubAgentSpec"),
    ("redkite_sdk", "is_bundle_enabled"),
    # Registry (8)
    ("redkite_sdk", "PluginRegistry"),
    ("redkite_sdk", "PluginInfo"),
    ("redkite_sdk", "PluginConflictWarning"),
    ("redkite_sdk", "RoleRegistry"),
    ("redkite_sdk", "RoleSpec"),
    ("redkite_sdk", "RoleResolution"),
    ("redkite_sdk", "SafetyRegistry"),
    ("redkite_sdk", "SkillSourceRegistry"),
    # Testing fakes (3)
    ("redkite_sdk.testing", "FakeBackend"),
    ("redkite_sdk.testing", "FakeLLM"),
    ("redkite_sdk.testing", "FakeSandbox"),
    # Scaffold entry (CLI also wired via [project.scripts])
    ("redkite_sdk.scaffold", "app"),
    # Host integration surface (redkite-sdk[host]) — runtime integration
    # for hosts that run agents in-process. Re-exports framework code.
    ("redkite_sdk.host", "HOST_RUN_CONFIGURABLE_KEYS"),
    ("redkite_sdk.host", "HostRunConfigurable"),
    ("redkite_sdk.host", "SKILLS_LOCAL_PATH"),
    ("redkite_sdk.host", "HTTPTransportSandbox"),
    ("redkite_sdk.host", "OpenShellSandbox"),
    ("redkite_sdk.host", "build_sandbox_backend"),
    ("redkite_sdk.host", "configure_openshell_resolver"),
    ("redkite_sdk.host", "get_sandbox"),
    ("redkite_sdk.host", "is_openshell_sandbox"),
    ("redkite_sdk.host", "make_agent_backend"),
    ("redkite_sdk.host", "set_sandbox"),
    ("redkite_sdk.host", "EngagementFilesystemBackend"),
    ("redkite_sdk.host", "rebind_sandbox_per_run"),
    ("redkite_sdk.host", "workspace_from_runtime"),
    ("redkite_sdk.host", "LLMFactory"),
    ("redkite_sdk.host", "SafetyOverrideViolation"),
    ("redkite_sdk.host", "build_middleware"),
    ("redkite_sdk.host", "build_tools"),
    ("redkite_sdk.host", "create_soundwave_agent"),
    ("redkite_sdk.host", "iter_override_bundles"),
    ("redkite_sdk.host", "resolve_prompt_overrides"),
    ("redkite_sdk.host", "resolve_role_model"),
    ("redkite_sdk.host", "ModelOverridesState"),
    ("redkite_sdk.host", "ProxyKeyState"),
    ("redkite_sdk.host", "SubagentTranscriptState"),
    ("redkite_sdk.host", "reduce_converging_value"),
)


@pytest.mark.parametrize(("module_name", "attr"), SDK_PUBLIC_API)
def test_sdk_public_name_importable(module_name: str, attr: str) -> None:
    module = importlib.import_module(module_name)
    value: Any = getattr(module, attr, None)
    assert value is not None, (
        f"{module_name}.{attr} returned None — accidental removal? "
        f"If intentional, update this manifest + CHANGELOG together."
    )


def test_sdk_manifest_count_unchanged() -> None:
    """Snapshot the manifest size."""
    expected = 56
    actual = len(SDK_PUBLIC_API)
    assert actual == expected, (
        f"SDK_PUBLIC_API has {actual} entries, expected {expected}. "
        f"If intentional, bump this number AND update the CHANGELOG."
    )
