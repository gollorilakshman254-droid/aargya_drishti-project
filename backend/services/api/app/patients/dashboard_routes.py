from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.database.models import (
    Patient,
    PatientConsent,
    PatientScreening,
    PatientVisit,
    PatientDiagnosis,
    PatientPrescription,
    PatientLabTest,
    PatientLabResult,
    PatientReferral,
    PatientAppointment,
    PatientFollowUp
)

from backend.services.api.app.auth.dependencies import require_permission
from backend.services.api.app.core.audit import record_audit_event

router = APIRouter(
    prefix="/dashboard",
    tags=["Patient Dashboard"]
)


@router.get("/patient/{patient_id}")
def get_patient_dashboard(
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

    consents = db.query(PatientConsent).filter(
        PatientConsent.patient_id == patient_id
    ).all()

    screenings = db.query(PatientScreening).filter(
        PatientScreening.patient_id == patient_id
    ).all()

    visits = db.query(PatientVisit).filter(
        PatientVisit.patient_id == patient_id
    ).all()

    diagnoses = db.query(PatientDiagnosis).filter(
        PatientDiagnosis.patient_id == patient_id
    ).all()

    prescriptions = db.query(PatientPrescription).filter(
        PatientPrescription.patient_id == patient_id
    ).all()

    lab_tests = db.query(PatientLabTest).filter(
        PatientLabTest.patient_id == patient_id
    ).all()

    lab_results = (
        db.query(PatientLabResult)
        .join(
            PatientLabTest,
            PatientLabResult.lab_test_id == PatientLabTest.id
        )
        .filter(PatientLabTest.patient_id == patient_id)
        .all()
    )

    referrals = db.query(PatientReferral).filter(
        PatientReferral.patient_id == patient_id
    ).all()

    appointments = db.query(PatientAppointment).filter(
        PatientAppointment.patient_id == patient_id
    ).all()

    follow_ups = db.query(PatientFollowUp).filter(
        PatientFollowUp.patient_id == patient_id
    ).all()

    record_audit_event(
        db=db,
        actor_id=int(current_user["user_id"]),
        actor_role=current_user["role"],
        event="PATIENT_DASHBOARD_VIEWED",
        resource_type="patient",
        resource_id=str(patient_id)
    )

    return {
        "patient": patient,
        "consents": consents,
        "screenings": screenings,
        "visits": visits,
        "diagnoses": diagnoses,
        "prescriptions": prescriptions,
        "lab_tests": lab_tests,
        "lab_results": lab_results,
        "referrals": referrals,
        "appointments": appointments,
        "follow_ups": follow_ups
    }