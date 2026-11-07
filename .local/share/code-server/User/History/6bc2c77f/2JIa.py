
"""
Central configuration for MP1 Prompt Lab.

Contains model settings, execution settings
and project directory paths.
"""

import os
from pathlib import Path


# --------------------------------------------------
# 1. Project directory configuration
# --------------------------------------------------

# Project root is one level above the src directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent / "MP1_PromptLab"

DATA_DIR = PROJECT_ROOT / "data"

RESULTS_DIR = PROJECT_ROOT / "results"


# --------------------------------------------------
# 2. OpenAI configuration
# --------------------------------------------------

MODEL_NAME = "gpt-4o-mini"

JUDGE_MODEL = "gpt-4o"

TEMPERATURE = 0.0


# --------------------------------------------------
# 3. Async execution configuration
# --------------------------------------------------

MAX_CONCURRENCY = 5

API_TIMEOUT = 60


# --------------------------------------------------
# 4. Dataset configuration
# --------------------------------------------------

JOB_SNIPPETS_FILE = DATA_DIR / "job_snippets.jsonl"

GOLDEN_SET_FILE = DATA_DIR / "golden_set.jsonl"


# --------------------------------------------------
# 5. API key validation
# --------------------------------------------------

def validate_environment() -> None:
    """Verify that the OpenAI API key is configured."""

    if not os.getenv("OPENAI_API_KEY"):
        raise EnvironmentError(
            "OPENAI_API_KEY is not configured."
        )
