import streamlit as st
from utils.gps_handler import create_gps_detector

st.set_page_config(page_title="GPS Test", page_icon="📍")

st.title("📍 Simple GPS Test")

st.markdown("### Test GPS Coordinate Capture")

# Test the GPS detector
gps_data = create_gps_detector()

if gps_data:
    st.success("✅ GPS coordinates captured successfully!")
    st.json(gps_data)
    
    st.markdown("### Coordinates Ready for Hospital Search")
    st.info(f"📍 Latitude: {gps_data['latitude']:.6f}")
    st.info(f"📍 Longitude: {gps_data['longitude']:.6f}")
    st.info(f"🎯 Accuracy: {gps_data['accuracy']}")
    
    # Test hospital search with these coordinates
    if st.button("🏥 Test Hospital Search"):
        from utils.hospital_finder import HospitalFinder
        finder = HospitalFinder()
        
        with st.spinner("Searching hospitals..."):
            hospitals = finder.find_hospitals(
                gps_data['latitude'],
                gps_data['longitude'],
                5000  # 5km radius
            )
            
            if hospitals:
                st.success(f"Found {len(hospitals)} hospitals!")
                for i, hospital in enumerate(hospitals[:5]):
                    st.write(f"{i+1}. **{hospital['name']}** - {hospital['distance']} km")
            else:
                st.warning("No hospitals found in the area")

else:
    st.info("👆 Use the GPS detector above to get your coordinates")

# Debug session state
if st.checkbox("Show Debug Info"):
    st.markdown("### Session State")
    st.json(dict(st.session_state))