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

def find_product(question: str) -> str:
    products = ["LAP123", "MOB456", "MON789"]

    for product in products:
        if product.lower() in question.lower():
            return product

    return "UNKNOWN"


def get_catalog_status(part_number: str) -> str:
    catalog_db = {
        "LAP123": "unpublished",
        "MOB456": "published",
        "MON789": "published"
    }

    return catalog_db.get(part_number.upper(), "catalog not found")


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
# Agents
# -------------------------

def find_product_agent(question: str) -> str:
    part_number = find_product(question)

    response = llm.invoke(f"""
You are a Product Identification Agent.

User question:
{question}

Detected part number:
{part_number}

Return only the final part number.
""")

    return response.content.strip()


def catalog_agent(part_number: str) -> str:
    catalog_status = get_catalog_status(part_number)

    response = llm.invoke(f"""
You are a Catalog Agent.

Part number:
{part_number}

Catalog tool result:
{catalog_status}

Explain any catalog issue.
""")

    return response.content


def inventory_agent(part_number: str, catalog_finding: str) -> str:
    inventory = get_inventory(part_number)

    response = llm.invoke(f"""
You are an Inventory Agent.

Part number:
{part_number}

Previous catalog finding:
{catalog_finding}

Inventory tool result:
{inventory}

Explain any inventory issue.
""")

    return response.content


def pricing_agent(part_number: str, catalog_finding: str, inventory_finding: str) -> str:
    price = get_price(part_number)

    response = llm.invoke(f"""
You are a Pricing Agent.

Part number:
{part_number}

Previous catalog finding:
{catalog_finding}

Previous inventory finding:
{inventory_finding}

Pricing tool result:
{price}

Explain any pricing issue.
""")

    return response.content


def synthesizer_agent(
    question: str,
    part_number: str,
    catalog_finding: str,
    inventory_finding: str,
    pricing_finding: str
) -> str:
    response = llm.invoke(f"""
You are a Synthesizer Agent.

Combine all findings into one final business diagnosis.

User question:
{question}

Part number:
{part_number}

Catalog finding:
{catalog_finding}

Inventory finding:
{inventory_finding}

Pricing finding:
{pricing_finding}

Return:
- summary
- root causes
- recommended actions
""")

    return response.content


# -------------------------
# Main Sequential Workflow
# -------------------------

question = input("Enter your question: ")

part_number = find_product_agent(question)
print("\nStep 1 - Product:")
print(part_number)

catalog_finding = catalog_agent(part_number)
print("\nStep 2 - Catalog Finding:")
print(catalog_finding)

inventory_finding = inventory_agent(
    part_number,
    catalog_finding
)
print("\nStep 3 - Inventory Finding:")
print(inventory_finding)

pricing_finding = pricing_agent(
    part_number,
    catalog_finding,
    inventory_finding
)
print("\nStep 4 - Pricing Finding:")
print(pricing_finding)

final_answer = synthesizer_agent(
    question,
    part_number,
    catalog_finding,
    inventory_finding,
    pricing_finding
)

print("\nFinal Diagnosis:")
print(final_answer)
