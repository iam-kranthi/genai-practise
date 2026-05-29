from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class ProductState(TypedDict):
    question: str
    part_number:str
    catalog_status:str
    final_answer:str

# Nodes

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

def final_answer_node(state: ProductState):
    part_number = state["part_number"]
    catalog_status = state["catalog_status"]

    answer = f"""
Product: {part_number}
Catalog Status: {catalog_status}
"""

    return {
        "final_answer": answer
    }

graph = StateGraph(ProductState)

graph.add_node("find_product_node",find_product_node)
graph.add_node("catalog_check_node",catalog_check_node)
graph.add_node("final_answer_node",final_answer_node)

graph.add_edge(START, "find_product_node")
graph.add_edge("find_product_node","catalog_check_node")
graph.add_edge("catalog_check_node","final_answer_node")
graph.add_edge("final_answer_node",END)

app = graph.compile()

result = app.invoke({
    "question": "Why is LAP123 not visible?",
    "part_number": "",
    "catalog_status": "",
    "final_answer": ""
})
    
print(result["final_answer"])