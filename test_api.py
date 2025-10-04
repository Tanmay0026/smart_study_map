#!/usr/bin/env python3
"""
Test script for the Smart Study Map API
Run this to verify all endpoints are working correctly
"""

import requests
import json
import time

API_BASE_URL = "http://localhost:8000"

def test_health():
    """Test the health endpoint"""
    print("Testing health endpoint...")
    try:
        response = requests.get(f"{API_BASE_URL}/health")
        if response.status_code == 200:
            print("Health check passed")
            return True
        else:
            print(f"Health check failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"Health check failed: {e}")
        return False

def test_generate_sample_data():
    """Test generating sample data"""
    print("Testing sample data generation...")
    try:
        response = requests.post(f"{API_BASE_URL}/admin/generate-sample-data")
        if response.status_code == 200:
            print("Sample data generated successfully")
            return True
        else:
            print(f"Sample data generation failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"Sample data generation failed: {e}")
        return False

def test_get_rooms():
    """Test getting all rooms"""
    print("Testing get rooms endpoint...")
    try:
        response = requests.get(f"{API_BASE_URL}/rooms")
        if response.status_code == 200:
            rooms = response.json()
            print(f"Retrieved {len(rooms)} rooms")
            return True
        else:
            print(f"Get rooms failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"Get rooms failed: {e}")
        return False

def test_create_room():
    """Test creating a new room"""
    print("Testing create room endpoint...")
    try:
        room_data = {
            "name": "Test Room",
            "capacity": 4,
            "resources": "Test resources"
        }
        response = requests.post(f"{API_BASE_URL}/rooms", json=room_data)
        if response.status_code == 200:
            room = response.json()
            print(f"Created room: {room['name']} (ID: {room['id']})")
            return room['id']
        else:
            print(f"Create room failed: {response.status_code}")
            return None
    except requests.exceptions.RequestException as e:
        print(f"Create room failed: {e}")
        return None

def test_update_room(room_id):
    """Test updating a room"""
    print("Testing update room endpoint...")
    try:
        room_data = {
            "name": "Updated Test Room",
            "capacity": 6,
            "resources": "Updated test resources"
        }
        response = requests.put(f"{API_BASE_URL}/rooms/{room_id}", json=room_data)
        if response.status_code == 200:
            room = response.json()
            print(f"Updated room: {room['name']}")
            return True
        else:
            print(f"Update room failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"Update room failed: {e}")
        return False

def test_delete_room(room_id):
    """Test deleting a room"""
    print("Testing delete room endpoint...")
    try:
        response = requests.delete(f"{API_BASE_URL}/rooms/{room_id}")
        if response.status_code == 200:
            print("Room deleted successfully")
            return True
        else:
            print(f"Delete room failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"Delete room failed: {e}")
        return False

def main():
    """Run all tests"""
    print("Smart Study Map API Test Suite")
    print("=" * 50)
    
    # Wait a moment for the server to start
    print("Waiting for server to be ready...")
    time.sleep(2)
    
    tests_passed = 0
    total_tests = 6
    
    # Test health endpoint
    if test_health():
        tests_passed += 1
    
    # Test generating sample data
    if test_generate_sample_data():
        tests_passed += 1
    
    # Test getting rooms
    if test_get_rooms():
        tests_passed += 1
    
    # Test creating a room
    room_id = test_create_room()
    if room_id:
        tests_passed += 1
        
        # Test updating the room
        if test_update_room(room_id):
            tests_passed += 1
        
        # Test deleting the room
        if test_delete_room(room_id):
            tests_passed += 1
    
    print("=" * 50)
    print(f"Test Results: {tests_passed}/{total_tests} tests passed")
    
    if tests_passed == total_tests:
        print("All tests passed! The API is working correctly.")
    else:
        print("Some tests failed. Check the server logs for details.")
    
    return tests_passed == total_tests

if __name__ == "__main__":
    main()
