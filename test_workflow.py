import sys
import os

sys.path.append(os.getcwd())

from backend.app.agents.workflow import medical_workflow_engine

def test_multi_agent_system():
    print("==================================================")
    print("Testing HealthAssist-AI Multi-Agent Engine...")
    print("==================================================")
    
    test_state = {
        "session_id": "test_session_001",
        "patient_id": "P-1001",
        "user_query": "Provide diagnostic evaluation for fever and infiltration on X-ray.",
        "raw_document_text": "CLINICAL HISTORY: 58-year-old male with persistent fever, productive cough, and dyspnea.\nFINDINGS: Bilateral lower lobe opacity.\nIMPRESSION: Suspected pneumonia.",
        "image_bytes": b"mock_xray_bytes",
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
    
    final_output = medical_workflow_engine.run(test_state)
    
    print("\n[SUCCESS] LangGraph Multi-Agent Workflow Executed Successfully!")
    print(f"Patient ID: {final_output['patient_id']}")
    print(f"Validation Status: {'VALIDATED' if final_output['is_validated'] else 'UNVALIDATED'}")
    print(f"DenseNet121 Findings: {final_output['densenet_findings']['abnormalities_detected']}")
    print(f"Retrieved RAG Context Count: {len(final_output['retrieved_chunks'])}")
    print(f"Citations Count: {len(final_output['citations'])}")
    print("\n--- Validated Summary Preview ---")
    print(final_output['validated_medical_summary'][:300])
    print("==================================================")

if __name__ == "__main__":
    test_multi_agent_system()
