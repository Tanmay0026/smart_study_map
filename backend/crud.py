from sqlalchemy.orm import Session
from typing import List, Optional
from models import Room, Booking
from schemas import RoomCreate, RoomUpdate, BookingCreate, BookingUpdate
from datetime import datetime

def get_room(db: Session, room_id: int) -> Optional[Room]:
    """Get a room by ID"""
    return db.query(Room).filter(Room.id == room_id).first()

def get_rooms(db: Session, skip: int = 0, limit: int = 100) -> List[Room]:
    """Get all rooms with pagination"""
    return db.query(Room).offset(skip).limit(limit).all()

def create_room(db: Session, room: RoomCreate) -> Room:
    """Create a new room"""
    db_room = Room(
        name=room.name,
        capacity=room.capacity,
        resources=room.resources
    )
    db.add(db_room)
    db.commit()
    db.refresh(db_room)
    return db_room

def update_room(db: Session, room_id: int, room: RoomUpdate) -> Room:
    """Update an existing room"""
    db_room = db.query(Room).filter(Room.id == room_id).first()
    if db_room:
        update_data = room.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_room, field, value)
        db.commit()
        db.refresh(db_room)
    return db_room

def delete_room(db: Session, room_id: int) -> bool:
    """Delete a room"""
    db_room = db.query(Room).filter(Room.id == room_id).first()
    if db_room:
        db.delete(db_room)
        db.commit()
        return True
    return False

# Booking CRUD operations
def get_booking(db: Session, booking_id: int) -> Optional[Booking]:
    """Get a booking by ID"""
    return db.query(Booking).filter(Booking.id == booking_id).first()

def get_bookings(db: Session, skip: int = 0, limit: int = 100) -> List[Booking]:
    """Get all bookings with pagination"""
    return db.query(Booking).offset(skip).limit(limit).all()

def get_active_bookings(db: Session) -> List[Booking]:
    """Get all active bookings"""
    return db.query(Booking).filter(Booking.status == "active").all()

def get_room_bookings(db: Session, room_id: int) -> List[Booking]:
    """Get all bookings for a specific room"""
    return db.query(Booking).filter(Booking.room_id == room_id).all()

def create_booking(db: Session, booking: BookingCreate) -> Booking:
    """Create a new booking"""
    db_booking = Booking(
        student_name=booking.student_name,
        student_email=booking.student_email,
        room_id=booking.room_id,
        notes=booking.notes,
        check_in_time=datetime.utcnow(),
        status="active"
    )
    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)
    return db_booking

def update_booking(db: Session, booking_id: int, booking: BookingUpdate) -> Optional[Booking]:
    """Update an existing booking"""
    db_booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if db_booking:
        update_data = booking.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_booking, field, value)
        db.commit()
        db.refresh(db_booking)
    return db_booking

def check_out_booking(db: Session, booking_id: int) -> Optional[Booking]:
    """Check out a booking (set check_out_time and status to completed)"""
    db_booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if db_booking and db_booking.status == "active":
        db_booking.check_out_time = datetime.utcnow()
        db_booking.status = "completed"
        db.commit()
        db.refresh(db_booking)
    return db_booking

def cancel_booking(db: Session, booking_id: int) -> Optional[Booking]:
    """Cancel a booking"""
    db_booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if db_booking and db_booking.status == "active":
        db_booking.status = "cancelled"
        db.commit()
        db.refresh(db_booking)
    return db_booking

def delete_booking(db: Session, booking_id: int) -> bool:
    """Delete a booking"""
    db_booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if db_booking:
        db.delete(db_booking)
        db.commit()
        return True
    return False
