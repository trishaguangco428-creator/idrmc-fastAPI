from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from database.db import get_db
from models.models import SystemUser, ActivityLog
import uuid

router = APIRouter(prefix="/auth", tags=["Auth"])

def log_action(db, action, log_type, user_name='System', urgent=False):
    db.add(ActivityLog(
        id=str(uuid.uuid4()), action=action,
        type=log_type, user_name=user_name, urgent=urgent
    ))
    db.commit()

@router.post("/login/")
def auth_login(data: dict, db: Session = Depends(get_db)):
    email    = data.get("email", "").strip().lower()
    password = data.get("password", "")

    if not email or not password:
        raise HTTPException(status_code=400, detail="Email and password required.")

    user = db.query(SystemUser).filter(
        func.lower(SystemUser.email) == email
    ).first()

    if not user or user.password != password:
        raise HTTPException(status_code=401, detail="Invalid credentials.")

    if user.status == 'Inactive':
        raise HTTPException(status_code=403, detail="Account is inactive.")

    log_action(db, f"Signed in: {user.name}", "Auth", user.name)

    return {
        "ok": True,
        "user": {
            "id":     str(user.id),
            "name":   user.name,
            "email":  user.email,
            "role":   user.role,
            "status": user.status,
        }
    }

@router.post("/logout/")
def auth_logout(data: dict, db: Session = Depends(get_db)):
    user_name = data.get("user_name", "Unknown")
    log_action(db, f"Signed out: {user_name}", "Auth", user_name)
    return {"ok": True}

@router.post("/register/")
def auth_register(data: dict, db: Session = Depends(get_db)):
    existing = db.query(SystemUser).filter(
        func.lower(SystemUser.email) == data.get("email", "").lower()
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already exists.")
    user = SystemUser(
        id=str(uuid.uuid4()),
        name=data.get("name"),
        email=data.get("email"),
        password=data.get("password"),
        role=data.get("role", "Staff"),
        status=data.get("status", "Active"),
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    log_action(db, f"New user registered: {user.name}", "User", user.name)
    return {"id": str(user.id), "name": user.name,
            "email": user.email, "role": user.role, "status": user.status}

@router.post("/heartbeat/")
def heartbeat(data: dict):
    return {"ok": True}

@router.post("/offline/")
def set_offline(data: dict):
    return {"ok": True}