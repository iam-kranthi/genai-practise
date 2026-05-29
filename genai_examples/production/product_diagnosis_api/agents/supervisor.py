from genai_examples.production.product_diagnosis_api.services.llm_service import get_llm

llm = get_llm()
def supervisor_agent(question: str) -> str:
    prompt=f"""
You are a supervisor agent.

Available agents:
- catalog_agent
- inventory_agent
- pricing_agent

Return ONLY one agent name.

Question:
{question}
"""
    response=llm.invoke(
        prompt
    )
    return response.content.strip().lower()