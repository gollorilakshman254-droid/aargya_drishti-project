from backend.services.api.app.core.roles import UserRole


ROLE_PERMISSIONS = {
    UserRole.HEALTH_WORKER: [
        "register_patient",
        "record_consent",
        "screening_intake",
        "upload_image",
        "run_ai_analysis",
    ],

    UserRole.MEDICAL_OFFICER: [
        "view_cases",
        "view_screening",
        "clinical_review",
        "sign_review",
        "create_referral",
        "book_appointment",
        "enter_diagnosis",
    ],

    UserRole.SPECIALIST: [
        "view_referred_cases",
        "consultation_notes",
        "create_referral",
        "confirm_appointment",
        "order_investigation",
        "view_pathology",
        "enter_diagnosis",
    ],

    UserRole.NAVIGATOR: [
        "book_appointment",
        "manage_navigation_tasks",
        "view_followup_status",
        "view_investigation_status",
    ],

    UserRole.DISTRICT_ADMIN: [
    "view_aggregate_dashboard",
    "view_system_audit",
    "manage_users"
    ],
}


def has_permission(role: UserRole, permission: str) -> bool:
    return permission in ROLE_PERMISSIONS.get(role, [])
