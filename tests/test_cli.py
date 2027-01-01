"""Tests for aetherlog.cli."""

import pytest

from aetherlog.cli import build_parser, main


def test_parser_has_help() -> None:
    parser = build_parser()
    assert parser.prog == "aetherlog"


def test_main_returns_zero() -> None:
    assert main([]) == 0


def test_help_exits_zero(capsys) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["--help"])
    assert exc.value.code == 0
    out = capsys.readouterr().out
    assert "usage: aetherlog" in out


def test_parser_has_search_subcommand() -> None:
    parser = build_parser()
    args = parser.parse_args(["search", "--keyword", "timeout"])
    assert args.command == "search"
    assert args.keyword == "timeout"


def test_search_prints_all_logs(capsys) -> None:
    assert main(["search", "--keyword", "myapp"]) == 0
    out = capsys.readouterr().out
    lines = out.splitlines()
    assert len(lines) == 6
    assert all("myapp" in line for line in lines)


def test_search_filters_by_container_and_keyword(capsys) -> None:
    assert main(["search", "--container", "myapp", "--keyword", "timeout"]) == 0
    out = capsys.readouterr().out
    lines = out.splitlines()
    assert len(lines) == 1
    assert "connection timeout" in lines[0]


def test_search_keyword_required(capsys) -> None:
    with pytest.raises(SystemExit):
        main(["search"])