import pandas as pd
import numpy as np

def predict_liver_disease(user_params):
    """Compare user parameters with liver dataset and predict outcome"""
    try:
        # Load liver dataset
        df = pd.read_csv('data/Liver Patient Dataset (LPD)_train.csv')
        
        # Extract features
        features = ['Age', 'Gender', 'Total_Bilirubin', 'Direct_Bilirubin', 
                   'Alkaline_Phosphotase', 'Alamine_Aminotransferase', 
                   'Aspartate_Aminotransferase', 'Total_Protiens', 
                   'Albumin', 'Albumin_and_Globulin_Ratio']
        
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
            # Dataset column: 1 = Liver Patient, 2 = Non Liver Patient, 0 = Healthy
            # Convert to binary: 1 = Liver Patient, 0 = Healthy/Non Liver Patient
            outcome = 1 if row['Dataset'] == 1 else 0
            distances.append((distance, outcome))
        
        # Find 7 nearest neighbors for better accuracy
        distances.sort(key=lambda x: x[0])
        nearest_7 = distances[:7]
        
        # Predict based on majority vote of nearest neighbors
        outcomes = [outcome for _, outcome in nearest_7]
        prediction = 1 if sum(outcomes) >= 4 else 0
        confidence = sum(outcomes) / 7 if prediction == 1 else (7 - sum(outcomes)) / 7
        
        return prediction, confidence
        
    except Exception as e:
        print(f"Error in liver disease prediction: {e}")
        return None, 0.0

if __name__ == "__main__":
    # Test
    test_params = {
        'Age': 45,
        'Gender': 1,
        'Total_Bilirubin': 1.8,
        'Direct_Bilirubin': 0.9,
        'Alkaline_Phosphotase': 140,
        'Alamine_Aminotransferase': 55,
        'Aspartate_Aminotransferase': 60,
        'Total_Protiens': 6.2,
        'Albumin': 3.6,
        'Albumin_and_Globulin_Ratio': 1.3
    }
    pred, conf = predict_liver_disease(test_params)
    print(f"Prediction: {pred}, Confidence: {conf:.2%}")