from backend.database.connection import SessionLocal
from backend.database.models import User
from backend.services.api.app.auth.security import hash_password

db = SessionLocal()

try:
    email = "navigator_demo@example.com"

    existing_user = db.query(User).filter(
        User.email == email
    ).first()

    if existing_user:
        print("Navigator account already exists")
    else:
        new_user = User(
            name="Demo Navigator",
            email=email,
            hashed_password=hash_password("NavigatorDemo@123"),
            role="navigator",
            is_active=True
        )

        db.add(new_user)
        db.commit()

        print("Navigator account created successfully!")

finally:
    db.close()