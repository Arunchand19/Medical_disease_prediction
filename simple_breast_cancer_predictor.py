import pandas as pd
import numpy as np
import os

def predict_breast_cancer(parameters):
    """
    Predict breast cancer using nearest neighbor matching with the dataset
    Returns: (prediction, confidence)
    """
    try:
        # Load the breast cancer dataset
        data_path = 'data/Breast_cancer_data.csv'
        if not os.path.exists(data_path):
            return 0, 0.5
        
        df = pd.read_csv(data_path)
        
        # Expected features from the dataset
        expected_features = ['mean_radius', 'mean_texture', 'mean_perimeter', 'mean_area', 'mean_smoothness']
        
        # Map app.py feature names to dataset column names
        feature_mapping = {
            'radius_mean': 'mean_radius',
            'texture_mean': 'mean_texture', 
            'perimeter_mean': 'mean_perimeter',
            'area_mean': 'mean_area',
            'smoothness_mean': 'mean_smoothness'
        }
        
        # Convert parameters to match dataset columns
        user_data = []
        for feature in expected_features:
            # Find the corresponding parameter
            param_key = None
            for app_key, dataset_key in feature_mapping.items():
                if dataset_key == feature:
                    param_key = app_key
                    break
            
            if param_key and param_key in parameters:
                user_data.append(float(parameters[param_key]))
            else:
                # Use default value if parameter not found
                if feature in df.columns:
                    user_data.append(df[feature].mean())
                else:
                    user_data.append(0.0)
        
        # Prepare the data
        X = df[expected_features].values
        y = df['diagnosis'].values  # 0 = benign, 1 = malignant
        
        # Simple normalization (z-score)
        X_mean = np.mean(X, axis=0)
        X_std = np.std(X, axis=0)
        X_normalized = (X - X_mean) / X_std
        user_normalized = (np.array(user_data) - X_mean) / X_std
        
        # Calculate distances to all points
        distances = np.sqrt(np.sum((X_normalized - user_normalized) ** 2, axis=1))
        
        # Find 5 nearest neighbors
        nearest_indices = np.argsort(distances)[:5]
        neighbor_predictions = y[nearest_indices]
        neighbor_distances = distances[nearest_indices]
        
        # Calculate prediction (majority vote)
        prediction = int(np.round(np.mean(neighbor_predictions)))
        
        # Calculate confidence based on consistency and distance
        consistency = np.mean(neighbor_predictions == prediction)
        avg_distance = np.mean(neighbor_distances)
        
        # Normalize distance (smaller distance = higher confidence)
        max_distance = np.max(distances)
        distance_confidence = 1 - (avg_distance / max_distance) if max_distance > 0 else 0.5
        
        # Combined confidence
        confidence = (consistency * 0.7) + (distance_confidence * 0.3)
        confidence = max(0.5, min(0.95, confidence))
        
        return prediction, confidence
        
    except Exception as e:
        print(f"Error in breast cancer prediction: {str(e)}")
        return 0, 0.5

if __name__ == "__main__":
    # Test the predictor
    test_params = {
        'radius_mean': 17.99,
        'texture_mean': 10.38,
        'perimeter_mean': 122.8,
        'area_mean': 1001.0,
        'smoothness_mean': 0.1184
    }
    
    prediction, confidence = predict_breast_cancer(test_params)
    print(f"Prediction: {prediction} ({'Malignant' if prediction == 1 else 'Benign'})")
    print(f"Confidence: {confidence:.2%}")