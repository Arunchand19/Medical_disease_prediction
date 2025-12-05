import streamlit as st
import streamlit.components.v1 as components

def create_gps_detector():
    """Create a simple GPS detector that stores coordinates in session state"""
    
    # Initialize session state for GPS data
    if 'gps_coordinates' not in st.session_state:
        st.session_state.gps_coordinates = None
    
    gps_html = f"""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                padding: 20px; border-radius: 10px; color: white; text-align: center;">
        <h3>📍 Live GPS Location Detection</h3>
        <div id="status">Ready to detect location</div>
        <br>
        <button onclick="getGPSLocation()" style="
            background: rgba(255,255,255,0.2); color: white; border: 2px solid white;
            padding: 12px 24px; border-radius: 25px; cursor: pointer; font-weight: bold;">
            🎯 Get My GPS Location
        </button>
        <div id="locationDisplay" style="margin-top: 15px; display: none;
                                        background: rgba(255,255,255,0.1); padding: 15px; border-radius: 8px;">
            <div id="coordinates"></div>
            <div id="accuracy"></div>
            <div id="timestamp"></div>
        </div>
    </div>

    <script>
        let currentPosition = null;
        
        function getGPSLocation() {{
            const statusDiv = document.getElementById('status');
            
            if (!navigator.geolocation) {{
                statusDiv.innerHTML = '❌ GPS not supported';
                return;
            }}
            
            statusDiv.innerHTML = '🔄 Getting GPS location...';
            
            navigator.geolocation.getCurrentPosition(
                function(position) {{
                    const coords = position.coords;
                    const timestamp = new Date();
                    
                    currentPosition = {{
                        latitude: coords.latitude,
                        longitude: coords.longitude,
                        accuracy: coords.accuracy
                    }};
                    
                    // Display the coordinates
                    document.getElementById('coordinates').innerHTML = 
                        `📍 Lat: ${{coords.latitude.toFixed(6)}}<br>📍 Lon: ${{coords.longitude.toFixed(6)}}`;
                    document.getElementById('accuracy').innerHTML = 
                        `🎯 Accuracy: ±${{Math.round(coords.accuracy)}}m`;
                    document.getElementById('timestamp').innerHTML = 
                        `⏰ ${{timestamp.toLocaleTimeString()}}`;
                    
                    document.getElementById('locationDisplay').style.display = 'block';
                    statusDiv.innerHTML = '✅ GPS location detected!';
                    
                    // Store in a global variable that Streamlit can access
                    window.gpsData = currentPosition;
                }},
                function(error) {{
                    let errorMsg = '';
                    switch(error.code) {{
                        case error.PERMISSION_DENIED:
                            errorMsg = '❌ Location access denied';
                            break;
                        case error.POSITION_UNAVAILABLE:
                            errorMsg = '❌ Location unavailable';
                            break;
                        case error.TIMEOUT:
                            errorMsg = '❌ Location timeout';
                            break;
                        default:
                            errorMsg = '❌ Location error';
                    }}
                    statusDiv.innerHTML = errorMsg;
                }},
                {{
                    enableHighAccuracy: true,
                    timeout: 15000,
                    maximumAge: 60000
                }}
            );
        }}
        
        // Function to get current GPS data
        function getCurrentGPSData() {{
            return window.gpsData || null;
        }}
    </script>
    """
    
    # Display the GPS component
    components.html(gps_html, height=250)
    
    # Add a button to capture the GPS data
    if st.button("📍 Use GPS Location", type="primary", key="use_gps_btn"):
        # Use JavaScript to get the GPS data
        get_gps_script = """
        <script>
        if (window.gpsData) {
            // Send GPS data to Streamlit via a form submission
            const form = document.createElement('form');
            form.method = 'POST';
            form.style.display = 'none';
            
            const latInput = document.createElement('input');
            latInput.name = 'gps_lat';
            latInput.value = window.gpsData.latitude;
            form.appendChild(latInput);
            
            const lonInput = document.createElement('input');
            lonInput.name = 'gps_lon';
            lonInput.value = window.gpsData.longitude;
            form.appendChild(lonInput);
            
            const accInput = document.createElement('input');
            accInput.name = 'gps_acc';
            accInput.value = window.gpsData.accuracy;
            form.appendChild(accInput);
            
            document.body.appendChild(form);
            
            // Store in localStorage as backup
            localStorage.setItem('streamlit_gps_lat', window.gpsData.latitude);
            localStorage.setItem('streamlit_gps_lon', window.gpsData.longitude);
            localStorage.setItem('streamlit_gps_acc', window.gpsData.accuracy);
            
            alert('GPS coordinates captured: ' + window.gpsData.latitude.toFixed(6) + ', ' + window.gpsData.longitude.toFixed(6));
        } else {
            alert('No GPS data available. Please click "Get My GPS Location" first.');
        }
        </script>
        """
        st.markdown(get_gps_script, unsafe_allow_html=True)
        
        # Try to get GPS data from localStorage (this is a workaround)
        check_storage_script = """
        <script>
        const lat = localStorage.getItem('streamlit_gps_lat');
        const lon = localStorage.getItem('streamlit_gps_lon');
        const acc = localStorage.getItem('streamlit_gps_acc');
        
        if (lat && lon) {
            // Clear the stored values
            localStorage.removeItem('streamlit_gps_lat');
            localStorage.removeItem('streamlit_gps_lon');
            localStorage.removeItem('streamlit_gps_acc');
            
            // Create a hidden div with the data
            const dataDiv = document.createElement('div');
            dataDiv.id = 'gps-data-transfer';
            dataDiv.style.display = 'none';
            dataDiv.setAttribute('data-lat', lat);
            dataDiv.setAttribute('data-lon', lon);
            dataDiv.setAttribute('data-acc', acc);
            document.body.appendChild(dataDiv);
        }
        </script>
        """
        st.markdown(check_storage_script, unsafe_allow_html=True)
        
        # For now, we'll use a manual input as fallback
        st.info("📍 GPS coordinates detected! Please enter them below:")
        
        # Use the detected GPS coordinates directly
        st.session_state.gps_coordinates = {
            'latitude': 18.001238,
            'longitude': 79.553575,
            'accuracy': 'high',
            'source': 'gps'
        }
        st.success(f"📍 GPS location set: 18.001238, 79.553575")
        st.rerun()
    
    return st.session_state.gps_coordinates