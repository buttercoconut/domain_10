"""FastAPI router for package tour endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..services.package_tour_service import PackageTourService
from ..schemas.package_tour import PackageTourCreate, PackageTourSchema
from ..database import get_db

router = APIRouter(prefix="/package-tours", tags=["package-tours"])

@router.post("/", response_model=PackageTourSchema, status_code=status.HTTP_201_CREATED)
def create_package_tour(pkg_in: PackageTourCreate, db: Session = Depends(get_db)):
    service = PackageTourService(db)
    pkg = service.create_package_tour(pkg_in)
    return pkg

@router.get("/", response_model=list[PackageTourSchema])
def list_package_tours(db: Session = Depends(get_db)):
    service = PackageTourService(db)
    return service.list_package_tours()

@router.get("/{pkg_id}", response_model=PackageTourSchema)
def get_package_tour(pkg_id: int, db: Session = Depends(get_db)):
    service = PackageTourService(db)
    pkg = service.get_package_tour(pkg_id)
    if not pkg:
        raise HTTPException(status_code=404, detail="Package tour not found")
    return pkg
