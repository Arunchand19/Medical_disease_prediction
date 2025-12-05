#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models.simple_predictor import SimplePredictor

def test_prediction_system():
    print("Testing Medical Disease Prediction System...")
    
    # Initialize predictor
    predictor = SimplePredictor()
    
    # Try to load existing models
    if not predictor.load():
        print("No existing models found. Training new models...")
        predictor.train_and_save()
        predictor.load()
    
    print(f"Loaded models for: {list(predictor.models.keys())}")
    
    # Test diabetes prediction with sample data
    diabetes_params = {
        'Pregnancies': 1,
        'Glucose': 106,
        'BloodPressure': 89,
        'SkinThickness': 45,
        'Insulin': 0,
        'BMI': 33.5600,
        'DiabetesPedigreeFunction': 1.2490,
        'Age': 20
    }
    
    print("\nTesting diabetes prediction...")
    print(f"Input parameters: {diabetes_params}")
    
    prediction, confidence = predictor.predict('diabetes', diabetes_params)
    
    if prediction is not None:
        result = "HIGH RISK" if prediction == 1 else "LOW RISK"
        print(f"Prediction: {result}")
        print(f"Confidence: {confidence:.2%}")
        print("✅ Prediction successful!")
    else:
        print("❌ Prediction failed!")
    
    # Test with edge case values
    print("\nTesting with edge case values...")
    edge_case_params = {
        'Pregnancies': 0,
        'Glucose': 200,
        'BloodPressure': 122,
        'SkinThickness': 99,
        'Insulin': 846,
        'BMI': 67.1,
        'DiabetesPedigreeFunction': 2.42,
        'Age': 81
    }
    
    prediction2, confidence2 = predictor.predict('diabetes', edge_case_params)
    
    if prediction2 is not None:
        result2 = "HIGH RISK" if prediction2 == 1 else "LOW RISK"
        print(f"Prediction: {result2}")
        print(f"Confidence: {confidence2:.2%}")
        print("✅ Edge case prediction successful!")
    else:
        print("❌ Edge case prediction failed!")
    
    print("\n" + "="*50)
    print("Prediction system test completed!")

if __name__ == "__main__":
    test_prediction_system()