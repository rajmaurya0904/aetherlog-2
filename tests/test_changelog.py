"""Test that CHANGELOG.md has a 0.1.0 entry."""

from pathlib import Path


def test_changelog_has_0_1_0_entry() -> None:
    changelog = Path("CHANGELOG.md").read_text()
    assert "## [0.1.0]" in changelog


def test_changelog_0_1_0_has_date() -> None:
    changelog = Path("CHANGELOG.md").read_text()
    assert "## [0.1.0] - 2027-01-01" in changelog
