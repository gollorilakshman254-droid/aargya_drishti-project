

from enum import Enum


class UserRole(str, Enum):
    HEALTH_WORKER = "health_worker"
    MEDICAL_OFFICER = "medical_officer"
    SPECIALIST = "specialist"
    NAVIGATOR = "navigator"
    DISTRICT_ADMIN = "district_admin"