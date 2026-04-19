from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import get_db
from models.models import Incident, Alert, EvacCenter, Resident, Resource

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/")
def dashboard_summary(db: Session = Depends(get_db)):
    return {
        "incidents": {
            "total":    db.query(Incident).count(),
            "active":   db.query(Incident).filter(
                Incident.status.in_(["Active","Pending"])).count(),
            "resolved": db.query(Incident).filter(
                Incident.status == "Resolved").count(),
        },
        "alerts": db.query(Alert).count(),
        "residents": {
            "total":       db.query(Resident).count(),
            "evacuated":   db.query(Resident).filter(
                Resident.evacuation_status == "Evacuated").count(),
            "unaccounted": db.query(Resident).filter(
                Resident.evacuation_status == "Unaccounted").count(),
            "safe":        db.query(Resident).filter(
                Resident.evacuation_status == "Safe").count(),
        },
        "evacuation": {
            "open_centers":    db.query(EvacCenter).filter(
                EvacCenter.status == "Open").count(),
            "total_centers":   db.query(EvacCenter).count(),
            "total_capacity":  sum(c.capacity for c in db.query(EvacCenter).all()),
            "total_occupancy": sum(c.occupancy for c in db.query(EvacCenter).all()),
        },
        "resources": db.query(Resource).count(),
    }