#!/usr/bin/env python3
"""
Setup script for Live Location Detection in Medical Disease Prediction System
"""

import os
import sys
import subprocess
import importlib

def check_and_install_packages():
    """Check and install required packages"""
    required_packages = [
        'streamlit>=1.28.0',
        'folium>=0.14.0',
        'streamlit-folium>=0.15.0',
        'requests>=2.31.0',
        'pandas>=1.5.0',
        'numpy>=1.24.0'
    ]
    
    print("🔍 Checking required packages...")
    
    for package in required_packages:
        package_name = package.split('>=')[0]
        try:
            importlib.import_module(package_name.replace('-', '_'))
            print(f"✅ {package_name} is installed")
        except ImportError:
            print(f"❌ {package_name} not found. Installing...")
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', package])
            print(f"✅ {package_name} installed successfully")

def verify_file_structure():
    """Verify all necessary files are in place"""
    required_files = [
        'utils/live_location.py',
        'utils/location_component.py',
        'utils/hospital_finder.py',
        'app.py',
        'test_live_location.py'
    ]
    
    print("\n📁 Verifying file structure...")
    
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✅ {file_path} exists")
        else:
            print(f"❌ {file_path} missing")
            return False
    
    return True

def test_imports():
    """Test if all modules can be imported"""
    print("\n🧪 Testing module imports...")
    
    try:
        from utils.live_location import LiveLocationDetector
        print("✅ LiveLocationDetector imported successfully")
        
        from utils.location_component import create_gps_component
        print("✅ GPS component imported successfully")
        
        from utils.hospital_finder import HospitalFinder
        print("✅ HospitalFinder imported successfully")
        
        # Test basic functionality
        detector = LiveLocationDetector()
        finder = HospitalFinder()
        
        print("✅ All modules initialized successfully")
        return True
        
    except Exception as e:
        print(f"❌ Import error: {str(e)}")
        return False

def create_demo_script():
    """Create a simple demo script"""
    demo_content = '''
import streamlit as st
from utils.live_location import LiveLocationDetector

st.title("📍 Live Location Demo")

detector = LiveLocationDetector()

st.markdown("## Quick Location Test")
location = detector.get_ip_location()

if location:
    st.success(f"📍 Detected location: {location['city']}, {location['region']}")
    st.info(f"Coordinates: {location['latitude']:.6f}, {location['longitude']:.6f}")
else:
    st.error("Could not detect location")

st.markdown("## GPS Location Interface")
gps_data = detector.get_browser_location()

if gps_data:
    st.json(gps_data)
'''
    
    with open('demo_live_location.py', 'w') as f:
        f.write(demo_content)
    
    print("✅ Demo script created: demo_live_location.py")

def main():
    """Main setup function"""
    print("🚀 Setting up Live Location Detection System")
    print("=" * 50)
    
    # Step 1: Check packages
    check_and_install_packages()
    
    # Step 2: Verify files
    if not verify_file_structure():
        print("\n❌ File structure verification failed!")
        return False
    
    # Step 3: Test imports
    if not test_imports():
        print("\n❌ Module import test failed!")
        return False
    
    # Step 4: Create demo
    create_demo_script()
    
    print("\n" + "=" * 50)
    print("🎉 Live Location Detection Setup Complete!")
    print("\n📋 Next Steps:")
    print("1. Run the main app: streamlit run app.py")
    print("2. Test live location: streamlit run test_live_location.py")
    print("3. Try the demo: streamlit run demo_live_location.py")
    print("\n🌟 Features Available:")
    print("• 🎯 High-precision GPS detection")
    print("• 🌐 IP-based location fallback")
    print("• 📝 Manual coordinate entry")
    print("• 🗺️ Interactive live maps")
    print("• 🏥 Dynamic hospital search")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)