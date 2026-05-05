from sqlalchemy import Column, Integer, ForeignKey, DateTime, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from ..database.database import Base

class Booking(Base):
    __tablename__ = "bookings"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    package_tour_id = Column(Integer, ForeignKey("package_tours.id"))
    booking_date = Column(DateTime, default=datetime.utcnow)
    total_price = Column(Float, nullable=False)

    user = relationship("User", back_populates="bookings")
    package_tour = relationship("PackageTour")
    payment = relationship("Payment", uselist=False, back_populates="booking", cascade="all, delete-orphan")
