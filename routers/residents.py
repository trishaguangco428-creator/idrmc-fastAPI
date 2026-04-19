from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.db import get_db
from models.models import Resident, ActivityLog
import uuid

router = APIRouter(prefix="/residents", tags=["Residents"])

def log_action(db, action, log_type, user_name='System', urgent=False):
    db.add(ActivityLog(id=str(uuid.uuid4()), action=action,
        type=log_type, user_name=user_name, urgent=urgent))
    db.commit()

def serialize(r):
    return {
        "id": str(r.id), "name": r.name, "zone": r.zone,
        "address": r.address, "household_members": r.household_members,
        "contact": r.contact, "evacuation_status": r.evacuation_status,
        "vulnerability_tags": r.vulnerability_tags or [],
        "lat": r.lat, "lng": r.lng, "notes": r.notes,
        "added_by": r.added_by, "source": r.source,
        "added_at": str(r.added_at) if r.added_at else None,
        "updated_at": str(r.updated_at) if r.updated_at else None,
    }

@router.get("/")
def get_residents(db: Session = Depends(get_db)):
    return [serialize(r) for r in
            db.query(Resident).order_by(Resident.added_at.desc()).all()]

@router.post("/")
def create_resident(data: dict, db: Session = Depends(get_db)):
    r = Resident(id=str(uuid.uuid4()), name=data.get("name"),
        zone=data.get("zone"), address=data.get("address", ""),
        household_members=data.get("household_members", 1),
        contact=data.get("contact", ""),
        evacuation_status=data.get("evacuation_status", "Safe"),
        vulnerability_tags=data.get("vulnerability_tags", []),
        lat=data.get("lat"), lng=data.get("lng"),
        notes=data.get("notes", ""),
        added_by=data.get("added_by", "Mobile"),
        source=data.get("source", "mobile"))
    db.add(r)
    db.commit()
    db.refresh(r)
    log_action(db, f"Resident added: {r.name} ({r.zone})",
        "Resident", data.get("added_by", "Mobile"))
    return serialize(r)

@router.patch("/{pk}/")
def update_resident(pk: str, data: dict, db: Session = Depends(get_db)):
    r = db.query(Resident).filter(Resident.id == pk).first()
    if not r:
        raise HTTPException(status_code=404, detail="Not found.")
    for key, value in data.items():
        setattr(r, key, value)
    db.commit()
    db.refresh(r)
    log_action(db, f"Resident updated: {r.name}", "Resident")
    return serialize(r)

@router.delete("/{pk}/")
def delete_resident(pk: str, db: Session = Depends(get_db)):
    r = db.query(Resident).filter(Resident.id == pk).first()
    if not r:
        raise HTTPException(status_code=404, detail="Not found.")
    name = r.name
    db.delete(r)
    db.commit()
    log_action(db, f"Resident deleted: {name}", "Resident", urgent=True)
    return None