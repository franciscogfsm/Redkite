"""Stability snapshot — every public ``redkite-core`` name imports.

Locks in the public surface so accidental removal / rename fails CI.
Spec §6.1 enumerates the SemVer-stable surface plugin authors and
downstream consumers can rely on at v1.0; this test asserts each
listed name is importable from its declared module.

To intentionally remove or rename a public name:
  1. Update this manifest in the same commit
  2. Update the CHANGELOG (and migration guide if the rename breaks
     callers)
  3. Bump the major version if at 1.0+
"""

from __future__ import annotations

import importlib
from typing import Any

import pytest

# (module, name) pairs. Every entry must resolve to an importable
# attribute. Reorganize by category for readability.
CORE_PUBLIC_API: tuple[tuple[str, str], ...] = (
    # redkite_core.types.engagement
    ("redkite_core.types.engagement", "RoE"),
    ("redkite_core.types.engagement", "OPPLAN"),
    ("redkite_core.types.engagement", "Finding"),
    ("redkite_core.types.engagement", "Evidence"),
    ("redkite_core.types.engagement", "Objective"),
    ("redkite_core.types.engagement", "AttackPath"),
    ("redkite_core.types.engagement", "ObjectivePhase"),
    ("redkite_core.types.engagement", "ObjectiveStatus"),
    ("redkite_core.types.engagement", "OpsecLevel"),
    ("redkite_core.types.engagement", "C2Tier"),
    ("redkite_core.types.engagement", "FindingSeverity"),
    ("redkite_core.types.engagement", "FindingConfidence"),
    ("redkite_core.types.engagement", "RemediationPriority"),
    ("redkite_core.types.engagement", "EngagementType"),
    ("redkite_core.types.engagement", "ScopeEntry"),
    ("redkite_core.types.engagement", "EscalationContact"),
    # redkite_core.types.engagement — OPPLAN objective lifecycle model
    ("redkite_core.types.engagement", "OBJECTIVE_STATUS_TRANSITIONS"),
    ("redkite_core.types.engagement", "OBJECTIVE_INVALIDATION_TRANSITIONS"),
    ("redkite_core.types.engagement", "RESOLVED_OBJECTIVE_STATUSES"),
    ("redkite_core.types.engagement", "ACTIONABLE_OBJECTIVE_STATUSES"),
    ("redkite_core.types.engagement", "PREREQUISITE_BOUND_OBJECTIVE_STATUSES"),
    ("redkite_core.types.engagement", "can_transition_objective"),
    ("redkite_core.types.engagement", "next_objective_statuses"),
    ("redkite_core.types.engagement", "ObjectiveOutcome"),
    # redkite_core.types.llm
    ("redkite_core.types.llm", "Tier"),
    ("redkite_core.types.llm", "AuthMethod"),
    ("redkite_core.types.llm", "ModelProfile"),
    ("redkite_core.types.llm", "Credentials"),
    ("redkite_core.types.llm", "ProxyConfig"),
    ("redkite_core.types.llm", "ModelAssignment"),
    ("redkite_core.types.llm", "LLMModelMapping"),
    # redkite_core.types.kg
    ("redkite_core.types.kg", "Node"),
    ("redkite_core.types.kg", "Edge"),
    ("redkite_core.types.kg", "NodeKind"),
    ("redkite_core.types.kg", "EdgeKind"),
    ("redkite_core.types.kg", "Severity"),
    ("redkite_core.types.kg", "KnowledgeGraph"),
    # redkite_core.types.roe — machine-readable RoE enforcement schema
    ("redkite_core.types.roe", "ScopeRule"),
    ("redkite_core.types.roe", "MachineEnforcement"),
    ("redkite_core.types.roe", "Decision"),
    ("redkite_core.types.roe", "evaluate_target"),
    ("redkite_core.types.roe", "evaluate_command"),
    # redkite_core.types.ocsf_event — AutoBot normalized event envelope
    ("redkite_core.types.ocsf_event", "OcsfEvent"),
    ("redkite_core.types.ocsf_event", "SignalType"),
    ("redkite_core.types.ocsf_event", "SeverityId"),
    ("redkite_core.types.ocsf_event", "Observable"),
    ("redkite_core.types.ocsf_event", "Metadata"),
    ("redkite_core.types.ocsf_event", "PROMOTED_FIELDS"),
    # redkite_core.types.event_store — event store query contract value types
    ("redkite_core.types.event_store", "EventPage"),
    ("redkite_core.types.event_store", "SourceInfo"),
    ("redkite_core.types.event_store", "StoreMetrics"),
    ("redkite_core.types.event_store", "IngestResult"),
    ("redkite_core.types.event_store", "SEARCHABLE_FIELDS"),
    # redkite_core.types.host — per-run configuration a trusted host passes
    ("redkite_core.types.host", "HostRunConfigurable"),
    ("redkite_core.types.host", "HOST_RUN_CONFIGURABLE_KEYS"),
    # redkite_core.protocols
    ("redkite_core.protocols", "BackendProtocol"),
    ("redkite_core.protocols", "MiddlewareProtocol"),
    ("redkite_core.protocols", "ToolProtocol"),
    ("redkite_core.protocols", "CallbackProtocol"),
    ("redkite_core.protocols", "LLMProtocol"),
    ("redkite_core.protocols", "SandboxProtocol"),
    ("redkite_core.protocols", "AgentProtocol"),
    ("redkite_core.protocols", "EventStoreProtocol"),
    ("redkite_core.protocols", "CoverageAdapterProtocol"),
    # redkite_core.contracts.slots
    ("redkite_core.contracts.slots", "MiddlewareSlot"),
    ("redkite_core.contracts.slots", "SAFETY_CRITICAL_SLOTS"),
    ("redkite_core.contracts.slots", "SLOTS_PER_ROLE"),
    # redkite_core.contracts.contributions
    ("redkite_core.contracts.contributions", "ToolContribution"),
    ("redkite_core.contracts.contributions", "MiddlewareContribution"),
    ("redkite_core.contracts.contributions", "PromptContribution"),
    ("redkite_core.contracts.contributions", "SubAgentContribution"),
    ("redkite_core.contracts.contributions", "SafetyDeclaration"),
    # redkite_core.registry
    ("redkite_core.registry", "PluginRegistry"),
    ("redkite_core.registry", "PluginInfo"),
    ("redkite_core.registry", "PluginConflictWarning"),
    ("redkite_core.registry", "RoleRegistry"),
    ("redkite_core.registry", "RoleSpec"),
    ("redkite_core.registry", "RoleResolution"),
    ("redkite_core.registry", "MiddlewareInfo"),
    ("redkite_core.registry", "ToolInfo"),
    ("redkite_core.registry", "OverrideInfo"),
    ("redkite_core.registry", "SafetyRegistry"),
    ("redkite_core.registry", "SkillSourceRegistry"),
    # redkite_core.plugin_loader (still here for back-compat;
    # contracts will eventually split into contracts/, registry/ per
    # spec §9.1 but the public symbol set stays the same).
    ("redkite_core.plugin_loader", "PluginBundle"),
    ("redkite_core.plugin_loader", "SubAgentSpec"),
    ("redkite_core.plugin_loader", "is_bundle_enabled"),
    ("redkite_core.plugin_loader", "load_plugin_tools"),
    ("redkite_core.plugin_loader", "load_plugin_middleware"),
    ("redkite_core.plugin_loader", "load_plugin_callbacks"),
    ("redkite_core.plugin_loader", "load_plugin_skill_sources"),
    ("redkite_core.plugin_loader", "load_subagents_for_parent"),
    ("redkite_core.plugin_loader", "load_plugin_agents"),
    # redkite_core.utils
    ("redkite_core.utils.config", "RedkiteConfig"),
    ("redkite_core.utils.config", "LLMConfig"),
    ("redkite_core.utils.config", "load_config"),
    ("redkite_core.utils.logging", "configure_logging"),
    ("redkite_core.utils.logging", "get_logger"),
)


@pytest.mark.parametrize(("module_name", "attr"), CORE_PUBLIC_API)
def test_public_name_importable(module_name: str, attr: str) -> None:
    """Each (module, name) in the manifest must resolve.

    Failures indicate accidental removal or rename — fix the
    implementation, or update both this manifest and the CHANGELOG
    in the same commit.
    """
    module = importlib.import_module(module_name)
    value: Any = getattr(module, attr, None)
    assert value is not None, (
        f"{module_name}.{attr} returned None — accidental removal? "
        f"If intentional, update this manifest + CHANGELOG together."
    )


def test_manifest_count_unchanged() -> None:
    """Snapshot the manifest size so silent drift surfaces.

    Bumping the count is fine in either direction — the test
    documents the intentional change in the diff. Lowering without
    a major-version bump is an audit signal.
    """
    # Update this number deliberately when adding/removing public names.
    # 2026-10-22: 75 -> 74, EnforcementMode removed (legacy audit/warn/enforce
    # modes retired; RoE now always fail-closed enforce). See CHANGELOG.
    # 2026-10-23: 74 -> 80, AutoBot OcsfEvent envelope added (OcsfEvent,
    # SignalType, SeverityId, Observable, Metadata, PROMOTED_FIELDS). See CHANGELOG.
    # 2026-10-23: 80 -> 86, AutoBot event-store query contract added
    # (EventStoreProtocol + EventPage, SourceInfo, StoreMetrics, IngestResult,
    # SEARCHABLE_FIELDS). See CHANGELOG.
    # 2026-10-23: 86 -> 87, AutoBot CoverageAdapterProtocol added. See CHANGELOG.
    expected = 97
    actual = len(CORE_PUBLIC_API)
    assert actual == expected, (
        f"CORE_PUBLIC_API has {actual} entries, expected {expected}. "
        f"If intentional, bump this number AND update the CHANGELOG."
    )
