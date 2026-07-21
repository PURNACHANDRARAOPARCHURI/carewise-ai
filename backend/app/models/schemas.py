from pydantic import BaseModel, EmailStr
from typing import List, Optional, Dict, Any
from datetime import datetime

# Auth Schemas
class UserRegister(BaseModel):
    username: str
    email: str
    password: str
    role: Optional[str] = "doctor"

class UserLogin(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    username: str
    role: str

# Multi-Agent State & Execution Schemas
class AnalysisRequest(BaseModel):
    patient_id: str
    report_text: Optional[str] = None
    image_base64: Optional[str] = None
    query: Optional[str] = "Provide comprehensive diagnostic assessment and medical summary."

class AgentOutputResponse(BaseModel):
    session_id: str
    patient_id: str
    ocr_results: Dict[str, Any]
    densenet_findings: Dict[str, Any]
    retrieved_context: List[str]
    medical_summary: str
    diagnosis_support: str
    recommendations: List[str]
    citations: List[str]
    validation_status: str

# Patient Record Schema
class PatientRecordCreate(BaseModel):
    patient_id: str
    patient_name: str
    age: int
    gender: str
    medical_condition: str
    diagnosis_summary: str

class AnalyticsMetric(BaseModel):
    total_reports_processed: int
    total_images_analyzed: int
    average_agent_latency_ms: float
    system_health: str
