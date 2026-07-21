from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.app.config import settings
from backend.app.database import init_db
from backend.app.routers import (
    auth, upload, ocr, medical_image, chat, rag, analytics, patient_records
)

# Initialize database tables
init_db()

app = FastAPI(
    title="HealthAssist-AI Backend API",
    description="Multi-Agent Medical Document Intelligence Platform powered by LangGraph, DenseNet121, FastAPI, and Google Gemini.",
    version=settings.VERSION
)

# Enable CORS for Streamlit Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Service Routers
app.include_router(auth.router)
app.include_router(upload.router)
app.include_router(ocr.router)
app.include_router(medical_image.router)
app.include_router(chat.router)
app.include_router(rag.router)
app.include_router(analytics.router)
app.include_router(patient_records.router)

@app.get("/")
def root():
    return {
        "platform": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "status": "Online",
        "docs_url": "/docs",
        "gemini_engine": "Configured",
        "langgraph_multi_agent": "Operational"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.app.main:app", host="0.0.0.0", port=8000, reload=True)
