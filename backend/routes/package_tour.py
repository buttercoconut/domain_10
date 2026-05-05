"""FastAPI router for package tours."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..services.package_tour_service import PackageTourService
from ..schemas.package_tour import PackageTourCreate, PackageTourOut

router = APIRouter(prefix="/tours", tags=["Package Tours"])

@router.get("/", response_model=list[PackageTourOut])
async def read_tours(db: Session = Depends(get_db)):
    service = PackageTourService(db)
    return service.get_all()

@router.post("/", response_model=PackageTourOut, status_code=status.HTTP_201_CREATED)
async def create_tour(tour_in: PackageTourCreate, db: Session = Depends(get_db)):
    service = PackageTourService(db)
    return service.create(tour_in)

@router.get("/{tour_id}", response_model=PackageTourOut)
async def read_tour(tour_id: int, db: Session = Depends(get_db)):
    service = PackageTourService(db)
    tour = service.get_by_id(tour_id)
    if not tour:
        raise HTTPException(status_code=404, detail="Tour not found")
    return tour

@router.delete("/{tour_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_tour(tour_id: int, db: Session = Depends(get_db)):
    service = PackageTourService(db)
    if not service.delete(tour_id):
        raise HTTPException(status_code=404, detail="Tour not found")
    return
