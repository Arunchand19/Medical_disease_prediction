import pandas as pd
import numpy as np

def predict_parkinsons(user_params):
    """Compare user parameters with Parkinson's dataset and predict outcome"""
    try:
        # Load Parkinson's dataset
        df = pd.read_csv('data/Parkinsson disease.csv')
        
        # Extract features (all columns except 'status')
        features = [col for col in df.columns if col != 'status']
        
        # Create user input array
        user_values = [user_params.get(f, 0) for f in features]
        
        # Normalize features to prevent large values from dominating distance calculation
        df_features = df[features]
        feature_means = df_features.mean()
        feature_stds = df_features.std()
        
        # Normalize user values
        normalized_user = [(user_values[i] - feature_means[features[i]]) / feature_stds[features[i]] 
                          for i in range(len(features))]
        
        # Calculate distances to all samples in dataset
        distances = []
        for _, row in df.iterrows():
            # Normalize dataset values
            normalized_dataset = [(row[features[i]] - feature_means[features[i]]) / feature_stds[features[i]] 
                                 for i in range(len(features))]
            
            # Calculate Euclidean distance
            distance = np.sqrt(sum((u - d)**2 for u, d in zip(normalized_user, normalized_dataset)))
            # Status: 1 = Parkinson's, 0 = Healthy
            outcome = int(row['status'])
            distances.append((distance, outcome))
        
        # Find 5 nearest neighbors for better accuracy
        distances.sort(key=lambda x: x[0])
        nearest_5 = distances[:5]
        
        # Predict based on majority vote of nearest neighbors
        outcomes = [outcome for _, outcome in nearest_5]
        prediction = 1 if sum(outcomes) >= 3 else 0
        confidence = sum(outcomes) / 5 if prediction == 1 else (5 - sum(outcomes)) / 5
        
        return prediction, confidence
        
    except Exception as e:
        print(f"Error in Parkinson's disease prediction: {e}")
        return None, 0.0

if __name__ == "__main__":
    # Test
    test_params = {
        'MDVP:Fo(Hz)': 150.0,
        'MDVP:Fhi(Hz)': 200.0,
        'MDVP:Flo(Hz)': 120.0,
        'MDVP:Jitter(%)': 0.01,
        'MDVP:Jitter(Abs)': 0.0001,
        'MDVP:RAP': 0.01,
        'MDVP:PPQ': 0.01,
        'Jitter:DDP': 0.03,
        'MDVP:Shimmer': 0.05,
        'MDVP:Shimmer(dB)': 0.5,
        'Shimmer:APQ3': 0.03,
        'Shimmer:APQ5': 0.04,
        'MDVP:APQ': 0.05,
        'Shimmer:DDA': 0.08,
        'NHR': 0.1,
        'HNR': 20.0,
        'RPDE': 0.5,
        'DFA': 0.7,
        'spread1': -5.0,
        'spread2': 0.2,
        'D2': 2.5,
        'PPE': 0.3
    }
    pred, conf = predict_parkinsons(test_params)
    print(f"Prediction: {pred}, Confidence: {conf:.2%}")