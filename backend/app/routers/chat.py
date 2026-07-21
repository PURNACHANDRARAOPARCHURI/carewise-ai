import uuid
from fastapi import APIRouter, Depends, Body
from sqlalchemy.orm import Session
from backend.app.database import get_db, ChatHistory
from backend.app.models.schemas import AnalysisRequest
from backend.app.agents.workflow import medical_workflow_engine

router = APIRouter(prefix="/api/chat", tags=["Chat Service"])

@router.post("/query")
def chat_with_multi_agent_system(
    request: AnalysisRequest,
    db: Session = Depends(get_db)
):
    session_id = str(uuid.uuid4())
    
    # Run full LangGraph multi-agent system
    initial_state = {
        "session_id": session_id,
        "patient_id": request.patient_id,
        "user_query": request.query or "Medical evaluation request",
        "raw_document_text": request.report_text,
        "image_bytes": None,
        "image_modality": "Chest X-Ray",
        "parsed_sections": {},
        "retrieved_chunks": [],
        "densenet_findings": {},
        "medical_reasoning_draft": "",
        "preliminary_diagnosis": "",
        "clinical_recommendations": [],
        "validated_medical_summary": "",
        "validated_diagnosis_support": "",
        "validated_recommendations": [],
        "citations": [],
        "is_validated": False,
        "validation_notes": ""
    }
    
    final_state = medical_workflow_engine.run(initial_state)
    
    # Save Chat Record
    chat_log = ChatHistory(
        session_id=session_id,
        user_message=request.query,
        agent_response=final_state["validated_medical_summary"],
        citations=final_state["citations"]
    )
    db.add(chat_log)
    db.commit()
    
    return {
        "session_id": session_id,
        "patient_id": request.patient_id,
        "ocr_results": final_state.get("extracted_medical_info", {}),
        "densenet_findings": final_state.get("densenet_findings", {}),
        "retrieved_context": final_state.get("retrieved_chunks", []),
        "medical_summary": final_state.get("validated_medical_summary", ""),
        "diagnosis_support": final_state.get("validated_diagnosis_support", ""),
        "recommendations": final_state.get("validated_recommendations", []),
        "citations": final_state.get("citations", []),
        "validation_status": "PASSED" if final_state.get("is_validated") else "FAILED"
    }
