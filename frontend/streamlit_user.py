import streamlit as st
import requests
import pandas as pd
from typing import List, Dict, Any
import time

# Configuration
API_BASE_URL = "http://localhost:8000"

def fetch_rooms() -> List[Dict[str, Any]]:
    """Fetch rooms from the API"""
    try:
        response = requests.get(f"{API_BASE_URL}/rooms")
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"Error fetching rooms: {str(e)}")
        return []

def check_api_health() -> bool:
    """Check if the API is running"""
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        return response.status_code == 200
    except requests.exceptions.RequestException:
        return False

def main():
    st.set_page_config(
        page_title="Smart Study Map - User View",
        page_icon="📚",
        layout="wide"
    )
    
    st.title("📚 Smart Study Map - Study Rooms")
    st.markdown("Find and explore available study rooms")
    
    # Check API health
    if not check_api_health():
        st.error("⚠️ Backend API is not running. Please start the FastAPI server first.")
        st.info("Run: `uvicorn backend.main:app --reload`")
        return
    
    # Sidebar for filters
    st.sidebar.header("🔍 Filters")
    
    # Fetch rooms
    with st.spinner("Loading rooms..."):
        rooms = fetch_rooms()
    
    if not rooms:
        st.warning("No rooms found. The database might be empty.")
        if st.button("🔄 Refresh"):
            st.rerun()
        return
    
    # Convert to DataFrame for easier filtering
    df = pd.DataFrame(rooms)
    
    # Search filter
    search_term = st.sidebar.text_input("🔍 Search rooms", placeholder="Enter room name...")
    if search_term:
        df = df[df['name'].str.contains(search_term, case=False, na=False)]
    
    # Capacity filter
    min_capacity = st.sidebar.number_input("Minimum Capacity", min_value=1, value=1)
    max_capacity = st.sidebar.number_input("Maximum Capacity", min_value=1, value=df['capacity'].max() if not df.empty else 1)
    
    if not df.empty:
        df = df[(df['capacity'] >= min_capacity) & (df['capacity'] <= max_capacity)]
    
    # Display results
    st.subheader(f"📋 Available Rooms ({len(df)} found)")
    
    if df.empty:
        st.info("No rooms match your filters. Try adjusting your search criteria.")
    else:
        # Display rooms in a nice format
        for idx, room in df.iterrows():
            with st.container():
                col1, col2, col3 = st.columns([3, 1, 1])
                
                with col1:
                    st.markdown(f"### {room['name']}")
                    if room['resources']:
                        st.markdown(f"**Resources:** {room['resources']}")
                
                with col2:
                    st.metric("Capacity", f"{room['capacity']} people")
                
                with col3:
                    st.metric("Room ID", room['id'])
                
                st.divider()
    
    # Refresh button
    if st.button("🔄 Refresh Data"):
        st.rerun()
    
    # Footer
    st.markdown("---")
    st.markdown("💡 **Tip:** Use the filters in the sidebar to find rooms that match your needs!")

if __name__ == "__main__":
    main()
