from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.database.models import Patient, PatientAppointment
from backend.database.schemas import (
    PatientAppointmentCreate,
    PatientAppointmentResponse
)
from backend.services.api.app.auth.dependencies import require_permission
from backend.services.api.app.core.audit import record_audit_event

router = APIRouter(
    prefix="/appointments",
    tags=["Patient Appointments"]
)


@router.post(
    "/",
    response_model=PatientAppointmentResponse,
    status_code=201
)
def create_appointment(
    appointment_data: PatientAppointmentCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_permission("book_appointment"))
):
    patient = db.query(Patient).filter(
        Patient.id == appointment_data.patient_id
    ).first()

    if not patient:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    new_appointment = PatientAppointment(
        patient_id=appointment_data.patient_id,
        specialist_name=appointment_data.specialist_name,
        appointment_date=appointment_data.appointment_date,
        appointment_reason=appointment_data.appointment_reason,
        booked_by=int(current_user["user_id"])
    )

    db.add(new_appointment)
    db.commit()
    db.refresh(new_appointment)

    record_audit_event(
        db=db,
        actor_id=int(current_user["user_id"]),
        actor_role=current_user["role"],
        event="PATIENT_APPOINTMENT_BOOKED",
        resource_type="patient_appointment",
        resource_id=str(new_appointment.id)
    )

    return new_appointment


@router.get(
    "/{patient_id}",
    response_model=list[PatientAppointmentResponse]
)
def get_patient_appointments(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_permission("book_appointment"))
):
    patient = db.query(Patient).filter(
        Patient.id == patient_id
    ).first()

    if not patient:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    return db.query(PatientAppointment).filter(
        PatientAppointment.patient_id == patient_id
    ).all()