from sqlalchemy import (
    Column, String, Integer, Float,
    Boolean, DateTime, JSON, Text
)
from sqlalchemy.sql import func
from database.db import Base
import uuid

def gen_uuid():
    return str(uuid.uuid4())

class SystemUser(Base):
    __tablename__ = "system_users"
    id         = Column(String, primary_key=True, default=gen_uuid)
    name       = Column(String(200))
    email      = Column(String, unique=True)
    password   = Column(String(200))
    role       = Column(String(20), default='Staff')
    status     = Column(String(20), default='Active')
    last_login = Column(DateTime, nullable=True)
    last_seen  = Column(DateTime, nullable=True)
    is_online  = Column(Boolean, default=False)
    created_at = Column(DateTime, server_default=func.now())

class Incident(Base):
    __tablename__ = "incidents"
    id            = Column(String, primary_key=True, default=gen_uuid)
    type          = Column(String(50))
    zone          = Column(String(50))
    location      = Column(Text, default='')
    severity      = Column(String(20), default='Medium')
    status        = Column(String(20), default='Pending')
    description   = Column(Text, default='')
    reporter      = Column(String(200), default='')
    source        = Column(String(20), default='web')
    lat           = Column(Float, nullable=True)
    lng           = Column(Float, nullable=True)
    date_reported = Column(DateTime, server_default=func.now())
    created_at    = Column(DateTime, server_default=func.now())

class Alert(Base):
    __tablename__ = "alerts"
    id               = Column(String, primary_key=True, default=gen_uuid)
    title            = Column(String(300), default='')
    message          = Column(Text)
    level            = Column(String(20), default='Advisory')
    zone             = Column(String(100), default='All Zones')
    channel          = Column(String(50), default='Web')
    sent_by          = Column(String(200), default='Admin')
    recipients_count = Column(Integer, default=0)
    sent_at          = Column(DateTime, server_default=func.now())
    created_at       = Column(DateTime, server_default=func.now())

class EvacCenter(Base):
    __tablename__ = "evac_centers"
    id                   = Column(String, primary_key=True, default=gen_uuid)
    name                 = Column(String(300))
    zone                 = Column(String(50))
    address              = Column(Text, default='')
    capacity             = Column(Integer, default=0)
    occupancy            = Column(Integer, default=0)
    status               = Column(String(20), default='Open')
    facilities_available = Column(JSON, default=list)
    contact_person       = Column(String(200), default='')
    contact              = Column(String(50), default='')
    lat                  = Column(Float, nullable=True)
    lng                  = Column(Float, nullable=True)
    created_at           = Column(DateTime, server_default=func.now())

class Resident(Base):
    __tablename__ = "residents"
    id                 = Column(String, primary_key=True, default=gen_uuid)
    name               = Column(String(300))
    zone               = Column(String(50))
    address            = Column(Text, default='')
    household_members  = Column(Integer, default=1)
    contact            = Column(String(50), default='')
    evacuation_status  = Column(String(20), default='Safe')
    vulnerability_tags = Column(JSON, default=list)
    lat                = Column(Float, nullable=True)
    lng                = Column(Float, nullable=True)
    notes              = Column(Text, default='')
    added_by           = Column(String(200), default='Mobile')
    source             = Column(String(20), default='mobile')
    added_at           = Column(DateTime, server_default=func.now())
    updated_at         = Column(DateTime, server_default=func.now())

class Resource(Base):
    __tablename__ = "resources"
    id         = Column(String, primary_key=True, default=gen_uuid)
    name       = Column(String(300))
    category   = Column(String(100))
    quantity   = Column(Integer, default=0)
    available  = Column(Integer, default=0)
    unit       = Column(String(50), default='pcs')
    location   = Column(String(300), default='')
    status     = Column(String(50), default='Available')
    notes      = Column(Text, default='')
    created_at = Column(DateTime, server_default=func.now())

class ActivityLog(Base):
    __tablename__ = "activity_log"
    id          = Column(String, primary_key=True, default=gen_uuid)
    action      = Column(Text)
    type        = Column(String(50))
    user_name   = Column(String(200), default='System')
    user_role   = Column(String(20), default='System')
    user_status = Column(String(20), default='')
    urgent      = Column(Boolean, default=False)
    created_at  = Column(DateTime, server_default=func.now())