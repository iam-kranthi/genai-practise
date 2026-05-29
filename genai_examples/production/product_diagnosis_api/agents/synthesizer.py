from genai_examples.production.product_diagnosis_api.services.llm_service import get_llm

def synthesizer_agent(
    question: str,
    selected_agent: str,
    agent_response: str
) -> str:
    response = get_llm().invoke(f"""
You are a Synthesizer Agent.

User question:
{question}

Selected agent:
{selected_agent}

Specialist response:
{agent_response}

Create final business answer.
""")

    return response.content