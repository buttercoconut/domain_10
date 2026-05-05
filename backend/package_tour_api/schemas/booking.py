from pydantic import BaseModel
from typing import Optional

class BookingBase(BaseModel):
    user_id: int
    package_tour_id: int
    total_price: float

class BookingCreate(BookingBase):
    pass

class BookingRead(BookingBase):
    id: int
    class Config:
        orm_mode = True
