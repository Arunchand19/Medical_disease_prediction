import streamlit as st
from utils.live_location import LiveLocationDetector
from utils.hospital_finder import HospitalFinder

st.set_page_config(
    page_title="Live Location Test",
    page_icon="📍",
    layout="wide"
)

st.title("📍 Live Location Detection Test")

# Initialize components
detector = LiveLocationDetector()
finder = HospitalFinder()

st.markdown("## Test Live Location Features")

# Test 1: IP Location Detection
st.markdown("### 🌐 IP-Based Location Detection")
if st.button("Test IP Location"):
    with st.spinner("Detecting location via IP..."):
        ip_location = detector.get_ip_location()
        st.json(ip_location)

# Test 2: GPS Location Detection
st.markdown("### 🎯 GPS Location Detection")
gps_data = detector.get_browser_location()
if gps_data:
    st.success("GPS data received!")
    st.json(gps_data)

# Test 3: Location Selector Interface
st.markdown("### 📍 Complete Location Interface")
location_data = detector.create_location_selector()

if location_data:
    st.markdown("### 📊 Location Data")
    detector.display_location_info(location_data)
    
    # Test hospital search with detected location
    st.markdown("### 🏥 Test Hospital Search")
    if st.button("Find Hospitals"):
        with st.spinner("Searching hospitals..."):
            hospitals = finder.find_hospitals(
                location_data['latitude'],
                location_data['longitude'],
                5000  # 5km radius
            )
            
            if hospitals:
                st.success(f"Found {len(hospitals)} hospitals!")
                for i, hospital in enumerate(hospitals[:3]):  # Show first 3
                    st.write(f"{i+1}. {hospital['name']} - {hospital['distance']} km")
            else:
                st.warning("No hospitals found")

# Test 4: Live Map
current_location = detector.get_stored_location()
if current_location:
    st.markdown("### 🗺️ Live Map Test")
    detector.create_live_map(
        current_location['latitude'],
        current_location['longitude']
    )

st.markdown("---")
st.markdown("**Debug Info:**")
if hasattr(st.session_state, 'gps_location'):
    st.json(st.session_state.gps_location)
else:
    st.info("No location data in session state")