
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware

from backend.services.api.app.auth.routes import router as auth_router
from backend.services.api.app.auth.dependencies import get_current_user
from backend.services.api.app.auth.dependencies import require_permission
from sqlalchemy.orm import Session
from backend.database.connection import get_db
from backend.services.api.app.core.audit import record_audit_event
from backend.services.api.app.patients.routes import router as patient_router
from backend.services.api.app.patients.consent_routes import router as consent_router
from backend.services.api.app.patients.screening_routes import router as screening_router
from backend.services.api.app.patients.visit_routes import router as visit_router
from backend.services.api.app.patients.diagnosis_routes import router as diagnosis_router
from backend.services.api.app.patients.prescription_routes import router as prescription_router
from backend.services.api.app.patients.lab_test_routes import router as lab_test_router
from backend.services.api.app.patients.lab_result_routes import router as lab_result_router
from backend.services.api.app.patients.referral_routes import router as referral_router
from backend.services.api.app.patients.appointment_routes import router as appointment_router
from backend.services.api.app.patients.followup_routes import router as followup_router
from backend.services.api.app.patients.dashboard_routes import router as dashboard_router
from backend.services.api.app.core.audit_routes import router as audit_router
from backend.services.api.app.users.routes import router as users_router



app = FastAPI(
    title="Aarogya Drishti API",
    description="Digital healthcare support for tribal communities",
    version="1.0.0"
)



app.include_router(auth_router)
app.include_router(patient_router)
app.include_router(consent_router)
app.include_router(screening_router)
app.include_router(visit_router)
app.include_router(diagnosis_router)
app.include_router(prescription_router)
app.include_router(lab_test_router)
app.include_router(lab_result_router)
app.include_router(referral_router)
app.include_router(appointment_router)
app.include_router(followup_router)
app.include_router(dashboard_router)
app.include_router(audit_router)
app.include_router(users_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.get("/")
def home():
    return {
        "message": "Welcome to Aarogya Drishti API",
        "status": "Running successfully"
    }


@app.get("/health")
def health_check():
    return {"status": "Healthy"}


# Protected API
@app.get("/auth/me")
def get_my_profile(
    current_user: dict = Depends(get_current_user)
):
    return {
        "message": "Authentication successful",
        "user_id": current_user["user_id"],
        "role": current_user["role"]
    }

@app.get("/protected/health-worker")
def health_worker_access(
    current_user: dict = Depends(
        require_permission("register_patient")
    )
):
    return {
        "message": "Health Worker permission granted",
        "user_id": current_user["user_id"],
        "role": current_user["role"],
        "permission": "register_patient"
    }

@app.post("/audit/test")
def test_audit(
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    record_audit_event(
        db=db,
        actor_id=int(current_user["user_id"]),
        actor_role=current_user["role"],
        event="AUDIT_TEST",
        resource_type="system",
        resource_id="test-001",
        metadata={"message": "Audit test successful"}
    )

    return {
        "message": "Audit event saved successfully"
    }


