#!/usr/bin/env python3
"""
AI Medical Disease Prediction System - Smart Launcher
Automatically detects system state and guides user through setup/launch
"""

import os
import sys
import subprocess

def check_system_ready():
    """Check if the system is ready to run"""
    
    # Check if main app exists
    if not os.path.exists('app.py'):
        return False, "Main application file (app.py) not found"
    
    # Check if models directory exists
    if not os.path.exists('models/saved_models'):
        return False, "Models directory not found"
    
    # Check if any models exist
    model_files = [f for f in os.listdir('models/saved_models') if f.endswith('_model.pkl')]
    if len(model_files) < 3:  # At least 3 models should exist
        return False, "Insufficient trained models found"
    
    # Check if database exists
    if not os.path.exists('medical_predictions.db'):
        return False, "Database not initialized"
    
    return True, "System ready"

def run_setup():
    """Run the complete system setup"""
    print("🔧 Running system setup...")
    print("This may take a few minutes...")
    print()
    
    try:
        result = subprocess.run([sys.executable, 'setup_complete_system.py'], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Setup completed successfully!")
            return True
        else:
            print("❌ Setup failed!")
            print("Error output:", result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ Setup error: {str(e)}")
        return False

def run_tests():
    """Run system tests"""
    print("🧪 Running system tests...")
    
    try:
        result = subprocess.run([sys.executable, 'test_complete_system.py'], 
                              capture_output=True, text=True)
        
        print(result.stdout)
        return result.returncode == 0
        
    except Exception as e:
        print(f"❌ Test error: {str(e)}")
        return False

def launch_application():
    """Launch the Streamlit application"""
    print("🚀 Launching AI Medical Disease Prediction System...")
    print("📍 The application will open in your default browser")
    print("🌐 URL: http://localhost:8501")
    print()
    print("⚠️  MEDICAL DISCLAIMER:")
    print("   This system is for educational purposes only.")
    print("   Always consult healthcare professionals for medical advice.")
    print("   For emergencies, contact emergency services immediately.")
    print()
    print("💡 Press Ctrl+C to stop the application")
    print("-" * 60)
    
    try:
        subprocess.run([sys.executable, 'run_app.py'])
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Launch error: {str(e)}")

def main():
    """Main launcher function"""
    print("🏥 AI Medical Disease Prediction System - Smart Launcher")
    print("=" * 60)
    print()
    
    # Check if system is ready
    is_ready, message = check_system_ready()
    
    if is_ready:
        print("✅ System is ready to run!")
        print(f"Status: {message}")
        print()
        
        # Ask user what they want to do
        print("What would you like to do?")
        print("1. 🚀 Launch the application")
        print("2. 🧪 Run system tests")
        print("3. 🔧 Re-run setup")
        print("4. ❌ Exit")
        print()
        
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == '1':
            launch_application()
        elif choice == '2':
            run_tests()
        elif choice == '3':
            if run_setup():
                launch_application()
        elif choice == '4':
            print("👋 Goodbye!")
        else:
            print("❌ Invalid choice. Launching application...")
            launch_application()
    
    else:
        print("⚠️ System not ready!")
        print(f"Issue: {message}")
        print()
        print("🔧 Running automatic setup...")
        print()
        
        if run_setup():
            print()
            print("✅ Setup completed! Launching application...")
            print()
            launch_application()
        else:
            print()
            print("❌ Setup failed. Please check the errors above.")
            print("💡 Try running manually:")
            print("   1. python setup_complete_system.py")
            print("   2. python run_app.py")

if __name__ == "__main__":
    main()