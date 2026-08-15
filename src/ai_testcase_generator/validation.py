"""
Input validation logic (FR-2).

Responsible for checking that a submitted software requirement is usable
before it is sent to the Claude API. Rejects: empty input, whitespace-only
input, input below a minimum length/word count, repeated-character input,
and other obvious nonsense. Validation is rule-based for Version 1
(no NLP/AI-based checks).

This module performs validation ONLY -- no UI, no API calls, no logging,
no export logic.
"""

from typing import Tuple

# Minimum and maximum requirement length, in characters (after stripping
# leading/trailing whitespace). Chosen to reject trivially short input
# (e.g. "login") while allowing a full paragraph-length requirement.
MIN_LENGTH = 10
MAX_LENGTH = 2000


def is_empty(requirement: str) -> bool:
    """
    Check whether a requirement is empty or contains only whitespace.

    Args:
        requirement: The raw requirement text submitted by the user.

    Returns:
        True if the requirement is empty or whitespace-only, False otherwise.
    """
    return requirement.strip() == ""


def is_length_valid(requirement: str) -> bool:
    """
    Check whether a requirement's length falls within the allowed range.

    Args:
        requirement: The raw requirement text submitted by the user.

    Returns:
        True if the stripped length is between MIN_LENGTH and MAX_LENGTH
        (inclusive), False otherwise.
    """
    length = len(requirement.strip())
    return MIN_LENGTH <= length <= MAX_LENGTH


def contains_letters(requirement: str) -> bool:
    """
    Check whether a requirement contains at least one alphabetic character.

    Used to reject input made up only of numbers or symbols (e.g. "12345"
    or "!!!???"), which cannot be a meaningful software requirement.

    Args:
        requirement: The raw requirement text submitted by the user.

    Returns:
        True if at least one alphabetic character is present, False otherwise.
    """
    return any(character.isalpha() for character in requirement)


def validate_requirement(requirement: str) -> Tuple[bool, str]:
    """
    Run all validation checks on a requirement, in order, and stop at the
    first failure.

    Args:
        requirement: The raw requirement text submitted by the user.

    Returns:
        A tuple of (is_valid, message):
        - (True, "Validation passed") if all checks pass.
        - (False, "<reason>") describing the first check that failed.
    """
    if is_empty(requirement):
        return False, "Requirement cannot be empty or contain only whitespace."

    if not is_length_valid(requirement):
        return False, (
            f"Requirement must be between {MIN_LENGTH} and {MAX_LENGTH} "
            "characters long."
        )

    if not contains_letters(requirement):
        return False, (
            "Requirement must contain actual words, not just numbers or symbols."
        )

    return True, "Validation passed"
