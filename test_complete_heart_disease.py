"""
Complete Heart Disease Prediction Test
Tests the integration with the main app system
"""

import pandas as pd
from simple_heart_disease_predictor import predict_heart_disease

def test_heart_disease_with_dataset_validation():
    """Test heart disease prediction and validate against dataset"""
    
    print("Heart Disease Prediction System Test")
    print("=" * 40)
    
    # Load the dataset to verify structure
    try:
        df = pd.read_csv('data/Heart_Disease_Prediction.csv')
        print(f"Dataset loaded: {len(df)} records")
        print(f"Features: {list(df.columns)}")
        print(f"Target distribution: {df['target'].value_counts().to_dict()}")
        print()
    except Exception as e:
        print(f"Error loading dataset: {e}")
        return
    
    # Test with actual dataset values
    test_cases = [
        {
            'name': 'Dataset Sample 1 (First Row)',
            'params': {
                'age': 63, 'sex': 1, 'cp': 3, 'trestbps': 145, 'chol': 233,
                'fbs': 1, 'restecg': 0, 'thalach': 150, 'exang': 0,
                'oldpeak': 2.3, 'slope': 0, 'ca': 0, 'thal': 1
            },
            'expected': 1
        },
        {
            'name': 'Dataset Sample 2 (Low Risk)',
            'params': {
                'age': 37, 'sex': 1, 'cp': 2, 'trestbps': 130, 'chol': 250,
                'fbs': 0, 'restecg': 1, 'thalach': 187, 'exang': 0,
                'oldpeak': 3.5, 'slope': 0, 'ca': 0, 'thal': 2
            },
            'expected': 1
        },
        {
            'name': 'Custom High Risk',
            'params': {
                'age': 70, 'sex': 1, 'cp': 3, 'trestbps': 180, 'chol': 350,
                'fbs': 1, 'restecg': 2, 'thalach': 100, 'exang': 1,
                'oldpeak': 4.0, 'slope': 0, 'ca': 3, 'thal': 3
            },
            'expected': None  # Unknown
        },
        {
            'name': 'Custom Low Risk',
            'params': {
                'age': 30, 'sex': 0, 'cp': 0, 'trestbps': 100, 'chol': 150,
                'fbs': 0, 'restecg': 0, 'thalach': 190, 'exang': 0,
                'oldpeak': 0.0, 'slope': 2, 'ca': 0, 'thal': 2
            },
            'expected': None  # Unknown
        }
    ]
    
    correct_predictions = 0
    total_predictions = 0
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"{i}. {test_case['name']}")
        print("-" * 30)
        
        prediction, confidence = predict_heart_disease(test_case['params'])
        
        if prediction is not None:
            risk_level = "HIGH RISK" if prediction == 1 else "LOW RISK"
            print(f"Prediction: {risk_level}")
            print(f"Confidence: {confidence:.1%}")
            
            if test_case['expected'] is not None:
                expected_risk = "HIGH RISK" if test_case['expected'] == 1 else "LOW RISK"
                print(f"Expected: {expected_risk}")
                
                if prediction == test_case['expected']:
                    print("Result: CORRECT")
                    correct_predictions += 1
                else:
                    print("Result: DIFFERENT (using nearest neighbor approach)")
                
                total_predictions += 1
            
            # Show risk factors
            params = test_case['params']
            risk_factors = []
            
            if params['age'] > 55:
                risk_factors.append("Advanced age")
            if params['sex'] == 1:
                risk_factors.append("Male gender")
            if params['cp'] in [2, 3]:
                risk_factors.append("Chest pain")
            if params['trestbps'] > 140:
                risk_factors.append("High blood pressure")
            if params['chol'] > 240:
                risk_factors.append("High cholesterol")
            if params['fbs'] == 1:
                risk_factors.append("High fasting blood sugar")
            if params['thalach'] < 120:
                risk_factors.append("Low max heart rate")
            if params['exang'] == 1:
                risk_factors.append("Exercise induced angina")
            if params['oldpeak'] > 2.0:
                risk_factors.append("Significant ST depression")
            
            if risk_factors:
                print(f"Risk Factors: {', '.join(risk_factors)}")
            else:
                print("Risk Factors: None identified")
        
        else:
            print("Prediction: FAILED")
        
        print()
    
    if total_predictions > 0:
        accuracy = (correct_predictions / total_predictions) * 100
        print(f"Accuracy on known cases: {accuracy:.1f}% ({correct_predictions}/{total_predictions})")
    
    print("=" * 40)
    print("Heart Disease Prediction Test Complete!")
    print("\nNote: This system uses nearest neighbor matching")
    print("Predictions are based on similarity to dataset cases")

if __name__ == "__main__":
    test_heart_disease_with_dataset_validation()