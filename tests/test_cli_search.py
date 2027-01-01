"""Tests for the CLI search subcommand with mocked docker and argparse fixtures."""

from unittest.mock import patch

import pytest

from aetherlog.cli import build_parser, main


def test_search_parser_has_search_subcommand() -> None:
    parser = build_parser()
    args = parser.parse_args(["search", "--keyword", "timeout"])
    assert args.command == "search"
    assert args.keyword == "timeout"


@patch("aetherlog.cli._SAMPLE_LOGS", ["mocked docker log line"])
def test_search_prints_mocked_logs(capsys) -> None:
    assert main(["search", "--keyword", "docker"]) == 0
    out = capsys.readouterr().out
    assert "mocked docker log line" in out


@patch("aetherlog.cli._SAMPLE_LOGS", ["mocked docker log line"])
def test_search_filters_by_container_and_keyword(capsys) -> None:
    assert main(["search", "--container", "docker", "--keyword", "mocked"]) == 0
    out = capsys.readouterr().out
    assert "mocked docker log line" in out


@patch("aetherlog.cli._SAMPLE_LOGS", ["mocked docker log line"])
def test_search_keyword_required(capsys) -> None:
    with pytest.raises(SystemExit):
        main(["search"])