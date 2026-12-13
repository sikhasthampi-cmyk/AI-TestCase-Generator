
"""
Prompt construction logic for the AI Test Case Generator.
"""


def build_test_case_prompt(requirement: str) -> str:
    """
    Build a structured prompt from a software requirement.

    Args:
        requirement: A validated software requirement.

    Returns:
        A prompt string for the Claude API.
    """
    if not isinstance(requirement, str) or not requirement.strip():
        raise ValueError("Requirement cannot be empty.")

    prompt = f"""
You are an experienced Senior QA Engineer.

Analyze the following software requirement and generate
comprehensive software test cases.

SOFTWARE REQUIREMENT:
{requirement.strip()}

TEST DESIGN INSTRUCTIONS:
1. Identify positive test scenarios.
2. Identify negative test scenarios.
3. Identify boundary value scenarios.
4. Identify edge cases.
5. Consider security and usability scenarios where relevant.
6. Avoid duplicate test cases.
7. Do not invent requirements. Clearly identify assumptions.

OUTPUT FORMAT:
Return the test cases in a structured JSON array.

Each test case must contain:
- test_case_id
- title
- objective
- preconditions
- test_steps
- test_data
- expected_result
- priority (High, Medium, or Low)

Return valid JSON only. Do not include Markdown code fences.
"""
    return prompt.strip()
