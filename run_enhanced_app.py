#!/usr/bin/env python3
"""
Run the Enhanced Medical Disease Prediction System
"""

import streamlit as st
import subprocess
import sys
import os

def main():
    # Change to the script directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # Run the Streamlit app
    subprocess.run([
        sys.executable, "-m", "streamlit", "run", "main_app.py",
        "--server.port", "8501",
        "--server.address", "localhost"
    ])

if __name__ == "__main__":
    main()
