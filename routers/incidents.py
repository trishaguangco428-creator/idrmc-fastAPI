from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.db import get_db
from models.models import Incident, ActivityLog
import uuid

router = APIRouter(prefix="/incidents", tags=["Incidents"])

def log_action(db, action, log_type, user_name='System', urgent=False):
    db.add(ActivityLog(id=str(uuid.uuid4()), action=action,
        type=log_type, user_name=user_name, urgent=urgent))
    db.commit()

def serialize(i):
    return {
        "id": str(i.id), "type": i.type, "zone": i.zone,
        "location": i.location, "severity": i.severity,
        "status": i.status, "description": i.description,
        "reporter": i.reporter, "source": i.source,
        "lat": i.lat, "lng": i.lng,
        "date_reported": str(i.date_reported) if i.date_reported else None,
        "created_at": str(i.created_at) if i.created_at else None,
    }

@router.get("/")
def get_incidents(db: Session = Depends(get_db)):
    return [serialize(i) for i in
            db.query(Incident).order_by(Incident.created_at.desc()).all()]

@router.post("/")
def create_incident(data: dict, db: Session = Depends(get_db)):
    inc = Incident(id=str(uuid.uuid4()), type=data.get("type"),
        zone=data.get("zone"), location=data.get("location", ""),
        severity=data.get("severity", "Medium"),
        status=data.get("status", "Pending"),
        description=data.get("description", ""),
        reporter=data.get("reporter", ""),
        source=data.get("source", "web"),
        lat=data.get("lat"), lng=data.get("lng"))
    db.add(inc)
    db.commit()
    db.refresh(inc)
    log_action(db, f"{inc.type} incident in {inc.zone}",
        "Incident", data.get("reporter", "System"), inc.severity == "High")
    return serialize(inc)

@router.patch("/{pk}/")
def update_incident(pk: str, data: dict, db: Session = Depends(get_db)):
    inc = db.query(Incident).filter(Incident.id == pk).first()
    if not inc:
        raise HTTPException(status_code=404, detail="Not found.")
    for key, value in data.items():
        setattr(inc, key, value)
    db.commit()
    db.refresh(inc)
    log_action(db, f"Incident updated: {inc.type} in {inc.zone}", "Incident")
    return serialize(inc)

@router.delete("/{pk}/")
def delete_incident(pk: str, db: Session = Depends(get_db)):
    inc = db.query(Incident).filter(Incident.id == pk).first()
    if not inc:
        raise HTTPException(status_code=404, detail="Not found.")
    label = f"{inc.type} in {inc.zone}"
    db.delete(inc)
    db.commit()
    log_action(db, f"Incident deleted: {label}", "Incident", urgent=True)
    return None