"""Pydantic schemas for API payloads."""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

# User schemas
class UserBase(BaseModel):
    email: str

class UserCreate(UserBase):
    password: str

class UserOut(UserBase):
    id: int
    is_active: int

    class Config:
        orm_mode = True

# PackageTour schemas
class PackageTourBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    itinerary: Optional[str] = None

class PackageTourCreate(PackageTourBase):
    pass

class PackageTourOut(PackageTourBase):
    id: int

    class Config:
        orm_mode = True

# Booking schemas
class BookingBase(BaseModel):
    package_tour_id: int

class BookingCreate(BookingBase):
    pass

class BookingOut(BookingBase):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        orm_mode = True

# Payment schemas
class PaymentBase(BaseModel):
    booking_id: int
    amount: float
    status: str

class PaymentCreate(PaymentBase):
    pass

class PaymentOut(PaymentBase):
    id: int
    payment_date: datetime

    class Config:
        orm_mode = True
