import streamlit as st

st.title("Test Hospital Finder Import")

try:
    from utils.hospital_finder import HospitalFinder
    st.success("HospitalFinder imported successfully!")
    
    finder = HospitalFinder()
    st.success("HospitalFinder initialized successfully!")
    
    # Test location detection
    location = finder.get_user_location_by_ip()
    if location:
        st.success(f"Location detected: {location['city']}, {location['country']}")
    else:
        st.warning("Could not detect location")
        
except Exception as e:
    st.error(f"Error: {str(e)}")
    st.error("Please install required packages: pip install folium streamlit-folium")