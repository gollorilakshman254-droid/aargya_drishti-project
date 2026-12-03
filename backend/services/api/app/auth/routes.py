
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.database.models import User
from backend.database.schemas import UserCreate, UserResponse

from backend.services.api.app.auth.security import hash_password
from backend.services.api.app.core.roles import UserRole
from backend.database.schemas import UserCreate, UserResponse, UserLogin, TokenResponse
from backend.services.api.app.auth.security import hash_password, verify_password
from backend.services.api.app.auth.jwt_handler import create_access_token
from backend.services.api.app.core.audit import record_audit_event

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register_user(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):

    # Check whether email already exists
    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if user_data.role != UserRole.HEALTH_WORKER.value:
        raise HTTPException(
            status_code=400,
            detail="Only health workers self-registration is allowed"
        )


    # Validate user role
    try:
        role = UserRole(user_data.role)
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid user role"
        )

    # Hash password
    hashed_password = hash_password(user_data.password)

    # Create new user
    new_user = User(
        name=user_data.name,
        email=user_data.email,
        hashed_password=hashed_password,
        role=role.value
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

@router.post("/login", response_model=TokenResponse)
def login_user(user_data: UserLogin, db: Session = Depends(get_db)):

    # Find user by email
    user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    # Check email and password
    if not user or not verify_password(
        user_data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    # Check whether account is active
    if not user.is_active:
        raise HTTPException(
            status_code=403,
            detail="User account is inactive"
        )

    # Generate JWT access token
    access_token = create_access_token(
        user_id=str(user.id),
        role=user.role
    )
    record_audit_event(
        db=db,
        actor_id=user.id,
        actor_role=user.role,
        event="LOGIN_SUCCESS",
        resource_type="user",
        resource_id=str(user.id),
        metadata={"action": "User login successful"}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

