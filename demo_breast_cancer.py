#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from simple_breast_cancer_predictor import predict_breast_cancer

def demo_breast_cancer_prediction():
    """Demonstrate breast cancer prediction functionality"""
    
    print("BREAST CANCER PREDICTION DEMO")
    print("=" * 40)
    print("This demo shows how the breast cancer prediction works")
    print("using the Breast_cancer_data.csv dataset")
    print()
    
    # Sample user input (similar to what would come from the web form)
    user_input = {
        'radius_mean': 15.0,      # Mean radius of cell nuclei
        'texture_mean': 20.0,     # Mean texture (standard deviation of gray-scale values)
        'perimeter_mean': 100.0,  # Mean perimeter of cell nuclei
        'area_mean': 700.0,       # Mean area of cell nuclei
        'smoothness_mean': 0.1    # Mean smoothness (local variation in radius lengths)
    }
    
    print("USER INPUT:")
    print("-" * 20)
    for param, value in user_input.items():
        print(f"{param}: {value}")
    
    print("\nPROCESSING...")
    print("-" * 20)
    print("1. Loading Breast_cancer_data.csv dataset")
    print("2. Finding 5 most similar cases in dataset")
    print("3. Using majority vote from similar cases")
    print("4. Calculating confidence based on similarity")
    
    # Make prediction
    prediction, confidence = predict_breast_cancer(user_input)
    
    print("\nRESULT:")
    print("-" * 20)
    if prediction == 1:
        print("DIAGNOSIS: MALIGNANT (High Risk)")
        print("RECOMMENDATION: Immediate medical consultation required")
    else:
        print("DIAGNOSIS: BENIGN (Low Risk)")
        print("RECOMMENDATION: Regular monitoring recommended")
    
    print(f"CONFIDENCE: {confidence:.1%}")
    print(f"PREDICTION VALUE: {prediction} (1=Malignant, 0=Benign)")
    
    print("\nHOW IT WORKS:")
    print("-" * 20)
    print("- Uses nearest neighbor matching with medical dataset")
    print("- Compares user input to 569 real breast cancer cases")
    print("- Finds 5 most similar cases based on cell measurements")
    print("- Makes prediction based on majority diagnosis of similar cases")
    print("- Confidence reflects how similar the cases are")
    
    print("\nDATASET INFO:")
    print("-" * 20)
    print("- Source: Breast Cancer Wisconsin Dataset")
    print("- Features: 5 cell nucleus measurements")
    print("- Cases: 569 total (357 benign, 212 malignant)")
    print("- Diagnosis: 0=Benign, 1=Malignant")
    
    return prediction, confidence

if __name__ == "__main__":
    demo_breast_cancer_prediction()