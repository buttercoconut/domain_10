from sqlalchemy.orm import Session
from ..models.booking import Booking
from ..schemas.booking import BookingCreate, BookingRead

class BookingService:
    def __init__(self, db: Session):
        self.db = db

    def create_booking(self, booking: BookingCreate) -> BookingRead:
        db_booking = Booking(**booking.dict())
        self.db.add(db_booking)
        self.db.commit()
        self.db.refresh(db_booking)
        return db_booking

    def get_booking(self, booking_id: int) -> BookingRead:
        return self.db.query(Booking).filter(Booking.id == booking_id).first()
