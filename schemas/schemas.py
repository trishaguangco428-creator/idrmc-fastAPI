from pydantic import BaseModel
from typing import Optional, List

# ── Users ─────────────────────────────────────────────────────────────────────
class UserCreate(BaseModel):
    name: str
    email: str
    password: str
    role: str = "Staff"
    status: str = "Active"

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None
    role: Optional[str] = None
    status: Optional[str] = None

# ── Incidents ─────────────────────────────────────────────────────────────────
class IncidentCreate(BaseModel):
    type: str
    zone: str
    location: str = ""
    severity: str = "Medium"
    status: str = "Pending"
    description: str = ""
    reporter: str = ""
    source: str = "web"
    lat: Optional[float] = None
    lng: Optional[float] = None

class IncidentUpdate(BaseModel):
    type: Optional[str] = None
    zone: Optional[str] = None
    location: Optional[str] = None
    severity: Optional[str] = None
    status: Optional[str] = None
    description: Optional[str] = None
    reporter: Optional[str] = None

# ── Alerts ────────────────────────────────────────────────────────────────────
class AlertCreate(BaseModel):
    title: str
    message: str = ""
    level: str = "Advisory"
    zone: str = "All Zones"
    channel: str = "Web"
    sent_by: str = "Admin"
    recipients_count: int = 0

# ── Evacuation Centers ────────────────────────────────────────────────────────
class EvacCreate(BaseModel):
    name: str
    zone: str
    address: str = ""
    capacity: int = 0
    occupancy: int = 0
    status: str = "Open"
    facilities_available: List[str] = []
    contact_person: str = ""
    contact: str = ""
    lat: Optional[float] = None
    lng: Optional[float] = None

class EvacUpdate(BaseModel):
    name: Optional[str] = None
    zone: Optional[str] = None
    address: Optional[str] = None
    capacity: Optional[int] = None
    occupancy: Optional[int] = None
    status: Optional[str] = None
    facilities_available: Optional[List[str]] = None
    contact_person: Optional[str] = None
    contact: Optional[str] = None

# ── Residents ─────────────────────────────────────────────────────────────────
class ResidentCreate(BaseModel):
    name: str
    zone: str
    address: str = ""
    household_members: int = 1
    contact: str = ""
    evacuation_status: str = "Safe"
    vulnerability_tags: List[str] = []
    lat: Optional[float] = None
    lng: Optional[float] = None
    notes: str = ""
    added_by: str = "Mobile"
    source: str = "mobile"

class ResidentUpdate(BaseModel):
    name: Optional[str] = None
    zone: Optional[str] = None
    address: Optional[str] = None
    household_members: Optional[int] = None
    contact: Optional[str] = None
    evacuation_status: Optional[str] = None
    vulnerability_tags: Optional[List[str]] = None
    notes: Optional[str] = None

# ── Resources ─────────────────────────────────────────────────────────────────
class ResourceCreate(BaseModel):
    name: str
    category: str
    quantity: int = 0
    available: int = 0
    unit: str = "pcs"
    location: str = ""
    status: str = "Available"
    notes: str = ""

class ResourceUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    quantity: Optional[int] = None
    available: Optional[int] = None
    unit: Optional[str] = None
    location: Optional[str] = None
    status: Optional[str] = None
    notes: Optional[str] = None