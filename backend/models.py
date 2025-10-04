from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class Room(Base):
    __tablename__ = "rooms"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, index=True)
    capacity = Column(Integer, nullable=False)
    resources = Column(Text, nullable=True)
    
    # Relationship to bookings
    bookings = relationship("Booking", back_populates="room")
    
    def __repr__(self):
        return f"<Room(id={self.id}, name='{self.name}', capacity={self.capacity})>"

class Booking(Base):
    __tablename__ = "bookings"
    
    id = Column(Integer, primary_key=True, index=True)
    student_name = Column(String(100), nullable=False)
    student_email = Column(String(100), nullable=False)
    room_id = Column(Integer, ForeignKey("rooms.id"), nullable=False)
    check_in_time = Column(DateTime, nullable=False, default=datetime.utcnow)
    check_out_time = Column(DateTime, nullable=True)
    status = Column(String(20), nullable=False, default="active")  # active, completed, cancelled
    notes = Column(Text, nullable=True)
    
    # Relationship to room
    room = relationship("Room", back_populates="bookings")
    
    def __repr__(self):
        return f"<Booking(id={self.id}, student='{self.student_name}', room_id={self.room_id})>"
