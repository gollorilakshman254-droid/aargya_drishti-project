
from sqlalchemy.orm import Session

from backend.database.models import AuditEvent


def record_audit_event(
    db: Session,
    actor_id: int | None,
    actor_role: str | None,
    event: str,
    resource_type: str | None = None,
    resource_id: str | None = None,
    metadata: dict | None = None
):
    audit_record = AuditEvent(
        actor_id=actor_id,
        actor_role=actor_role,
        event_name=event,
        resource_type=resource_type,
        resource_id=resource_id,
        event_metadata=metadata or {}
    )

    db.add(audit_record)
    db.commit()
    db.refresh(audit_record)

    return audit_record
