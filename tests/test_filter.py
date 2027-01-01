"""Tests for aetherlog.filter.filter_by_severity."""

import pytest

from aetherlog.filter import filter_by_severity


def test_filter_by_severity_error():
    logs = [
        "2024-01-01 error: something failed",
        "2024-01-01 warning: proceed with caution",
        "2024-01-01 info: all good",
        "2024-01-01 debug: tracing",
    ]
    result = filter_by_severity(logs, "error")
    assert result == ["2024-01-01 error: something failed"]


def test_filter_by_severity_case_insensitive():
    logs = [
        "error: boom",
        "ERROR: crash",
        "Error: fail",
    ]
    result = filter_by_severity(logs, "ERROR")
    assert result == ["error: boom", "ERROR: crash", "Error: fail"]


def test_filter_by_severity_warning():
    logs = [
        "warning: low disk",
        "info: started",
    ]
    result = filter_by_severity(logs, "warning")
    assert result == ["warning: low disk"]


def test_filter_by_severity_info():
    logs = [
        "info: running",
        "debug: tracing",
    ]
    result = filter_by_severity(logs, "info")
    assert result == ["info: running"]


def test_filter_by_severity_debug():
    logs = [
        "debug: variable x=1",
        "info: started",
    ]
    result = filter_by_severity(logs, "debug")
    assert result == ["debug: variable x=1"]


def test_filter_by_severity_empty_list():
    result = filter_by_severity([], "error")
    assert result == []


def test_filter_by_severity_invalid_level():
    logs = ["2024-01-01 error: boom"]
    with pytest.raises(ValueError) as exc:
        filter_by_severity(logs, "trace")
    assert "Valid levels" in str(exc.value)


def test_filter_by_severity_partial_match():
    """Lines with the severity marker anywhere should match."""
    logs = [
        "error: something went wrong",
        "all good no error here",
        "[error] component failed",
    ]
    result = filter_by_severity(logs, "error")
    assert len(result) == 2


def test_filter_by_severity_with_brackets():
    """Lines with [level] format should match."""
    logs = [
        "[error] service crashed",
        "[warning] low memory",
    ]
    result = filter_by_severity(logs, "error")
    assert result == ["[error] service crashed"]


def test_filter_by_severity_level_at_start():
    """Lines starting with level should match."""
    logs = [
        "error something bad happened",
        "info all good",
    ]
    result = filter_by_severity(logs, "error")
    assert result == ["error something bad happened"]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
