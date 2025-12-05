#!/usr/bin/env python3
"""
Test script for the enhanced hospital finder functionality
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.hospital_finder import HospitalFinder

def test_hospital_finder():
    """Test the hospital finder functionality"""
    print("Hospital Testing Enhanced Hospital Finder")
    print("=" * 50)
    
    finder = HospitalFinder()
    
    # Test 1: IP-based location detection
    print("\n1. Testing IP-based location detection...")
    location = finder.get_user_location_by_ip()
    if location:
        print(f"Location detected: {location['city']}, {location['country']}")
        print(f"   Coordinates: {location['latitude']:.4f}, {location['longitude']:.4f}")
        
        # Test hospital search with detected location
        print(f"\n2. Searching for hospitals near {location['city']}...")
        hospitals = finder.find_hospitals(location['latitude'], location['longitude'], 5000)
        
        if hospitals:
            print(f"Found {len(hospitals)} hospitals")
            for i, hospital in enumerate(hospitals[:3]):  # Show first 3
                print(f"   {i+1}. {hospital['name']} - {hospital['distance']} km")
                print(f"      Address: {hospital['address']}")
                print(f"      Emergency: {hospital['emergency']}")
        else:
            print("No hospitals found")
    else:
        print("Could not detect location via IP")
    
    # Test 2: Geocoding
    print("\n3. Testing geocoding...")
    test_locations = ["New York, NY", "Los Angeles, CA", "Chicago, IL"]
    
    for location_name in test_locations:
        result = finder.geocode_location(location_name)
        if result:
            print(f"{location_name}: {result['latitude']:.4f}, {result['longitude']:.4f}")
        else:
            print(f"Could not geocode: {location_name}")
    
    # Test 3: Distance calculation
    print("\n4. Testing distance calculation...")
    # New York to Los Angeles
    ny_lat, ny_lon = 40.7128, -74.0060
    la_lat, la_lon = 34.0522, -118.2437
    
    distance = finder.calculate_distance(ny_lat, ny_lon, la_lat, la_lon)
    print(f"Distance NY to LA: {distance:.2f} km")
    
    # Test 4: Travel time estimation
    print("\n5. Testing travel time estimation...")
    test_distances = [1.5, 5.2, 15.8, 45.3]
    for dist in test_distances:
        time_est = finder.estimate_travel_time(dist)
        print(f"   {dist} km -> {time_est}")
    
    # Test 5: Specialist recommendations
    print("\n6. Testing specialist recommendations...")
    diseases = ['diabetes', 'heart_disease', 'kidney_disease']
    for disease in diseases:
        specialist = finder.get_specialist_recommendations(disease)
        print(f"{disease}: {specialist['specialist']} (Urgency: {specialist['urgency']})")
    
    print("\n" + "=" * 50)
    print("Hospital Finder Test Complete!")

if __name__ == "__main__":
    test_hospital_finder()