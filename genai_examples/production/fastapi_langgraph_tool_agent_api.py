from typing import TypedDict

from fastapi import FastAPI
from pydantic import BaseModel

from langgraph.graph import (
    StateGraph,
    START,
    END
)

from langchain_groq import ChatGroq
from langchain_core.tools import tool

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
    title="LangGraph Tool Agent API"
)


# -------------------------
# Request Schema
# -------------------------

class ProductRequest(
    BaseModel
):
    question: str


# -------------------------
# Tools
# -------------------------

@tool
def get_catalog_status(
    part_number: str
) -> str:
    """
    Get product catalog status.
    """

    catalog_db = {
        "LAP123": "unpublished",
        "MOB456": "published"
    }

    return catalog_db.get(
        part_number.upper(),
        "not found"
    )


@tool
def get_inventory_status(
    part_number: str
) -> str:
    """
    Get inventory status.
    """

    inventory_db = {
        "LAP123": "0 units",
        "MOB456": "10 units"
    }

    return inventory_db.get(
        part_number.upper(),
        "inventory unknown"
    )


tools = {
    "get_catalog_status":
    get_catalog_status,

    "get_inventory_status":
    get_inventory_status
}


llm_with_tools = llm.bind_tools(
    list(tools.values())
)


# -------------------------
# LangGraph State
# -------------------------

class ProductState(
    TypedDict
):
    question: str
    tool_results: list
    final_answer: str


# -------------------------
# Tool Calling Agent Node
# -------------------------

def tool_agent_node(
    state: ProductState
):

    response = llm_with_tools.invoke(
        state["question"]
    )

    tool_results = []

    if response.tool_calls:

        for tool_call in (
            response.tool_calls
        ):

            tool_name = (
                tool_call["name"]
            )

            tool_args = (
                tool_call["args"]
            )

            tool_function = (
                tools.get(tool_name)
            )

            if tool_function:

                tool_response = (
                    tool_function.invoke(
                        tool_args
                    )
                )

            else:

                tool_response = (
                    "Tool not found"
                )

            tool_results.append(
                {
                    "tool":
                    tool_name,

                    "args":
                    tool_args,

                    "result":
                    tool_response
                }
            )

    return {
        "tool_results":
        tool_results
    }


# -------------------------
# Final Answer Node
# -------------------------

def final_answer_node(
    state: ProductState
):

    response = llm.invoke(
        f"""
You are an ecommerce diagnosis agent.

User Question:
{state["question"]}

Tool Results:
{state["tool_results"]}

Create final diagnosis.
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
    "tool_agent",
    tool_agent_node
)

graph.add_node(
    "final_answer",
    final_answer_node
)

graph.add_edge(
    START,
    "tool_agent"
)

graph.add_edge(
    "tool_agent",
    "final_answer"
)

graph.add_edge(
    "final_answer",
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
    "/diagnose-product"
)
def diagnose_product(
    request: ProductRequest
):

    result = (
        langgraph_app.invoke(
            {
                "question":
                request.question,

                "tool_results":
                [],

                "final_answer":
                ""
            }
        )
    )

    return {
        "question":
        request.question,

        "tool_results":
        result["tool_results"],

        "final_answer":
        result["final_answer"]
    }