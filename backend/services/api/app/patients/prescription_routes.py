from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.database.models import Patient, PatientPrescription
from backend.database.schemas import (
    PatientPrescriptionCreate,
    PatientPrescriptionResponse
)
from backend.services.api.app.auth.dependencies import require_permission
from backend.services.api.app.core.audit import record_audit_event

router = APIRouter(
    prefix="/prescriptions",
    tags=["Patient Prescriptions"]
)


@router.post("/", response_model=PatientPrescriptionResponse, status_code=201)
def create_prescription(
    prescription_data: PatientPrescriptionCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_permission("enter_diagnosis"))
):
    patient = db.query(Patient).filter(
        Patient.id == prescription_data.patient_id
    ).first()

    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    new_prescription = PatientPrescription(
        patient_id=prescription_data.patient_id,
        medicine_name=prescription_data.medicine_name,
        dosage=prescription_data.dosage,
        frequency=prescription_data.frequency,
        duration=prescription_data.duration,
        prescribed_by=int(current_user["user_id"])
    )

    db.add(new_prescription)
    db.commit()
    db.refresh(new_prescription)

    record_audit_event(
        db=db,
        actor_id=int(current_user["user_id"]),
        actor_role=current_user["role"],
        event="PATIENT_PRESCRIPTION_RECORDED",
        resource_type="patient_prescription",
        resource_id=str(new_prescription.id)
    )

    return new_prescription


@router.get("/{patient_id}")
def get_patient_prescriptions(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_permission("enter_diagnosis"))
):
    patient = db.query(Patient).filter(
        Patient.id == patient_id
    ).first()

    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    return db.query(PatientPrescription).filter(
        PatientPrescription.patient_id == patient_id
    ).all()