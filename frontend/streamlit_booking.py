import streamlit as st
import requests
import pandas as pd
from typing import List, Dict, Any
from datetime import datetime, timedelta
import time

# Configuration
API_BASE_URL = "http://localhost:8000"

def check_api_health() -> bool:
    """Check if the API is running"""
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        return response.status_code == 200
    except requests.exceptions.RequestException:
        return False

def fetch_rooms() -> List[Dict[str, Any]]:
    """Fetch rooms from the API"""
    try:
        response = requests.get(f"{API_BASE_URL}/rooms")
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"Error fetching rooms: {str(e)}")
        return []

def fetch_active_bookings() -> List[Dict[str, Any]]:
    """Fetch active bookings from the API"""
    try:
        response = requests.get(f"{API_BASE_URL}/bookings/active")
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"Error fetching bookings: {str(e)}")
        return []

def create_booking(booking_data: Dict[str, Any]) -> bool:
    """Create a new booking"""
    try:
        response = requests.post(f"{API_BASE_URL}/bookings", json=booking_data)
        response.raise_for_status()
        return True
    except requests.exceptions.RequestException as e:
        st.error(f"Error creating booking: {str(e)}")
        return False

def checkout_booking(booking_id: int) -> bool:
    """Check out a booking"""
    try:
        response = requests.post(f"{API_BASE_URL}/bookings/{booking_id}/checkout")
        response.raise_for_status()
        return True
    except requests.exceptions.RequestException as e:
        st.error(f"Error checking out booking: {str(e)}")
        return False

def cancel_booking(booking_id: int) -> bool:
    """Cancel a booking"""
    try:
        response = requests.post(f"{API_BASE_URL}/bookings/{booking_id}/cancel")
        response.raise_for_status()
        return True
    except requests.exceptions.RequestException as e:
        st.error(f"Error cancelling booking: {str(e)}")
        return False

def main():
    st.set_page_config(
        page_title="Smart Study Map - Booking System",
        page_icon="📅",
        layout="wide"
    )
    
    st.title("📅 Smart Study Map - Booking System")
    st.markdown("Book and manage your study room reservations")
    
    # Check API health
    if not check_api_health():
        st.error("⚠️ Backend API is not running. Please start the FastAPI server first.")
        st.info("Run: `python start_backend.py`")
        return
    
    # Sidebar for navigation
    st.sidebar.header("📋 Navigation")
    page = st.sidebar.selectbox("Choose a page:", ["Book a Room", "My Bookings", "Room Status"])
    
    if page == "Book a Room":
        show_booking_page()
    elif page == "My Bookings":
        show_my_bookings_page()
    elif page == "Room Status":
        show_room_status_page()

def show_booking_page():
    """Show the room booking page"""
    st.subheader("📅 Book a Study Room")
    
    # Fetch rooms
    with st.spinner("Loading available rooms..."):
        rooms = fetch_rooms()
    
    if not rooms:
        st.warning("No rooms available. Please contact the administrator.")
        return
    
    # Room selection
    room_options = {f"{room['name']} (Capacity: {room['capacity']})": room['id'] for room in rooms}
    selected_room_name = st.selectbox("Select a room:", list(room_options.keys()))
    selected_room_id = room_options[selected_room_name]
    
    # Get room details
    selected_room = next(room for room in rooms if room['id'] == selected_room_id)
    
    # Display room information
    col1, col2 = st.columns(2)
    with col1:
        st.info(f"**Room:** {selected_room['name']}")
        st.info(f"**Capacity:** {selected_room['capacity']} people")
    with col2:
        if selected_room['resources']:
            st.info(f"**Resources:** {selected_room['resources']}")
    
    # Booking form
    st.markdown("---")
    st.markdown("### 📝 Booking Details")
    
    with st.form("booking_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            student_name = st.text_input("Your Name", placeholder="Enter your full name")
            student_email = st.text_input("Email Address", placeholder="your.email@example.com")
        
        with col2:
            notes = st.text_area("Notes (Optional)", placeholder="Any special requirements or notes...", height=100)
        
        submitted = st.form_submit_button("📅 Book This Room", type="primary")
        
        if submitted:
            if student_name and student_email:
                booking_data = {
                    "student_name": student_name,
                    "student_email": student_email,
                    "room_id": selected_room_id,
                    "notes": notes if notes else None
                }
                
                if create_booking(booking_data):
                    st.success(f"✅ Successfully booked {selected_room['name']}!")
                    st.balloons()
                    time.sleep(2)
                    st.rerun()
                else:
                    st.error("Failed to create booking. Please try again.")
            else:
                st.error("Please fill in your name and email address.")

def show_my_bookings_page():
    """Show the user's bookings page"""
    st.subheader("📋 My Bookings")
    
    # Fetch active bookings
    with st.spinner("Loading your bookings..."):
        bookings = fetch_active_bookings()
    
    if not bookings:
        st.info("You have no active bookings.")
        return
    
    # Display bookings
    for booking in bookings:
        with st.container():
            col1, col2, col3 = st.columns([3, 1, 1])
            
            with col1:
                st.markdown(f"### {booking['room']['name']}")
                st.markdown(f"**Student:** {booking['student_name']}")
                st.markdown(f"**Email:** {booking['student_email']}")
                st.markdown(f"**Check-in:** {booking['check_in_time'][:19]}")
                if booking['notes']:
                    st.markdown(f"**Notes:** {booking['notes']}")
            
            with col2:
                st.metric("Room ID", booking['room']['id'])
                st.metric("Capacity", f"{booking['room']['capacity']} people")
            
            with col3:
                if st.button(f"Check Out", key=f"checkout_{booking['id']}"):
                    if checkout_booking(booking['id']):
                        st.success("Checked out successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to check out.")
                
                if st.button(f"Cancel", key=f"cancel_{booking['id']}"):
                    if cancel_booking(booking['id']):
                        st.success("Booking cancelled!")
                        st.rerun()
                    else:
                        st.error("Failed to cancel booking.")
            
            st.divider()

def show_room_status_page():
    """Show room status and availability"""
    st.subheader("🏢 Room Status & Availability")
    
    # Fetch rooms and bookings
    with st.spinner("Loading room status..."):
        rooms = fetch_rooms()
        active_bookings = fetch_active_bookings()
    
    if not rooms:
        st.warning("No rooms available.")
        return
    
    # Create booking lookup
    booking_lookup = {booking['room_id']: booking for booking in active_bookings}
    
    # Display room status
    for room in rooms:
        with st.container():
            col1, col2, col3 = st.columns([3, 1, 1])
            
            with col1:
                st.markdown(f"### {room['name']}")
                if room['resources']:
                    st.markdown(f"**Resources:** {room['resources']}")
                
                # Check if room is booked
                if room['id'] in booking_lookup:
                    booking = booking_lookup[room['id']]
                    st.warning(f"🔒 **Currently booked by:** {booking['student_name']}")
                    st.info(f"**Check-in time:** {booking['check_in_time'][:19]}")
                else:
                    st.success("✅ **Available**")
            
            with col2:
                st.metric("Capacity", f"{room['capacity']} people")
                st.metric("Room ID", room['id'])
            
            with col3:
                if room['id'] in booking_lookup:
                    st.markdown("**Status:** 🔒 Booked")
                else:
                    st.markdown("**Status:** ✅ Available")
            
            st.divider()
    
    # Summary
    total_rooms = len(rooms)
    booked_rooms = len(booking_lookup)
    available_rooms = total_rooms - booked_rooms
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Rooms", total_rooms)
    with col2:
        st.metric("Available", available_rooms)
    with col3:
        st.metric("Booked", booked_rooms)

if __name__ == "__main__":
    main()
