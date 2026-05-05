"""Payment service placeholder."""
from sqlalchemy.orm import Session
from ..models.package_tour import Payment

class PaymentService:
    def __init__(self, db: Session):
        self.db = db

    def create_payment(self, booking_id: int, amount: float) -> Payment:
        payment = Payment(booking_id=booking_id, amount=amount, status="completed")
        self.db.add(payment)
        self.db.commit()
        self.db.refresh(payment)
        return payment
