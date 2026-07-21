from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.app.database import get_db, PatientHistory
from backend.app.models.schemas import PatientRecordCreate

router = APIRouter(prefix="/api/patients", tags=["Patient Records API"])

@router.get("/")
def list_patients(db: Session = Depends(get_db)):
    patients = db.query(PatientHistory).all()
    if not patients:
        # Seed default sample records
        sample = [
            PatientHistory(patient_id="P-1001", patient_name="John Doe", age=58, gender="Male", medical_condition="Hypertension & Chronic Cough", diagnosis_summary="Suspected Pneumonia"),
            PatientHistory(patient_id="P-1002", patient_name="Jane Smith", age=45, gender="Female", medical_condition="Type 2 Diabetes", diagnosis_summary="Routine Glycemic Check"),
            PatientHistory(patient_id="P-1003", patient_name="Robert Johnson", age=67, gender="Male", medical_condition="Dyspnea & Chest Pain", diagnosis_summary="Cardiomegaly & Infiltration")
        ]
        db.add_all(sample)
        db.commit()
        patients = db.query(PatientHistory).all()
    return patients

@router.post("/")
def create_patient_record(record: PatientRecordCreate, db: Session = Depends(get_db)):
    new_patient = PatientHistory(
        patient_id=record.patient_id,
        patient_name=record.patient_name,
        age=record.age,
        gender=record.gender,
        medical_condition=record.medical_condition,
        diagnosis_summary=record.diagnosis_summary
    )
    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)
    return new_patient
