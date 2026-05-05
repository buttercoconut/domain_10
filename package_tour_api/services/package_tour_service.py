"""Service layer for package tour operations."""

from sqlalchemy.orm import Session
from .database import get_db
from ..models.package_tour import PackageTour, Itinerary
from ..schemas.package_tour import PackageTourCreate, PackageTour as PackageTourSchema
from typing import List

class PackageTourService:
    def __init__(self, db: Session):
        self.db = db

    def create_package_tour(self, tour_in: PackageTourCreate) -> PackageTourSchema:
        tour = PackageTour(name=tour_in.name, description=tour_in.description, price=tour_in.price)
        self.db.add(tour)
        self.db.flush()  # get id
        for it in tour_in.itineraries:
            itinerary = Itinerary(package_tour_id=tour.id, day=it.day, activity=it.activity)
            self.db.add(itinerary)
        self.db.commit()
        self.db.refresh(tour)
        return tour

    def get_package_tour(self, tour_id: int) -> PackageTourSchema:
        return self.db.query(PackageTour).filter(PackageTour.id == tour_id).first()

    def list_package_tours(self) -> List[PackageTourSchema]:
        return self.db.query(PackageTour).all()

    def delete_package_tour(self, tour_id: int) -> None:
        tour = self.db.query(PackageTour).filter(PackageTour.id == tour_id).first()
        if tour:
            self.db.delete(tour)
            self.db.commit()
