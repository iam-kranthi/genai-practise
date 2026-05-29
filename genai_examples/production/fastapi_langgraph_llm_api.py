from pydantic import BaseModel
from typing import TypedDict
from langgraph.graph import StateGraph,START,END
from langchain_groq import ChatGroq
from genai_examples.config import get_groq_api_key
from fastapi import FastAPI


groq_api_key=get_groq_api_key()

llm=ChatGroq(
    api_key=groq_api_key,
    model="llama-3.3-70b-versatile",
    temperature=0
)

app = FastAPI(
    title="Fastapi Langgraph LLM API"
)

class ProductRequest(BaseModel):
    question:str

class ProductState(TypedDict):
    question:str
    part_number:str
    catalog_status:str
    diagnosis_node:str
    inventory_status:str
    final_answer:str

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

def diagnosis_node(state:ProductState):
    prompt=f"""
You are a catalog management expert, analyze the below product data and synthesize the answer in natural language.

question: {state["question"]}

part_number: {state["part_number"]}

Catalog_Status: {state["catalog_status"]}

Inventory_Status: {state["inventory_status"]}

"""
    response=llm.invoke(
        prompt
    )

    return {
        "final_answer": response.content
    }

graph=StateGraph(ProductState)

graph.add_node("find_product",find_product_node)
graph.add_node("catalog_check",catalog_check_node)
graph.add_node("inventory_check",inventory_check_node)
graph.add_node("diagnosis",diagnosis_node)

graph.add_edge(START,"find_product")
graph.add_edge("find_product","catalog_check")
graph.add_edge("catalog_check","inventory_check")
graph.add_edge("inventory_check","diagnosis")
graph.add_edge("diagnosis",END)

langgraph_app=graph.compile()

@app.post("/diagnose-product")
def diagnose_product(request: ProductRequest):
    response=langgraph_app .invoke({
        "question":request.question,
        "part_number":"",
        "catalog_status":"",
        "diagnosis_node":"",
        "inventory_status":"",
        "final_answer":""
    })
    return response