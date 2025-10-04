import streamlit as st
import requests
import pandas as pd
from typing import List, Dict, Any, Optional
import json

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

def create_room(room_data: Dict[str, Any]) -> bool:
    """Create a new room"""
    try:
        response = requests.post(f"{API_BASE_URL}/rooms", json=room_data)
        response.raise_for_status()
        return True
    except requests.exceptions.RequestException as e:
        st.error(f"Error creating room: {str(e)}")
        return False

def update_room(room_id: int, room_data: Dict[str, Any]) -> bool:
    """Update an existing room"""
    try:
        response = requests.put(f"{API_BASE_URL}/rooms/{room_id}", json=room_data)
        response.raise_for_status()
        return True
    except requests.exceptions.RequestException as e:
        st.error(f"Error updating room: {str(e)}")
        return False

def delete_room(room_id: int) -> bool:
    """Delete a room"""
    try:
        response = requests.delete(f"{API_BASE_URL}/rooms/{room_id}")
        response.raise_for_status()
        return True
    except requests.exceptions.RequestException as e:
        st.error(f"Error deleting room: {str(e)}")
        return False

def generate_sample_data() -> bool:
    """Generate sample data"""
    try:
        response = requests.post(f"{API_BASE_URL}/admin/generate-sample-data")
        response.raise_for_status()
        return True
    except requests.exceptions.RequestException as e:
        st.error(f"Error generating sample data: {str(e)}")
        return False

def main():
    st.set_page_config(
        page_title="Smart Study Map - Admin Dashboard",
        page_icon="⚙️",
        layout="wide"
    )
    
    st.title("⚙️ Smart Study Map - Admin Dashboard")
    st.markdown("Manage study rooms and system settings")
    
    # Check API health
    if not check_api_health():
        st.error("⚠️ Backend API is not running. Please start the FastAPI server first.")
        st.info("Run: `uvicorn backend.main:app --reload`")
        return
    
    # Sidebar for actions
    st.sidebar.header("🛠️ Actions")
    
    # Generate sample data button
    if st.sidebar.button("🌱 Generate Sample Data", type="primary"):
        with st.spinner("Generating sample data..."):
            if generate_sample_data():
                st.success("Sample data generated successfully!")
                st.rerun()
            else:
                st.error("Failed to generate sample data")
    
    st.sidebar.markdown("---")
    
    # Main content area
    tab1, tab2, tab3 = st.tabs(["📋 View Rooms", "➕ Add Room", "✏️ Edit Room"])
    
    # Tab 1: View Rooms
    with tab1:
        st.subheader("📋 All Rooms")
        
        # Fetch and display rooms
        with st.spinner("Loading rooms..."):
            rooms = fetch_rooms()
        
        if not rooms:
            st.warning("No rooms found. Generate sample data or add a new room.")
        else:
            # Convert to DataFrame for better display
            df = pd.DataFrame(rooms)
            
            # Display rooms table
            st.dataframe(
                df,
                use_container_width=True,
                column_config={
                    "id": st.column_config.NumberColumn("ID", width="small"),
                    "name": st.column_config.TextColumn("Room Name", width="medium"),
                    "capacity": st.column_config.NumberColumn("Capacity", width="small"),
                    "resources": st.column_config.TextColumn("Resources", width="large")
                }
            )
            
            # Delete room section
            st.subheader("🗑️ Delete Room")
            room_to_delete = st.selectbox(
                "Select room to delete:",
                options=[(room['id'], room['name']) for room in rooms],
                format_func=lambda x: f"ID {x[0]}: {x[1]}"
            )
            
            if st.button("Delete Room", type="secondary"):
                if room_to_delete:
                    if delete_room(room_to_delete[0]):
                        st.success(f"Room '{room_to_delete[1]}' deleted successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to delete room")
    
    # Tab 2: Add Room
    with tab2:
        st.subheader("➕ Add New Room")
        
        with st.form("add_room_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                room_name = st.text_input("Room Name", placeholder="e.g., Study Room A")
                capacity = st.number_input("Capacity", min_value=1, max_value=100, value=4)
            
            with col2:
                resources = st.text_area(
                    "Resources", 
                    placeholder="e.g., Whiteboard, WiFi, Power outlets",
                    height=100
                )
            
            submitted = st.form_submit_button("Add Room", type="primary")
            
            if submitted:
                if room_name:
                    room_data = {
                        "name": room_name,
                        "capacity": capacity,
                        "resources": resources if resources else None
                    }
                    
                    if create_room(room_data):
                        st.success("Room added successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to add room")
                else:
                    st.error("Please enter a room name")
    
    # Tab 3: Edit Room
    with tab3:
        st.subheader("✏️ Edit Room")
        
        # Fetch rooms for selection
        rooms = fetch_rooms()
        
        if not rooms:
            st.warning("No rooms available to edit.")
        else:
            # Room selection
            room_options = [(room['id'], room['name']) for room in rooms]
            selected_room = st.selectbox(
                "Select room to edit:",
                options=room_options,
                format_func=lambda x: f"ID {x[0]}: {x[1]}"
            )
            
            if selected_room:
                # Get current room data
                current_room = next(room for room in rooms if room['id'] == selected_room[0])
                
                with st.form("edit_room_form"):
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        room_name = st.text_input(
                            "Room Name", 
                            value=current_room['name']
                        )
                        capacity = st.number_input(
                            "Capacity", 
                            min_value=1, 
                            max_value=100, 
                            value=current_room['capacity']
                        )
                    
                    with col2:
                        resources = st.text_area(
                            "Resources",
                            value=current_room['resources'] or "",
                            height=100
                        )
                    
                    submitted = st.form_submit_button("Update Room", type="primary")
                    
                    if submitted:
                        if room_name:
                            room_data = {
                                "name": room_name,
                                "capacity": capacity,
                                "resources": resources if resources else None
                            }
                            
                            if update_room(selected_room[0], room_data):
                                st.success("Room updated successfully!")
                                st.rerun()
                            else:
                                st.error("Failed to update room")
                        else:
                            st.error("Please enter a room name")
    
    # Footer
    st.markdown("---")
    st.markdown("🔗 **API Documentation:** [http://localhost:8000/docs](http://localhost:8000/docs)")

if __name__ == "__main__":
    main()
