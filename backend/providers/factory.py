from __future__ import annotations
import os
from .llm import OpenAICompatibleLLM

def optional_llm():
    if os.getenv('GISAM_LLM_BASE_URL') and os.getenv('GISAM_LLM_API_KEY') and os.getenv('GISAM_LLM_MODEL'):
        return OpenAICompatibleLLM()
    return None
