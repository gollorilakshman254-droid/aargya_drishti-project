
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.database.models import User
from backend.services.api.app.auth.dependencies import require_permission
from backend.services.api.app.core.audit import record_audit_event


router = APIRouter(
    prefix="/users",
    tags=["User Management"]
)


# 1. Get All Users
@router.get("/")
def get_all_users(
    db: Session = Depends(get_db),
    current_user: dict = Depends(
        require_permission("manage_users")
    )
):
    users = db.query(User).order_by(User.id.asc()).all()

    return [
        {
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "role": user.role,
            "is_active": user.is_active,
            "created_at": user.created_at
        }
        for user in users
    ]


# 2. Get User by ID
@router.get("/{user_id}")
def get_user_by_id(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(
        require_permission("manage_users")
    )
):
    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "role": user.role,
        "is_active": user.is_active,
        "created_at": user.created_at
    }


# 3. Update User Status
@router.patch("/{user_id}/status")
def update_user_status(
    user_id: int,
    is_active: bool,
    db: Session = Depends(get_db),
    current_user: dict = Depends(
        require_permission("manage_users")
    )
):
    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    old_status = user.is_active

    user.is_active = is_active

    db.commit()
    db.refresh(user)

    record_audit_event(
        db=db,
        actor_id=int(current_user["user_id"]),
        actor_role=current_user["role"],
        event="USER_STATUS_UPDATED",
        resource_type="user",
        resource_id=str(user.id),
        metadata={
            "old_status": old_status,
            "new_status": user.is_active
        }
    )

    return {
        "message": "User status updated successfully",
        "user_id": user.id,
        "is_active": user.is_active
    }


# 4. Update User Role
@router.patch("/{user_id}/role")
def update_user_role(
    user_id: int,
    role: str,
    db: Session = Depends(get_db),
    current_user: dict = Depends(
        require_permission("manage_users")
    )
):
    allowed_roles = [
        "health_worker",
        "medical_officer",
        "specialist",
        "navigator",
        "district_admin"
    ]

    if role not in allowed_roles:
        raise HTTPException(
            status_code=400,
            detail="Invalid user role"
        )

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    old_role = user.role

    user.role = role

    db.commit()
    db.refresh(user)

    record_audit_event(
        db=db,
        actor_id=int(current_user["user_id"]),
        actor_role=current_user["role"],
        event="USER_ROLE_UPDATED",
        resource_type="user",
        resource_id=str(user.id),
        metadata={
            "old_role": old_role,
            "new_role": user.role
        }
    )

    return {
        "message": "User role updated successfully",
        "user_id": user.id,
        "role": user.role
    }
