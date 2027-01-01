"""Tests for aetherlog.__main__."""

import pytest

from aetherlog.__main__ import main as main_entry


def test_main_entry_exists() -> None:
    assert callable(main_entry)


def test_help_exits_zero(capsys) -> None:
    with pytest.raises(SystemExit) as exc:
        main_entry(["--help"])
    assert exc.value.code == 0
    out = capsys.readouterr().out
    assert "usage: aetherlog" in out
