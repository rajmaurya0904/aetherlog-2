"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import aetherlog_2


def test_version_is_set() -> None:
    assert aetherlog_2.__version__
