
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from backend.services.api.app.auth.jwt_handler import verify_access_token
from backend.services.api.app.core.roles import UserRole
from backend.services.api.app.core.permission import has_permission

security = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials

    try:
        payload = verify_access_token(token)

        user_id = payload.get("sub")
        role = payload.get("role")

        if not user_id or not role:
            raise HTTPException(
                status_code=401,
                detail="Invalid token data"
            )

        return {
            "user_id": user_id,
            "role": role
        }

    except ValueError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )


# Role-Based Permission Check
def require_permission(permission: str):

    def permission_checker(
        current_user: dict = Depends(get_current_user)
    ):
        try:
            user_role = UserRole(current_user["role"])
        except (ValueError, KeyError):
            raise HTTPException(
                status_code=403,
                detail="Invalid user role"
            )

        if not has_permission(user_role, permission):
            raise HTTPException(
                status_code=403,
                detail="You do not have permission to perform this action"
            )

        return current_user

    return permission_checker
