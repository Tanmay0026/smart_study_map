from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
import uvicorn

from database import get_db, engine
from models import Base
from crud import get_rooms, create_room, update_room, delete_room, get_room, get_bookings, create_booking, get_booking, update_booking, check_out_booking, cancel_booking, delete_booking, get_active_bookings, get_room_bookings
from schemas import Room, RoomCreate, RoomUpdate, Booking, BookingCreate, BookingUpdate, BookingWithRoom
from seed import generate_sample_data

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Smart Study Map API",
    description="API for managing study rooms and resources",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "ok"}

@app.get("/rooms", response_model=List[Room])
async def list_rooms(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all rooms"""
    rooms = get_rooms(db, skip=skip, limit=limit)
    return rooms

@app.post("/rooms", response_model=Room)
async def add_room(room: RoomCreate, db: Session = Depends(get_db)):
    """Add a new room"""
    return create_room(db=db, room=room)

@app.get("/rooms/{room_id}", response_model=Room)
async def get_room_by_id(room_id: int, db: Session = Depends(get_db)):
    """Get a specific room by ID"""
    room = get_room(db, room_id=room_id)
    if room is None:
        raise HTTPException(status_code=404, detail="Room not found")
    return room

@app.put("/rooms/{room_id}", response_model=Room)
async def update_room_by_id(room_id: int, room: RoomUpdate, db: Session = Depends(get_db)):
    """Update a room by ID"""
    existing_room = get_room(db, room_id=room_id)
    if existing_room is None:
        raise HTTPException(status_code=404, detail="Room not found")
    return update_room(db=db, room_id=room_id, room=room)

@app.delete("/rooms/{room_id}")
async def delete_room_by_id(room_id: int, db: Session = Depends(get_db)):
    """Delete a room by ID"""
    existing_room = get_room(db, room_id=room_id)
    if existing_room is None:
        raise HTTPException(status_code=404, detail="Room not found")
    delete_room(db=db, room_id=room_id)
    return {"message": "Room deleted successfully"}

@app.post("/admin/generate-sample-data")
async def generate_sample_rooms(db: Session = Depends(get_db)):
    """Generate sample rooms and store in database"""
    try:
        generate_sample_data(db)
        return {"message": "Sample data generated successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating sample data: {str(e)}")

# Booking endpoints
@app.get("/bookings", response_model=List[BookingWithRoom])
async def list_bookings(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all bookings"""
    bookings = get_bookings(db, skip=skip, limit=limit)
    return bookings

@app.get("/bookings/active", response_model=List[BookingWithRoom])
async def list_active_bookings(db: Session = Depends(get_db)):
    """Get all active bookings"""
    bookings = get_active_bookings(db)
    return bookings

@app.get("/bookings/room/{room_id}", response_model=List[BookingWithRoom])
async def list_room_bookings(room_id: int, db: Session = Depends(get_db)):
    """Get all bookings for a specific room"""
    bookings = get_room_bookings(db, room_id=room_id)
    return bookings

@app.post("/bookings", response_model=BookingWithRoom)
async def add_booking(booking: BookingCreate, db: Session = Depends(get_db)):
    """Create a new booking"""
    # Check if room exists
    room = get_room(db, room_id=booking.room_id)
    if room is None:
        raise HTTPException(status_code=404, detail="Room not found")
    
    return create_booking(db=db, booking=booking)

@app.get("/bookings/{booking_id}", response_model=BookingWithRoom)
async def get_booking_by_id(booking_id: int, db: Session = Depends(get_db)):
    """Get a specific booking by ID"""
    booking = get_booking(db, booking_id=booking_id)
    if booking is None:
        raise HTTPException(status_code=404, detail="Booking not found")
    return booking

@app.put("/bookings/{booking_id}", response_model=BookingWithRoom)
async def update_booking_by_id(booking_id: int, booking: BookingUpdate, db: Session = Depends(get_db)):
    """Update a booking by ID"""
    existing_booking = get_booking(db, booking_id=booking_id)
    if existing_booking is None:
        raise HTTPException(status_code=404, detail="Booking not found")
    return update_booking(db=db, booking_id=booking_id, booking=booking)

@app.post("/bookings/{booking_id}/checkout", response_model=BookingWithRoom)
async def checkout_booking(booking_id: int, db: Session = Depends(get_db)):
    """Check out a booking"""
    existing_booking = get_booking(db, booking_id=booking_id)
    if existing_booking is None:
        raise HTTPException(status_code=404, detail="Booking not found")
    if existing_booking.status != "active":
        raise HTTPException(status_code=400, detail="Only active bookings can be checked out")
    return check_out_booking(db=db, booking_id=booking_id)

@app.post("/bookings/{booking_id}/cancel", response_model=BookingWithRoom)
async def cancel_booking_by_id(booking_id: int, db: Session = Depends(get_db)):
    """Cancel a booking"""
    existing_booking = get_booking(db, booking_id=booking_id)
    if existing_booking is None:
        raise HTTPException(status_code=404, detail="Booking not found")
    if existing_booking.status != "active":
        raise HTTPException(status_code=400, detail="Only active bookings can be cancelled")
    return cancel_booking(db=db, booking_id=booking_id)

@app.delete("/bookings/{booking_id}")
async def delete_booking_by_id(booking_id: int, db: Session = Depends(get_db)):
    """Delete a booking by ID"""
    existing_booking = get_booking(db, booking_id=booking_id)
    if existing_booking is None:
        raise HTTPException(status_code=404, detail="Booking not found")
    delete_booking(db=db, booking_id=booking_id)
    return {"message": "Booking deleted successfully"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
