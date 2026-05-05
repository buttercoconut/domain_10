"""Pydantic schemas for API requests and responses."""

from typing import List, Optional
from pydantic import BaseModel, EmailStr, Field

class ItinerarySchema(BaseModel):
    day: int
    activity: str

    class Config:
        orm_mode = True

class PackageTourBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float

class PackageTourCreate(PackageTourBase):
    itineraries: List[ItinerarySchema] = []

class PackageTourSchema(PackageTourBase):
    id: int
    itineraries: List[ItinerarySchema] = []

    class Config:
        orm_mode = True

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str = Field(..., min_length=8)

class UserSchema(UserBase):
    id: int

    class Config:
        orm_mode = True

class BookingBase(BaseModel):
    package_tour_id: int

class BookingCreate(BookingBase):
    pass

class BookingSchema(BaseModel):
    id: int
    status: str
    package_tour: PackageTourBase

    class Config:
        orm_mode = True
