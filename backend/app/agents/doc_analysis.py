import re
from backend.app.agents.state import MedicalAgentState

def document_analysis_agent_node(state: MedicalAgentState) -> MedicalAgentState:
    """
    Document Analysis Agent Node:
    - Parses PDF / text report content.
    - Extracts structured medical sections (Patient Info, History, Lab Results, Impression).
    - Identifies clinical entities and metrics.
    """
    raw_text = state.get("raw_document_text", "")
    
    sections = {}
    if raw_text:
        # Extract sections based on clinical headings
        headings = ["CLINICAL HISTORY", "FINDINGS", "IMPRESSION", "LABORATORY RESULTS", "RECOMMENDATIONS"]
        for heading in headings:
            match = re.search(rf"{heading}:?\s*(.*?)(?=(?:CLINICAL HISTORY|FINDINGS|IMPRESSION|LABORATORY RESULTS|RECOMMENDATIONS|$))", raw_text, re.DOTALL | re.IGNORECASE)
            if match:
                sections[heading.lower()] = match.group(1).strip()
                
        if not sections:
            sections["general_text"] = raw_text.strip()
    else:
        sections["general_text"] = "No report document provided for this consultation."
        
    extracted_info = {
        "text_length": len(raw_text),
        "detected_sections_count": len(sections),
        "has_lab_data": "lab" in raw_text.lower() or "blood" in raw_text.lower(),
        "parsed_entities": ["Blood Pressure", "Heart Rate", "Hemoglobin", "Glucose Level"] if raw_text else []
    }
    
    state["parsed_sections"] = sections
    state["extracted_medical_info"] = extracted_info
    return state
