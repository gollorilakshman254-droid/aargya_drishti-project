
from pydantic import BaseModel, EmailStr, Field
from datetime import datetime

class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=72)
    role: str


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str
    is_active: bool

    model_config = {"from_attributes": True}


class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=72)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class PatientCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)

    age: int = Field(ge=1, le=120)

    sex: str = Field(min_length=1, max_length=20)

    phone: str | None = Field(default=None, max_length=15)

    village: str = Field(min_length=2, max_length=100)

    habitation: str | None = Field(default=None, max_length=100)

    gram_panchayat: str | None = Field(default=None, max_length=100)

    mandal: str = Field(min_length=2, max_length=100)


class PatientResponse(BaseModel):
    id: int
    patient_code: str
    name: str
    age: int
    sex: str
    phone: str | None
    village: str
    habitation: str | None
    gram_panchayat: str | None
    mandal: str
    created_by: int

    model_config = {"from_attributes": True}
 
class PatientUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    age: int | None = Field(default=None, ge=1, le=120)
    sex: str | None = Field(default=None, min_length=1, max_length=20)
    phone: str | None = Field(default=None, max_length=15)
    village: str | None = Field(default=None, min_length=2, max_length=100)
    habitation: str | None = Field(default=None, max_length=100)
    gram_panchayat: str | None = Field(default=None, max_length=100)
    mandal: str | None = Field(default=None, min_length=2, max_length=100)
  
class PatientConsentCreate(BaseModel):
    patient_id: int = Field(gt=0)

    consent_type: str = Field(
        min_length=3,
        max_length=50
    )

    is_granted: bool
 
 
class PatientScreeningCreate(BaseModel):
    patient_id: int = Field(gt=0)

    screening_type: str = Field(
        min_length=2,
        max_length=100
    )

    symptoms: str | None = Field(
        default=None,
        max_length=500
    )

    blood_pressure: str | None = Field(
        default=None,
        max_length=30
    )

    temperature: str | None = Field(
        default=None,
        max_length=30
    )
class PatientScreeningResponse(BaseModel):
    id: int
    patient_id: int
    screening_type: str
    symptoms: str | None
    blood_pressure: str | None
    temperature: str | None
    recorded_by: int

    model_config = {"from_attributes": True}  
class PatientVisitCreate(BaseModel):
    patient_id: int = Field(gt=0)

    visit_type: str = Field(
        min_length=2,
        max_length=100
    )

    facility_name: str = Field(
        min_length=2,
        max_length=150
    )

    notes: str | None = Field(
        default=None,
        max_length=500
    )


class PatientVisitResponse(BaseModel):
    id: int
    patient_id: int
    visit_date: datetime
    visit_type: str
    facility_name: str
    notes: str | None
    recorded_by: int

    model_config = {"from_attributes": True}
class PatientDiagnosisCreate(BaseModel):
    patient_id: int = Field(gt=0)

    diagnosis_name: str = Field(
        min_length=2,
        max_length=200
    )

    diagnosis_description: str | None = Field(
        default=None,
        max_length=500
    )
class PatientDiagnosisResponse(BaseModel):
    id: int
    patient_id: int
    diagnosis_name: str
    diagnosis_description: str | None
    diagnosed_by: int
    created_at: datetime

    model_config = {"from_attributes": True} 
class PatientPrescriptionCreate(BaseModel):
    patient_id: int = Field(gt=0)
    medicine_name: str = Field(min_length=2, max_length=200)
    dosage: str = Field(min_length=1, max_length=100)
    frequency: str = Field(min_length=1, max_length=100)
    duration: str = Field(min_length=1, max_length=100)


class PatientPrescriptionResponse(BaseModel):
    id: int
    patient_id: int
    medicine_name: str
    dosage: str
    frequency: str
    duration: str
    prescribed_by: int
    created_at: datetime

    model_config = {"from_attributes": True}  
class PatientLabTestCreate(BaseModel):
    patient_id: int = Field(gt=0)
    test_name: str = Field(min_length=2, max_length=200)
    test_description: str | None = Field(
        default=None,
        max_length=500
    )


class PatientLabTestResponse(BaseModel):
    id: int
    patient_id: int
    test_name: str
    test_description: str | None
    ordered_by: int
    created_at: datetime

    model_config = {"from_attributes": True}
class PatientLabResultCreate(BaseModel):
    lab_test_id: int = Field(gt=0)
    result_value: str = Field(min_length=1, max_length=200)
    result_notes: str | None = Field(
        default=None,
        max_length=500
    )


class PatientLabResultResponse(BaseModel):
    id: int
    lab_test_id: int
    result_value: str
    result_notes: str | None
    recorded_by: int
    created_at: datetime

    model_config = {"from_attributes": True}
class PatientReferralCreate(BaseModel):
    patient_id: int = Field(gt=0)
    referred_to: str = Field(min_length=1, max_length=200)
    referral_reason: str = Field(min_length=1, max_length=500)


class PatientReferralResponse(BaseModel):
    id: int
    patient_id: int
    referred_to: str
    referral_reason: str
    referred_by: int
    status: str
    created_at: datetime

    model_config = {"from_attributes": True}
class PatientAppointmentCreate(BaseModel):
    patient_id: int = Field(gt=0)
    specialist_name: str = Field(min_length=1, max_length=200)
    appointment_date: datetime
    appointment_reason: str | None = Field(
        default=None,
        max_length=500
    )


class PatientAppointmentResponse(BaseModel):
    id: int
    patient_id: int
    specialist_name: str
    appointment_date: datetime
    appointment_reason: str | None
    status: str
    booked_by: int
    created_at: datetime

    model_config = {"from_attributes": True}  
class PatientFollowUpCreate(BaseModel):
    patient_id: int = Field(gt=0)
    follow_up_date: datetime
    follow_up_notes: str | None = Field(
        default=None,
        max_length=500
    )


class PatientFollowUpResponse(BaseModel):
    id: int
    patient_id: int
    follow_up_date: datetime
    follow_up_notes: str | None
    status: str
    created_by: int
    created_at: datetime

    model_config = {"from_attributes": True}      