"""Summarize log lines with optional truncation.

This module provides a simple helper that takes a list of log lines and
returns a single string. If the number of lines exceeds ``max_lines`` the
output is truncated and a marker is appended.
"""

from __future__ import annotations

__all__ = ["summarize"]


def summarize(logs: list[str], max_lines: int = 100) -> str:
    """Return a truncated summary of log lines.

    Parameters
    ----------
    logs:
        List of log lines.
    max_lines:
        Maximum number of lines to include before truncation. Defaults to
        ``100``.

    Returns
    -------
    str
        All lines joined with newlines if the list is short enough; otherwise
        the first ``max_lines`` lines followed by ``"\n... [truncated]"``.
        If ``logs`` is empty, returns ``"No logs available"``.
    """
    if not logs:
        return "No logs available"
    if len(logs) <= max_lines:
        return "\n".join(logs)
    return "\n".join(logs[:max_lines]) + "\n... [truncated]"
