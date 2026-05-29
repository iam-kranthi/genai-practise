from typing import TypedDict
from langgraph.graph import (
    StateGraph,
    START,
    END
)


class ProductState(TypedDict):
    question: str
    part_number: str
    catalog_status: str
    inventory_status: str
    price_status: str
    final_answer: str


def find_product_node(state: ProductState):

    print("\nRunning: find_product_node")

    question = state["question"]

    if "lap123" in question.lower():
        part_number = "LAP123"

    elif "mob456" in question.lower():
        part_number = "MOB456"

    else:
        part_number = "UNKNOWN"

    print("Part Number:", part_number)

    return {
        "part_number": part_number
    }


def catalog_check_node(state: ProductState):

    print("\nRunning: catalog_check_node")

    catalog_db = {
        "LAP123": "unpublished",
        "MOB456": "published"
    }

    status = catalog_db.get(
        state["part_number"],
        "not found"
    )

    print("Catalog Status:", status)

    return {
        "catalog_status": status
    }


def inventory_check_node(state: ProductState):

    print("\nRunning: inventory_check_node")

    inventory_db = {
        "LAP123": "0 units",
        "MOB456": "10 units"
    }

    status = inventory_db.get(
        state["part_number"],
        "inventory not found"
    )

    print("Inventory Status:", status)

    return {
        "inventory_status": status
    }


def pricing_check_node(state: ProductState):

    print("\nRunning: pricing_check_node")

    pricing_db = {
        "LAP123": "price missing",
        "MOB456": "$800"
    }

    status = pricing_db.get(
        state["part_number"],
        "price not found"
    )

    print("Price Status:", status)

    return {
        "price_status": status
    }


def final_answer_node(state: ProductState):

    print("\nRunning: final_answer_node")

    answer = f"""
Product:
{state["part_number"]}

Catalog:
{state.get("catalog_status")}

Inventory:
{state.get("inventory_status")}

Price:
{state.get("price_status")}
"""

    return {
        "final_answer": answer
    }


graph = StateGraph(ProductState)

graph.add_node(
    "find_product",
    find_product_node
)

graph.add_node(
    "catalog_check",
    catalog_check_node
)

graph.add_node(
    "inventory_check",
    inventory_check_node
)

graph.add_node(
    "pricing_check",
    pricing_check_node
)

graph.add_node(
    "final_answer",
    final_answer_node
)

# START

graph.add_edge(
    START,
    "find_product"
)

# PARALLEL EDGES

graph.add_edge(
    "find_product",
    "catalog_check"
)

graph.add_edge(
    "find_product",
    "inventory_check"
)

graph.add_edge(
    "find_product",
    "pricing_check"
)

# MERGE INTO FINAL

graph.add_edge(
    "catalog_check",
    "final_answer"
)

graph.add_edge(
    "inventory_check",
    "final_answer"
)

graph.add_edge(
    "pricing_check",
    "final_answer"
)

graph.add_edge(
    "final_answer",
    END
)

app = graph.compile()

result = app.invoke(
    {
        "question": "Why is MOB456 not sellable?",
        "part_number": "",
        "catalog_status": "",
        "inventory_status": "",
        "price_status": "",
        "final_answer": ""
    }
)

print("\nFINAL OUTPUT:\n")

print(result["final_answer"])