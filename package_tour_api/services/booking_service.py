"""Service layer for booking and payment operations."""

from sqlalchemy.orm import Session
from ..models import Booking, Payment, PackageTour, User
from ..schemas import BookingCreate, BookingOut, PaymentCreate, PaymentOut
from datetime import datetime

class BookingService:
    def __init__(self, db: Session):
        self.db = db

    def create_booking(self, user_id: int, booking_in: BookingCreate) -> BookingOut:
        # Verify package exists
        package = self.db.query(PackageTour).filter(PackageTour.id == booking_in.package_tour_id).first()
        if not package:
            raise ValueError("PackageTour not found")
        booking = Booking(user_id=user_id, package_tour_id=booking_in.package_tour_id, status="pending")
        self.db.add(booking)
        self.db.commit()
        self.db.refresh(booking)
        return BookingOut.from_orm(booking)

    def get_user_bookings(self, user_id: int) -> list[BookingOut]:
        bookings = self.db.query(Booking).filter(Booking.user_id == user_id).all()
        return [BookingOut.from_orm(b) for b in bookings]

    def create_payment(self, booking_id: int, payment_in: PaymentCreate) -> PaymentOut:
        booking = self.db.query(Booking).filter(Booking.id == booking_id).first()
        if not booking:
            raise ValueError("Booking not found")
        payment = Payment(booking_id=booking_id, amount=booking.package_tour.price, payment_method=payment_in.payment_method, status="completed", transaction_id=f"TXN{datetime.utcnow().timestamp()}", paid_at=datetime.utcnow())
        self.db.add(payment)
        booking.status = "confirmed"
        self.db.commit()
        self.db.refresh(payment)
        return PaymentOut.from_orm(payment)
