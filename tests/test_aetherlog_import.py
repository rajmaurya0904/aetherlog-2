"""Test that the aetherlog package imports and has the correct version."""

import aetherlog


def test_import_and_version() -> None:
    assert aetherlog.__version__ == "0.1.0"
