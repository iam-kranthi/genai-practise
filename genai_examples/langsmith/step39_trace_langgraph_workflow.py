from langgraph.graph import StateGraph,START,END
from typing import TypedDict
from dotenv import load_dotenv

load_dotenv()

class ProductState(TypedDict):
    question:str
    part_number:str
    catalog_status:str
    inventory_status:str
    price_status:str
    final_answer:str

def find_product_node(state: ProductState):
    if "lap123" in state["question"].lower():
        return {"part_number": "LAP123"}

    if "mob456" in state["question"].lower():
        return {"part_number": "MOB456"}

    return {"part_number": "UNKNOWN"}


def catalog_check_node(state: ProductState):
    catalog_db = {
        "LAP123": "unpublished",
        "MOB456": "published"
    }

    return {
        "catalog_status": catalog_db.get(
            state["part_number"],
            "not found"
        )
    }


def inventory_check_node(state: ProductState):
    inventory_db = {
        "LAP123": "0 units",
        "MOB456": "10 units"
    }

    return {
        "inventory_status": inventory_db.get(
            state["part_number"],
            "inventory not found"
        )
    }


def pricing_check_node(state: ProductState):
    pricing_db = {
        "LAP123": "price missing",
        "MOB456": "$800"
    }

    return {
        "price_status": pricing_db.get(
            state["part_number"],
            "price not found"
        )
    }


def final_answer_node(state: ProductState):
    return {
        "final_answer": f"""
Product: {state["part_number"]}
Catalog Status: {state["catalog_status"]}
Inventory Status: {state["inventory_status"]}
Price Status: {state["price_status"]}
"""
    }

graph = StateGraph(ProductState)

graph.add_node("find_product", find_product_node)
graph.add_node("catalog_check", catalog_check_node)
graph.add_node("inventory_check", inventory_check_node)
graph.add_node("pricing_check", pricing_check_node)
graph.add_node("final_answer", final_answer_node)

graph.add_edge(START,"find_product")
graph.add_edge("find_product","catalog_check")
graph.add_edge("catalog_check","inventory_check")
graph.add_edge("inventory_check","pricing_check")
graph.add_edge("pricing_check","final_answer")
graph.add_edge("final_answer",END)

app=graph.compile()
response = app.invoke(
    {
        "question": "Why is MOB456 not sellable?",
        "part_number": "",
        "catalog_status": "",
        "inventory_status": "",
        "price_status": "",
        "final_answer": ""
    }
)

print(response["final_answer"])