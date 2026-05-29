from genai_examples.production.product_diagnosis_api.services.llm_service import get_llm

def catalog_agent(question:str) -> str:
    prompt=f"""
You are a catalog agent.

Question: {question}

Diagnose catalog-related issue.
"""
    response=get_llm().invoke(prompt)
    return response.content