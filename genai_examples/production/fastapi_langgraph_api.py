from langgraph.graph import StateGraph, START, END
from pydantic import BaseModel
from fastapi import FastAPI
from typing import TypedDict

app = FastAPI(
    title="FastAPI LangGraph API"
)

class ProductRequest(BaseModel):
    question:str

class ProductState(TypedDict):
    question:str
    part_number:str
    catalog_status:str
    inventory_status:str

def find_product_node(state: ProductState):
    question = state["question"]
    part_number=""
    if "lap123" in question.lower():
        part_number="LAP123"
    elif "mob456" in question.lower():
        part_number="MOB456"
    else:
        part_number="UNKNOWN"

    return {"part_number": part_number}

def catalog_check_node(state: ProductState):
    part_number = state["part_number"]

    print("part_number",part_number)


    catalog_db = {
        "LAP123": "unpublished",
        "MOB456": "published"
    }

    catalog_status = catalog_db.get(
        part_number,
        "not found"
    )

    return{
        "catalog_status": catalog_status
    }

def inventory_check_node(state:ProductState):
    inventory_db = {
        "LAP123": "0 units",
        "MOB456": "10 units"
    }
    status = inventory_db.get(
        state["part_number"],
        "inventory not found"
    )
    return {
        "inventory_status": status
    }

graph = StateGraph(ProductState)

graph.add_node("find_product_node",find_product_node)
graph.add_node("catalog_check_node",catalog_check_node)
graph.add_node("inventory_check_node",inventory_check_node)

graph.add_edge(START,"find_product_node")
graph.add_edge("find_product_node","catalog_check_node")
graph.add_edge("catalog_check_node","inventory_check_node")
graph.add_edge("inventory_check_node",END)

langgraph_app = graph.compile()

@app.post("/diagnose-product")
def diagnose_product(request:ProductRequest):
    results = langgraph_app.invoke({
        "question": request.question,
        "part_number": "",
        "catalog_status": "",
        "inventory_status": ""
    })
    return results