from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.database.models import Patient, PatientVisit
from backend.database.schemas import (
    PatientVisitCreate,
    PatientVisitResponse
)

from backend.services.api.app.auth.dependencies import require_permission
from backend.services.api.app.core.audit import record_audit_event


router = APIRouter(
    prefix="/visits",
    tags=["Patient Visits"]
)


@router.post(
    "/",
    response_model=PatientVisitResponse,
    status_code=201
)
def create_patient_visit(
    visit_data: PatientVisitCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(
        require_permission("screening_intake")
    )
):
    patient = db.query(Patient).filter(
        Patient.id == visit_data.patient_id
    ).first()

    if patient is None:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    new_visit = PatientVisit(
        patient_id=visit_data.patient_id,
        visit_type=visit_data.visit_type,
        facility_name=visit_data.facility_name,
        notes=visit_data.notes,
        recorded_by=int(current_user["user_id"])
    )

    db.add(new_visit)
    db.commit()
    db.refresh(new_visit)

    record_audit_event(
        db=db,
        actor_id=int(current_user["user_id"]),
        actor_role=current_user["role"],
        event="PATIENT_VISIT_RECORDED",
        resource_type="patient",
        resource_id=str(patient.id),
        metadata={"visit_id": new_visit.id}
    )

    return new_visit
@router.get(
    "/{patient_id}",
    response_model=list[PatientVisitResponse]
)
def get_patient_visits(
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

    visits = db.query(PatientVisit).filter(
        PatientVisit.patient_id == patient_id
    ).all()

    return visits