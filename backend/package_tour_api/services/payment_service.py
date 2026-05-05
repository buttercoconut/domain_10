from sqlalchemy.orm import Session
from ..models.payment import Payment
from ..schemas.payment import PaymentCreate, PaymentRead

class PaymentService:
    def __init__(self, db: Session):
        self.db = db

    def create_payment(self, payment: PaymentCreate) -> PaymentRead:
        db_payment = Payment(**payment.dict())
        self.db.add(db_payment)
        self.db.commit()
        self.db.refresh(db_payment)
        return db_payment

    def get_payment(self, payment_id: int) -> PaymentRead:
        return self.db.query(Payment).filter(Payment.id == payment_id).first()
