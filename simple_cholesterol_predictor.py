import pandas as pd
import numpy as np
import os

def predict_cholesterol(parameters):
    """
    Predict cholesterol risk using nearest neighbor matching from dataset
    """
    try:
        # Load cholesterol dataset
        df = pd.read_csv('data/cholesterol.csv')
        
        # Features to match
        features = ['age', 'sex', 'cp', 'trestbps', 'fbs', 'restecg', 'thalach', 'chol']
        
        # Create input vector
        input_values = []
        for feature in features:
            value = parameters.get(feature, 0)
            input_values.append(float(value))
        
        # Calculate distances to all records in dataset
        distances = []
        for idx, row in df.iterrows():
            distance = 0
            for i, feature in enumerate(features):
                # Normalize by feature range to give equal weight
                feature_range = df[feature].max() - df[feature].min()
                if feature_range > 0:
                    normalized_diff = (row[feature] - input_values[i]) / feature_range
                    distance += normalized_diff ** 2
                else:
                    distance += (row[feature] - input_values[i]) ** 2
            
            distances.append((np.sqrt(distance), idx, row['num']))
        
        # Sort by distance and get nearest neighbors
        distances.sort(key=lambda x: x[0])
        nearest_neighbors = distances[:5]  # Get 5 nearest neighbors
        
        # Make prediction based on nearest neighbors
        if nearest_neighbors:
            # Weighted voting based on inverse distance
            total_weight = 0
            weighted_sum = 0
            
            for distance, idx, target in nearest_neighbors:
                # Use inverse distance as weight (add small value to avoid division by zero)
                weight = 1 / (distance + 0.001)
                weighted_sum += target * weight
                total_weight += weight
            
            # Final prediction
            prediction_score = weighted_sum / total_weight
            prediction = 1 if prediction_score > 0.5 else 0
            
            # Calculate confidence based on agreement of neighbors
            neighbor_predictions = [target for _, _, target in nearest_neighbors]
            agreement = sum(1 for pred in neighbor_predictions if pred == prediction) / len(neighbor_predictions)
            confidence = max(0.6, agreement)  # Minimum confidence of 60%
            
            return prediction, confidence
        
        else:
            # Fallback: simple rule-based prediction
            # High cholesterol risk if cholesterol > 240 or multiple risk factors
            chol_level = parameters.get('chol', 200)
            age = parameters.get('age', 30)
            
            risk_score = 0
            if chol_level > 240:
                risk_score += 0.4
            elif chol_level > 200:
                risk_score += 0.2
            
            if age > 55:
                risk_score += 0.2
            elif age > 45:
                risk_score += 0.1
            
            if parameters.get('sex', 0) == 1:  # Male
                risk_score += 0.1
            
            if parameters.get('fbs', 0) == 1:  # High fasting blood sugar
                risk_score += 0.1
            
            prediction = 1 if risk_score > 0.5 else 0
            confidence = min(0.8, risk_score + 0.2)
            
            return prediction, confidence
    
    except Exception as e:
        print(f"Error in cholesterol prediction: {e}")
        return 0, 0.5  # Default safe prediction

if __name__ == "__main__":
    # Test the predictor
    test_params = {
        'age': 45,
        'sex': 1,
        'cp': 2,
        'trestbps': 130,
        'fbs': 0,
        'restecg': 1,
        'thalach': 150,
        'chol': 250
    }
    
    pred, conf = predict_cholesterol(test_params)
    print(f"Prediction: {pred}, Confidence: {conf:.3f}")