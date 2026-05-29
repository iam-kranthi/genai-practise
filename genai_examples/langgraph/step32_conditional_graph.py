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
    final_answer: str


# -------------------------
# Nodes
# -------------------------

def find_product_node(state: ProductState):

    question = state["question"]

    if "lap123" in question.lower():
        part_number = "LAP123"

    elif "mob456" in question.lower():
        part_number = "MOB456"

    else:
        part_number = "UNKNOWN"

    return {
        "part_number": part_number
    }


def catalog_check_node(state: ProductState):

    part_number = state["part_number"]

    catalog_db = {
        "LAP123": "unpublished",
        "MOB456": "published"
    }

    catalog_status = catalog_db.get(
        part_number,
        "not found"
    )

    return {
        "catalog_status": catalog_status
    }


def inventory_check_node(state: ProductState):

    part_number = state["part_number"]

    inventory_db = {
        "LAP123": "0 units",
        "MOB456": "10 units"
    }

    inventory_status = inventory_db.get(
        part_number,
        "inventory unknown"
    )

    return {
        "inventory_status": inventory_status
    }


def final_answer_node(state: ProductState):

    answer = f"""
Part Number:
{state['part_number']}

Catalog Status:
{state['catalog_status']}

Inventory Status:
{state.get('inventory_status', 'Not Checked')}
"""

    return {
        "final_answer": answer
    }


# -------------------------
# Conditional Routing
# -------------------------

def route_after_catalog(
    state: ProductState
):

    if state["catalog_status"] == "unpublished":

        return "final_answer"

    return "inventory_check"


# -------------------------
# Build Graph
# -------------------------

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
    "final_answer",
    final_answer_node
)

graph.add_edge(
    START,
    "find_product"
)

graph.add_edge(
    "find_product",
    "catalog_check"
)

# CONDITIONAL EDGE

graph.add_conditional_edges(
    "catalog_check",
    route_after_catalog
)

graph.add_edge(
    "inventory_check",
    "final_answer"
)

graph.add_edge(
    "final_answer",
    END
)

app = graph.compile()

# -------------------------
# Run
# -------------------------

result = app.invoke(
    {
        "question": "Why is MOB456 not sellable?",
        "part_number": "",
        "catalog_status": "",
        "inventory_status": "",
        "final_answer": ""
    }
)

print(result["final_answer"])