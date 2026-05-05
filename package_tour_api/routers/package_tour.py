from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..models.package_tour import PackageTour, Itinerary
from ..schemas.package_tour import PackageTourCreate, PackageTourRead, ItinerarySchema

router = APIRouter()

@router.post("/", response_model=PackageTourRead, status_code=status.HTTP_201_CREATED)
async def create_package_tour(tour: PackageTourCreate, db: Session = Depends(get_db)):
    db_tour = PackageTour(name=tour.name, description=tour.description, price=tour.price)
    db.add(db_tour)
    db.commit()
    db.refresh(db_tour)
    # Add itineraries
    for it in tour.itineraries:
        itinerary = Itinerary(day=it.day, activity=it.activity, package_tour_id=db_tour.id)
        db.add(itinerary)
    db.commit()
    db.refresh(db_tour)
    return db_tour

@router.get("/", response_model=list[PackageTourRead])
async def list_package_tours(db: Session = Depends(get_db)):
    return db.query(PackageTour).all()
