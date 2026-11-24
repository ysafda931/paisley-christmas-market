from datetime import datetime, timezone
from sqlmodel import SQLModel, Field
from pydantic import EmailStr

class TraderApplicationBase(SQLModel):
    full_name: str = Field(min_length=1)
    business_name: str = Field(min_length=1)
    description: str = Field(min_length=1)
    email: EmailStr
    phone: str = Field(min_length=7)
    product_type: str = Field(min_length=1)
    business_age: str = Field(min_length=1)
    stall_type: str = Field(min_length=1)
    stall_date: str = Field(min_length=1)
    stall_size: str = Field(min_length=1)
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

class Admin(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True)
    hashed_password: str