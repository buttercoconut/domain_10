"""FastAPI router for package tour endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..services.package_tour_service import PackageTourService
from ..schemas import PackageTourCreate, PackageTourOut

router = APIRouter(prefix="/tours", tags=["Package Tours"])

@router.get("/", response_model=list[PackageTourOut])
async def list_tours(db: Session = Depends(get_db)):
    service = PackageTourService(db)
    return service.get_all()

@router.post("/", response_model=PackageTourOut, status_code=status.HTTP_201_CREATED)
async def create_tour(tour_in: PackageTourCreate, db: Session = Depends(get_db)):
    service = PackageTourService(db)
    return service.create(tour_in)

@router.get("/{tour_id}", response_model=PackageTourOut)
async def get_tour(tour_id: int, db: Session = Depends(get_db)):
    service = PackageTourService(db)
    try:
        return service.get_by_id(tour_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="PackageTour not found")
