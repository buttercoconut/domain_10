from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class PackageTour(Base):
    __tablename__ = "package_tours"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String)
    price = Column(Float, nullable=False)
    # relationship to itinerary
    itineraries = relationship("Itinerary", back_populates="package_tour")

class Itinerary(Base):
    __tablename__ = "itineraries"
    id = Column(Integer, primary_key=True, index=True)
    package_tour_id = Column(Integer, ForeignKey("package_tours.id"))
    day = Column(Integer)
    activity = Column(String)
    package_tour = relationship("PackageTour", back_populates="itineraries")

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)

class Booking(Base):
    __tablename__ = "bookings"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    package_tour_id = Column(Integer, ForeignKey("package_tours.id"))
    status = Column(String, default="pending")
    user = relationship("User")
    package_tour = relationship("PackageTour")

class Payment(Base):
    __tablename__ = "payments"
    id = Column(Integer, primary_key=True, index=True)
    booking_id = Column(Integer, ForeignKey("bookings.id"))
    amount = Column(Float)
    status = Column(String)
    booking = relationship("Booking")
