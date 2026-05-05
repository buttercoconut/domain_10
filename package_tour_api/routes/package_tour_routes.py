"""FastAPI router for package tour endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..services.package_tour_service import PackageTourService
from ..schemas.package_tour import PackageTourCreate, PackageTour as PackageTourSchema

router = APIRouter(prefix="/package_tours", tags=["Package Tours"])

@router.post("/", response_model=PackageTourSchema, status_code=status.HTTP_201_CREATED)
def create_package_tour(tour_in: PackageTourCreate, db: Session = Depends(get_db)):
    service = PackageTourService(db)
    return service.create_package_tour(tour_in)

@router.get("/", response_model=list[PackageTourSchema])
def list_package_tours(db: Session = Depends(get_db)):
    service = PackageTourService(db)
    return service.list_package_tours()

@router.get("/{tour_id}", response_model=PackageTourSchema)
def get_package_tour(tour_id: int, db: Session = Depends(get_db)):
    service = PackageTourService(db)
    tour = service.get_package_tour(tour_id)
    if not tour:
        raise HTTPException(status_code=404, detail="Package tour not found")
    return tour

@router.delete("/{tour_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_package_tour(tour_id: int, db: Session = Depends(get_db)):
    service = PackageTourService(db)
    service.delete_package_tour(tour_id)
    return None
