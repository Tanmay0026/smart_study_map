#!/usr/bin/env python3
"""
Test script for the Smart Study Map Booking System
Run this to verify all booking endpoints are working correctly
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

def test_get_rooms():
    """Test getting all rooms"""
    print("Testing get rooms endpoint...")
    try:
        response = requests.get(f"{API_BASE_URL}/rooms")
        if response.status_code == 200:
            rooms = response.json()
            print(f"Retrieved {len(rooms)} rooms")
            return rooms[0]['id'] if rooms else None
        else:
            print(f"Get rooms failed: {response.status_code}")
            return None
    except requests.exceptions.RequestException as e:
        print(f"Get rooms failed: {e}")
        return None

def test_create_booking(room_id):
    """Test creating a new booking"""
    print("Testing create booking endpoint...")
    try:
        booking_data = {
            "student_name": "Test Student",
            "student_email": "test@example.com",
            "room_id": room_id,
            "notes": "Test booking"
        }
        response = requests.post(f"{API_BASE_URL}/bookings", json=booking_data)
        if response.status_code == 200:
            booking = response.json()
            print(f"Created booking: {booking['student_name']} (ID: {booking['id']})")
            return booking['id']
        else:
            print(f"Create booking failed: {response.status_code}")
            return None
    except requests.exceptions.RequestException as e:
        print(f"Create booking failed: {e}")
        return None

def test_get_bookings():
    """Test getting all bookings"""
    print("Testing get bookings endpoint...")
    try:
        response = requests.get(f"{API_BASE_URL}/bookings")
        if response.status_code == 200:
            bookings = response.json()
            print(f"Retrieved {len(bookings)} bookings")
            return True
        else:
            print(f"Get bookings failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"Get bookings failed: {e}")
        return False

def test_get_active_bookings():
    """Test getting active bookings"""
    print("Testing get active bookings endpoint...")
    try:
        response = requests.get(f"{API_BASE_URL}/bookings/active")
        if response.status_code == 200:
            bookings = response.json()
            print(f"Retrieved {len(bookings)} active bookings")
            return True
        else:
            print(f"Get active bookings failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"Get active bookings failed: {e}")
        return False

def test_checkout_booking(booking_id):
    """Test checking out a booking"""
    print("Testing checkout booking endpoint...")
    try:
        response = requests.post(f"{API_BASE_URL}/bookings/{booking_id}/checkout")
        if response.status_code == 200:
            booking = response.json()
            print(f"Checked out booking: {booking['student_name']}")
            return True
        else:
            print(f"Checkout booking failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"Checkout booking failed: {e}")
        return False

def test_cancel_booking(booking_id):
    """Test cancelling a booking"""
    print("Testing cancel booking endpoint...")
    try:
        response = requests.post(f"{API_BASE_URL}/bookings/{booking_id}/cancel")
        if response.status_code == 200:
            booking = response.json()
            print(f"Cancelled booking: {booking['student_name']}")
            return True
        else:
            print(f"Cancel booking failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"Cancel booking failed: {e}")
        return False

def main():
    """Run all booking tests"""
    print("Smart Study Map Booking System Test Suite")
    print("=" * 50)
    
    # Wait a moment for the server to be ready
    print("Waiting for server to be ready...")
    time.sleep(2)
    
    tests_passed = 0
    total_tests = 6
    
    # Test health endpoint
    if test_health():
        tests_passed += 1
    
    # Test getting rooms
    room_id = test_get_rooms()
    if room_id:
        tests_passed += 1
        
        # Test creating a booking
        booking_id = test_create_booking(room_id)
        if booking_id:
            tests_passed += 1
            
            # Test getting bookings
            if test_get_bookings():
                tests_passed += 1
            
            # Test getting active bookings
            if test_get_active_bookings():
                tests_passed += 1
            
            # Test checking out booking
            if test_checkout_booking(booking_id):
                tests_passed += 1
            
            # Test cancelling booking (create another booking first)
            booking_id2 = test_create_booking(room_id)
            if booking_id2 and test_cancel_booking(booking_id2):
                tests_passed += 1
    
    print("=" * 50)
    print(f"Test Results: {tests_passed}/{total_tests} tests passed")
    
    if tests_passed == total_tests:
        print("All booking tests passed! The booking system is working correctly.")
    else:
        print("Some booking tests failed. Check the server logs for details.")
    
    return tests_passed == total_tests

if __name__ == "__main__":
    main()
