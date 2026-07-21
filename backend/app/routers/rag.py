from fastapi import APIRouter, Body
from backend.app.agents.retriever import retriever_agent_node

router = APIRouter(prefix="/api/rag", tags=["RAG Service"])

@router.post("/search")
def search_medical_knowledge(payload: dict = Body(...)):
    query = payload.get("query", "hypertension")
    state = {"user_query": query}
    state_out = retriever_agent_node(state)
    return {
        "query": query,
        "embedding_model": "BGE Embeddings (BAAI/bge-large-en-v1.5)",
        "results": state_out["retrieved_chunks"],
        "scores": state_out["relevance_scores"]
    }
