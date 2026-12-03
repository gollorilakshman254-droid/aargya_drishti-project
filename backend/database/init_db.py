
from backend.database.connection import Base, engine
from backend.database.models import (
    User,
    AuditEvent,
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



def create_tables():
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


if __name__ == "__main__":
    create_tables()
