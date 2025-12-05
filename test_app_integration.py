import sys
import os
sys.path.append('.')

# Test the app integration without Streamlit
def test_app_integration():
    """Test the app integration with corrected models"""
    
    # Import the functions from app.py
    import importlib.util
    spec = importlib.util.spec_from_file_location("app", "app.py")
    app_module = importlib.util.module_from_spec(spec)
    
    # Mock streamlit functions to avoid import errors
    class MockStreamlit:
        def cache_resource(self, func):
            return func
        def error(self, msg):
            print(f"ERROR: {msg}")
        def warning(self, msg):
            print(f"WARNING: {msg}")
        def success(self, msg):
            print(f"SUCCESS: {msg}")
    
    # Replace streamlit in the module
    sys.modules['streamlit'] = MockStreamlit()
    
    try:
        spec.loader.exec_module(app_module)
        
        # Test loading models
        print("Testing model loading...")
        models, scalers = app_module.load_models()
        
        if models and scalers:
            print(f"✓ Models loaded successfully: {list(models.keys())}")
            
            # Test diabetes prediction
            diabetes_params = {
                'Pregnancies': 6,
                'Glucose': 148,
                'BloodPressure': 72,
                'SkinThickness': 35,
                'Insulin': 0,
                'BMI': 33.6,
                'DiabetesPedigreeFunction': 0.627,
                'Age': 50
            }
            
            prediction, confidence = app_module.make_prediction('diabetes', diabetes_params, models, scalers)
            
            if prediction is not None:
                print(f"✓ Diabetes prediction successful: {prediction} (confidence: {confidence:.2%})")
            else:
                print("✗ Diabetes prediction failed")
            
            # Test heart disease prediction
            heart_params = {
                'age': 63,
                'sex': 1,
                'cp': 3,
                'trestbps': 145,
                'chol': 233,
                'fbs': 1,
                'restecg': 0,
                'thalach': 150,
                'exang': 0,
                'oldpeak': 2.3,
                'slope': 0,
                'ca': 0,
                'thal': 1
            }
            
            prediction, confidence = app_module.make_prediction('heart_disease', heart_params, models, scalers)
            
            if prediction is not None:
                print(f"✓ Heart disease prediction successful: {prediction} (confidence: {confidence:.2%})")
            else:
                print("✗ Heart disease prediction failed")
                
            return True
        else:
            print("✗ Failed to load models")
            return False
            
    except Exception as e:
        print(f"✗ Error testing app integration: {str(e)}")
        return False

if __name__ == "__main__":
    test_app_integration()