from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.db import get_db
from models.models import Resource, ActivityLog
import uuid

router = APIRouter(prefix="/resources", tags=["Resources"])

def log_action(db, action, log_type, user_name='System', urgent=False):
    db.add(ActivityLog(id=str(uuid.uuid4()), action=action,
        type=log_type, user_name=user_name, urgent=urgent))
    db.commit()

def serialize(r):
    return {
        "id": str(r.id), "name": r.name, "category": r.category,
        "quantity": r.quantity, "available": r.available,
        "unit": r.unit, "location": r.location, "status": r.status,
        "notes": r.notes,
        "created_at": str(r.created_at) if r.created_at else None,
    }

@router.get("/")
def get_resources(db: Session = Depends(get_db)):
    return [serialize(r) for r in db.query(Resource).all()]

@router.post("/")
def create_resource(data: dict, db: Session = Depends(get_db)):
    r = Resource(id=str(uuid.uuid4()), name=data.get("name"),
        category=data.get("category"), quantity=data.get("quantity", 0),
        available=data.get("available", 0), unit=data.get("unit", "pcs"),
        location=data.get("location", ""),
        status=data.get("status", "Available"), notes=data.get("notes", ""))
    db.add(r)
    db.commit()
    db.refresh(r)
    log_action(db, f"Resource added: {r.name}", "Resource")
    return serialize(r)

@router.patch("/{pk}/")
def update_resource(pk: str, data: dict, db: Session = Depends(get_db)):
    r = db.query(Resource).filter(Resource.id == pk).first()
    if not r:
        raise HTTPException(status_code=404, detail="Not found.")
    for key, value in data.items():
        setattr(r, key, value)
    db.commit()
    db.refresh(r)
    log_action(db, f"Resource updated: {r.name}", "Resource")
    return serialize(r)

@router.delete("/{pk}/")
def delete_resource(pk: str, db: Session = Depends(get_db)):
    r = db.query(Resource).filter(Resource.id == pk).first()
    if not r:
        raise HTTPException(status_code=404, detail="Not found.")
    name = r.name
    db.delete(r)
    db.commit()
    log_action(db, f"Resource deleted: {name}", "Resource", urgent=True)
    return None