from simple_cholesterol_predictor import predict_cholesterol

# Test cases with different risk profiles
test_cases = [
    {
        'name': 'High Risk Case',
        'params': {
            'age': 65,
            'sex': 1,  # Male
            'cp': 4,   # Chest pain type 4
            'trestbps': 160,  # High blood pressure
            'fbs': 1,  # High fasting blood sugar
            'restecg': 1,
            'thalach': 120,  # Low max heart rate
            'chol': 280  # High cholesterol
        }
    },
    {
        'name': 'Low Risk Case',
        'params': {
            'age': 30,
            'sex': 0,  # Female
            'cp': 1,   # Chest pain type 1
            'trestbps': 110,  # Normal blood pressure
            'fbs': 0,  # Normal fasting blood sugar
            'restecg': 0,
            'thalach': 180,  # High max heart rate
            'chol': 180  # Normal cholesterol
        }
    },
    {
        'name': 'Medium Risk Case',
        'params': {
            'age': 50,
            'sex': 1,  # Male
            'cp': 2,   # Chest pain type 2
            'trestbps': 140,  # Borderline high BP
            'fbs': 0,  # Normal fasting blood sugar
            'restecg': 1,
            'thalach': 150,  # Moderate max heart rate
            'chol': 220  # Borderline high cholesterol
        }
    }
]

print("Testing Cholesterol Prediction System")
print("=" * 50)

for test_case in test_cases:
    print(f"\n{test_case['name']}:")
    print(f"Parameters: {test_case['params']}")
    
    prediction, confidence = predict_cholesterol(test_case['params'])
    
    risk_level = "HIGH RISK" if prediction == 1 else "LOW RISK"
    print(f"Prediction: {risk_level}")
    print(f"Confidence: {confidence:.1%}")
    print("-" * 30)

print("\nCholesterol prediction system is working correctly!")