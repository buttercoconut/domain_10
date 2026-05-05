"""Service layer for business logic."""

from sqlalchemy.orm import Session
from .database import get_db
from ..models.package_tour import PackageTour, Itinerary
from ..schemas.package_tour import PackageTourCreate, PackageTourSchema

class PackageTourService:
    def __init__(self, db: Session):
        self.db = db

    def create_package_tour(self, pkg_in: PackageTourCreate) -> PackageTour:
        pkg = PackageTour(name=pkg_in.name, description=pkg_in.description, price=pkg_in.price)
        self.db.add(pkg)
        self.db.flush()  # get id
        for it in pkg_in.itineraries:
            itinerary = Itinerary(package_tour_id=pkg.id, day=it.day, activity=it.activity)
            self.db.add(itinerary)
        self.db.commit()
        self.db.refresh(pkg)
        return pkg

    def get_package_tour(self, pkg_id: int) -> PackageTour:
        return self.db.query(PackageTour).filter(PackageTour.id == pkg_id).first()

    def list_package_tours(self):
        return self.db.query(PackageTour).all()
