from genai_examples.production.product_diagnosis_api.services.llm_service import get_llm

def inventory_agent(question:str) -> str:
    prompt=f"""
You are a inventory agent.

Question: {question}

Diagnose inventory-related issue.
"""
    response=get_llm().invoke(prompt)
    return response.content