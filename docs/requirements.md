# AI Test Case Generator — Requirements Document

**Status:** Draft v1 (finalized)
**Last updated:** 2026-08-10

## 1. Project Overview

### Problem
Writing test cases manually from software requirements is repetitive, time-consuming, and inconsistent — different testers working from the same requirement often produce different coverage, and edge cases get missed. This project generates a solid first draft of test cases from a requirement using AI, so a tester reviews and refines instead of starting from a blank page.

### Target Users
Designed for QA engineers, software testers, and students learning software testing. Version 1 will be used only by the project author, but the design and terminology should remain generic enough for the broader audience.

### Version 1 Scope
- Streamlit web interface (not CLI)
- Single requirement entered as free text
- AI-generated test cases with a consistent structure
- Export to CSV, Markdown, or Excel (.xlsx)
- No accounts, no database, no batch processing, no document upload

## 2. Functional Requirements

| ID | Requirement |
|----|-------------|
| FR-1 | The system shall allow the user to enter a software requirement as free text via a Streamlit web interface. |
| FR-2 | The system shall validate the input using rule-based checks and reject: empty input, whitespace-only input, input below a minimum length/word count, input made of repeated characters, and other obvious nonsense. It shall display a clear error message explaining why the input was rejected. |
| FR-3 | The system shall send valid requirements to the Claude API using a structured prompt designed to produce consistent, high-quality test cases. |
| FR-4 | The system shall generate test cases using a consistent, fixed output structure for every requirement, including: ID, title, objective, preconditions, test steps, test data (when applicable), expected result, and priority. |
| FR-5 | The system shall display generated test cases in the UI in a readable, structured table format. |
| FR-6 | The system shall allow the user to export generated test cases as CSV, Markdown, or Excel (.xlsx). |
| FR-7 | The system shall display a clear, user-friendly error message if the AI call fails (timeout, API error, rate limit, network issue). |

## 3. Non-Functional Requirements

| ID | Category | Requirement |
|----|----------|-------------|
| NFR-1 | Usability | The UI shall be understandable without external instructions. |
| NFR-2 | Performance | Test case generation shall complete in under 10 seconds under normal conditions, with visible loading feedback while the user waits. |
| NFR-3 | Reliability | The system shall fail gracefully on bad input or API failure, without crashing. |
| NFR-4 | Security | No API keys or secrets shall ever be committed to Git; credentials shall be loaded from environment variables or a secrets file excluded via `.gitignore`. |
| NFR-5 | Maintainability | The codebase shall be modular, separating UI, AI integration, export, and validation logic into distinct components. |
| NFR-6 | Portability | The system shall run locally after a documented setup process (clone, install dependencies, run). |
| NFR-7 | Cost-awareness | The system shall minimize unnecessary API calls and keep prompt sizes efficient to control API costs. |
| NFR-8 | Testability | The project shall include automated unit tests covering core logic (input validation, prompt construction, export functions). |
| NFR-9 | Logging | The system shall log key events — requirement submissions, API calls, errors, and export actions — to support debugging and traceability. |
| NFR-10 | Code Quality | The project shall follow Python best practices, including meaningful naming, modular design, type hints where appropriate, docstrings for public functions, and consistent formatting. |

## 4. Out of Scope for Version 1 (Future Enhancements)

- Uploading requirement documents (PDF/Word) instead of pasting text
- Batch processing of multiple requirements at once
- Export formats for TestRail, Zephyr, or Jira
- Saved history across sessions
- Multi-user accounts
- AI-assisted requirement ambiguity detection

## 5. Open Items

None currently — all prior open questions have been resolved as of this version.
