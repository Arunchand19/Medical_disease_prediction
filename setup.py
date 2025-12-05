"""
Setup script for Medical Disease Prediction System
Run this script to initialize the project
"""

import os
import subprocess
import sys

def install_requirements():
    """Install required packages"""
    print("Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("Requirements installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"Error installing requirements: {e}")
        return False
    return True

def create_directories():
    """Create necessary directories"""
    directories = [
        'data',
        'models/saved_models',
        'reports',
        'utils',
        'pages'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"Created directory: {directory}")

def generate_datasets():
    """Generate sample datasets"""
    print("Generating sample datasets...")
    try:
        from data.sample_datasets import save_all_datasets
        save_all_datasets()
        print("Sample datasets created successfully!")
    except Exception as e:
        print(f"Error creating datasets: {e}")
        return False
    return True

def train_models():
    """Train machine learning models"""
    print("Training machine learning models...")
    try:
        from models.disease_models import train_all_models
        train_all_models()
        print("Models trained successfully!")
    except Exception as e:
        print(f"Error training models: {e}")
        return False
    return True

def main():
    """Main setup function"""
    print("Medical Disease Prediction System Setup")
    print("=" * 50)
    
    # Create directories
    create_directories()
    
    # Install requirements
    if not install_requirements():
        return
    
    # Generate datasets
    if not generate_datasets():
        return
    
    # Train models
    if not train_models():
        return
    
    print("\n" + "=" * 50)
    print("Setup completed successfully!")
    print("\nTo run the application:")
    print("streamlit run app.py")
    print("\nThe application will open in your web browser.")

if __name__ == "__main__":
    main()