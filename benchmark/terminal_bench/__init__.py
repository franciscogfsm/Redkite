"""Canonical Harbor entry point for the Terminal-Bench adapter."""

import os

# Set the single-component guard before importing the Redkite agent.
os.environ.setdefault("REDKITE_SKIP_BOOT", "1")

from benchmark.terminal_bench.agent import RedkiteTerminalBenchAgent  # noqa: E402

__all__ = ["RedkiteTerminalBenchAgent"]
