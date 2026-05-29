from fastapi import FastAPI
from genai_examples.production.product_diagnosis_api.schemas import ProductRequest
from genai_examples.production.product_diagnosis_api.workflows.diagnosis_graph import build_diagnosis_graph

app = FastAPI(
    title="Production Product Diagnosis API"
)

diagnosis_graph = (
    build_diagnosis_graph()
)

@app.get("/")
def health_check():

    return {
        "status": "ok"
    }

@app.post("/multi-agent-diagnosis")
def multi_agent_diagnosis(request: ProductRequest):
    result = diagnosis_graph.invoke(
        {
            "question":request.question,
            "selected_agent":"",
            "agent_response":"",
            "final_answer":""
        }
    )
    return {
        "question":request.question,
        "selected_agent":result["selected_agent"],
        "agent_response":result["agent_response"],
        "final_answer":result["final_answer"]
    }