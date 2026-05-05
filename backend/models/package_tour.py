"""SQLAlchemy models for the package tour domain."""

from sqlalchemy import Column, Integer, String, Text, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from .database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Integer, default=1)
    bookings = relationship("Booking", back_populates="user")

class PackageTour(Base):
    __tablename__ = "package_tours"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    price = Column(Float, nullable=False)
    itinerary = Column(Text)  # JSON string or simple text
    bookings = relationship("Booking", back_populates="package_tour")

class Booking(Base):
    __tablename__ = "bookings"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    package_tour_id = Column(Integer, ForeignKey("package_tours.id"))
    created_at = Column(DateTime)
    payment = relationship("Payment", uselist=False, back_populates="booking")
    user = relationship("User", back_populates="bookings")
    package_tour = relationship("PackageTour", back_populates="bookings")

class Payment(Base):
    __tablename__ = "payments"
    id = Column(Integer, primary_key=True, index=True)
    booking_id = Column(Integer, ForeignKey("bookings.id"))
    amount = Column(Float, nullable=False)
    status = Column(String(50), nullable=False)
    payment_date = Column(DateTime)
    booking = relationship("Booking", back_populates="payment")
