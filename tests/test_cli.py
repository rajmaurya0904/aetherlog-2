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