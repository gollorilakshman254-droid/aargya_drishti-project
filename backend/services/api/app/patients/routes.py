
from uuid import uuid4

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.database.models import Patient
from backend.database.schemas import PatientCreate, PatientResponse

from backend.services.api.app.auth.dependencies import require_permission
from backend.services.api.app.core.audit import record_audit_event
from backend.database.schemas import PatientUpdate

router = APIRouter(
    prefix="/patients",
    tags=["Patients"]
)


@router.post(
    "/",
    response_model=PatientResponse,
    status_code=201
)
def register_patient(
    patient_data: PatientCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(
        require_permission("register_patient")
    )
):
    new_patient = Patient(
        patient_code=f"PT-{uuid4().hex[:8].upper()}",
        name=patient_data.name,
        age=patient_data.age,
        sex=patient_data.sex,
        phone=patient_data.phone,
        village=patient_data.village,
        habitation=patient_data.habitation,
        gram_panchayat=patient_data.gram_panchayat,
        mandal=patient_data.mandal,
        created_by=int(current_user["user_id"])
    )

    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)

    record_audit_event(
        db=db,
        actor_id=int(current_user["user_id"]),
        actor_role=current_user["role"],
        event="PATIENT_REGISTERED",
        resource_type="patient",
        resource_id=str(new_patient.id),
        metadata={"patient_code": new_patient.patient_code}
    )

    return new_patient


@router.get(
    "/",
    response_model=list[PatientResponse]
)
def get_patients(
    db: Session = Depends(get_db),
    current_user: dict = Depends(
        require_permission("register_patient")
    )
):
    patients = db.query(Patient).order_by(Patient.id.desc()).all()

    return patients

@router.get(
    "/{patient_id}",
    response_model=PatientResponse
)
def get_patient_by_id(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(
        require_permission("register_patient")
    )
):
    patient = db.query(Patient).filter(
        Patient.id == patient_id
    ).first()

    if patient is None:
        from fastapi import HTTPException
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    return patient

@router.put("/{patient_id}", response_model=PatientResponse)
def update_patient(
    patient_id: int,
    patient_data: PatientUpdate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(
        require_permission("register_patient")
    )
):
    patient = db.query(Patient).filter(
        Patient.id == patient_id
    ).first()

    if patient is None:
        from fastapi import HTTPException
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    update_data = patient_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(patient, key, value)

    db.commit()
    db.refresh(patient)

    record_audit_event(
        db=db,
        actor_id=int(current_user["user_id"]),
        actor_role=current_user["role"],
        event="PATIENT_UPDATED",
        resource_type="patient",
        resource_id=str(patient.id),
        metadata={"patient_code": patient.patient_code}
    )

    return patient

@router.delete("/{patient_id}")
def delete_patient(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(
        require_permission("register_patient")
    )
):
    patient = db.query(Patient).filter(
        Patient.id == patient_id
    ).first()

    if patient is None:
        from fastapi import HTTPException
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    patient_code = patient.patient_code

    db.delete(patient)
    db.commit()

    record_audit_event(
        db=db,
        actor_id=int(current_user["user_id"]),
        actor_role=current_user["role"],
        event="PATIENT_DELETED",
        resource_type="patient",
        resource_id=str(patient_id),
        metadata={"patient_code": patient_code}
    )

    return {
        "message": "Patient deleted successfully",
        "patient_id": patient_id
    }


