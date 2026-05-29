from typing import TypedDict

from fastapi import FastAPI
from pydantic import BaseModel

from langgraph.graph import (
    StateGraph,
    START,
    END
)

from langchain_groq import ChatGroq

from genai_examples.config import (
    get_groq_api_key
)


# -------------------------
# LLM
# -------------------------

api_key = get_groq_api_key()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    groq_api_key=api_key,
    temperature=0
)


# -------------------------
# FastAPI
# -------------------------

app = FastAPI(
    title="LangGraph Multi-Agent API"
)


# -------------------------
# Request Schema
# -------------------------

class ProductRequest(
    BaseModel
):
    question: str


# -------------------------
# LangGraph State
# -------------------------

class ProductState(
    TypedDict
):
    question: str
    selected_agent: str
    agent_response: str
    final_answer: str


# -------------------------
# Supervisor Node
# -------------------------

def supervisor_node(
    state: ProductState
):

    response = llm.invoke(
        f"""
You are a Supervisor Agent.

Available agents:
- catalog
- inventory
- pricing

Select ONLY one agent.

Question:
{state["question"]}
"""
    )

    return {
        "selected_agent":
        response.content
        .strip()
        .lower()
    }


# -------------------------
# Catalog Agent
# -------------------------

def catalog_agent_node(
    state: ProductState
):

    response = llm.invoke(
        f"""
You are a Catalog Agent.

Question:
{state["question"]}

Diagnose catalog issue.
"""
    )

    return {
        "agent_response":
        response.content
    }


# -------------------------
# Inventory Agent
# -------------------------

def inventory_agent_node(
    state: ProductState
):

    response = llm.invoke(
        f"""
You are an Inventory Agent.

Question:
{state["question"]}

Diagnose inventory issue.
"""
    )

    return {
        "agent_response":
        response.content
    }


# -------------------------
# Pricing Agent
# -------------------------

def pricing_agent_node(
    state: ProductState
):

    response = llm.invoke(
        f"""
You are a Pricing Agent.

Question:
{state["question"]}

Diagnose pricing issue.
"""
    )

    return {
        "agent_response":
        response.content
    }


# -------------------------
# Router
# -------------------------

def supervisor_router(
    state: ProductState
):

    selected_agent = (
        state["selected_agent"]
    )

    if "catalog" in selected_agent:
        return "catalog_agent"

    elif "inventory" in selected_agent:
        return "inventory_agent"

    elif "pricing" in selected_agent:
        return "pricing_agent"

    return "catalog_agent"


# -------------------------
# Synthesizer Node
# -------------------------

def synthesizer_node(
    state: ProductState
):

    response = llm.invoke(
        f"""
You are a Synthesizer Agent.

Question:
{state["question"]}

Selected Agent:
{state["selected_agent"]}

Agent Response:
{state["agent_response"]}

Create final business response.
"""
    )

    return {
        "final_answer":
        response.content
    }


# -------------------------
# Build Graph
# -------------------------

graph = StateGraph(
    ProductState
)

graph.add_node(
    "supervisor",
    supervisor_node
)

graph.add_node(
    "catalog_agent",
    catalog_agent_node
)

graph.add_node(
    "inventory_agent",
    inventory_agent_node
)

graph.add_node(
    "pricing_agent",
    pricing_agent_node
)

graph.add_node(
    "synthesizer",
    synthesizer_node
)

graph.add_edge(
    START,
    "supervisor"
)

graph.add_conditional_edges(
    "supervisor",
    supervisor_router
)

graph.add_edge(
    "catalog_agent",
    "synthesizer"
)

graph.add_edge(
    "inventory_agent",
    "synthesizer"
)

graph.add_edge(
    "pricing_agent",
    "synthesizer"
)

graph.add_edge(
    "synthesizer",
    END
)

langgraph_app = (
    graph.compile()
)


# -------------------------
# Health Check
# -------------------------

@app.get("/")
def health_check():

    return {
        "status": "ok"
    }


# -------------------------
# API Endpoint
# -------------------------

@app.post(
    "/multi-agent-diagnosis"
)
def multi_agent_diagnosis(
    request: ProductRequest
):

    result = (
        langgraph_app.invoke(
            {
                "question":
                request.question,

                "selected_agent":
                "",

                "agent_response":
                "",

                "final_answer":
                ""
            }
        )
    )

    return result