import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from simple_heart_disease_predictor import predict_heart_disease

def test_heart_disease_predictions():
    """Test heart disease predictions with various scenarios"""
    
    print("Testing Heart Disease Prediction System")
    print("=" * 50)
    
    # Test cases with different risk profiles
    test_cases = [
        {
            'name': 'High Risk Patient',
            'params': {
                'age': 65,
                'sex': 1,  # Male
                'cp': 3,   # Typical angina
                'trestbps': 160,  # High blood pressure
                'chol': 300,      # High cholesterol
                'fbs': 1,         # High fasting blood sugar
                'restecg': 1,     # Abnormal ECG
                'thalach': 120,   # Low max heart rate
                'exang': 1,       # Exercise induced angina
                'oldpeak': 3.0,   # High ST depression
                'slope': 0,       # Downsloping
                'ca': 2,          # 2 major vessels
                'thal': 3         # Reversible defect
            }
        },
        {
            'name': 'Low Risk Patient',
            'params': {
                'age': 35,
                'sex': 0,  # Female
                'cp': 0,   # Asymptomatic
                'trestbps': 110,  # Normal blood pressure
                'chol': 180,      # Normal cholesterol
                'fbs': 0,         # Normal fasting blood sugar
                'restecg': 0,     # Normal ECG
                'thalach': 180,   # High max heart rate
                'exang': 0,       # No exercise induced angina
                'oldpeak': 0.0,   # No ST depression
                'slope': 2,       # Upsloping
                'ca': 0,          # No major vessels
                'thal': 2         # Fixed defect
            }
        },
        {
            'name': 'Moderate Risk Patient',
            'params': {
                'age': 50,
                'sex': 1,  # Male
                'cp': 2,   # Non-anginal pain
                'trestbps': 140,  # Borderline high BP
                'chol': 220,      # Borderline high cholesterol
                'fbs': 0,         # Normal fasting blood sugar
                'restecg': 0,     # Normal ECG
                'thalach': 150,   # Moderate max heart rate
                'exang': 0,       # No exercise induced angina
                'oldpeak': 1.0,   # Mild ST depression
                'slope': 1,       # Flat
                'ca': 1,          # 1 major vessel
                'thal': 2         # Fixed defect
            }
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n{i}. Testing {test_case['name']}")
        print("-" * 30)
        
        prediction, confidence = predict_heart_disease(test_case['params'])
        
        if prediction is not None:
            risk_level = "HIGH RISK" if prediction == 1 else "LOW RISK"
            print(f"Prediction: {risk_level}")
            print(f"Confidence: {confidence:.2%}")
            
            # Show key parameters
            params = test_case['params']
            print(f"Key Parameters:")
            print(f"   Age: {params['age']}, Sex: {'Male' if params['sex'] == 1 else 'Female'}")
            print(f"   Chest Pain: {params['cp']}, BP: {params['trestbps']}")
            print(f"   Cholesterol: {params['chol']}, Max Heart Rate: {params['thalach']}")
        else:
            print("Prediction failed")
    
    print("\n" + "=" * 50)
    print("Heart Disease Prediction Test Complete!")

if __name__ == "__main__":
    test_heart_disease_predictions()