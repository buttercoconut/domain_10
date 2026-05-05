"""FastAPI router for booking endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..services.booking_service import BookingService
from ..schemas import BookingCreate, BookingOut, PaymentCreate, PaymentOut

router = APIRouter(prefix="/bookings", tags=["Bookings"])

@router.post("/", response_model=BookingOut, status_code=status.HTTP_201_CREATED)
async def create_booking(booking_in: BookingCreate, user_id: int = 1, db: Session = Depends(get_db)):
    # In a real app, user_id would come from auth context
    service = BookingService(db)
    return service.create_booking(user_id, booking_in)

@router.get("/my", response_model=list[BookingOut])
async def list_user_bookings(user_id: int = 1, db: Session = Depends(get_db)):
    service = BookingService(db)
    return service.get_user_bookings(user_id)

@router.post("/{booking_id}/pay", response_model=PaymentOut)
async def pay_booking(booking_id: int, payment_in: PaymentCreate, db: Session = Depends(get_db)):
    service = BookingService(db)
    try:
        return service.create_payment(booking_id, payment_in)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
