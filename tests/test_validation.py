"""
Unit tests for src/ai_testcase_generator/validation.py.

Covers: empty input, whitespace-only input, too-short input,
too-long input, numbers/symbols-only input, and valid input acceptance.

Run with: pytest
"""

import pytest

from ai_testcase_generator.validation import (
    MAX_LENGTH,
    MIN_LENGTH,
    contains_letters,
    is_empty,
    is_length_valid,
    validate_requirement,
)

# A realistic, valid requirement reused across several tests.
VALID_REQUIREMENT = "The system shall allow a user to log in with an email and password."


# ---------------------------------------------------------------------------
# is_empty
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "requirement",
    [
        "",  # completely empty
        " ",  # single space
        "   ",  # multiple spaces
        "\t",  # tab
        "\n",  # newline
        "  \t\n  ",  # mixed whitespace
    ],
)
def test_is_empty_returns_true_for_blank_input(requirement: str) -> None:
    """Empty and whitespace-only strings are treated as empty."""
    assert is_empty(requirement) is True


@pytest.mark.parametrize(
    "requirement",
    [
        VALID_REQUIREMENT,
        "a",  # short, but not empty
        "  padded  ",  # whitespace around real content
        "123",  # not letters, but not empty either
    ],
)
def test_is_empty_returns_false_for_non_blank_input(requirement: str) -> None:
    """Any string with non-whitespace content is not empty."""
    assert is_empty(requirement) is False


# ---------------------------------------------------------------------------
# is_length_valid
# ---------------------------------------------------------------------------


def test_is_length_valid_accepts_typical_requirement() -> None:
    """A realistic requirement falls comfortably within the allowed range."""
    assert is_length_valid(VALID_REQUIREMENT) is True


@pytest.mark.parametrize(
    "requirement",
    [
        "",  # zero length
        "a",  # far below minimum
        "a" * (MIN_LENGTH - 1),  # boundary: one below minimum
    ],
)
def test_is_length_valid_rejects_too_short_input(requirement: str) -> None:
    """Input shorter than MIN_LENGTH is rejected."""
    assert is_length_valid(requirement) is False


def test_is_length_valid_rejects_too_long_input() -> None:
    """Input longer than MAX_LENGTH is rejected."""
    assert is_length_valid("a" * (MAX_LENGTH + 1)) is False


@pytest.mark.parametrize("length", [MIN_LENGTH, MAX_LENGTH])
def test_is_length_valid_accepts_boundary_lengths(length: int) -> None:
    """The minimum and maximum lengths are themselves valid (inclusive range)."""
    assert is_length_valid("a" * length) is True


def test_is_length_valid_ignores_surrounding_whitespace() -> None:
    """Length is measured after stripping, so padding does not rescue short input."""
    padded_short_input = " " * 50 + "short" + " " * 50
    assert is_length_valid(padded_short_input) is False


# ---------------------------------------------------------------------------
# contains_letters
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "requirement",
    [
        VALID_REQUIREMENT,
        "abc",
        "login123",  # letters mixed with digits
        "user@example.com",  # letters mixed with symbols
        "é",  # non-ASCII letters count too
    ],
)
def test_contains_letters_returns_true_when_letters_present(requirement: str) -> None:
    """Any alphabetic character satisfies the check."""
    assert contains_letters(requirement) is True


@pytest.mark.parametrize(
    "requirement",
    [
        "",  # nothing at all
        "12345",  # digits only
        "!!!???",  # symbols only
        "123 456 789",  # digits and whitespace only
        "   ",  # whitespace only
    ],
)
def test_contains_letters_returns_false_without_letters(requirement: str) -> None:
    """Input made only of digits, symbols, or whitespace has no letters."""
    assert contains_letters(requirement) is False


# ---------------------------------------------------------------------------
# validate_requirement
# ---------------------------------------------------------------------------


def test_validate_requirement_accepts_valid_requirement() -> None:
    """A realistic requirement passes all checks."""
    is_valid, message = validate_requirement(VALID_REQUIREMENT)
    assert is_valid is True
    assert message == "Validation passed"


@pytest.mark.parametrize("requirement", ["", "   ", "\n\t"])
def test_validate_requirement_rejects_empty_input(requirement: str) -> None:
    """Empty input is rejected with the empty-specific message."""
    is_valid, message = validate_requirement(requirement)
    assert is_valid is False
    assert "empty" in message.lower()


def test_validate_requirement_rejects_too_short_input() -> None:
    """Non-empty but too-short input is rejected with the length message."""
    is_valid, message = validate_requirement("login")
    assert is_valid is False
    assert "characters" in message.lower()


def test_validate_requirement_rejects_too_long_input() -> None:
    """Input above MAX_LENGTH is rejected with the length message."""
    is_valid, message = validate_requirement("a" * (MAX_LENGTH + 1))
    assert is_valid is False
    assert "characters" in message.lower()


def test_validate_requirement_rejects_input_without_letters() -> None:
    """Long-enough input made only of digits/symbols is rejected."""
    is_valid, message = validate_requirement("1234567890 !!!")
    assert is_valid is False
    assert "numbers or symbols" in message.lower()


def test_validate_requirement_reports_empty_before_length() -> None:
    """
    Check ordering: empty input would also fail the length check, but the
    clearer 'empty' message must win.
    """
    _, message = validate_requirement("")
    assert "empty" in message.lower()
    assert "characters" not in message.lower()


def test_validate_requirement_returns_two_item_tuple() -> None:
    """The contract is always a (bool, str) tuple, for both pass and fail."""
    for requirement in (VALID_REQUIREMENT, ""):
        result = validate_requirement(requirement)
        assert isinstance(result, tuple)
        assert len(result) == 2
        assert isinstance(result[0], bool)
        assert isinstance(result[1], str)
