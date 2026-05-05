"""SQLAlchemy models for the package tour domain."""

from sqlalchemy import Column, Integer, String, Text, Float, ForeignKey
from sqlalchemy.orm import relationship

from .database import Base

class PackageTour(Base):
    __tablename__ = "package_tours"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    price = Column(Float, nullable=False)
    # One-to-many with Itinerary
    itineraries = relationship("Itinerary", back_populates="package_tour", cascade="all, delete-orphan")

class Itinerary(Base):
    __tablename__ = "itineraries"

    id = Column(Integer, primary_key=True, index=True)
    package_tour_id = Column(Integer, ForeignKey("package_tours.id"), nullable=False)
    day = Column(Integer, nullable=False)
    activity = Column(String(255), nullable=False)
    package_tour = relationship("PackageTour", back_populates="itineraries")

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    # One-to-many with Booking
    bookings = relationship("Booking", back_populates="user", cascade="all, delete-orphan")

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    package_tour_id = Column(Integer, ForeignKey("package_tours.id"), nullable=False)
    status = Column(String(50), default="pending")
    user = relationship("User", back_populates="bookings")
    package_tour = relationship("PackageTour")
    payment = relationship("Payment", uselist=False, back_populates="booking", cascade="all, delete-orphan")

class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    booking_id = Column(Integer, ForeignKey("bookings.id"), nullable=False)
    amount = Column(Float, nullable=False)
    transaction_id = Column(String(255), unique=True)
    status = Column(String(50), default="pending")
    booking = relationship("Booking", back_populates="payment")
