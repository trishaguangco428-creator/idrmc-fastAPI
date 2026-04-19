from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.db import get_db
from models.models import EvacCenter, ActivityLog
import uuid

router = APIRouter(prefix="/evacuation-centers", tags=["Evacuation Centers"])

def log_action(db, action, log_type, user_name='System', urgent=False):
    db.add(ActivityLog(id=str(uuid.uuid4()), action=action,
        type=log_type, user_name=user_name, urgent=urgent))
    db.commit()

def serialize(c):
    return {
        "id": str(c.id), "name": c.name, "zone": c.zone,
        "address": c.address, "capacity": c.capacity,
        "occupancy": c.occupancy, "status": c.status,
        "facilities_available": c.facilities_available or [],
        "contact_person": c.contact_person, "contact": c.contact,
        "lat": c.lat, "lng": c.lng,
        "created_at": str(c.created_at) if c.created_at else None,
    }

@router.get("/")
def get_evac_centers(db: Session = Depends(get_db)):
    return [serialize(c) for c in db.query(EvacCenter).all()]

@router.post("/")
def create_evac_center(data: dict, db: Session = Depends(get_db)):
    center = EvacCenter(id=str(uuid.uuid4()), name=data.get("name"),
        zone=data.get("zone"), address=data.get("address", ""),
        capacity=data.get("capacity", 0), occupancy=data.get("occupancy", 0),
        status=data.get("status", "Open"),
        facilities_available=data.get("facilities_available", []),
        contact_person=data.get("contact_person", ""),
        contact=data.get("contact", ""),
        lat=data.get("lat"), lng=data.get("lng"))
    db.add(center)
    db.commit()
    db.refresh(center)
    log_action(db, f"Evac center added: {center.name}", "Evacuation")
    return serialize(center)

@router.patch("/{pk}/")
def update_evac_center(pk: str, data: dict, db: Session = Depends(get_db)):
    center = db.query(EvacCenter).filter(EvacCenter.id == pk).first()
    if not center:
        raise HTTPException(status_code=404, detail="Not found.")
    for key, value in data.items():
        setattr(center, key, value)
    db.commit()
    db.refresh(center)
    log_action(db, f"Evac center updated: {center.name}", "Evacuation")
    return serialize(center)

@router.delete("/{pk}/")
def delete_evac_center(pk: str, db: Session = Depends(get_db)):
    center = db.query(EvacCenter).filter(EvacCenter.id == pk).first()
    if not center:
        raise HTTPException(status_code=404, detail="Not found.")
    name = center.name
    db.delete(center)
    db.commit()
    log_action(db, f"Evac center deleted: {name}", "Evacuation", urgent=True)
    return None