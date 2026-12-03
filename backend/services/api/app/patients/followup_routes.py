from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.database.models import Patient, PatientFollowUp
from backend.database.schemas import (
    PatientFollowUpCreate,
    PatientFollowUpResponse
)
from backend.services.api.app.auth.dependencies import require_permission
from backend.services.api.app.core.audit import record_audit_event

router = APIRouter(
    prefix="/follow-ups",
    tags=["Patient Follow-ups"]
)


@router.post(
    "/",
    response_model=PatientFollowUpResponse,
    status_code=201
)
def create_follow_up(
    follow_up_data: PatientFollowUpCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_permission("manage_navigation_tasks"))
):
    patient = db.query(Patient).filter(
        Patient.id == follow_up_data.patient_id
    ).first()

    if not patient:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    new_follow_up = PatientFollowUp(
        patient_id=follow_up_data.patient_id,
        follow_up_date=follow_up_data.follow_up_date,
        follow_up_notes=follow_up_data.follow_up_notes,
        created_by=int(current_user["user_id"])
    )

    db.add(new_follow_up)
    db.commit()
    db.refresh(new_follow_up)

    record_audit_event(
        db=db,
        actor_id=int(current_user["user_id"]),
        actor_role=current_user["role"],
        event="PATIENT_FOLLOW_UP_CREATED",
        resource_type="patient_follow_up",
        resource_id=str(new_follow_up.id)
    )

    return new_follow_up


@router.get(
    "/{patient_id}",
    response_model=list[PatientFollowUpResponse]
)
def get_patient_follow_ups(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_permission("view_followup_status"))
):
    patient = db.query(Patient).filter(
        Patient.id == patient_id
    ).first()

    if not patient:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    return db.query(PatientFollowUp).filter(
        PatientFollowUp.patient_id == patient_id
    ).all()