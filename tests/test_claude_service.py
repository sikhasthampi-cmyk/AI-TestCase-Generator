import httpx2

from anthropic import (
    AuthenticationError,
    RateLimitError,
    APITimeoutError,
    APIConnectionError,
)


from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from src.ai_testcase_generator import claude_service


def test_generate_test_cases_success(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-api-key")

    expected_response = '[{"test_case_id": "TC001", "title": "Valid login"}]'

    mock_client = Mock()
    mock_client.messages.create.return_value = SimpleNamespace(
        content=[SimpleNamespace(text=expected_response)]
    )

    monkeypatch.setattr(
        claude_service,
        "Anthropic",
        Mock(return_value=mock_client)
    )

    result = claude_service.generate_test_cases(
        "User should be able to log in"
    )

    assert result == expected_response
    mock_client.messages.create.assert_called_once()


def test_generate_test_cases_without_api_key(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)

    with pytest.raises(ValueError, match="ANTHROPIC_API_KEY"):
        claude_service.generate_test_cases(
            "User should be able to log in"
        )


def create_mock_response(status_code):
    request = httpx2.Request(
        "POST",
        "https://api.anthropic.com/v1/messages"
    )

    return httpx2.Response(
        status_code=status_code,
        request=request
    )


def test_authentication_error(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-api-key")

    mock_client = Mock()
    mock_client.messages.create.side_effect = AuthenticationError(
        "Invalid API key",
        response=create_mock_response(401),
        body=None
    )

    monkeypatch.setattr(
        claude_service,
        "Anthropic",
        Mock(return_value=mock_client)
    )

    with pytest.raises(RuntimeError, match="Authentication failed"):
        claude_service.generate_test_cases("User login requirement")


def test_rate_limit_error(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-api-key")

    mock_client = Mock()
    mock_client.messages.create.side_effect = RateLimitError(
        "Rate limit exceeded",
        response=create_mock_response(429),
        body=None
    )

    monkeypatch.setattr(
        claude_service,
        "Anthropic",
        Mock(return_value=mock_client)
    )

    with pytest.raises(RuntimeError, match="rate limit"):
        claude_service.generate_test_cases("User login requirement")


def test_timeout_error(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-api-key")

    request = httpx2.Request(
        "POST",
        "https://api.anthropic.com/v1/messages"
    )

    mock_client = Mock()
    mock_client.messages.create.side_effect = APITimeoutError(
        request=request
    )

    monkeypatch.setattr(
        claude_service,
        "Anthropic",
        Mock(return_value=mock_client)
    )

    with pytest.raises(RuntimeError, match="timed out"):
        claude_service.generate_test_cases("User login requirement")


def test_network_error(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-api-key")

    request = httpx2.Request(
        "POST",
        "https://api.anthropic.com/v1/messages"
    )

    mock_client = Mock()
    mock_client.messages.create.side_effect = APIConnectionError(
        request=request
    )

    monkeypatch.setattr(
        claude_service,
        "Anthropic",
        Mock(return_value=mock_client)
    )

    with pytest.raises(RuntimeError, match="Unable to connect"):
        claude_service.generate_test_cases("User login requirement")
