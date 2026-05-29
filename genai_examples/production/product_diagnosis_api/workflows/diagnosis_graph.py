from typing import TypedDict
from langgraph.graph import StateGraph,START,END

from genai_examples.production.product_diagnosis_api.agents.supervisor import supervisor_agent
from genai_examples.production.product_diagnosis_api.agents.catalog_agent import catalog_agent
from genai_examples.production.product_diagnosis_api.agents.pricing_agent import pricing_agent
from genai_examples.production.product_diagnosis_api.agents.inventory_agent import inventory_agent
from genai_examples.production.product_diagnosis_api.agents.synthesizer import synthesizer_agent

class ProductState(TypedDict):
    question:str
    selected_agent:str
    agent_response:str
    final_answer:str

def supervisor_node(state:ProductState):
    selected_agent=supervisor_agent(state["question"])
    return{
        "selected_agent":selected_agent
    }
    
def catalog_node(state:ProductState):
    question=state["question"]
    response=catalog_agent(question)

    return {
        "agent_response":response
    }

def pricing_node(state:ProductState):
    question=state["question"]
    response=pricing_agent(question)

    return {
        "agent_response":response
    }

def inventory_node(state:ProductState):
    question=state["question"]
    response=catalog_agent(question)

    return {
        "agent_response":response
    }

def synthesizer_node(state:ProductState):
    final_answer = synthesizer_agent(
        question=state["question"],
        selected_agent=state["selected_agent"],
        agent_response=state["agent_response"]
    )

    return {
        "final_answer": final_answer
    }

def supervisor_router(state: ProductState):
    selected_agent = state["selected_agent"]

    if "catalog" in selected_agent:
        return "catalog_agent"

    if "inventory" in selected_agent:
        return "inventory_agent"

    if "pricing" in selected_agent:
        return "pricing_agent"

    return "catalog_agent"


def build_diagnosis_graph():
    graph = StateGraph(ProductState)

    graph.add_node("supervisor", supervisor_node)
    graph.add_node("catalog_agent", catalog_node)
    graph.add_node("inventory_agent", inventory_node)
    graph.add_node("pricing_agent", pricing_node)
    graph.add_node("synthesizer", synthesizer_node)

    graph.add_edge(START, "supervisor")

    graph.add_conditional_edges(
        "supervisor",
        supervisor_router
    )

    graph.add_edge("catalog_agent", "synthesizer")
    graph.add_edge("inventory_agent", "synthesizer")
    graph.add_edge("pricing_agent", "synthesizer")

    graph.add_edge("synthesizer", END)

    return graph.compile()