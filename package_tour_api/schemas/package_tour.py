"""Pydantic schemas for API requests and responses."""

from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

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

class PackageTour(PackageTourBase):
    id: int
    itineraries: List[ItinerarySchema] = []

    class Config:
        orm_mode = True

class BookingBase(BaseModel):
    package_tour_id: int

class BookingCreate(BookingBase):
    pass

class Booking(PackageTourBase):
    id: int
    booking_date: Optional[datetime] = None
    status: str

    class Config:
        orm_mode = True

class PaymentSchema(BaseModel):
    amount: float
    status: str

    class Config:
        orm_mode = True
