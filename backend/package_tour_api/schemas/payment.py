from pydantic import BaseModel

class PaymentBase(BaseModel):
    booking_id: int
    amount: float
    method: str
    status: str

class PaymentCreate(PaymentBase):
    pass

class PaymentRead(PaymentBase):
    id: int
    class Config:
        orm_mode = True
