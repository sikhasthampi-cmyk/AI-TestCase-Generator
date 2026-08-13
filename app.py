"""
Streamlit entry point for the AI Test Case Generator.

This file is the thin UI layer: it wires together user input, validation,
prompt building, the Claude API call, result formatting, and export --
without containing business logic itself. All core logic lives in
src/ai_testcase_generator/.

Run with: streamlit run app.py
"""
