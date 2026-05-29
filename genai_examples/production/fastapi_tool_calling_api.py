from langchain_groq import ChatGroq
from genai_examples.config import get_groq_api_key
from fastapi import FastAPI
from langchain_core.tools import tool
from pydantic import BaseModel

groq_api_key=get_groq_api_key()

llm=ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=groq_api_key,
    temperature=0
)

@tool
def get_product_price(product_name: str) -> str:
    """
    Get product price by product name.
    """

    product_price = {
        "laptop":"1200",
        "mobile":"900",
        "headphones":"890",
        "watch":"1000"
    }

    return product_price.get(product_name.lower(), "Product not available.")

@tool
def get_product_stock(product_name: str) -> str:
    """
    Get product stock by product name
    """
    product_stock = {
        "laptop":"1",
        "mobile":"2",
        "headphones":"4",
        "watch":"1"
    }

    return product_stock.get(product_name.lower(), "No inventory found")

available_tools = llm.bind_tools(
    [get_product_price,get_product_stock]
)

app = FastAPI(
    title="FastAPI Tool Calling Agent API"
)

catalog_tools={
    "get_product_price":get_product_price,
    "get_product_stock":get_product_stock
}

class UserQuestion(BaseModel):
    question:str

@app.post("/diagnose-product")
def diagnose_product(request:UserQuestion):
    prompt=f"""
You need to analyze the tools available and give the tool which is required to fix the user question.
question:{request.question}
"""
    tools_response = []
    response=available_tools.invoke(
       prompt 
    )
    for tool_call in response.tool_calls:
        tool_name=tool_call["name"]
        tool_args=tool_call["args"]
        execution_tool = catalog_tools.get(tool_name)
        response = execution_tool.invoke(tool_args)
        tools_response.append(
            {
                "question":request.question,
                "tool_used":tool_name,
                "tool_args":tool_args,
                "tool_response":response
            }
        )
    response = llm.invoke(
        f"""
You are sentisizer agent. Anaylyze the resonse from the tools and tools user for the below user question and frame in single sentence in best sentence.
tool_response:{tools_response}

"""
    )
    return {
        "final_answer":response.content
    }