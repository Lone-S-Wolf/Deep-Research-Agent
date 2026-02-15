import os
from functools import lru_cache
from typing import Optional

from tavily import TavilyClient


# Helper functions to get tavily web-search client
def _get_tavily_api_key() -> Optional[str]:
    api_key = os.environ.get("TAVILY_API_KEY")
    
    if not api_key:
        print("Tavily API key not available")
        return None
    
    return api_key


# Generator function to get tavily client
@lru_cache(maxsize=1)
def get_tavily_client() -> Optional[TavilyClient]:
    """
    Returns a TavilyClient for shallow web search.

    - Lazy initialized
    - Cached
    - Safe if API key is missing
    """

    api_key = _get_tavily_api_key()
    if not api_key:
        return None

    return TavilyClient(api_key=api_key)
