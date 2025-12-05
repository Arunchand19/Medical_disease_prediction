#!/usr/bin/env python3
"""
Installation script for enhanced hospital finder dependencies
"""

import subprocess
import sys
import os

def install_package(package):
    """Install a package using pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        return True
    except subprocess.CalledProcessError:
        return False

def main():
    """Install required packages for hospital finder"""
    print("🏥 Installing Enhanced Hospital Finder Dependencies")
    print("=" * 60)
    
    required_packages = [
        "folium>=0.14.0",
        "streamlit-folium>=0.15.0", 
        "requests>=2.31.0"
    ]
    
    for package in required_packages:
        print(f"\n📦 Installing {package}...")
        if install_package(package):
            print(f"✅ Successfully installed {package}")
        else:
            print(f"❌ Failed to install {package}")
    
    print("\n" + "=" * 60)
    print("🎉 Installation complete!")
    print("\n📋 Next steps:")
    print("1. Run: python test_hospital_finder.py")
    print("2. Launch app: streamlit run app.py")
    print("3. Navigate to 'Find Hospitals' section")

if __name__ == "__main__":
    main()