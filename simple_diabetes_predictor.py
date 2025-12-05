import pandas as pd
import numpy as np

def predict_diabetes(user_params):
    """Compare user parameters with diabetes dataset and predict outcome"""
    try:
        # Load diabetes dataset
        df = pd.read_csv('data/diabetes.csv')
        
        # Extract features and target
        features = ['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age']
        
        # Create user input array
        user_values = [user_params.get(f, 0) for f in features]
        
        # Calculate distances to all samples in dataset
        distances = []
        for _, row in df.iterrows():
            dataset_values = [row[f] for f in features]
            # Calculate Euclidean distance
            distance = np.sqrt(sum((u - d)**2 for u, d in zip(user_values, dataset_values)))
            distances.append((distance, row['Outcome']))
        
        # Find 5 nearest neighbors
        distances.sort(key=lambda x: x[0])
        nearest_5 = distances[:5]
        
        # Predict based on majority vote of nearest neighbors
        outcomes = [outcome for _, outcome in nearest_5]
        prediction = 1 if sum(outcomes) >= 3 else 0
        confidence = sum(outcomes) / 5 if prediction == 1 else (5 - sum(outcomes)) / 5
        
        return prediction, confidence
        
    except Exception as e:
        print(f"Error in diabetes prediction: {e}")
        return None, 0.0

if __name__ == "__main__":
    # Test
    test_params = {
        'Pregnancies': 8,
        'Glucose': 100,
        'BloodPressure': 63,
        'SkinThickness': 49,
        'Insulin': 0,
        'BMI': 33.55,
        'DiabetesPedigreeFunction': 1.249,
        'Age': 20
    }
    pred, conf = predict_diabetes(test_params)
    print(f"Prediction: {pred}, Confidence: {conf:.2%}")