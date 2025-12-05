import streamlit as st
import requests
import json
from .gps_handler import create_gps_detector

class LiveLocationDetector:
    def __init__(self):
        self.ip_api_url = "http://ip-api.com/json/"
        self.backup_apis = [
            "https://ipapi.co/json/",
            "https://api.ipify.org?format=json",
            "https://httpbin.org/ip"
        ]
    
    def get_browser_location(self):
        """Get precise GPS location using simplified GPS detector"""
        return create_gps_detector()
    
    def get_ip_location(self):
        """Get approximate location using IP geolocation with multiple fallbacks"""
        for api_url in [self.ip_api_url] + self.backup_apis:
            try:
                response = requests.get(api_url, timeout=5)
                data = response.json()
                
                # Handle different API response formats
                if api_url == self.ip_api_url and data.get('status') == 'success':
                    return {
                        'latitude': data['lat'],
                        'longitude': data['lon'],
                        'city': data.get('city', 'Unknown'),
                        'region': data.get('regionName', 'Unknown'),
                        'country': data.get('country', 'Unknown'),
                        'accuracy': 'city_level',
                        'source': 'ip_geolocation'
                    }
                elif 'latitude' in data and 'longitude' in data:
                    return {
                        'latitude': data['latitude'],
                        'longitude': data['longitude'],
                        'city': data.get('city', 'Unknown'),
                        'region': data.get('region', 'Unknown'),
                        'country': data.get('country', 'Unknown'),
                        'accuracy': 'city_level',
                        'source': 'ip_geolocation'
                    }
                elif 'lat' in data and 'lon' in data:
                    return {
                        'latitude': data['lat'],
                        'longitude': data['lon'],
                        'city': data.get('city', 'Unknown'),
                        'region': data.get('region', 'Unknown'),
                        'country': data.get('country', 'Unknown'),
                        'accuracy': 'city_level',
                        'source': 'ip_geolocation'
                    }
            except Exception as e:
                continue
        
        # Return default location if all APIs fail
        return {
            'latitude': 40.7128,
            'longitude': -74.0060,
            'city': 'New York',
            'region': 'New York',
            'country': 'United States',
            'accuracy': 'default',
            'source': 'fallback'
        }
    
    def get_stored_location(self):
        """Check if location is stored in session state"""
        if hasattr(st.session_state, 'gps_location'):
            return st.session_state.gps_location
        return None
    
    def store_location(self, latitude, longitude, accuracy=None, source='manual'):
        """Store location in session state"""
        st.session_state.gps_location = {
            'latitude': latitude,
            'longitude': longitude,
            'accuracy': accuracy,
            'source': source,
            'timestamp': st.session_state.get('location_timestamp', None)
        }
    
    def get_best_location(self):
        """Get the most accurate available location"""
        # Check for stored GPS location first
        stored = self.get_stored_location()
        if stored and stored.get('source') == 'gps':
            return stored
        
        # Fall back to IP location
        ip_location = self.get_ip_location()
        return ip_location
    
    def create_location_selector(self):
        """Create an interactive location selection interface"""
        st.markdown("### 📍 Select Your Location Method")
        
        location_method = st.radio(
            "Choose how to set your location:",
            ["🎯 GPS (Most Accurate)"],
            help="GPS provides exact coordinates"
        )
        
        location_data = None
        
        if location_method == "🎯 GPS (Most Accurate)":
            st.info("📱 This will request access to your device's GPS for precise location")
            
            # Use the simplified GPS detector
            gps_data = create_gps_detector()
            
            if gps_data:
                self.store_location(
                    gps_data['latitude'],
                    gps_data['longitude'],
                    gps_data.get('accuracy', 'high'),
                    'gps'
                )
                location_data = gps_data
                st.success(f"📍 GPS location set: {gps_data['latitude']:.6f}, {gps_data['longitude']:.6f}")
        

        
        return location_data
    
    def display_location_info(self, location_data):
        """Display current location information"""
        if not location_data:
            return
        
        st.markdown("### 📍 Current Location")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            # Allow user to edit latitude manually via a text field
            lat_input = st.text_input("Latitude", value=f"{location_data['latitude']:.6f}", key="manual_lat")
        
        with col2:
            # Allow user to edit longitude manually via a text field
            lon_input = st.text_input("Longitude", value=f"{location_data['longitude']:.6f}", key="manual_lon")
        
        with col3:
            accuracy_icon = {
                'high': '🎯',
                'city_level': '🌐',
                'manual': '📝',
                'exact': '📍',
                'address_level': '🏠',
                'default': '❓'
            }
            accuracy = location_data.get('accuracy', 'unknown')
            st.metric("Accuracy", f"{accuracy_icon.get(accuracy, '❓')} {accuracy.replace('_', ' ').title()}")

        # Update coordinates button: validate and store manual lat/lon
        try:
            # Only enable update if the inputs exist (they do) and are changed
            if st.button("Update Coordinates"):
                try:
                    new_lat = float(lat_input)
                    new_lon = float(lon_input)
                    # Basic validation for latitude/longitude ranges
                    if not (-90.0 <= new_lat <= 90.0 and -180.0 <= new_lon <= 180.0):
                        st.error("Latitude must be between -90 and 90 and longitude between -180 and 180.")
                    else:
                        self.store_location(new_lat, new_lon, accuracy='manual', source='manual')
                        st.success(f"📍 Location updated: {new_lat:.6f}, {new_lon:.6f}")
                        st.experimental_rerun()
                except ValueError:
                    st.error("Invalid input: please enter numeric latitude and longitude values.")
        except Exception:
            # In case Streamlit session state keys are not yet available or other UI issues,
            # fall back to displaying the info without the update action.
            pass
        
        # Additional info
        if 'city' in location_data:
            st.info(f"📍 {location_data.get('city', '')}, {location_data.get('region', '')}, {location_data.get('country', '')}")
        
        if 'address' in location_data:
            st.info(f"📍 {location_data['address']}")
    
    def create_live_map(self, latitude, longitude):
        """Create a live updating map centered on user location"""
        try:
            import folium
            from streamlit_folium import st_folium
            
            # Create map with user location
            m = folium.Map(
                location=[latitude, longitude],
                zoom_start=15,
                tiles='OpenStreetMap'
            )
            
            # Add user location marker
            folium.Marker(
                [latitude, longitude],
                popup=folium.Popup(
                    f"<b>📍 Your Location</b><br>Lat: {latitude:.6f}<br>Lon: {longitude:.6f}",
                    max_width=200
                ),
                tooltip="Your Current Location",
                icon=folium.Icon(color='red', icon='user', prefix='fa')
            ).add_to(m)
            
            # Add accuracy circle if available
            stored_location = self.get_stored_location()
            if stored_location and stored_location.get('accuracy') == 'high':
                folium.Circle(
                    location=[latitude, longitude],
                    radius=50,  # 50 meter accuracy circle
                    color='blue',
                    fillColor='lightblue',
                    fillOpacity=0.3,
                    popup="GPS Accuracy: ±50m"
                ).add_to(m)
            
            # Display map
            map_data = st_folium(m, width=700, height=400, returned_objects=["last_object_clicked"])
            
            # Handle map clicks for location updates
            if map_data['last_object_clicked']:
                clicked_lat = map_data['last_object_clicked']['lat']
                clicked_lon = map_data['last_object_clicked']['lng']
                
                if st.button("📍 Use Clicked Location"):
                    self.store_location(clicked_lat, clicked_lon, 'map_click', 'manual')
                    st.success(f"📍 Location updated: {clicked_lat:.6f}, {clicked_lon:.6f}")
                    st.rerun()
            
            return True
            
        except ImportError:
            st.error("📍 Map functionality requires folium. Install with: pip install folium streamlit-folium")
            return False