
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.database.models import Patient, PatientConsent
from backend.database.schemas import PatientConsentCreate

from backend.services.api.app.auth.dependencies import require_permission
from backend.services.api.app.core.audit import record_audit_event


router = APIRouter(
    prefix="/consents",
    tags=["Patient Consent"]
)


@router.post("/", status_code=201)
def record_patient_consent(
    consent_data: PatientConsentCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(
        require_permission("record_consent")
    )
):
    patient = db.query(Patient).filter(
        Patient.id == consent_data.patient_id
    ).first()

    if patient is None:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    if consent_data.consent_type not in [
        "examination",
        "imaging",
        "teleconsultation",
        "data_processing"
    ]:
        raise HTTPException(
            status_code=400,
            detail="Invalid consent type"
        )

    new_consent = PatientConsent(
        patient_id=consent_data.patient_id,
        consent_type=consent_data.consent_type,
        is_granted=consent_data.is_granted,
        recorded_by=int(current_user["user_id"])
    )

    db.add(new_consent)
    db.commit()
    db.refresh(new_consent)

    record_audit_event(
        db=db,
        actor_id=int(current_user["user_id"]),
        actor_role=current_user["role"],
        event="PATIENT_CONSENT_RECORDED",
        resource_type="patient",
        resource_id=str(patient.id),
        metadata={
            "consent_type": consent_data.consent_type,
            "is_granted": consent_data.is_granted
        }
    )

    return {
        "message": "Patient consent recorded successfully",
        "consent_id": new_consent.id,
        "patient_id": new_consent.patient_id,
        "consent_type": new_consent.consent_type,
        "is_granted": new_consent.is_granted
    }

@router.get("/{patient_id}")
def get_patient_consents(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(
        require_permission("record_consent")
    )
):
    patient = db.query(Patient).filter(
        Patient.id == patient_id
    ).first()

    if patient is None:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    consents = db.query(PatientConsent).filter(
        PatientConsent.patient_id == patient_id
    ).all()

    return consents

