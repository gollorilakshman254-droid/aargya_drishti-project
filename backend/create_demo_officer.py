from backend.database.connection import SessionLocal
from backend.database.models import User
from backend.services.api.app.auth.security import hash_password

db = SessionLocal()

try:
    email = "medicalofficer_demo@example.com"

    existing_user = db.query(User).filter(
        User.email == email
    ).first()

    if existing_user:
        print("Medical Officer account already exists")
    else:
        new_user = User(
            name="Demo Medical Officer",
            email=email,
            hashed_password=hash_password("MedicalDemo@123"),
            role="medical_officer",
            is_active=True
        )

        db.add(new_user)
        db.commit()

        print("Medical Officer account created successfully!")

finally:
    db.close()