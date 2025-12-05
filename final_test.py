print("Testing Medical Disease Prediction System...")

# Test 1: Simple Predictor
from models.simple_predictor import SimplePredictor

predictor = SimplePredictor()
if predictor.load():
    print("OK Models loaded successfully")
    
    # Test with exact UI parameters
    heart_params = {
        'age': 20, 'sex': 1, 'cp': 1, 'trestbps': 147, 'chol': 345, 
        'fbs': 0, 'restecg': 1, 'thalach': 136, 'exang': 0, 
        'oldpeak': 3.1, 'slope': 1, 'ca': 2, 'thal': 1
    }
    
    pred, conf = predictor.predict('heart_disease', heart_params)
    if pred is not None:
        result = "HIGH RISK" if pred == 1 else "LOW RISK"
        print(f"OK Heart Disease: {result} ({conf:.1%} confidence)")
    else:
        print("ERROR Heart Disease prediction failed")
        
    # Test diabetes
    diabetes_params = {
        'Pregnancies': 2, 'Glucose': 100, 'BloodPressure': 60, 
        'SkinThickness': 49, 'Insulin': 423, 'BMI': 33.55, 
        'DiabetesPedigreeFunction': 1.249, 'Age': 20
    }
    
    pred, conf = predictor.predict('diabetes', diabetes_params)
    if pred is not None:
        result = "HIGH RISK" if pred == 1 else "LOW RISK"
        print(f"OK Diabetes: {result} ({conf:.1%} confidence)")
    else:
        print("ERROR Diabetes prediction failed")
        
    print("\nSYSTEM READY! Run: streamlit run app.py")
else:
    print("ERROR Failed to load models")