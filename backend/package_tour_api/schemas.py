from pydantic import BaseModel, Field
from typing import List, Optional

class ItineraryBase(BaseModel):
    day: int
    activity: str

class ItineraryCreate(ItineraryBase):
    pass

class Itinerary(ItineraryBase):
    id: int
    class Config:
        orm_mode = True

class PackageTourBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float

class PackageTourCreate(PackageTourBase):
    itineraries: List[ItineraryCreate] = []

class PackageTour(PackageTourBase):
    id: int
    itineraries: List[Itinerary] = []
    class Config:
        orm_mode = True

class BookingBase(BaseModel):
    user_id: int
    package_tour_id: int

class BookingCreate(BookingBase):
    pass

class Booking(BookingBase):
    id: int
    status: str
    class Config:
        orm_mode = True
