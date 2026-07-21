import logging
from backend.app.agents.state import MedicalAgentState

logger = logging.getLogger("coordinator_agent")

def coordinator_agent_node(state: MedicalAgentState) -> MedicalAgentState:
    """
    Coordinator Agent Node:
    - Inspects incoming patient request state.
    - Routes task execution to parallel agents (Document Analysis, Retriever, DenseNet121 Image Analysis).
    - Initializes missing state fields.
    """
    logger.info(f"[Coordinator Agent] Orchestrating session {state.get('session_id')} for patient {state.get('patient_id')}")
    
    if "parsed_sections" not in state or state["parsed_sections"] is None:
        state["parsed_sections"] = {}
    if "retrieved_chunks" not in state or state["retrieved_chunks"] is None:
        state["retrieved_chunks"] = []
    if "densenet_findings" not in state or state["densenet_findings"] is None:
        state["densenet_findings"] = {}
        
    return state
