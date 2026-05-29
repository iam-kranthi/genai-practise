# GenAI Practice

Sequential Python examples for GenAI workflows with Groq, LangChain, ChromaDB,
sentence-transformers, RAG, tool calling, agents, LangGraph, LangSmith, MCP,
Streamlit, FastAPI, and natural language to SQL.

The examples are arranged as a step-by-step learning path. Most scripts are
small and runnable on their own, while the later production examples show the
same ideas behind FastAPI endpoints and a service-style package layout.

## Requirements

- Python 3.11 or newer
- A Groq API key for examples that call an LLM
- Docker Desktop, only if you want to run the containerized production API

## Setup

Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```text
GROQ_API_KEY=your_api_key_here
MODEL_NAME=llama-3.3-70b-versatile
TEMPERATURE=0
```

Optional settings:

```text
HF_TOKEN=your_hugging_face_token
LANGSMITH_TRACING=true
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_PROJECT=genai-practice
```

`HF_TOKEN` is only needed if Hugging Face rate limits model downloads. The
LangSmith variables are only needed for the tracing examples.

## Project Structure

```text
genai_examples/
  basics/       Steps 01-05: Groq and LangChain basics
  embeddings/   Steps 06-08: embeddings and vector search
  rag/          Steps 09-13: retrieval-augmented generation
  apps/         Step 14: Streamlit RAG app
  tools/        Steps 15-16: LangChain tool calling
  agents/       Steps 17-29: agent loops and multi-agent workflows
  sql/          Step 30: natural language to SQL
  langgraph/    Steps 31-37: LangGraph workflows
  langsmith/    Steps 38-39: tracing examples
  mcp/          Steps 40-45: MCP servers and clients
  production/   FastAPI examples and production-style API layouts
  config.py     Shared environment configuration

data/            Sample text and PDF files used by RAG examples
project_starter/ Optional starter scaffold, separate from the learning path
requirements.txt
```

## How To Run

Run Python examples from the project root with `python -m`:

```powershell
python -m genai_examples.basics.step01_groq_email_writer
```

Run a specific learning-path step by replacing the module name:

```powershell
python -m genai_examples.rag.step11_pdf_file_rag
python -m genai_examples.langgraph.step31_basic_graph
python -m genai_examples.mcp.step40_basic_mcp_server
```

Run the Streamlit app with:

```powershell
streamlit run genai_examples/apps/step14_streamlit_rag_chat.py
```

Run a FastAPI example with Uvicorn:

```powershell
uvicorn genai_examples.production.fastapi_basic_ai_api:app --reload
```

Run the production-style product diagnosis API with:

```powershell
uvicorn genai_examples.production.product_diagnosis_api.main:app --reload
```

Once the server is running, open:

```text
http://127.0.0.1:8000/docs
```

Run the containerized product diagnosis API:

```powershell
docker compose -f genai_examples/production/docker-compose.yml up --build
```

## Learning Path

| Step | Module | Purpose |
| --- | --- | --- |
| 01 | `genai_examples.basics.step01_groq_email_writer` | Write a professional email from a user-provided reason. |
| 02 | `genai_examples.basics.step02_langchain_topic_explainer` | Explain a topic with a LangChain prompt chain. |
| 03 | `genai_examples.basics.step03_groq_customer_info_extractor` | Extract customer and order details as JSON. |
| 04 | `genai_examples.basics.step04_groq_review_sentiment_extractor` | Extract sentiment and reason from a product review. |
| 05 | `genai_examples.basics.step05_groq_support_ticket_classifier` | Classify support tickets by category and priority. |
| 06 | `genai_examples.embeddings.step06_sentence_transformer_semantic_search` | Run semantic search with sentence-transformers. |
| 07 | `genai_examples.embeddings.step07_chromadb_ticket_search` | Search support-ticket text with ChromaDB. |
| 08 | `genai_examples.embeddings.step08_chromadb_metadata_filter_search` | Search ChromaDB with metadata filters. |
| 09 | `genai_examples.rag.step09_langchain_rag_with_context` | Retrieve context and answer with Groq. |
| 10 | `genai_examples.rag.step10_text_file_rag` | Run RAG over `data/company_policy.txt`. |
| 11 | `genai_examples.rag.step11_pdf_file_rag` | Run RAG over `data/company_policy.pdf`. |
| 12 | `genai_examples.rag.step12_rag_with_sources` | Print retrieved source metadata with the answer. |
| 13 | `genai_examples.rag.step13_conversational_rag` | Use chat history for follow-up RAG questions. |
| 14 | `genai_examples.apps.step14_streamlit_rag_chat` | Run a Streamlit chatbot over the company policy PDF. |
| 15 | `genai_examples.tools.step15_basic_tool_calling` | Demonstrate one LangChain tool call. |
| 16 | `genai_examples.tools.step16_multiple_tools` | Demonstrate multiple product tools. |
| 17 | `genai_examples.agents.step17_basic_agent_loop` | Run a basic repeated tool-calling loop. |
| 18 | `genai_examples.agents.step18_product_diagnosis_agent` | Diagnose product price, stock, and sellability. |
| 19 | `genai_examples.agents.step19_structured_diagnosis_agent` | Produce structured JSON diagnosis output. |
| 20 | `genai_examples.agents.step20_stage_prod_compare_agent` | Compare Stage and Production product data. |
| 21 | `genai_examples.agents.step21_autonomous_diagnosis_agent` | Use product lookup and environment checks. |
| 22 | `genai_examples.agents.step22_react_agent` | Demonstrate a ReAct-style diagnosis flow. |
| 23 | `genai_examples.agents.step23_memory_agent` | Demonstrate a memory-based agent pattern. |
| 24 | `genai_examples.agents.step24_planning_agent` | Plan first, then execute tool-assisted diagnosis. |
| 25 | `genai_examples.agents.step25_reflection_agent` | Review and improve an initial agent answer. |
| 26 | `genai_examples.agents.step26_basic_multi_agent_system` | Split work across simple specialized agents. |
| 27 | `genai_examples.agents.step27_multi_agent_system` | Coordinate a fuller multi-agent workflow. |
| 28 | `genai_examples.agents.step28_sequential_multi_agent_workflow` | Run multiple agents in a fixed sequence. |
| 29 | `genai_examples.agents.step29_tool_based_multi_agent_system` | Combine multi-agent routing with tools. |
| 30 | `genai_examples.sql.step30_natural_language_to_sql` | Convert a natural-language question into SQLite SELECT. |
| 31 | `genai_examples.langgraph.step31_basic_graph` | Build a basic LangGraph workflow. |
| 32 | `genai_examples.langgraph.step32_conditional_graph` | Add conditional routing to a graph. |
| 33 | `genai_examples.langgraph.step33_multiple_conditional_routes` | Route across multiple conditional paths. |
| 34 | `genai_examples.langgraph.step34_parallel_execution_graph` | Run graph branches in parallel. |
| 35 | `genai_examples.langgraph.step35_retry_workflow` | Add retry behavior to a workflow. |
| 36 | `genai_examples.langgraph.step36_human_approval_workflow` | Add a human approval checkpoint. |
| 37 | `genai_examples.langgraph.step37_thread_id_memory` | Use thread IDs for graph memory. |
| 38 | `genai_examples.langsmith.step38_simple_trace` | Trace a simple LLM call. |
| 39 | `genai_examples.langsmith.step39_trace_langgraph_workflow` | Trace a LangGraph workflow. |
| 40 | `genai_examples.mcp.step40_basic_mcp_server` | Define a basic MCP server. |
| 41 | `genai_examples.mcp.step41_basic_mcp_client` | Call an MCP server from a client. |
| 42 | `genai_examples.mcp.step42_multi_tool_mcp_server` | Expose multiple MCP tools. |
| 43 | `genai_examples.mcp.step43_mcp_ai_agent_client` | Let an AI agent choose MCP tools. |
| 44 | `genai_examples.mcp.step44_commerce_diagnosis_mcp_server` | Expose commerce diagnosis tools through MCP. |
| 45 | `genai_examples.mcp.step45_commerce_diagnosis_ai_client` | Run an AI client against commerce MCP tools. |

## Production APIs

The `genai_examples.production` package contains FastAPI examples that wrap
LLM, tool-calling, and LangGraph workflows behind HTTP endpoints.

The product diagnosis API is organized as a small service:

```text
genai_examples/production/product_diagnosis_api/
  agents/       Supervisor and specialist agents
  services/     Shared LLM factory
  workflows/    LangGraph workflow assembly
  config.py     API-specific config wrapper
  main.py       FastAPI app and routes
  schemas.py    Request models
```

Example request body for `POST /multi-agent-diagnosis`:

```json
{
  "question": "Why is product SKU-123 not selling?"
}
```

## Notes

Some examples download embedding model files from Hugging Face the first time
they run. If you see a Hugging Face unauthenticated warning, the script can
still work, but setting `HF_TOKEN` may improve rate limits.

`products.db` is generated locally by the SQL example and is ignored by Git.
