"""Tests for aetherlog.service_filter.filter_by_service."""

import pytest

from aetherlog.service_filter import filter_by_service


def test_filter_by_service_matches_first_word():
    logs = [
        "auth login succeeded",
        "db query SELECT *",
        "auth logout",
        "web request GET /",
    ]
    result = filter_by_service(logs, "auth")
    assert result == ["auth login succeeded", "auth logout"]


def test_filter_by_service_case_sensitive():
    logs = [
        "Auth login succeeded",
        "auth login succeeded",
        "AUTH logout",
    ]
    result = filter_by_service(logs, "auth")
    assert result == ["auth login succeeded"]


def test_filter_by_service_no_match():
    logs = [
        "db query SELECT *",
        "web request GET /",
    ]
    result = filter_by_service(logs, "auth")
    assert result == []


def test_filter_by_service_empty_list_with_api():
    result = filter_by_service([], "api")
    assert result == []


def test_filter_by_service_no_match_with_api():
    logs = [
        "db query SELECT *",
        "web request GET /",
    ]
    result = filter_by_service(logs, "api")
    assert result == []


def test_filter_by_service_single_word_line():
    logs = [
        "auth",
        "db",
        "auth",
    ]
    result = filter_by_service(logs, "auth")
    assert result == ["auth", "auth"]


def test_filter_by_service_line_with_no_space():
    logs = [
        "auth",
        "auth extra",
    ]
    result = filter_by_service(logs, "auth")
    assert result == ["auth", "auth extra"]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
