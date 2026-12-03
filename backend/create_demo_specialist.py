from backend.database.connection import SessionLocal
from backend.database.models import User
from backend.services.api.app.auth.security import hash_password

db = SessionLocal()

try:
    email = "specialist_demo@example.com"

    existing_user = db.query(User).filter(
        User.email == email
    ).first()

    if existing_user:
        print("Specialist account already exists")
    else:
        new_user = User(
            name="Demo Specialist",
            email=email,
            hashed_password=hash_password("SpecialistDemo@123"),
            role="specialist",
            is_active=True
        )

        db.add(new_user)
        db.commit()

        print("Specialist account created successfully!")

finally:
    db.close()