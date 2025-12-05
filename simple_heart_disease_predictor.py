import pandas as pd
import numpy as np

def predict_heart_disease(user_params):
    """Compare user parameters with heart disease dataset and predict outcome"""
    try:
        # Load heart disease dataset
        df = pd.read_csv('data/Heart_Disease_Prediction.csv')
        
        # Extract features and target
        features = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']
        
        # Create user input array
        user_values = [user_params.get(f, 0) for f in features]
        
        # Calculate distances to all samples in dataset
        distances = []
        for _, row in df.iterrows():
            dataset_values = [row[f] for f in features]
            # Calculate Euclidean distance
            distance = np.sqrt(sum((u - d)**2 for u, d in zip(user_values, dataset_values)))
            distances.append((distance, row['target']))
        
        # Find 5 nearest neighbors
        distances.sort(key=lambda x: x[0])
        nearest_5 = distances[:5]
        
        # Predict based on majority vote of nearest neighbors
        outcomes = [outcome for _, outcome in nearest_5]
        prediction = 1 if sum(outcomes) >= 3 else 0
        confidence = sum(outcomes) / 5 if prediction == 1 else (5 - sum(outcomes)) / 5
        
        return prediction, confidence
        
    except Exception as e:
        print(f"Error in heart disease prediction: {e}")
        return None, 0.0

if __name__ == "__main__":
    # Test
    test_params = {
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
    pred, conf = predict_heart_disease(test_params)
    print(f"Prediction: {pred}, Confidence: {conf:.2%}")