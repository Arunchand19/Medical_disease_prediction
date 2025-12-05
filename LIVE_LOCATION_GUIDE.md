# 📍 Live Location Detection Guide

## Overview
The Medical Disease Prediction System now includes advanced live location detection for accurate hospital finding and location-based services.

## 🌟 New Features

### 1. 🎯 High-Precision GPS Detection
- **Real-time GPS coordinates** from device sensors
- **Accuracy indicators** (±meters)
- **Location tracking** with continuous updates
- **Permission handling** with user-friendly prompts

### 2. 🌐 Smart IP-Based Detection
- **Automatic fallback** when GPS is unavailable
- **Multiple API endpoints** for reliability
- **City-level accuracy** for approximate location
- **No permissions required**

### 3. 📝 Manual Location Entry
- **Coordinate input** (latitude/longitude)
- **Address geocoding** (convert addresses to coordinates)
- **Interactive map selection** (click to set location)
- **Validation and error handling**

### 4. 🗺️ Live Interactive Maps
- **Real-time location display**
- **Clickable map interface**
- **Accuracy circles** for GPS precision
- **Hospital markers** with detailed info

## 🚀 How to Use

### Quick Start
1. **Run the setup script:**
   ```bash
   python setup_live_location.py
   ```

2. **Launch the application:**
   ```bash
   streamlit run app.py
   ```

3. **Navigate to "Find Hospitals"**

### Location Detection Methods

#### Method 1: GPS Detection (Most Accurate)
1. Select "🎯 GPS (Most Accurate)"
2. Click "📍 Get My Exact Location"
3. Allow location access when prompted
4. View your precise coordinates with accuracy

#### Method 2: IP Detection (Quick & Easy)
1. Select "🌐 IP Detection (Approximate)"
2. Click "🌐 Detect Location by IP"
3. Get instant city-level location
4. No permissions required

#### Method 3: Manual Entry (Custom)
1. Select "📝 Manual Entry"
2. Choose "Coordinates" or "Address/City"
3. Enter your location details
4. Confirm and use the location

### Hospital Search
1. **Set your location** using any method above
2. **Adjust search radius** (1-50 km)
3. **Filter by specialty** (optional)
4. **Click "🔍 Find Hospitals"**
5. **View results** on map and in detailed list

## 🔧 Technical Details

### GPS Accuracy Levels
- **High (±5-50m)**: GPS with high accuracy enabled
- **Medium (±50-500m)**: Standard GPS
- **City Level (±1-10km)**: IP-based detection
- **Manual**: User-specified coordinates

### Browser Compatibility
- **Chrome/Edge**: Full GPS support
- **Firefox**: Full GPS support
- **Safari**: Full GPS support (iOS 14.5+)
- **Mobile browsers**: Enhanced GPS accuracy

### Privacy & Security
- **No data storage**: Location data stays in your browser
- **Permission-based**: GPS only works with user consent
- **Secure APIs**: All location services use HTTPS
- **Local processing**: Coordinates processed locally

## 🛠️ Troubleshooting

### GPS Not Working?
1. **Check permissions**: Allow location access in browser
2. **Enable location services**: Turn on device GPS
3. **Try different browser**: Some browsers have better GPS support
4. **Use IP detection**: Fallback to approximate location

### Inaccurate Location?
1. **Wait for GPS lock**: Initial readings may be less accurate
2. **Move outdoors**: GPS works better with clear sky view
3. **Refresh location**: Click detect button again
4. **Use manual entry**: Enter known coordinates

### No Hospitals Found?
1. **Increase search radius**: Try 10-20 km range
2. **Check location**: Verify coordinates are correct
3. **Try different area**: Some rural areas have fewer hospitals
4. **Remove specialty filter**: Search for all hospital types

## 📱 Mobile Usage

### Best Practices
- **Allow location access** when prompted
- **Use in good signal areas** for better GPS accuracy
- **Keep app in foreground** during location detection
- **Enable high accuracy mode** in device settings

### Mobile-Specific Features
- **Touch-friendly interface**
- **Swipe gestures** on maps
- **Auto-zoom** to user location
- **Call hospital directly** from results

## 🔮 Advanced Features

### Location Tracking
- **Continuous updates** as you move
- **Real-time hospital search** updates
- **Movement detection** with automatic refresh
- **Battery-optimized** tracking

### Map Interactions
- **Click to set location** on map
- **Drag markers** to adjust position
- **Zoom controls** for detailed view
- **Layer switching** (satellite, terrain)

### Data Export
- **Save favorite locations**
- **Export hospital lists**
- **Share location links**
- **Download offline maps** (future feature)

## 🆘 Support

### Common Issues
- **"Location access denied"**: Check browser permissions
- **"GPS timeout"**: Try IP detection instead
- **"No hospitals found"**: Increase search radius
- **"Map not loading"**: Check internet connection

### Getting Help
1. **Check this guide** for common solutions
2. **Run test script**: `streamlit run test_live_location.py`
3. **View browser console** for error messages
4. **Contact support** with specific error details

## 🎯 Tips for Best Results

### For Accurate GPS
- **Use outdoors** or near windows
- **Wait 30-60 seconds** for GPS lock
- **Keep device still** during detection
- **Enable high accuracy** in device settings

### For Hospital Search
- **Start with 5-10 km radius**
- **Use specialty filters** for specific needs
- **Check multiple hospitals** for comparison
- **Verify hospital information** before visiting

### For Emergency Situations
- **Call emergency services** (911/112) immediately
- **Don't rely solely on app** for emergencies
- **Have backup contact numbers** ready
- **Know nearest hospital address** manually

---

**🏥 Made with ❤️ for better healthcare through technology**

*For technical support or feature requests, please contact the development team.*