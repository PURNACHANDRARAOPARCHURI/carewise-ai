from typing import TypedDict, List, Dict, Any, Optional

class MedicalAgentState(TypedDict):
    session_id: str
    patient_id: str
    user_query: str
    
    # Input payloads
    raw_document_text: Optional[str]
    image_bytes: Optional[bytes]
    image_modality: Optional[str] # X-Ray, CT, MRI
    
    # Document Analysis Agent Outputs
    parsed_sections: Dict[str, str]
    extracted_medical_info: Dict[str, Any]
    
    # Retriever Agent Outputs
    retrieved_chunks: List[str]
    relevance_scores: List[float]
    
    # Medical Image Analysis Agent (DenseNet121) Outputs
    densenet_findings: Dict[str, Any]
    detected_abnormalities: List[str]
    disease_probabilities: Dict[str, float]
    
    # Medical Reasoning Agent Outputs (Gemini)
    medical_reasoning_draft: str
    preliminary_diagnosis: str
    clinical_recommendations: List[str]
    
    # Response Validation Agent Outputs
    validated_medical_summary: str
    validated_diagnosis_support: str
    validated_recommendations: List[str]
    citations: List[str]
    is_validated: bool
    validation_notes: str
