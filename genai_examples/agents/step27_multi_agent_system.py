from langchain_groq import ChatGroq
from genai_examples.config import get_groq_api_key
import json
import re


llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=get_groq_api_key(),
    temperature=0
)

def parse_selected_agents(response):
    content = response.strip()

    # Handles ```json ... ``` response
    fenced_json = re.search(r"```(?:json)?\s*(.*?)\s*```", content, re.DOTALL)
    if fenced_json:
        content = fenced_json.group(1)

    try:
        payload = json.loads(content)
    except json.JSONDecodeError:
        return []

    return payload.get("agents", [])

def call_selected_agents(question, supervisor_response):
    available_agents = {
        "catalog_agent": catalog_agent,
        "inventory_agent": inventory_agent,
        "price_agent": price_agent,
        "order_agent": order_agent,
        "user_agent": user_agent,
    }

    selected_agents = parse_selected_agents(supervisor_response)

    print("selected_agents",selected_agents)

    results = {}

    for agent_name in selected_agents:
        agent_function = available_agents.get(agent_name)

        if agent_function:
            results[agent_name] = agent_function(question)

    return results


# Catalog_Agent
def catalog_agent(question):
    prompt = f"""
You are a catalog agent.

Answer with only one of the following:
- buyable issue
- display issue
- product issue

Question: {question}

"""
    response = llm.invoke(prompt)
    return response.content


# Inventory Agent
def inventory_agent(question):
    prompt = f"""
You are an inventory agent.

Answer with only one of the following:
- stock issue
- buyable issue

Question: {question}

"""
    response = llm.invoke(prompt)
    return response.content


# Pricing Agent
def price_agent(question):
    prompt = f"""
You are an pricing agent.

Answer with only one of the following:
- price issue
- wrong price issue

Question: {question}

"""
    response = llm.invoke(prompt)
    return response.content

# Order Agent
def order_agent(question):
    prompt = f"""
You are an order agent.

Answer with only one of the following:
- order issue
- order shipping issue
- order tracking issue

Question: {question}

"""
    response = llm.invoke(prompt)
    return response.content

# User Agent
def user_agent(question):
    prompt = f"""
You are an user agent.

Answer with only one of the following:
- user login issue
- user password reset issue

Question: {question}

"""
    response = llm.invoke(prompt)
    return response.content

# supervisor agent
def supervisor_agent(question):
    prompt = f"""
You are a supervisor agent.

Choose one or more agents needed to answer the question.

Available Tools: catalog_agent,inventory_agent,price_agent,order_agent,user_agent

Return only valid JSON format in this format: 
{{
  "agents": []
}}

Question: {question}

"""
    response = llm.invoke(prompt)
    return response.content


# Synthesizer Agent
def synthesizer_agent(response, question):
    prompt = f"""
You are synthesizer agent

Your job is to combine multiple specialist agent findings
into one clear final business answer.

Question: {question}

Response: {response}

"""
    response = llm.invoke(prompt)
    return response.content


question = input("Enter your question?")

response = supervisor_agent(question)

print("\nSUPERVISOR RESPONSE:\n")
print(response)

final_response = call_selected_agents(question, response)

synthesizer_response = synthesizer_agent(final_response,question)

print("\nFINAL RESPONSE:\n")
print(json.dumps(synthesizer_response, indent=2))
