"""Filter logs by severity level."""

# No imports needed


def filter_by_severity(logs: list[str], level: str) -> list[str]:
    """Return only log lines matching the given severity level.

    Filtering is case-insensitive. Valid levels are: error, warning, info, debug.

    Args:
        logs: List of log lines to filter.
        level: Severity level to match (case-insensitive).

    Returns:
        List of log lines matching the given level.

    Raises:
        ValueError: If level is not one of error, warning, info, debug.
    """
    valid_levels = {"error", "warning", "info", "debug"}
    normalized = level.strip().lower()
    if normalized not in valid_levels:
        raise ValueError(
            f"Invalid severity level: {level!r}. "
            f"Valid levels are: {', '.join(sorted(valid_levels))}"
        )
    return [line for line in logs if _has_severity(line, normalized)]


def _has_severity(line: str, level: str) -> bool:
    """Check if a log line contains the given severity level marker.

    Looks for patterns like: <level>:, [level], or level at start of line
    followed by a space or colon (not as a substring of another word).
    """
    lower = line.lower()
    # Level followed by colon (e.g., "error:", "warning:")
    if f"{level}:" in lower:
        return True
    # Level in brackets (e.g., "[error]", "[warning]")
    if f"[{level}]" in lower:
        return True
    # Level at start of line followed by space or colon
    if lower.startswith(f"{level} ") or lower.startswith(f"{level}:"):
        return True
    # Level at start of line followed by end of string
    if lower == level:
        return True
    return False
