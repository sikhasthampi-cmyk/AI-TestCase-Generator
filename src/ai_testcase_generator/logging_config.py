"""
Centralized logging configuration (NFR-9).

Responsible for configuring how the application logs events -- requirement
submissions, API calls, errors, and export actions -- consistently across
all modules. Named logging_config.py (rather than logging.py) to avoid
shadowing/confusion with Python's built-in `logging` module.
"""
