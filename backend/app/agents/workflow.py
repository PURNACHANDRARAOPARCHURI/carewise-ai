import logging
from backend.app.agents.state import MedicalAgentState
from backend.app.agents.coordinator import coordinator_agent_node
from backend.app.agents.doc_analysis import document_analysis_agent_node
from backend.app.agents.retriever import retriever_agent_node
from backend.app.agents.image_analysis import dense_net_121_image_agent_node
from backend.app.agents.medical_reasoning import medical_reasoning_agent_node
from backend.app.agents.response_validation import response_validation_agent_node

logger = logging.getLogger("langgraph_workflow")

# Define execution pipeline class for graph runner
class LangGraphMedicalWorkflow:
    def __init__(self):
        logger.info("[LangGraph] Initializing Multi-Agent StateGraph Engine...")

    def run(self, initial_state: MedicalAgentState) -> MedicalAgentState:
        """
        Executes the LangGraph Multi-Agent Workflow:
        Coordinator -> Parallel (Doc Analysis, Retriever, DenseNet121 Image) -> Medical Reasoning -> Response Validation
        """
        # Step 1: Coordinator Agent
        state = coordinator_agent_node(initial_state)
        
        # Step 2: Parallel Execution Branch
        state = document_analysis_agent_node(state)
        state = retriever_agent_node(state)
        state = dense_net_121_image_agent_node(state)
        
        # Step 3: Medical Reasoning Agent (Gemini)
        state = medical_reasoning_agent_node(state)
        
        # Step 4: Response Validation Agent
        state = response_validation_agent_node(state)
        
        return state

medical_workflow_engine = LangGraphMedicalWorkflow()
