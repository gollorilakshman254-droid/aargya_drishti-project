
from datetime import datetime

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.database.models import AuditEvent
from backend.services.api.app.auth.dependencies import require_permission

router = APIRouter(
    prefix="/audit",
    tags=["Audit Logs"]
)


@router.get("/")
def get_audit_logs(
    event_name: str | None = Query(default=None),
    actor_role: str | None = Query(default=None),
    start_date: datetime | None = Query(default=None),
    end_date: datetime | None = Query(default=None),
    limit: int = Query(default=100, ge=1, le=500),
    db: Session = Depends(get_db),
    current_user: dict = Depends(
        require_permission("view_system_audit")
    )
):
    query = db.query(AuditEvent)

    if event_name:
        query = query.filter(
            AuditEvent.event_name == event_name
        )

    if actor_role:
        query = query.filter(
            AuditEvent.actor_role == actor_role
        )

    if start_date:
        query = query.filter(
            AuditEvent.at >= start_date
        )

    if end_date:
        query = query.filter(
            AuditEvent.at <= end_date
        )

    logs = (
        query.order_by(AuditEvent.at.desc())
        .limit(limit)
        .all()
    )

    return [
        {
            "id": log.id,
            "actor_id": log.actor_id,
            "actor_role": log.actor_role,
            "event_name": log.event_name,
            "resource_type": log.resource_type,
            "resource_id": log.resource_id,
            "event_metadata": log.event_metadata,
            "at": log.at
        }
        for log in logs
    ]
