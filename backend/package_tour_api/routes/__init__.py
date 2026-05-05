"""API routes for package tour operations."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas, services

router = APIRouter(prefix="/package-tours", tags=["package-tours"])

@router.post("/", response_model=schemas.PackageTourOut)
def create_package_tour(tour_in: schemas.PackageTourCreate, db: Session = Depends(get_db)):
    return services.create_package_tour(db, tour_in)

@router.get("/", response_model=list[schemas.PackageTourOut])
def list_package_tours(db: Session = Depends(get_db)):
    tours = db.query(models.PackageTour).all()
    return tours

# Booking routes
@router.post("/bookings", response_model=schemas.BookingOut)
def create_booking(booking_in: schemas.BookingCreate, db: Session = Depends(get_db)):
    # For demo, assume user_id=1
    user_id = 1
    booking = services.create_booking(db, user_id, booking_in)
    return booking

# Payment route (placeholder)
@router.post("/payments", status_code=status.HTTP_201_CREATED)
def process_payment(booking_id: int, amount: float, provider: str, transaction_id: str, db: Session = Depends(get_db)):
    payment = services.process_payment(db, booking_id, amount, provider, transaction_id)
    return {"payment_id": payment.id}
