"""Tests for aetherlog.summarize."""

from aetherlog.summarizer import summarize


def test_summarize_within_limit():
    logs = [
        "2024-01-01 error: something failed",
        "2024-01-01 warning: proceed with caution",
        "2024-01-01 info: all good",
    ]
    result = summarize(logs, max_lines=10)
    assert result == "\n".join(logs)


def test_summarize_exact_limit():
    logs = ["line1", "line2", "line3"]
    result = summarize(logs, max_lines=3)
    assert result == "\n".join(logs)


def test_summarize_truncated():
    logs = [f"line{i}" for i in range(150)]
    result = summarize(logs, max_lines=100)
    lines = result.split("\n")
    assert len(lines) == 101  # 100 content lines + 1 truncated marker
    assert lines[-1] == "... [truncated]"
    assert lines[:100] == [f"line{i}" for i in range(100)]


def test_summarize_empty():
    result = summarize([], max_lines=10)
    assert result == "No logs available"


def test_summarize_one_line():
    result = summarize(["single line"], max_lines=5)
    assert result == "single line"


def test_summarize_one_line_truncated():
    result = summarize(["single line"], max_lines=0)
    assert result == "\n... [truncated]"