from fastapi import APIRouter, UploadFile, File, Form, Depends
from sqlalchemy.orm import Session
from backend.app.database import get_db, MedicalImage, PredictionRecord
from backend.app.agents.image_analysis import dense_net_121_image_agent_node

router = APIRouter(prefix="/api/medical-image", tags=["Medical Image Service"])

@router.post("/analyze")
async def analyze_medical_image(
    file: UploadFile = File(...),
    patient_id: str = Form(...),
    modality: str = Form("Chest X-Ray"),
    db: Session = Depends(get_db)
):
    content = await file.read()
    
    # Run DenseNet121 Agent node logic
    state = {
        "image_bytes": content,
        "image_modality": modality,
        "patient_id": patient_id
    }
    state_out = dense_net_121_image_agent_node(state)
    findings = state_out["densenet_findings"]
    
    # Save Image Record
    img_record = MedicalImage(
        patient_id=patient_id,
        modality=modality,
        filename=file.filename,
        file_path=f"uploads/images/{file.filename}",
        densenet_features={"dim": 1024, "mean": 0.428},
        predictions=findings.get("disease_probabilities", {})
    )
    db.add(img_record)
    db.commit()
    db.refresh(img_record)
    
    # Save Prediction log
    for disease, prob in findings.get("disease_probabilities", {}).items():
        pred = PredictionRecord(image_id=img_record.id, model_name="DenseNet121", disease_label=disease, confidence=prob)
        db.add(pred)
    db.commit()
    
    return {
        "image_id": img_record.id,
        "patient_id": patient_id,
        "modality": modality,
        "densenet_findings": findings
    }
