
from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    func,
    UniqueConstraint
)

from backend.database.connection import Base


class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(
        String(150),
        unique=True,
        nullable=False,
        index=True
    )

    hashed_password = Column(String(255), nullable=False)

    role = Column(String(50), nullable=False)

    is_active = Column(Boolean, default=True, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
from sqlalchemy import JSON, ForeignKey, Index

class AuditEvent(Base):
    __tablename__ = "audit_events"

    id = Column(Integer, primary_key=True, index=True)

    actor_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=True
    )

    actor_role = Column(String(50), nullable=True)

    event_name = Column(
        "event",
        String(100),
        nullable=False
    )

    resource_type = Column(String(100), nullable=True)

    resource_id = Column(String(100), nullable=True)

    event_metadata = Column(
        "metadata",
        JSON,
        nullable=True
    )

    at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        Index(
            "ix_audit_resource_time",
            "resource_type",
            "resource_id",
            "at"
        ),
    )

class Patient(Base):

    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)

    patient_code = Column(String(30), unique=True, nullable=False, index=True)

    name = Column(String(100), nullable=False)

    age = Column(Integer, nullable=False)

    sex = Column(String(20), nullable=False)

    phone = Column(String(15), nullable=True)

    village = Column(String(100), nullable=False)

    habitation = Column(String(100), nullable=True)

    gram_panchayat = Column(String(100), nullable=True)

    mandal = Column(String(100), nullable=False)

    created_by = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

class PatientConsent(Base):
    __tablename__ = "patient_consents"

    id = Column(Integer, primary_key=True, index=True)

    patient_id = Column(
        Integer,
        ForeignKey("patients.id"),
        nullable=False
    )

    consent_type = Column(String(50), nullable=False)

    is_granted = Column(Boolean, nullable=False)

    recorded_by = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    recorded_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

class PatientScreening(Base):
    __tablename__ = "patient_screenings"

    id = Column(Integer, primary_key=True, index=True)

    patient_id = Column(
        Integer,
        ForeignKey("patients.id"),
        nullable=False
    )

    screening_type = Column(
        String(100),
        nullable=False
    )

    symptoms = Column(
        String(500),
        nullable=True
    )

    blood_pressure = Column(
        String(30),
        nullable=True
    )

    temperature = Column(
        String(30),
        nullable=True
    )

    recorded_by = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
class PatientVisit(Base):
    __tablename__ = "patient_visits"

    id = Column(Integer, primary_key=True, index=True)

    patient_id = Column(
        Integer,
        ForeignKey("patients.id"),
        nullable=False
    )

    visit_date = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    visit_type = Column(
        String(100),
        nullable=False
    )

    facility_name = Column(
        String(150),
        nullable=False
    )

    notes = Column(
        String(500),
        nullable=True
    )

    recorded_by = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )
class PatientDiagnosis(Base):
    __tablename__ = "patient_diagnoses"

    id = Column(Integer, primary_key=True, index=True)

    patient_id = Column(
        Integer,
        ForeignKey("patients.id"),
        nullable=False
    )

    diagnosis_name = Column(
        String(200),
        nullable=False
    )

    diagnosis_description = Column(
        String(500),
        nullable=True
    )

    diagnosed_by = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
class PatientPrescription(Base):
    __tablename__ = "patient_prescriptions"

    id = Column(Integer, primary_key=True, index=True)

    patient_id = Column(
        Integer,
        ForeignKey("patients.id"),
        nullable=False
    )

    medicine_name = Column(
        String(200),
        nullable=False
    )

    dosage = Column(
        String(100),
        nullable=False
    )

    frequency = Column(
        String(100),
        nullable=False
    )

    duration = Column(
        String(100),
        nullable=False
    )

    prescribed_by = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
class PatientLabTest(Base):
    __tablename__ = "patient_lab_tests"

    id = Column(Integer, primary_key=True, index=True)

    patient_id = Column(
        Integer,
        ForeignKey("patients.id"),
        nullable=False
    )

    test_name = Column(
        String(200),
        nullable=False
    )

    test_description = Column(
        String(500),
        nullable=True
    )

    ordered_by = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
class PatientLabResult(Base):
    __tablename__ = "patient_lab_results"

    id = Column(Integer, primary_key=True, index=True)

    lab_test_id = Column(
        Integer,
        ForeignKey("patient_lab_tests.id"),
        nullable=False
    )

    result_value = Column(
        String(200),
        nullable=False
    )

    result_notes = Column(
        String(500),
        nullable=True
    )

    recorded_by = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
class PatientReferral(Base):
    __tablename__ = "patient_referrals"

    id = Column(Integer, primary_key=True, index=True)

    patient_id = Column(
        Integer,
        ForeignKey("patients.id"),
        nullable=False
    )

    referred_to = Column(
        String(200),
        nullable=False
    )

    referral_reason = Column(
        String(500),
        nullable=False
    )

    referred_by = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    status = Column(
        String(50),
        default="pending",
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
class PatientAppointment(Base):
    __tablename__ = "patient_appointments"

    id = Column(Integer, primary_key=True, index=True)

    patient_id = Column(
        Integer,
        ForeignKey("patients.id"),
        nullable=False
    )

    specialist_name = Column(
        String(200),
        nullable=False
    )

    appointment_date = Column(
        DateTime(timezone=True),
        nullable=False
    )

    appointment_reason = Column(
        String(500),
        nullable=True
    )

    status = Column(
        String(50),
        default="scheduled",
        nullable=False
    )

    booked_by = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    ) 
class PatientFollowUp(Base):
    __tablename__ = "patient_follow_ups"

    id = Column(Integer, primary_key=True, index=True)

    patient_id = Column(
        Integer,
        ForeignKey("patients.id"),
        nullable=False
    )

    follow_up_date = Column(
        DateTime(timezone=True),
        nullable=False
    )

    follow_up_notes = Column(
        String(500),
        nullable=True
    )

    status = Column(
        String(50),
        default="pending",
        nullable=False
    )

    created_by = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )       