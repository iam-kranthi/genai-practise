from typing import TypedDict
from langgraph.graph import StateGraph,START,END

class ProductState(TypedDict):
    question:str
    diagnosis:str
    approval_status:str
    final_answer:str

def diagnosis_node(state: ProductState):
    print("\nRunning diagnosis_node")

    diagnosis = """
Product LAP123 is unpublished.
Recommended fix:
Publish the product.
"""

    return {
        "diagnosis": diagnosis
    }

def approval_node(state: ProductState):
    print("\n Running approval_node")
    print("\nDiagnosis:")
    print(state["diagnosis"])

    approval = input(
        "\nApprove fix? (yes/no): "
    )

    return {
        "approval_status": approval.lower()
    }

def execute_fix_node(state: ProductState):

    print("\nRunning execute_fix_node")

    return {
        "final_answer":
        "Fix approved and executed."
    }

def reject_fix_node(state: ProductState):

    print("\nRunning reject_fix_node")

    return {
        "final_answer":
        "Fix rejected by human reviewer."
    }


def approval_router(state: ProductState):

    if state["approval_status"] == "yes":

        return "execute_fix"

    return "reject_fix"

graph =StateGraph(ProductState)
graph.add_node("diagnosis_node",diagnosis_node)
graph.add_node("approval_node",approval_node)
graph.add_node("execute_fix",execute_fix_node)
graph.add_node("reject_fix",reject_fix_node)


graph.add_edge(START,"diagnosis_node")
graph.add_edge("diagnosis_node","approval_node")
graph.add_conditional_edges("approval_node",approval_router)
graph.add_edge("execute_fix",END)
graph.add_edge("reject_fix",END)

app = graph.compile()


response = app.invoke(
    {
        "question": "Fix LAP123",
        "diagnosis": "",
        "approval_status": "",
        "final_answer": ""
    }
)

print(response["final_answer"])