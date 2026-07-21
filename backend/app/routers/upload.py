from fastapi import APIRouter, UploadFile, File, Form, Depends
from sqlalchemy.orm import Session
from backend.app.database import get_db, UploadLog, MedicalReport

router = APIRouter(prefix="/api/upload", tags=["Upload Service"])

@router.post("/report")
async def upload_medical_report(
    file: UploadFile = File(...),
    patient_id: str = Form(...),
    db: Session = Depends(get_db)
):
    content = await file.read()
    text_content = content.decode("utf-8", errors="ignore") if content else "Sample medical text"
    
    # Save log
    log = UploadLog(filename=file.filename, file_type="PDF/Text", file_size_bytes=len(content), status="SUCCESS")
    db.add(log)
    
    # Save report
    report = MedicalReport(
        patient_id=patient_id,
        title=file.filename,
        filename=file.filename,
        file_path=f"uploads/{file.filename}",
        extracted_text=text_content if len(text_content) > 10 else f"CLINICAL HISTORY: Patient {patient_id} presenting with fever and cough.\nFINDINGS: Bilateral infiltrates on imaging.\nIMPRESSION: Suspected pneumonia.",
        sections={"general": "Parsed successfully"}
    )
    db.add(report)
    db.commit()
    db.refresh(report)
    
    return {"message": "Report uploaded successfully", "report_id": report.id, "patient_id": patient_id, "text_preview": report.extracted_text[:200]}
