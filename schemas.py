from pydantic import BaseModel
from typing import Optional


class CustomerOut(BaseModel):
    id: int
    name: str
    email: str
    phone: Optional[str] = None
    city: Optional[str] = None

    class Config:
        from_attributes = True

class CustomerCreate(BaseModel):
    id: int
    name: str
    email: str
    phone: Optional[str] = None
    city: Optional[str] = None