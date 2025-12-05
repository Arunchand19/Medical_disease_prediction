import os
import sys
import subprocess

def check_models():
    """Check if models are available and working"""
    try:
        from models.corrected_disease_models import CorrectedDiseasePredictor
        
        predictor = CorrectedDiseasePredictor()
        if predictor.load_models() and len(predictor.models) > 0:
            print(f"✓ Models loaded successfully: {list(predictor.models.keys())}")
            return True
        else:
            print("✗ No models found. Training new models...")
            from models.corrected_disease_models import train_all_corrected_models
            train_all_corrected_models()
            return True
    except Exception as e:
        print(f"✗ Error with models: {e}")
        return False

def launch_app():
    """Launch the Streamlit app"""
    if check_models():
        print("\n🚀 Launching AI Medical Disease Prediction System...")
        print("📊 The app will open in your default browser")
        print("🔗 URL: http://localhost:8501")
        print("\n⚠️  Note: If you encounter any prediction errors, please refresh the page")
        print("💡 The system now uses corrected models that match the actual datasets")
        
        # Launch Streamlit
        try:
            subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py", "--server.port", "8501"], 
                         cwd=os.getcwd())
        except KeyboardInterrupt:
            print("\n👋 App stopped by user")
        except Exception as e:
            print(f"\n❌ Error launching app: {e}")
    else:
        print("❌ Cannot launch app due to model issues")

if __name__ == "__main__":
    launch_app()