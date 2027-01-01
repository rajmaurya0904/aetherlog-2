"""Filter logs by service name."""

from __future__ import annotations


def filter_by_service(logs: list[str], service_name: str) -> list[str]:
    """Return only log lines whose first word matches the given service name.

    Filtering is case-sensitive: the first word (before the first space) of
    each log line must exactly equal *service_name*.

    Args:
        logs: List of log lines to filter.
        service_name: Service name to match as the first word.

    Returns:
        List of log lines whose first word matches *service_name* exactly.

    Example:
        >>> logs = [
        ...     "auth login succeeded",
        ...     "db query SELECT *",
        ...     "auth logout",
        ... ]
        >>> filter_by_service(logs, "auth")
        ['auth login succeeded', 'auth logout']
    """
    return [line for line in logs if line.split(" ", 1)[0] == service_name]
