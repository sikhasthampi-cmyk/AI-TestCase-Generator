
"""
Claude API integration for the AI Test Case Generator.
"""

import os

from anthropic import (
    Anthropic,
    AuthenticationError,
    RateLimitError,
    APITimeoutError,
    APIConnectionError,
)
from dotenv import load_dotenv

from src.ai_testcase_generator.prompt_builder import build_test_case_prompt


load_dotenv()


def generate_test_cases(requirement: str) -> str:
    """
    Send a software requirement to Claude and return its response.

    Handles authentication, rate limit, timeout, and network errors.
    """

    prompt = build_test_case_prompt(requirement)

    api_key = os.getenv("ANTHROPIC_API_KEY")

    if not api_key or api_key == "your-api-key-here":
        raise ValueError("ANTHROPIC_API_KEY is missing or not configured.")

    try:
        client = Anthropic(
            api_key=api_key,
            timeout=30.0
        )

        response = client.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=4096,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.content[0].text

    except AuthenticationError as error:
        raise RuntimeError("Authentication failed. Check your API key.") from error

    except RateLimitError as error:
        raise RuntimeError("API rate limit reached. Please try again later.") from error

    except APITimeoutError as error:
        raise RuntimeError("Claude API request timed out.") from error

    except APIConnectionError as error:
        raise RuntimeError("Unable to connect to Claude API. Check your network.") from error
