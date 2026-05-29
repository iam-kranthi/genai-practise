from genai_examples.production.product_diagnosis_api.config import get_groq_api_key,get_llm_temperature,get_llm_model
from langchain_groq import ChatGroq

def get_llm():
    llm = ChatGroq(
        model=get_llm_model(),
        api_key=get_groq_api_key(),
        temperature=get_llm_temperature()
    )
    return llm