from genai_examples.config import (
    get_groq_api_key as get_shared_groq_api_key,
    get_llm_model as get_shared_llm_model,
    get_llm_temperature as get_shared_llm_temperature,
)

def get_groq_api_key() -> str:
    return get_shared_groq_api_key()

def get_llm_model() -> str:
    return get_shared_llm_model()

def get_llm_temperature() -> str:
    return get_shared_llm_temperature()
