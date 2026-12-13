# AI Test Case Generator

An AI-powered application that helps QA engineers, software testers, and
students generate software test cases from software requirements, using
the Claude API.

**Status:** Core Python modules implemented, including:

- Claude API integration
- Prompt construction
- Response validation
- Test case formatting
- Excel export

Unit tests are in place. The Streamlit application and AI QA Agent capabilities are under development.

## Documentation

See [`docs/requirements.md`](docs/requirements.md) for the full functional
and non-functional requirements.

## Tech Stack

- Python
- Streamlit (UI)
- Claude API (test case generation)

## Setup

_Instructions will be added once the implementation is functional._

## Project Structure

```
app.py                              # Streamlit entry point
src/ai_testcase_generator/          # core logic (validation, prompts,
                                     # Claude API, formatting, export, logging)
tests/                              # unit tests, mirrors src/ structure
docs/                                # project documentation
```
