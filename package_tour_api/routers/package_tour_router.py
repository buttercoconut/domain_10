# routers/package_tour_router.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.package_tour import PackageTourCreate, PackageTour
from ..services.package_tour_service import PackageTourService

router = APIRouter(prefix="/package_tours", tags=["Package Tours"])

@router.post("/", response_model=PackageTour, status_code=status.HTTP_201_CREATED)
def create_package_tour(pkg_in: PackageTourCreate, db: Session = Depends(get_db)):
    service = PackageTourService(db)
    try:
        pkg = service.create_package_tour(pkg_in)
        return pkg
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=list[PackageTour])
def read_package_tours(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    service = PackageTourService(db)
    return service.search_package_tours(skip=skip, limit=limit)
