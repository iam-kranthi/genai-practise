import json
import re
from langchain_groq import ChatGroq
from genai_examples.config import get_groq_api_key

api_key = get_groq_api_key()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    groq_api_key=api_key,
    temperature=0
)

# -------------------------
# Business Tools
# -------------------------

def get_publish_status(part_number: str) -> str:
    catalog_db = {
        "LAP123": "unpublished",
        "MOB456": "published",
        "MON789": "published"
    }

    return catalog_db.get(part_number.upper(), "product not found")


def get_inventory(part_number: str) -> str:
    inventory_db = {
        "LAP123": "0 units available",
        "MOB456": "10 units available",
        "MON789": "5 units available"
    }

    return inventory_db.get(part_number.upper(), "inventory not found")


def get_price(part_number: str) -> str:
    pricing_db = {
        "LAP123": "price missing",
        "MOB456": "$800",
        "MON789": "$500"
    }

    return pricing_db.get(part_number.upper(), "price not found")


# -------------------------
# Specialist Agents
# -------------------------

def catalog_agent(part_number: str) -> str:
    publish_status = get_publish_status(part_number)

    response = llm.invoke(f"""
You are a Catalog Agent.

Part number:
{part_number}

Catalog tool result:
{publish_status}

Explain if there is any catalog issue.
""")

    return response.content


def inventory_agent(part_number: str) -> str:
    inventory = get_inventory(part_number)

    response = llm.invoke(f"""
You are an Inventory Agent.

Part number:
{part_number}

Inventory tool result:
{inventory}

Explain if there is any inventory issue.
""")

    return response.content


def pricing_agent(part_number: str) -> str:
    price = get_price(part_number)

    response = llm.invoke(f"""
You are a Pricing Agent.

Part number:
{part_number}

Pricing tool result:
{price}

Explain if there is any pricing issue.
""")

    return response.content


def extract_json(content: str) -> dict:
    content = content.strip()

    match = re.search(r"```(?:json)?\s*(.*?)\s*```", content, re.DOTALL)
    if match:
        content = match.group(1).strip()

    return json.loads(content)


# -------------------------
# Supervisor Agent
# -------------------------

def supervisor_agent(question: str) -> list:
    response = llm.invoke(f"""
You are a Supervisor Agent.

Choose one or more agents needed to answer the question.

Available agents:
- catalog_agent
- inventory_agent
- pricing_agent

If the question is about sellable, buyable, or purchasable status,
select catalog_agent, inventory_agent, and pricing_agent.

Return only valid JSON in this format:
{{
  "agents": []
}}

Question:
{question}
""")

    print("\nRaw supervisor response:")
    print(response.content)

    data = extract_json(response.content)
    return data.get("agents", [])



# -------------------------
# Synthesizer Agent
# -------------------------

def synthesizer_agent(question: str, agent_results: list) -> str:
    response = llm.invoke(f"""
You are a Synthesizer Agent.

Combine all specialist findings into one final business answer.

User question:
{question}

Specialist findings:
{agent_results}

Return:
- summary
- root causes
- recommended actions
""")

    return response.content


# -------------------------
# Main Program
# -------------------------

question = input("Enter your question: ")

part_number = input("Enter part number: ").upper()

selected_agents = supervisor_agent(question)

print("\nSupervisor selected agents:")
print(selected_agents)

agent_results = []

for agent_name in selected_agents:

    if agent_name == "catalog_agent":
        result = catalog_agent(part_number)

    elif agent_name == "inventory_agent":
        result = inventory_agent(part_number)

    elif agent_name == "pricing_agent":
        result = pricing_agent(part_number)

    else:
        result = "Unknown agent"

    agent_results.append({
        "agent": agent_name,
        "result": result
    })

print("\nAgent Results:")
print(agent_results)

final_answer = synthesizer_agent(
    question,
    agent_results
)

print("\nFinal Answer:")
print(final_answer)
