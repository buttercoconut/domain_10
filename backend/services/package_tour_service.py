"""Service layer for package tours."""

from sqlalchemy.orm import Session
from ..models.package_tour import PackageTour
from ..schemas.package_tour import PackageTourCreate, PackageTourOut

class PackageTourService:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(PackageTour).all()

    def get_by_id(self, tour_id: int):
        return self.db.query(PackageTour).filter(PackageTour.id == tour_id).first()

    def create(self, tour_in: PackageTourCreate):
        tour = PackageTour(**tour_in.dict())
        self.db.add(tour)
        self.db.commit()
        self.db.refresh(tour)
        return tour

    def delete(self, tour_id: int):
        tour = self.get_by_id(tour_id)
        if tour:
            self.db.delete(tour)
            self.db.commit()
            return True
        return False
