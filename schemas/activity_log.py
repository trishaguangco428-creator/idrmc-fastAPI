# schemas/activity_log.py
from pydantic import BaseModel
from typing import Optional

class ActivityLogCreate(BaseModel):
    user_id: Optional[str] = None
    user_name: Optional[str] = None
    action: str
    module: str = ""
    details: str = ""
    ip_address: Optional[str] = None
    source: str = "web"