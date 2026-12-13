
import pytest

from src.ai_testcase_generator.prompt_builder import build_test_case_prompt


def test_build_prompt_with_valid_requirement():
    requirement = "Lock account after three incorrect password attempts"

    prompt = build_test_case_prompt(requirement)

    assert isinstance(prompt, str)
    assert requirement in prompt
    assert "Senior QA Engineer" in prompt


def test_prompt_contains_test_design_instructions():
    requirement = "User should be able to reset password"

    prompt = build_test_case_prompt(requirement)

    assert "positive test scenarios" in prompt
    assert "negative test scenarios" in prompt
    assert "boundary value scenarios" in prompt
    assert "security" in prompt


def test_prompt_contains_required_output_fields():
    prompt = build_test_case_prompt("User login requirement")

    required_fields = [
        "test_case_id",
        "title",
        "objective",
        "preconditions",
        "test_steps",
        "test_data",
        "expected_result",
        "priority",
    ]

    for field in required_fields:
        assert field in prompt


def test_empty_requirement_raises_error():
    with pytest.raises(ValueError):
        build_test_case_prompt("")


def test_whitespace_requirement_raises_error():
    with pytest.raises(ValueError):
        build_test_case_prompt("   ")


def test_non_string_requirement_raises_error():
    with pytest.raises(ValueError):
        build_test_case_prompt(None)

