from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.database.models import Patient, PatientLabTest
from backend.database.schemas import (
    PatientLabTestCreate,
    PatientLabTestResponse
)
from backend.services.api.app.auth.dependencies import require_permission
from backend.services.api.app.core.audit import record_audit_event

router = APIRouter(
    prefix="/lab-tests",
    tags=["Patient Lab Tests"]
)


@router.post("/", response_model=PatientLabTestResponse, status_code=201)
def create_lab_test(
    test_data: PatientLabTestCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_permission("order_investigation"))
):
    patient = db.query(Patient).filter(
        Patient.id == test_data.patient_id
    ).first()

    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    new_test = PatientLabTest(
        patient_id=test_data.patient_id,
        test_name=test_data.test_name,
        test_description=test_data.test_description,
        ordered_by=int(current_user["user_id"])
    )

    db.add(new_test)
    db.commit()
    db.refresh(new_test)

    record_audit_event(
        db=db,
        actor_id=int(current_user["user_id"]),
        actor_role=current_user["role"],
        event="PATIENT_LAB_TEST_RECORDED",
        resource_type="patient_lab_test",
        resource_id=str(new_test.id)
    )

    return new_test


@router.get("/{patient_id}", response_model=list[PatientLabTestResponse])
def get_patient_lab_tests(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_permission("order_investigation"))
):
    patient = db.query(Patient).filter(
        Patient.id == patient_id
    ).first()

    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    return db.query(PatientLabTest).filter(
        PatientLabTest.patient_id == patient_id
    ).all()