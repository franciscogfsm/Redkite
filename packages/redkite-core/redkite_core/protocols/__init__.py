"""Plugin-author Protocols for the Redkite contract layer.

Each Protocol declares the duck-type interface plugin authors must
implement to contribute a tool, middleware, callback, etc. Decorated
with ``@runtime_checkable`` so ``isinstance(obj, MiddlewareProtocol)``
works at runtime; static type checkers verify shape at plugin compile
time.

Submodules:

  * ``backend``    — deepagents-style filesystem backend
  * ``middleware`` — langchain agent middleware
  * ``tool``       — langchain ``@tool``-style callable
  * ``callback``   — langchain ``BaseCallbackHandler``
  * ``llm``        — bound language model
  * ``sandbox``    — sandbox transport (HTTPSandbox or equivalent)
  * ``agent``      — compiled agent / sub-agent

All Protocols ship in this contract layer so plugin authors can
declare conformance without depending on the framework runtime.
"""

from __future__ import annotations

from redkite_core.protocols.agent import AgentProtocol
from redkite_core.protocols.backend import BackendProtocol
from redkite_core.protocols.callback import CallbackProtocol
from redkite_core.protocols.coverage import CoverageAdapterProtocol
from redkite_core.protocols.event_store import EventStoreProtocol
from redkite_core.protocols.llm import LLMProtocol
from redkite_core.protocols.middleware import MiddlewareProtocol
from redkite_core.protocols.sandbox import SandboxProtocol
from redkite_core.protocols.tool import ToolProtocol

__all__ = [
    "AgentProtocol",
    "BackendProtocol",
    "CallbackProtocol",
    "CoverageAdapterProtocol",
    "EventStoreProtocol",
    "LLMProtocol",
    "MiddlewareProtocol",
    "SandboxProtocol",
    "ToolProtocol",
]
