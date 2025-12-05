import sys
import os
sys.path.append('.')

from models.corrected_disease_models import CorrectedDiseasePredictor

def test_models():
    """Test the corrected disease prediction models"""
    predictor = CorrectedDiseasePredictor()
    
    # Load models
    if predictor.load_models():
        print("Models loaded successfully!")
        print(f"Available models: {list(predictor.models.keys())}")
        
        # Test diabetes prediction
        if 'diabetes' in predictor.models:
            diabetes_input = {
                'Pregnancies': 6,
                'Glucose': 148,
                'BloodPressure': 72,
                'SkinThickness': 35,
                'Insulin': 0,
                'BMI': 33.6,
                'DiabetesPedigreeFunction': 0.627,
                'Age': 50
            }
            
            prediction, confidence = predictor.predict('diabetes', diabetes_input)
            print(f"\nDiabetes Test:")
            print(f"Input: {diabetes_input}")
            print(f"Prediction: {prediction} (0=No Diabetes, 1=Diabetes)")
            print(f"Confidence: {confidence:.2%}")
        
        # Test heart disease prediction
        if 'heart_disease' in predictor.models:
            heart_input = {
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
            
            prediction, confidence = predictor.predict('heart_disease', heart_input)
            print(f"\nHeart Disease Test:")
            print(f"Input: {heart_input}")
            print(f"Prediction: {prediction} (0=No Heart Disease, 1=Heart Disease)")
            print(f"Confidence: {confidence:.2%}")
        
        return True
    else:
        print("Failed to load models!")
        return False

if __name__ == "__main__":
    test_models()