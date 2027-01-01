"""Tests for the CLI query subcommand with a mocked docker client."""

from unittest.mock import patch

from aetherlog.cli import build_parser, main


def test_query_parser_has_query_subcommand() -> None:
    parser = build_parser()
    args = parser.parse_args(["query"])
    assert args.command == "query"


def test_query_prints_all_logs(capsys) -> None:
    assert main(["query"]) == 0
    out = capsys.readouterr().out
    lines = out.splitlines()
    assert len(lines) == 8
    assert "2024-01-01 error: myapp failed to start" in lines


def test_query_filters_by_severity(capsys) -> None:
    assert main(["query", "--severity", "error"]) == 0
    out = capsys.readouterr().out
    lines = out.splitlines()
    assert all("error" in line for line in lines)
    assert len(lines) == 3


def test_query_filters_by_container(capsys) -> None:
    assert main(["query", "--container", "myapp"]) == 0
    out = capsys.readouterr().out
    lines = out.splitlines()
    assert all("myapp" in line for line in lines)
    assert len(lines) == 6


def test_query_filters_by_severity_and_container(capsys) -> None:
    assert main(["query", "--severity", "error", "--container", "otherapp"]) == 0
    out = capsys.readouterr().out
    lines = out.splitlines()
    assert len(lines) == 1
    assert "otherapp crash" in lines[0]


@patch("aetherlog.cli.filter_by_severity")
def test_query_mocks_filter_by_severity(mock_filter, capsys) -> None:
    mock_filter.return_value = ["mocked error line"]
    assert main(["query", "--severity", "error"]) == 0
    mock_filter.assert_called_once()
    out = capsys.readouterr().out
    assert "mocked error line" in out


def test_query_invalid_severity_returns_error(capsys) -> None:
    assert main(["query", "--severity", "bogus"]) == 1
    out = capsys.readouterr().out
    assert "Error:" in out


@patch("aetherlog.cli._SAMPLE_LOGS", [
    "2024-01-01 error: test_container failed to start",
    "2024-01-01 info: test_container started successfully",
    "2024-01-01 error: otherapp crash",
])
def test_query_container_test_container_severity_error(capsys) -> None:
    assert main(["query", "--container", "test_container", "--severity", "error"]) == 0
    out = capsys.readouterr().out
    lines = out.splitlines()
    assert all("error" in line for line in lines)
    assert all("test_container" in line for line in lines)
    assert len(lines) == 1
    assert "test_container failed to start" in lines[0]
