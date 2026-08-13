"""
Input validation logic (FR-2).

Responsible for checking that a submitted software requirement is usable
before it is sent to the Claude API. Rejects: empty input, whitespace-only
input, input below a minimum length/word count, repeated-character input,
and other obvious nonsense. Validation is rule-based for Version 1
(no NLP/AI-based checks).
"""
