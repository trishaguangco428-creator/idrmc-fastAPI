from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from database.db import get_db
from models.models import SystemUser, ActivityLog
from schemas.schemas import UserCreate, UserUpdate
from core.security import hash_password, get_current_user
import uuid

router = APIRouter(prefix="/users", tags=["Users"])

def log(db, action, user_name="System", urgent=False):
    db.add(ActivityLog(id=str(uuid.uuid4()), action=action,
                       type="User", user_name=user_name, urgent=urgent))
    db.commit()

def serialize(u):
    return {"id": str(u.id), "name": u.name, "email": u.email,
            "role": u.role, "status": u.status,
            "last_login": str(u.last_login) if u.last_login else None,
            "created_at": str(u.created_at) if u.created_at else None}

@router.get("/")
def get_users(db: Session = Depends(get_db)):
    return [serialize(u) for u in db.query(SystemUser).all()]

@router.get("/{pk}/")
def get_user(pk: str, db: Session = Depends(get_db)):
    user = db.query(SystemUser).filter(SystemUser.id == pk).first()
    if not user:
        raise HTTPException(status_code=404, detail="Not found.")
    return serialize(user)

@router.post("/", status_code=201)
def create_user(data: UserCreate, db: Session = Depends(get_db)):
    if db.query(SystemUser).filter(SystemUser.email == data.email).first():
        raise HTTPException(status_code=400, detail="Email already exists.")
    user = SystemUser(id=str(uuid.uuid4()), name=data.name, email=data.email,
                      password=hash_password(data.password),
                      role=data.role, status=data.status)
    db.add(user)
    db.commit()
    db.refresh(user)
    log(db, f"User added: {user.name}")
    return serialize(user)

@router.patch("/{pk}/")
def update_user(pk: str, data: UserUpdate, db: Session = Depends(get_db)):
    user = db.query(SystemUser).filter(SystemUser.id == pk).first()
    if not user:
        raise HTTPException(status_code=404, detail="Not found.")
    for key, value in data.model_dump(exclude_unset=True).items():
        if key == "password":
            if value:
                setattr(user, key, hash_password(value))
        else:
            setattr(user, key, value)
    db.commit()
    db.refresh(user)
    log(db, f"User updated: {user.name}")
    return serialize(user)

@router.delete("/{pk}/", status_code=204)
def delete_user(pk: str, db: Session = Depends(get_db)):
    user = db.query(SystemUser).filter(SystemUser.id == pk).first()
    if not user:
        raise HTTPException(status_code=404, detail="Not found.")
    name = user.name
    db.delete(user)
    db.commit()
    log(db, f"User deleted: {name}", urgent=True)
    return Response(status_code=204)