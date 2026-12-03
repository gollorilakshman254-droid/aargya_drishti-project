from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.database.models import Patient, PatientDiagnosis
from backend.database.schemas import (
    PatientDiagnosisCreate,
    PatientDiagnosisResponse
)
from backend.services.api.app.auth.dependencies import require_permission
from backend.services.api.app.core.audit import record_audit_event

router = APIRouter(
    prefix="/diagnoses",
    tags=["Patient Diagnosis"]
)


@router.post(
    "/",
    response_model=PatientDiagnosisResponse,
    status_code=201
)
def create_diagnosis(
    diagnosis_data: PatientDiagnosisCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_permission("enter_diagnosis"))
):
    patient = db.query(Patient).filter(
        Patient.id == diagnosis_data.patient_id
    ).first()

    if not patient:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    new_diagnosis = PatientDiagnosis(
        patient_id=diagnosis_data.patient_id,
        diagnosis_name=diagnosis_data.diagnosis_name,
        diagnosis_description=diagnosis_data.diagnosis_description,
        diagnosed_by=int(current_user["user_id"])
    )

    db.add(new_diagnosis)
    db.commit()
    db.refresh(new_diagnosis)

    record_audit_event(
        db=db,
        actor_id=int(current_user["user_id"]),
        actor_role=current_user["role"],
        event="PATIENT_DIAGNOSIS_RECORDED",
        resource_type="patient_diagnosis",
        resource_id=str(new_diagnosis.id)
    )

    return new_diagnosis


@router.get("/{patient_id}")
def get_patient_diagnoses(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_permission("enter_diagnosis"))
):
    patient = db.query(Patient).filter(
        Patient.id == patient_id
    ).first()

    if not patient:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    return db.query(PatientDiagnosis).filter(
        PatientDiagnosis.patient_id == patient_id
    ).all()