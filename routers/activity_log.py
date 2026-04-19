from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import get_db
from models.models import ActivityLog
from schemas.activity_log import ActivityLogCreate

router = APIRouter(prefix="/activity-log", tags=["Activity Log"])


def serialize(l):
    return {
        "id":         str(l.id),
        "action":     l.action,
        "type":       l.type,
        "user_name":  l.user_name,
        "userName":   l.user_name,
        "urgent":     l.urgent,
        "created_at": str(l.created_at) if l.created_at else None,
    }


@router.get("/")
def get_logs(db: Session = Depends(get_db)):
    logs = db.query(ActivityLog).order_by(
        ActivityLog.created_at.desc()).limit(200).all()
    return [serialize(l) for l in logs]


@router.post("/", status_code=201)
def create_log(data: ActivityLogCreate, db: Session = Depends(get_db)):
    log = ActivityLog(**data.dict())
    db.add(log)
    db.commit()
    db.refresh(log)
    return serialize(log)