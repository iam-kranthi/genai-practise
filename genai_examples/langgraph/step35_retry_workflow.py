from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class ProductState(TypedDict):
    question:str
    inventory_status:str
    retry_count:int
    error_message:str
    final_answer:str

def inventory_check_node(state:ProductState):
    print("\n Running...inventory_check_node")
    retry_count=state["retry_count"]
    # Simulate failure first time
    if retry_count < 1:
        print("Inventory system failed.")
        return {
            "inventory_status": "FAILED",
            "error_message": "Inventory DB timeout"
        }
    print("Inventory system success.")
    return {
        "inventory_status": "10 units available",
        "error_message": ""
    }

def retry_node(state: ProductState):

    print("\nRunning retry_node")

    retry_count = state["retry_count"] + 1

    print("Retry Count:", retry_count)

    return {
        "retry_count": retry_count
    }

def final_answer_node(state: ProductState):

    print("\nRunning final_answer_node")

    answer = f"""
Inventory Status:
{state["inventory_status"]}

Retry Count:
{state["retry_count"]}
"""

    return {
        "final_answer": answer
    }

def error_handler_node(state: ProductState):

    print("\nRunning error_handler_node")

    answer = f"""
Workflow Failed

Error:
{state["error_message"]}

Retries Attempted:
{state["retry_count"]}
"""

    return {
        "final_answer": answer
    }

# -------------------------
# Routing Logic
# -------------------------

def route_after_inventory(state: ProductState):

    if state["inventory_status"] == "FAILED":

        if state["retry_count"] >= 1:

            return "error_handler"

        return "retry_node"

    return "final_answer"

# -------------------------
# Build Graph
# -------------------------

graph = StateGraph(ProductState)

graph.add_node(
    "inventory_check",
    inventory_check_node
)

graph.add_node(
    "retry_node",
    retry_node
)

graph.add_node(
    "final_answer",
    final_answer_node
)

graph.add_node(
    "error_handler",
    error_handler_node
)

graph.add_edge(
    START,
    "inventory_check"
)

graph.add_conditional_edges(
    "inventory_check",
    route_after_inventory
)

# Retry Loop

graph.add_edge(
    "retry_node",
    "inventory_check"
)

graph.add_edge(
    "final_answer",
    END
)

graph.add_edge(
    "error_handler",
    END
)

app = graph.compile()

result = app.invoke(
    {
        "question": "Check inventory",
        "inventory_status": "",
        "retry_count": 0,
        "error_message": "",
        "final_answer": ""
    }
)

print("\nFINAL RESULT:\n")

print(result["final_answer"])