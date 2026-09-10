from __future__ import annotations
import os
from .llm import NvidiaNemotronLLM

def optional_llm():
    if os.getenv("NVIDIA_API_KEY", "").strip():
        return NvidiaNemotronLLM()
    return None
