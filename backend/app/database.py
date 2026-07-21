import datetime
from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, Float, ForeignKey, JSON, Boolean
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from backend.app.config import settings

engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(30), default="doctor") # doctor, patient, admin, healthcare_professional
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class MedicalReport(Base):
    __tablename__ = "medical_reports"
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(String(50), index=True)
    title = Column(String(255))
    filename = Column(String(255))
    file_path = Column(String(500))
    extracted_text = Column(Text)
    sections = Column(JSON)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class MedicalImage(Base):
    __tablename__ = "medical_images"
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(String(50), index=True)
    modality = Column(String(50)) # X-Ray, CT, MRI
    filename = Column(String(255))
    file_path = Column(String(500))
    densenet_features = Column(JSON)
    predictions = Column(JSON)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class EmbeddingRecord(Base):
    __tablename__ = "embeddings"
    id = Column(Integer, primary_key=True, index=True)
    doc_id = Column(Integer, index=True)
    chunk_text = Column(Text)
    vector_data = Column(JSON) # Stores embedding vector floats
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class PatientHistory(Base):
    __tablename__ = "patient_history"
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(String(50), index=True)
    patient_name = Column(String(100))
    age = Column(Integer)
    gender = Column(String(20))
    medical_condition = Column(Text)
    diagnosis_summary = Column(Text)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow)

class ChatHistory(Base):
    __tablename__ = "chat_history"
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String(100), index=True)
    user_message = Column(Text)
    agent_response = Column(Text)
    citations = Column(JSON)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class AnalyticsLog(Base):
    __tablename__ = "analytics"
    id = Column(Integer, primary_key=True, index=True)
    event_name = Column(String(100))
    latency_ms = Column(Float)
    details = Column(JSON)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class UploadLog(Base):
    __tablename__ = "upload_logs"
    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String(255))
    file_type = Column(String(50))
    file_size_bytes = Column(Integer)
    status = Column(String(50))
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class PredictionRecord(Base):
    __tablename__ = "predictions"
    id = Column(Integer, primary_key=True, index=True)
    image_id = Column(Integer, ForeignKey("medical_images.id"))
    model_name = Column(String(100), default="DenseNet121")
    disease_label = Column(String(100))
    confidence = Column(Float)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

def init_db():
    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
