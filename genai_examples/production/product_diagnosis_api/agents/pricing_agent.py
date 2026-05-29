from genai_examples.production.product_diagnosis_api.services.llm_service import get_llm

def pricing_agent(question:str) -> str:
    prompt=f"""
You are a pricing agent.

Question: {question}

Diagnose pricing-related issue.
"""
    response=get_llm().invoke(prompt)
    return response.content