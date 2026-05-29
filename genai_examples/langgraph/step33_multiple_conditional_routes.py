from typing import TypedDict
from langgraph.graph import StateGraph,START,END

class ProductState(TypedDict):
    question:str
    part_number:str
    catalog_status:str
    inventory_status:str
    price_status:str
    final_answer:str

def find_product_node(state:ProductState):
    question = state["question"]
    if "lap123" in question.lower():
        part_number = "LAP123"
    elif "mob456" in question.lower():
        part_number = "MOB456"
    elif "mon789" in question.lower():
        part_number = "MON789"
    else:
        part_number = "UNKNOWN"

    return {"part_number":part_number}

def catalog_check_node(state:ProductState):
    part_number=state["part_number"]
    catalog_db = {
        "LAP123": "unpublished",
        "MOB456": "published",
        "MON789": "published"
    }

    status = catalog_db.get(
        state["part_number"],
        "not found"
    )

    return {"catalog_status": status}

def inventory_check_node(state:ProductState):
    inventory_db = {
        "LAP123": "0 units",
        "MOB456": "10 units",
        "MON789": "5 units"
    }

    status = inventory_db.get(
        state["part_number"],
        "inventory not found"
    )

    return {"inventory_status": status}

def pricing_check_node(state: ProductState):
    pricing_db = {
        "LAP123": "price missing",
        "MOB456": "$800",
        "MON789": "price missing"
    }
    print(state["part_number"])
    status = pricing_db.get(
        state["part_number"],
        "price not found"
    )
    print(status)
    return {"price_status": status}

def final_answer_node(state: ProductState):
    answer = f"""
Product: {state["part_number"]}

Catalog Status: {state.get("catalog_status", "not checked")}
Inventory Status: {state.get("inventory_status", "not checked")}
Price Status: {state.get("price_status", "not checked")}
"""

    return {"final_answer": answer}

def route_after_catalog(state:ProductState):
    if state["catalog_status"] == "unpublished":
        return "final_answer"
    return "inventory_check"

def route_after_inventory(state:ProductState):
    if "0 units" in state["inventory_status"].lower():
        return "final_answer"
    return "pricing_check"

graph = StateGraph(ProductState)

graph.add_node("find_product", find_product_node)
graph.add_node("catalog_check", catalog_check_node)
graph.add_node("inventory_check", inventory_check_node)
graph.add_node("pricing_check", pricing_check_node)
graph.add_node("final_answer", final_answer_node)

graph.add_edge(START, "find_product")
graph.add_edge("find_product","catalog_check")
graph.add_conditional_edges("catalog_check",route_after_catalog)
graph.add_conditional_edges("inventory_check",route_after_inventory)
graph.add_edge("pricing_check","final_answer")
graph.add_edge("final_answer",END)

app = graph.compile()

question = input("Enter question: ")

response = app.invoke({
    "question": question,
    "part_number": "",
    "catalog_status": "",
    "inventory_status": "",
    "price_status": "",
    "final_answer": ""
})

print(response["final_answer"])

    


