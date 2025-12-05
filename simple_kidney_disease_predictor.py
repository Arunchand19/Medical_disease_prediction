import pandas as pd
import numpy as np
import os

def predict_kidney_disease(parameters):
    """
    Predict kidney disease using nearest neighbor matching with the dataset
    Returns: (prediction_text, confidence)
    """
    try:
        # Load the kidney disease dataset
        data_path = 'data/kidney_disease_dataset.csv'
        if not os.path.exists(data_path):
            return "No_Disease", 0.5
        
        df = pd.read_csv(data_path)
        
        # Get numeric columns for comparison (exclude categorical text columns)
        numeric_columns = []
        for col in df.columns:
            if col != 'Target' and pd.api.types.is_numeric_dtype(df[col]):
                numeric_columns.append(col)
        
        # Map categorical parameters to numeric values
        categorical_mapping = {
            'yes': 1, 'no': 0,
            'good': 1, 'poor': 0,
            'present': 1, 'not present': 0,
            'normal': 0, 'abnormal': 1,
            'high': 2, 'moderate': 1, 'low': 0
        }
        
        # Convert user parameters to numeric values
        user_data = []
        for col in numeric_columns:
            if col in parameters:
                value = parameters[col]
                # Convert categorical values to numeric
                if isinstance(value, str):
                    value = categorical_mapping.get(value.lower(), 0)
                user_data.append(float(value))
            else:
                # Use column mean as default
                user_data.append(df[col].mean())
        
        # Prepare dataset for comparison
        X = df[numeric_columns].fillna(df[numeric_columns].mean()).values
        y = df['Target'].values
        
        # Simple normalization (z-score)
        X_mean = np.mean(X, axis=0)
        X_std = np.std(X, axis=0)
        X_std[X_std == 0] = 1  # Avoid division by zero
        
        X_normalized = (X - X_mean) / X_std
        user_normalized = (np.array(user_data) - X_mean) / X_std
        
        # Calculate distances to all points
        distances = np.sqrt(np.sum((X_normalized - user_normalized) ** 2, axis=1))
        
        # Find 5 nearest neighbors
        nearest_indices = np.argsort(distances)[:5]
        neighbor_predictions = y[nearest_indices]
        neighbor_distances = distances[nearest_indices]
        
        # Get the most common prediction (mode)
        unique_predictions, counts = np.unique(neighbor_predictions, return_counts=True)
        prediction = unique_predictions[np.argmax(counts)]
        
        # Calculate confidence based on consistency and distance
        consistency = np.max(counts) / len(neighbor_predictions)
        avg_distance = np.mean(neighbor_distances)
        
        # Normalize distance confidence
        max_distance = np.max(distances) if np.max(distances) > 0 else 1
        distance_confidence = 1 - (avg_distance / max_distance)
        
        # Combined confidence
        confidence = (consistency * 0.7) + (distance_confidence * 0.3)
        confidence = max(0.5, min(0.95, confidence))
        
        return prediction, confidence
        
    except Exception as e:
        print(f"Error in kidney disease prediction: {str(e)}")
        return "No_Disease", 0.5

if __name__ == "__main__":
    # Test the predictor
    test_params = {
        'Age of the patient': 54,
        'Blood pressure (mm/Hg)': 167,
        'Specific gravity of urine': 1.023,
        'Albumin in urine': 1,
        'Sugar in urine': 4,
        'Red blood cells in urine': 'normal',
        'Pus cells in urine': 'abnormal',
        'Hypertension (yes/no)': 'yes',
        'Diabetes mellitus (yes/no)': 'yes'
    }
    
    prediction, confidence = predict_kidney_disease(test_params)
    print(f"Prediction: {prediction}")
    print(f"Confidence: {confidence:.2%}")