"""Redkite middleware - custom AgentMiddleware implementations."""

from redkite.middleware.budget import BudgetEnforcementMiddleware
from redkite.middleware.budget_pause import BudgetPauseManager, BudgetPolicy
from redkite.middleware.context_engineering import (
    ModelCapabilities,
    build_cache_optimized_prompt,
    coerce_json_string,
    coerce_nullish,
    handle_hallucinated_tool,
)
from redkite.middleware.engagement import EngagementContextMiddleware
from redkite.middleware.event_logging import EventLogMiddleware
from redkite.middleware.filesystem import FilesystemMiddleware
from redkite.middleware.hitl import (
    DEFAULT_HIGH_IMPACT_POLICY,
    ApprovalDecision,
    ApprovalPolicyRule,
    ApprovalRequest,
    ApprovalTransport,
    FileBackedApprovalTransport,
    HITLApprovalMiddleware,
    InProcessApprovalTransport,
)
from redkite.middleware.kg import KGMiddleware
from redkite.middleware.notifications import (
    SandboxNotificationMiddleware,
)
from redkite.middleware.operator_steering import OperatorSteeringMiddleware
from redkite.middleware.opplan import OPPLANMiddleware
from redkite.middleware.output_bounds import BoundedOutputMiddleware
from redkite.middleware.parallel_dispatch import ParallelDispatchMiddleware
from redkite.middleware.prompt_injection_shield import (
    PromptInjectionShieldMiddleware,
)
from redkite.middleware.scan_resume import ScanResumeManager
from redkite.middleware.skillogy import SkillogyMiddleware, maybe_install_skillogy
from redkite.middleware.skills import SkillsMiddleware
from redkite.middleware.time_window import TimeWindowMiddleware
from redkite.middleware.tool_call_ids import ToolCallIdSanitizingMiddleware
from redkite.middleware.untrusted_output import UntrustedOutputMiddleware

__all__ = [
    "ApprovalDecision",
    "ApprovalPolicyRule",
    "ApprovalRequest",
    "ApprovalTransport",
    "BudgetEnforcementMiddleware",
    "DEFAULT_HIGH_IMPACT_POLICY",
    "EngagementContextMiddleware",
    "EventLogMiddleware",
    "FileBackedApprovalTransport",
    "FilesystemMiddleware",
    "HITLApprovalMiddleware",
    "InProcessApprovalTransport",
    "KGMiddleware",
    "OPPLANMiddleware",
    "PromptInjectionShieldMiddleware",
    "OperatorSteeringMiddleware",
    "ParallelDispatchMiddleware",
    "SandboxNotificationMiddleware",
    "SkillogyMiddleware",
    "SkillsMiddleware",
    "TimeWindowMiddleware",
    "ToolCallIdSanitizingMiddleware",
    "UntrustedOutputMiddleware",
    "maybe_install_skillogy",
    "BoundedOutputMiddleware",
    "ScanResumeManager",
    "BudgetPauseManager",
    "BudgetPolicy",
    "ModelCapabilities",
    "coerce_nullish",
    "coerce_json_string",
    "handle_hallucinated_tool",
    "build_cache_optimized_prompt",
]
