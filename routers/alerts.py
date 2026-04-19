from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.db import get_db
from models.models import Alert, ActivityLog
import uuid

router = APIRouter(prefix="/alerts", tags=["Alerts"])

def log_action(db, action, log_type, user_name='System', urgent=False):
    db.add(ActivityLog(id=str(uuid.uuid4()), action=action,
        type=log_type, user_name=user_name, urgent=urgent))
    db.commit()

def serialize(a):
    return {
        "id": str(a.id), "title": a.title, "message": a.message,
        "level": a.level, "zone": a.zone, "channel": a.channel,
        "sent_by": a.sent_by, "recipients_count": a.recipients_count,
        "sent_at": str(a.sent_at) if a.sent_at else None,
        "created_at": str(a.created_at) if a.created_at else None,
    }

@router.get("/")
def get_alerts(db: Session = Depends(get_db)):
    return [serialize(a) for a in
            db.query(Alert).order_by(Alert.created_at.desc()).all()]

@router.post("/")
def create_alert(data: dict, db: Session = Depends(get_db)):
    alert = Alert(id=str(uuid.uuid4()), title=data.get("title", ""),
        message=data.get("message", ""), level=data.get("level", "Advisory"),
        zone=data.get("zone", "All Zones"), channel=data.get("channel", "Web"),
        sent_by=data.get("sent_by", "Admin"),
        recipients_count=data.get("recipients_count", 0))
    db.add(alert)
    db.commit()
    db.refresh(alert)
    log_action(db, f"{alert.level} alert sent to {alert.zone}",
        "Alert", alert.sent_by, alert.level == "Danger")
    return serialize(alert)

@router.delete("/{pk}/")
def delete_alert(pk: str, db: Session = Depends(get_db)):
    alert = db.query(Alert).filter(Alert.id == pk).first()
    if not alert:
        raise HTTPException(status_code=404, detail="Not found.")
    db.delete(alert)
    db.commit()
    log_action(db, "Alert deleted", "Alert")
    return None