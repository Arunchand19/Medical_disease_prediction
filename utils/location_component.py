import streamlit as st
import streamlit.components.v1 as components

def create_gps_component():
    """Create a JavaScript component for GPS location detection"""
    
    gps_html = """
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            .location-container {
                padding: 20px;
                border-radius: 10px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                text-align: center;
                margin: 10px 0;
            }
            .location-button {
                background: rgba(255,255,255,0.2);
                color: white;
                border: 2px solid white;
                padding: 12px 24px;
                border-radius: 25px;
                cursor: pointer;
                font-size: 16px;
                font-weight: bold;
                transition: all 0.3s ease;
                margin: 10px;
            }
            .location-button:hover {
                background: white;
                color: #667eea;
                transform: translateY(-2px);
            }
            .location-info {
                background: rgba(255,255,255,0.1);
                padding: 15px;
                border-radius: 8px;
                margin: 10px 0;
                font-family: monospace;
            }
            .status {
                font-size: 18px;
                margin: 10px 0;
            }
            .coordinates {
                font-size: 14px;
                word-break: break-all;
            }
        </style>
    </head>
    <body>
        <div class="location-container">
            <h3>📍 Live GPS Location Detection</h3>
            <div id="status" class="status">Ready to detect location</div>
            <button class="location-button" onclick="getCurrentLocation()">
                🎯 Get My GPS Location
            </button>
            <button class="location-button" onclick="watchLocation()">
                📡 Track My Location
            </button>
            <div id="locationInfo" class="location-info" style="display:none;">
                <div id="coordinates" class="coordinates"></div>
                <div id="accuracy"></div>
                <div id="timestamp"></div>
            </div>
        </div>

        <script>
            let watchId = null;
            let lastKnownPosition = null;

            function updateStatus(message, isError = false) {
                const statusDiv = document.getElementById('status');
                statusDiv.innerHTML = message;
                statusDiv.style.color = isError ? '#ff6b6b' : 'white';
            }

            function displayLocationInfo(position) {
                const coords = position.coords;
                const timestamp = new Date(position.timestamp);
                
                lastKnownPosition = {
                    latitude: coords.latitude,
                    longitude: coords.longitude,
                    accuracy: coords.accuracy,
                    timestamp: position.timestamp
                };

                document.getElementById('coordinates').innerHTML = 
                    `📍 Lat: ${coords.latitude.toFixed(6)}<br>📍 Lon: ${coords.longitude.toFixed(6)}`;
                
                document.getElementById('accuracy').innerHTML = 
                    `🎯 Accuracy: ±${Math.round(coords.accuracy)}m`;
                
                document.getElementById('timestamp').innerHTML = 
                    `⏰ ${timestamp.toLocaleTimeString()}`;
                
                document.getElementById('locationInfo').style.display = 'block';

                // Store in sessionStorage for Streamlit access
                sessionStorage.setItem('gps_latitude', coords.latitude);
                sessionStorage.setItem('gps_longitude', coords.longitude);
                sessionStorage.setItem('gps_accuracy', coords.accuracy);
                sessionStorage.setItem('gps_timestamp', position.timestamp);
            }

            function handleLocationError(error) {
                let errorMessage = '';
                switch(error.code) {
                    case error.PERMISSION_DENIED:
                        errorMessage = '❌ Location access denied';
                        break;
                    case error.POSITION_UNAVAILABLE:
                        errorMessage = '❌ Location unavailable';
                        break;
                    case error.TIMEOUT:
                        errorMessage = '❌ Location request timeout';
                        break;
                    default:
                        errorMessage = '❌ Unknown location error';
                        break;
                }
                updateStatus(errorMessage, true);
            }

            function getCurrentLocation() {
                if (!navigator.geolocation) {
                    updateStatus('❌ Geolocation not supported', true);
                    return;
                }

                updateStatus('🔄 Getting your location...');
                
                navigator.geolocation.getCurrentPosition(
                    function(position) {
                        updateStatus('✅ Location detected successfully!');
                        displayLocationInfo(position);
                    },
                    handleLocationError,
                    {
                        enableHighAccuracy: true,
                        timeout: 15000,
                        maximumAge: 60000
                    }
                );
            }

            function watchLocation() {
                if (!navigator.geolocation) {
                    updateStatus('❌ Geolocation not supported', true);
                    return;
                }

                if (watchId !== null) {
                    navigator.geolocation.clearWatch(watchId);
                    watchId = null;
                    updateStatus('📍 Location tracking stopped');
                    return;
                }

                updateStatus('📡 Starting location tracking...');
                
                watchId = navigator.geolocation.watchPosition(
                    function(position) {
                        updateStatus('📡 Tracking your location...');
                        displayLocationInfo(position);
                    },
                    handleLocationError,
                    {
                        enableHighAccuracy: true,
                        timeout: 10000,
                        maximumAge: 5000
                    }
                );
            }

            // Auto-request permission on load
            window.addEventListener('load', function() {
                if (navigator.permissions) {
                    navigator.permissions.query({name: 'geolocation'}).then(function(result) {
                        if (result.state === 'granted') {
                            updateStatus('🎯 Location permission granted - Click to get location');
                        } else if (result.state === 'prompt') {
                            updateStatus('📍 Click button to request location access');
                        } else {
                            updateStatus('❌ Location permission denied', true);
                        }
                    });
                }
            });
        </script>
    </body>
    </html>
    """
    
    # Create the component
    location_data = components.html(gps_html, height=300)
    
    return location_data