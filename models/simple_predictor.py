import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
import joblib
import os

class SimplePredictor:
    def __init__(self):
        self.models = {}
        self.scalers = {}
        self.features = {}
    
    def train_and_save(self):
        datasets = {
            'diabetes': ('data/diabetes.csv', 'Outcome'),
            'heart_disease': ('data/Heart_Disease_Prediction.csv', 'target'),
            'kidney_disease': ('data/kidney_disease_dataset.csv', 'classification'),
            'liver_disease': ('data/Liver Patient Dataset (LPD)_train.csv', 'Dataset'),
            'parkinsons': ('data/Parkinsson disease.csv', 'status'),
            'breast_cancer': ('data/breast-cancer.csv', 'diagnosis'),
            'cholesterol': ('data/cholesterol.csv', 'num')
        }
        
        for disease, (file_path, target_col) in datasets.items():
            if os.path.exists(file_path):
                try:
                    df = pd.read_csv(file_path)
                    
                    # Handle target column
                    if target_col in df.columns:
                        X = df.drop(target_col, axis=1)
                        y = df[target_col]
                    else:
                        continue
                    
                    # Clean data - ensure numeric types and handle missing values
                    X = X.select_dtypes(include=[np.number])
                    X = X.fillna(X.median())
                    
                    # Ensure binary target
                    if len(y.unique()) > 2:
                        y = (y > y.median()).astype(int)
                    
                    # Convert target to binary if needed
                    y = y.astype(int)
                    
                    # Train model
                    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
                    
                    scaler = StandardScaler()
                    X_train_scaled = scaler.fit_transform(X_train)
                    
                    model = RandomForestClassifier(n_estimators=50, random_state=42, max_depth=5)
                    model.fit(X_train_scaled, y_train)
                    
                    # Save
                    self.models[disease] = model
                    self.scalers[disease] = scaler
                    self.features[disease] = list(X.columns)
                    
                    # Create directory if it doesn't exist
                    os.makedirs('models/saved_models', exist_ok=True)
                    
                    joblib.dump(model, f'models/saved_models/{disease}_model.pkl')
                    joblib.dump(scaler, f'models/saved_models/{disease}_scaler.pkl')
                    
                    print(f"OK {disease}: {len(X.columns)} features")
                    
                except Exception as e:
                    print(f"ERROR {disease}: {e}")
        
        joblib.dump(self.features, 'models/saved_models/features.pkl')
    
    def load(self):
        try:
            if os.path.exists('models/saved_models/features.pkl'):
                self.features = joblib.load('models/saved_models/features.pkl')
                for disease in self.features.keys():
                    model_path = f'models/saved_models/{disease}_model.pkl'
                    scaler_path = f'models/saved_models/{disease}_scaler.pkl'
                    if os.path.exists(model_path) and os.path.exists(scaler_path):
                        self.models[disease] = joblib.load(model_path)
                        self.scalers[disease] = joblib.load(scaler_path)
                return len(self.models) > 0
            return False
        except Exception as e:
            print(f"Error loading models: {e}")
            return False
    
    def predict(self, disease, params):
        if disease not in self.models or disease not in self.scalers:
            print(f"Model not found for disease: {disease}")
            return None, 0.0
        
        try:
            features = self.features[disease]
            
            # Create input array with proper validation
            input_data = []
            for feature in features:
                value = params.get(feature, 0)
                # Convert to float and handle edge cases
                try:
                    float_value = float(value)
                    # Replace inf and nan with 0
                    if np.isnan(float_value) or np.isinf(float_value):
                        float_value = 0.0
                    input_data.append(float_value)
                except (ValueError, TypeError):
                    input_data.append(0.0)
            
            # Ensure we have the right number of features
            if len(input_data) != len(features):
                print(f"Feature mismatch: expected {len(features)}, got {len(input_data)}")
                return None, 0.0
            
            # Scale the input
            input_array = np.array(input_data).reshape(1, -1)
            scaled = self.scalers[disease].transform(input_array)
            
            # Make prediction
            pred = self.models[disease].predict(scaled)[0]
            prob = self.models[disease].predict_proba(scaled)[0]
            
            # Get confidence as the maximum probability
            confidence = float(np.max(prob))
            
            return int(pred), confidence
            
        except Exception as e:
            print(f"Prediction error for {disease}: {e}")
            return None, 0.0

if __name__ == "__main__":
    predictor = SimplePredictor()
    predictor.train_and_save()