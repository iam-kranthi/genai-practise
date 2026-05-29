import os
from pathlib import Path

from dotenv import load_dotenv


load_dotenv(Path(__file__).resolve().parents[1] / ".env")


def get_groq_api_key():
    groq_api_key = os.getenv("GROQ_API_KEY")

    if not groq_api_key:
        raise ValueError("GROQ_API_KEY is missing. Add it to your .env file.")

    return groq_api_key

def get_llm_model():
    llm_model = os.getenv("MODEL_NAME")

    if not llm_model:
        raise ValueError("llm_model is missing. Add it to your .env file.")

    return llm_model

def get_llm_temperature():
    llm_temperature = os.getenv("TEMPERATURE")

    if not llm_temperature:
        raise ValueError("llm_temperature is missing. Add it to your .env file.")

    return llm_temperature