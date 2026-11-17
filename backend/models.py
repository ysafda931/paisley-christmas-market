from datetime import datetime, timezone
from sqlmodel import SQLModel, Field

class TraderApplicationBase(SQLModel):
    full_name: str
    business_name: str
    description: str
    email: str
    phone: str
    product_type: str
    business_age: str
    stall_type: str
    stall_date: str
    stall_size: str
    consent: bool

class TraderApplication(TraderApplicationBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
   
    status: str = "pending"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    
class TraderApplicationCreate(TraderApplicationBase):
    pass

from typing import Literal

class StatusUpdate(SQLModel):
    status: Literal["approved", "rejected"]