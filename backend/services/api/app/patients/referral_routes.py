from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.database.models import Patient, PatientReferral
from backend.database.schemas import (
    PatientReferralCreate,
    PatientReferralResponse
)
from backend.services.api.app.auth.dependencies import require_permission
from backend.services.api.app.core.audit import record_audit_event

router = APIRouter(
    prefix="/referrals",
    tags=["Patient Referrals"]
)


@router.post(
    "/",
    response_model=PatientReferralResponse,
    status_code=201
)
def create_referral(
    referral_data: PatientReferralCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_permission("create_referral"))
):
    patient = db.query(Patient).filter(
        Patient.id == referral_data.patient_id
    ).first()

    if not patient:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    new_referral = PatientReferral(
        patient_id=referral_data.patient_id,
        referred_to=referral_data.referred_to,
        referral_reason=referral_data.referral_reason,
        referred_by=int(current_user["user_id"])
    )

    db.add(new_referral)
    db.commit()
    db.refresh(new_referral)

    record_audit_event(
        db=db,
        actor_id=int(current_user["user_id"]),
        actor_role=current_user["role"],
        event="PATIENT_REFERRAL_CREATED",
        resource_type="patient_referral",
        resource_id=str(new_referral.id)
    )

    return new_referral


@router.get(
    "/{patient_id}",
    response_model=list[PatientReferralResponse]
)
def get_patient_referrals(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_permission("view_cases"))
):
    patient = db.query(Patient).filter(
        Patient.id == patient_id
    ).first()

    if not patient:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    return db.query(PatientReferral).filter(
        PatientReferral.patient_id == patient_id
    ).all()