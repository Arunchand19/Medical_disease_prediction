import requests
import streamlit as st
import json
import time
from .live_location import LiveLocationDetector

try:
    import folium
    from streamlit_folium import st_folium
    FOLIUM_AVAILABLE = True
except ImportError:
    folium = None
    st_folium = None
    FOLIUM_AVAILABLE = False

class HospitalFinder:
    def __init__(self):
        self.overpass_url = "https://overpass-api.de/api/interpreter"
        self.nominatim_url = "https://nominatim.openstreetmap.org"
        self.location_detector = LiveLocationDetector()
        
    def get_user_location_by_ip(self):
        """Get approximate user location using IP geolocation with enhanced fallbacks"""
        return self.location_detector.get_ip_location()
    
    def get_live_location(self):
        """Get the best available location (GPS > IP > Default)"""
        return self.location_detector.get_best_location()
    
    def create_location_interface(self):
        """Create comprehensive location selection interface"""
        return self.location_detector.create_location_selector()
    
    def geocode_location(self, location_name):
        """Convert location name to coordinates using Nominatim"""
        try:
            params = {
                'q': location_name,
                'format': 'json',
                'limit': 1
            }
            response = requests.get(f"{self.nominatim_url}/search", params=params, timeout=10)
            data = response.json()
            
            if data:
                return {
                    'latitude': float(data[0]['lat']),
                    'longitude': float(data[0]['lon']),
                    'display_name': data[0]['display_name']
                }
        except Exception as e:
            st.error(f"Geocoding error: {str(e)}")
        return None
        
    def find_hospitals(self, latitude, longitude, radius=5000):
        """Find hospitals near given coordinates using OpenStreetMap data"""
        
        # Enhanced Overpass API query for hospitals and clinics
        query = f"""
        [out:json][timeout:30];
        (
          node["amenity"="hospital"](around:{radius},{latitude},{longitude});
          way["amenity"="hospital"](around:{radius},{latitude},{longitude});
          relation["amenity"="hospital"](around:{radius},{latitude},{longitude});
          node["amenity"="clinic"](around:{radius},{latitude},{longitude});
          way["amenity"="clinic"](around:{radius},{latitude},{longitude});
          node["healthcare"="hospital"](around:{radius},{latitude},{longitude});
          way["healthcare"="hospital"](around:{radius},{latitude},{longitude});
        );
        out center meta;
        """
        
        try:
            with st.spinner('Searching for nearby hospitals...'):
                response = requests.post(self.overpass_url, data=query, timeout=30)
                response.raise_for_status()
                data = response.json()
            
            hospitals = []
            processed_names = set()  # Avoid duplicates
            
            for element in data['elements']:
                if 'tags' in element:
                    name = element['tags'].get('name', element['tags'].get('operator', 'Unknown Hospital'))
                    
                    # Skip if already processed or no name
                    if not name or name in processed_names or name == 'Unknown Hospital':
                        continue
                    
                    processed_names.add(name)
                    
                    # Get coordinates
                    if element['type'] == 'node':
                        lat, lon = element['lat'], element['lon']
                    elif 'center' in element:
                        lat, lon = element['center']['lat'], element['center']['lon']
                    else:
                        continue
                    
                    # Calculate distance
                    distance = self.calculate_distance(latitude, longitude, lat, lon)
                    
                    # Extract hospital information
                    hospital_info = {
                        'name': name,
                        'latitude': lat,
                        'longitude': lon,
                        'distance': round(distance, 2),
                        'phone': element['tags'].get('phone', element['tags'].get('contact:phone', 'N/A')),
                        'website': element['tags'].get('website', element['tags'].get('contact:website', 'N/A')),
                        'emergency': element['tags'].get('emergency', 'unknown'),
                        'address': self.format_address(element['tags']),
                        'amenity': element['tags'].get('amenity', element['tags'].get('healthcare', 'hospital')),
                        'speciality': element['tags'].get('healthcare:speciality', 'General'),
                        'opening_hours': element['tags'].get('opening_hours', 'N/A'),
                        'wheelchair': element['tags'].get('wheelchair', 'unknown')
                    }
                    hospitals.append(hospital_info)
            
            # Sort by distance and return top 15
            hospitals.sort(key=lambda x: x['distance'])
            
            if hospitals:
                st.success(f"Found {len(hospitals)} hospitals within {radius/1000:.1f} km")
                return hospitals[:15]
            else:
                st.warning("No hospitals found in the specified area. Showing sample data.")
                return self.get_sample_hospitals(latitude, longitude)
            
        except requests.exceptions.RequestException as e:
            st.error(f"Network error while searching hospitals: {str(e)}")
            return self.get_sample_hospitals(latitude, longitude)
        except Exception as e:
            st.error(f"Error finding hospitals: {str(e)}")
            return self.get_sample_hospitals(latitude, longitude)
    
    def format_address(self, tags):
        """Format address from OSM tags"""
        address_parts = []
        
        # House number and street
        if 'addr:housenumber' in tags and 'addr:street' in tags:
            address_parts.append(f"{tags['addr:housenumber']} {tags['addr:street']}")
        elif 'addr:street' in tags:
            address_parts.append(tags['addr:street'])
        
        # City
        if 'addr:city' in tags:
            address_parts.append(tags['addr:city'])
        
        # Postcode
        if 'addr:postcode' in tags:
            address_parts.append(tags['addr:postcode'])
        
        return ', '.join(address_parts) if address_parts else 'Address not available'
    
    def calculate_distance(self, lat1, lon1, lat2, lon2):
        """Calculate distance between two coordinates in kilometers"""
        import math
        
        R = 6371  # Earth's radius in kilometers
        
        lat1_rad = math.radians(lat1)
        lat2_rad = math.radians(lat2)
        delta_lat = math.radians(lat2 - lat1)
        delta_lon = math.radians(lon2 - lon1)
        
        a = (math.sin(delta_lat/2) * math.sin(delta_lat/2) +
             math.cos(lat1_rad) * math.cos(lat2_rad) *
             math.sin(delta_lon/2) * math.sin(delta_lon/2))
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
        
        return R * c
    
    def get_hospital_rating(self, hospital_name):
        """Simulate hospital rating (in real app, integrate with review APIs)"""
        import hashlib
        # Generate consistent rating based on hospital name
        hash_value = int(hashlib.md5(hospital_name.encode()).hexdigest(), 16)
        return (hash_value % 5) + 1  # Rating between 1-5
    
    def estimate_travel_time(self, distance_km):
        """Estimate travel time based on distance"""
        # Assume average city speed of 30 km/h
        time_hours = distance_km / 30
        time_minutes = int(time_hours * 60)
        
        if time_minutes < 60:
            return f"{time_minutes} min"
        else:
            hours = time_minutes // 60
            minutes = time_minutes % 60
            return f"{hours}h {minutes}m"
    
    def get_sample_hospitals(self, latitude, longitude):
        """Fallback sample hospitals if API fails"""
        import random
        
        sample_hospitals = [
            'City General Hospital', 'Regional Medical Center', 'Community Health Clinic',
            'Metropolitan Hospital', 'Central Medical Center', 'University Hospital',
            'Emergency Care Center', 'Specialty Medical Institute', 'Downtown Clinic'
        ]
        
        hospitals = []
        for i, name in enumerate(sample_hospitals[:6]):
            # Generate random nearby coordinates
            lat_offset = random.uniform(-0.02, 0.02)
            lon_offset = random.uniform(-0.02, 0.02)
            
            hospitals.append({
                'name': name,
                'latitude': latitude + lat_offset,
                'longitude': longitude + lon_offset,
                'distance': round(random.uniform(0.5, 8.0), 2),
                'phone': f'+1-555-{random.randint(1000, 9999)}',
                'website': 'N/A',
                'emergency': random.choice(['yes', 'no', 'unknown']),
                'address': f'{random.randint(100, 999)} Medical St, City, State',
                'amenity': 'hospital',
                'speciality': random.choice(['General', 'Emergency', 'Cardiology', 'Neurology']),
                'opening_hours': '24/7' if random.choice([True, False]) else '08:00-18:00',
                'wheelchair': random.choice(['yes', 'no', 'limited'])
            })
        
        return sorted(hospitals, key=lambda x: x['distance'])
    
    def create_hospital_map(self, user_lat, user_lon, hospitals):
        """Create interactive map with hospital locations"""
        
        if not FOLIUM_AVAILABLE:
            st.error("Map functionality requires folium and streamlit-folium. Install with: pip install folium streamlit-folium")
            return None
        
        # Create map centered on user location with appropriate zoom
        m = folium.Map(
            location=[user_lat, user_lon], 
            zoom_start=13,
            tiles='OpenStreetMap'
        )
        
        # Add user location marker with custom icon
        folium.Marker(
            [user_lat, user_lon],
            popup=folium.Popup("<b>📍 Your Current Location</b>", max_width=200),
            tooltip="You are here",
            icon=folium.Icon(color='red', icon='user', prefix='fa')
        ).add_to(m)
        
        # Add circle to show search radius
        if hospitals:
            max_distance = max(hospital['distance'] for hospital in hospitals)
            folium.Circle(
                location=[user_lat, user_lon],
                radius=max_distance * 1000,  # Convert km to meters
                color='blue',
                fillColor='lightblue',
                fillOpacity=0.1,
                weight=2,
                popup=f"Search radius: {max_distance:.1f} km"
            ).add_to(m)
        
        # Add hospital markers with detailed popups
        for i, hospital in enumerate(hospitals):
            # Determine marker color based on emergency services
            if hospital['emergency'] == 'yes':
                marker_color = 'green'
                emergency_icon = '🚨'
            elif hospital['emergency'] == 'no':
                marker_color = 'orange'
                emergency_icon = '🏥'
            else:
                marker_color = 'blue'
                emergency_icon = '🏥'
            
            # Create detailed popup
            popup_html = f"""
            <div style="width: 250px;">
                <h4 style="margin: 0; color: #2c3e50;">{emergency_icon} {hospital['name']}</h4>
                <hr style="margin: 5px 0;">
                <p style="margin: 2px 0;"><b>📍 Distance:</b> {hospital['distance']} km</p>
                <p style="margin: 2px 0;"><b>📞 Phone:</b> {hospital['phone']}</p>
                <p style="margin: 2px 0;"><b>🏠 Address:</b> {hospital['address']}</p>
                <p style="margin: 2px 0;"><b>🚨 Emergency:</b> {hospital['emergency'].title()}</p>
                <p style="margin: 2px 0;"><b>🩺 Type:</b> {hospital['amenity'].title()}</p>
                <p style="margin: 2px 0;"><b>⏰ Hours:</b> {hospital['opening_hours']}</p>
                <p style="margin: 2px 0;"><b>♿ Wheelchair:</b> {hospital['wheelchair'].title()}</p>
            </div>
            """
            
            folium.Marker(
                [hospital['latitude'], hospital['longitude']],
                popup=folium.Popup(popup_html, max_width=300),
                tooltip=f"{hospital['name']} ({hospital['distance']} km)",
                icon=folium.Icon(
                    color=marker_color, 
                    icon='plus-sign',
                    prefix='fa'
                )
            ).add_to(m)
            
            # Add numbered markers for easy identification
            folium.Marker(
                [hospital['latitude'], hospital['longitude']],
                icon=folium.DivIcon(
                    html=f'<div style="background-color: white; border: 2px solid {marker_color}; border-radius: 50%; width: 20px; height: 20px; text-align: center; line-height: 16px; font-weight: bold; font-size: 12px;">{i+1}</div>',
                    icon_size=(20, 20),
                    icon_anchor=(10, 10)
                )
            ).add_to(m)
        
        return m
    
    def reverse_geocode(self, latitude, longitude):
        """Get location name from coordinates"""
        try:
            params = {
                'lat': latitude,
                'lon': longitude,
                'format': 'json',
                'zoom': 10
            }
            response = requests.get(f"{self.nominatim_url}/reverse", params=params, timeout=10)
            data = response.json()
            
            if 'display_name' in data:
                return data['display_name']
        except:
            pass
        return f"Location: {latitude:.4f}, {longitude:.4f}"
    
    def get_directions_url(self, start_lat, start_lon, end_lat, end_lon):
        """Generate Google Maps directions URL"""
        return f"https://www.google.com/maps/dir/{start_lat},{start_lon}/{end_lat},{end_lon}"
    
    def filter_hospitals_by_specialty(self, hospitals, specialty):
        """Filter hospitals by medical specialty"""
        if specialty == "All" or not specialty:
            return hospitals
        
        specialty_keywords = {
            'Emergency': ['emergency', 'trauma', 'urgent'],
            'Cardiology': ['cardio', 'heart', 'cardiac'],
            'Neurology': ['neuro', 'brain', 'neurological'],
            'Oncology': ['cancer', 'oncology', 'tumor'],
            'Pediatrics': ['pediatric', 'children', 'child'],
            'Orthopedics': ['orthopedic', 'bone', 'joint'],
            'Maternity': ['maternity', 'obstetric', 'gynecology']
        }
        
        keywords = specialty_keywords.get(specialty, [specialty.lower()])
        
        filtered = []
        for hospital in hospitals:
            hospital_text = f"{hospital['name']} {hospital['speciality']}".lower()
            if any(keyword in hospital_text for keyword in keywords):
                filtered.append(hospital)
        
        return filtered if filtered else hospitals  # Return all if no matches
    
    def get_specialist_recommendations(self, disease):
        """Get specialist recommendations based on disease"""
        specialists = {
            'diabetes': {
                'specialist': 'Endocrinologist',
                'description': 'Specializes in diabetes and hormonal disorders',
                'when_to_visit': 'For diabetes management, insulin therapy, and blood sugar control',
                'urgency': 'Medium',
                'tests': ['HbA1c', 'Fasting Glucose', 'Insulin levels']
            },
            'heart_disease': {
                'specialist': 'Cardiologist',
                'description': 'Specializes in heart and cardiovascular diseases',
                'when_to_visit': 'For heart problems, chest pain, and cardiovascular risk assessment',
                'urgency': 'High',
                'tests': ['ECG', 'Echocardiogram', 'Stress Test']
            },
            'kidney_disease': {
                'specialist': 'Nephrologist',
                'description': 'Specializes in kidney diseases and disorders',
                'when_to_visit': 'For kidney function problems, dialysis, and kidney disease management',
                'urgency': 'High',
                'tests': ['Creatinine', 'BUN', 'Urinalysis']
            },
            'liver_disease': {
                'specialist': 'Hepatologist/Gastroenterologist',
                'description': 'Specializes in liver diseases and digestive system',
                'when_to_visit': 'For liver problems, hepatitis, and digestive issues',
                'urgency': 'High',
                'tests': ['Liver Function Tests', 'Hepatitis Panel', 'Ultrasound']
            },
            'parkinsons': {
                'specialist': 'Movement Disorder Neurologist',
                'description': 'Specializes in nervous system and brain disorders',
                'when_to_visit': 'For movement disorders, tremors, and neurological symptoms',
                'urgency': 'Medium',
                'tests': ['DaTscan', 'MRI Brain', 'Clinical Assessment']
            },
            'breast_cancer': {
                'specialist': 'Oncologist',
                'description': 'Specializes in cancer diagnosis and treatment',
                'when_to_visit': 'For cancer screening, diagnosis, and treatment',
                'urgency': 'Very High',
                'tests': ['Mammography', 'Biopsy', 'CT Scan']
            },
            'cholesterol': {
                'specialist': 'Cardiologist/Lipid Specialist',
                'description': 'Specializes in cardiovascular health and lipid disorders',
                'when_to_visit': 'For cholesterol management and cardiovascular risk reduction',
                'urgency': 'Medium',
                'tests': ['Lipid Panel', 'Coronary Calcium Score', 'Carotid Ultrasound']
            }
        }
        
        return specialists.get(disease, {
            'specialist': 'General Physician',
            'description': 'Primary care doctor for general health concerns',
            'when_to_visit': 'For initial consultation and general health assessment',
            'urgency': 'Low',
            'tests': ['Basic Blood Panel', 'Physical Examination']
        })