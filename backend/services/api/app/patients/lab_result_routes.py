from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.database.models import PatientLabTest, PatientLabResult
from backend.database.schemas import (
    PatientLabResultCreate,
    PatientLabResultResponse
)
from backend.services.api.app.auth.dependencies import require_permission
from backend.services.api.app.core.audit import record_audit_event

router = APIRouter(
    prefix="/lab-results",
    tags=["Patient Lab Results"]
)


@router.post("/", response_model=PatientLabResultResponse, status_code=201)
def create_lab_result(
    result_data: PatientLabResultCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_permission("view_pathology"))
):
    lab_test = db.query(PatientLabTest).filter(
        PatientLabTest.id == result_data.lab_test_id
    ).first()

    if not lab_test:
        raise HTTPException(status_code=404, detail="Lab test not found")

    new_result = PatientLabResult(
        lab_test_id=result_data.lab_test_id,
        result_value=result_data.result_value,
        result_notes=result_data.result_notes,
        recorded_by=int(current_user["user_id"])
    )

    db.add(new_result)
    db.commit()
    db.refresh(new_result)

    record_audit_event(
        db=db,
        actor_id=int(current_user["user_id"]),
        actor_role=current_user["role"],
        event="PATIENT_LAB_RESULT_RECORDED",
        resource_type="patient_lab_result",
        resource_id=str(new_result.id)
    )

    return new_result


@router.get("/{lab_test_id}", response_model=list[PatientLabResultResponse])
def get_lab_results(
    lab_test_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_permission("view_pathology"))
):
    lab_test = db.query(PatientLabTest).filter(
        PatientLabTest.id == lab_test_id
    ).first()

    if not lab_test:
        raise HTTPException(status_code=404, detail="Lab test not found")

    return db.query(PatientLabResult).filter(
        PatientLabResult.lab_test_id == lab_test_id
    ).all()