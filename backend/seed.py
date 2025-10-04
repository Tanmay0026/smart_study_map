from sqlalchemy.orm import Session
from models import Room

def generate_sample_data(db: Session):
    """Generate sample rooms and store in database"""
    
    # Clear existing data
    db.query(Room).delete()
    db.commit()
    
    # Sample rooms data
    sample_rooms = [
        {
            "name": "Quiet Study Room A",
            "capacity": 4,
            "resources": "Whiteboard, Projector, WiFi, Power outlets"
        },
        {
            "name": "Group Study Room B",
            "capacity": 8,
            "resources": "Large table, Whiteboard, WiFi, Power outlets, TV screen"
        },
        {
            "name": "Computer Lab 1",
            "capacity": 20,
            "resources": "20 Desktop computers, Projector, WiFi, Printer access"
        },
        {
            "name": "Reading Room",
            "capacity": 12,
            "resources": "Comfortable chairs, Reading lamps, WiFi, Quiet environment"
        },
        {
            "name": "Presentation Room",
            "capacity": 15,
            "resources": "Large screen, Microphone, WiFi, Presentation tools"
        },
        {
            "name": "Collaboration Space",
            "capacity": 6,
            "resources": "Round table, Whiteboard, WiFi, Power outlets, Coffee machine"
        },
        {
            "name": "Silent Study Zone",
            "capacity": 10,
            "resources": "Individual desks, WiFi, Power outlets, Noise-canceling environment"
        },
        {
            "name": "Research Lab",
            "capacity": 8,
            "resources": "Research computers, Printer, Scanner, WiFi, Reference materials"
        }
    ]
    
    # Add sample rooms to database
    for room_data in sample_rooms:
        room = Room(**room_data)
        db.add(room)
    
    db.commit()
    print(f"Generated {len(sample_rooms)} sample rooms")
