import os
from functools import lru_cache
from typing import Optional

from openai import OpenAI


# Model configuraion centralized from here
PLANNER_EVALUATOR_MODEL = "gpt-oss-20b"
SYNTHESIS_MODEL = "qwen3-next-80b-a3b-instruct"


# Helper functions to initailize llm client
def _get_fyra_api_key() -> Optional[str]:
    api_key = os.environ.get("FYRA_API_KEY")
    if not api_key:
        print("FYRA_API_KEY not found in environment")
        return None
    return api_key

@lru_cache(maxsize=1)
def _get_llm_cached(api_key: str):
    return OpenAI(api_key=api_key, base_url="https://fyra.im/v1")


# Generator function to get llm client
def get_llm():
    api_key = _get_fyra_api_key()
    if not api_key:
        return None
    return _get_llm_cached(api_key)
