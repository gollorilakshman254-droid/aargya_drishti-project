
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.database.models import Patient, PatientScreening
from backend.database.schemas import PatientScreeningCreate

from backend.services.api.app.auth.dependencies import require_permission
from backend.services.api.app.core.audit import record_audit_event
from backend.database.schemas import PatientScreeningResponse
from backend.database.schemas import PatientScreeningResponse
router = APIRouter(
    prefix="/screenings",
    tags=["Patient Screening"]
)


@router.post(
    "/",
    response_model=dict,
    status_code=201
)
def create_screening(
    screening_data: PatientScreeningCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(
        require_permission("screening_intake")
    )
):
    patient = db.query(Patient).filter(
        Patient.id == screening_data.patient_id
    ).first()

    if patient is None:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    new_screening = PatientScreening(
        patient_id=screening_data.patient_id,
        screening_type=screening_data.screening_type,
        symptoms=screening_data.symptoms,
        blood_pressure=screening_data.blood_pressure,
        temperature=screening_data.temperature,
        recorded_by=int(current_user["user_id"])
    )

    db.add(new_screening)
    db.commit()
    db.refresh(new_screening)

    record_audit_event(
        db=db,
        actor_id=int(current_user["user_id"]),
        actor_role=current_user["role"],
        event="PATIENT_SCREENING_RECORDED",
        resource_type="patient",
        resource_id=str(patient.id),
        metadata={
            "screening_id": new_screening.id,
            "screening_type": new_screening.screening_type
        }
    )

    return {
        "message": "Patient screening recorded successfully",
        "screening_id": new_screening.id,
        "patient_id": new_screening.patient_id,
        "screening_type": new_screening.screening_type
    }
@router.get(
    "/{patient_id}",
    response_model=list[PatientScreeningResponse]
)
def get_patient_screenings(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(
        require_permission("view_screening")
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

    screenings = db.query(PatientScreening).filter(
        PatientScreening.patient_id == patient_id
    ).all()

    return screenings
