import sys
import os
sys.path.append('.')

from models.corrected_disease_models import CorrectedDiseasePredictor

def test_prediction_functionality():
    """Test prediction functionality directly"""
    
    print("Loading corrected disease predictor...")
    predictor = CorrectedDiseasePredictor()
    
    if predictor.load_models():
        print(f"Models loaded: {list(predictor.models.keys())}")
        
        # Test diabetes prediction with the exact same parameters from the UI
        diabetes_params = {
            'Pregnancies': 2,
            'Glucose': 100,
            'BloodPressure': 60,
            'SkinThickness': 49,
            'Insulin': 423,
            'BMI': 33.5500,
            'DiabetesPedigreeFunction': 1.2490,
            'Age': 20
        }
        
        print(f"\nTesting diabetes prediction with parameters: {diabetes_params}")
        
        prediction, confidence = predictor.predict('diabetes', diabetes_params)
        
        if prediction is not None:
            result = "HIGH RISK" if prediction == 1 else "LOW RISK"
            print(f"Prediction: {result}")
            print(f"Confidence: {confidence:.2%}")
            print("SUCCESS: Prediction completed successfully!")
        else:
            print("ERROR: Prediction failed")
            
        # Test with heart disease parameters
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
        
        print(f"\nTesting heart disease prediction with parameters: {heart_params}")
        
        prediction, confidence = predictor.predict('heart_disease', heart_params)
        
        if prediction is not None:
            result = "HIGH RISK" if prediction == 1 else "LOW RISK"
            print(f"Prediction: {result}")
            print(f"Confidence: {confidence:.2%}")
            print("SUCCESS: Heart disease prediction completed successfully!")
        else:
            print("ERROR: Heart disease prediction failed")
            
        return True
    else:
        print("ERROR: Failed to load models")
        return False

if __name__ == "__main__":
    test_prediction_functionality()