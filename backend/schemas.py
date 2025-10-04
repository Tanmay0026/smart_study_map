from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class RoomBase(BaseModel):
    name: str
    capacity: int
    resources: Optional[str] = None

class RoomCreate(RoomBase):
    pass

class RoomUpdate(BaseModel):
    name: Optional[str] = None
    capacity: Optional[int] = None
    resources: Optional[str] = None

class Room(RoomBase):
    id: int
    
    class Config:
        from_attributes = True

class BookingBase(BaseModel):
    student_name: str
    student_email: str
    room_id: int
    notes: Optional[str] = None

class BookingCreate(BookingBase):
    pass

class BookingUpdate(BaseModel):
    student_name: Optional[str] = None
    student_email: Optional[str] = None
    notes: Optional[str] = None
    status: Optional[str] = None

class Booking(BookingBase):
    id: int
    check_in_time: datetime
    check_out_time: Optional[datetime] = None
    status: str
    
    class Config:
        from_attributes = True

class BookingWithRoom(Booking):
    room: Room
