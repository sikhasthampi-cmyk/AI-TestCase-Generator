"""
Claude API integration (FR-3, FR-7).

Responsible for sending prompts to the Claude API, receiving responses, and
handling API errors (timeouts, rate limits, network issues). Acts as an
adapter between this application and the Claude SDK, so the rest of the
codebase does not depend directly on the SDK.
"""
