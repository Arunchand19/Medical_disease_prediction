import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import NearestNeighbors
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib
import os

class CholesterolPredictor:
    def __init__(self):
        self.model = None
        self.scaler = None
        self.features = None
        self.dataset = None
        self.nn_model = None
        
    def load_and_train(self):
        """Load cholesterol dataset and train the model"""
        try:
            # Load dataset
            df = pd.read_csv('data/cholesterol.csv')
            
            # Features and target
            self.features = ['age', 'sex', 'cp', 'trestbps', 'fbs', 'restecg', 'thalach', 'chol']
            X = df[self.features]
            y = df['num']  # Target column as specified
            
            # Store dataset for nearest neighbor matching
            self.dataset = df.copy()
            
            # Train Random Forest model
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
            
            # Scale features
            self.scaler = StandardScaler()
            X_train_scaled = self.scaler.fit_transform(X_train)
            X_test_scaled = self.scaler.transform(X_test)
            
            # Train Random Forest
            self.model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
            self.model.fit(X_train_scaled, y_train)
            
            # Train Nearest Neighbors for similarity matching
            self.nn_model = NearestNeighbors(n_neighbors=5, metric='euclidean')
            X_scaled = self.scaler.transform(X)
            self.nn_model.fit(X_scaled)
            
            # Calculate accuracy
            accuracy = self.model.score(X_test_scaled, y_test)
            print(f"Cholesterol model accuracy: {accuracy:.3f}")
            
            return True
            
        except Exception as e:
            print(f"Error training cholesterol model: {e}")
            return False
    
    def find_nearest_matches(self, input_params, n_matches=5):
        """Find nearest matches in dataset for given input parameters"""
        try:
            # Create input array
            input_data = []
            for feature in self.features:
                value = input_params.get(feature, 0)
                input_data.append(float(value))
            
            input_array = np.array(input_data).reshape(1, -1)
            input_scaled = self.scaler.transform(input_array)
            
            # Find nearest neighbors
            distances, indices = self.nn_model.kneighbors(input_scaled)
            
            # Get matching records
            matches = []
            for i, idx in enumerate(indices[0]):
                match = self.dataset.iloc[idx].copy()
                match['distance'] = distances[0][i]
                matches.append(match)
            
            return matches
            
        except Exception as e:
            print(f"Error finding nearest matches: {e}")
            return []
    
    def predict_with_matching(self, input_params):
        """Predict using both model and nearest neighbor matching"""
        try:
            # Get model prediction
            input_data = []
            for feature in self.features:
                value = input_params.get(feature, 0)
                input_data.append(float(value))
            
            input_array = np.array(input_data).reshape(1, -1)
            input_scaled = self.scaler.transform(input_array)
            
            # Model prediction
            model_pred = self.model.predict(input_scaled)[0]
            model_prob = self.model.predict_proba(input_scaled)[0]
            model_confidence = np.max(model_prob)
            
            # Nearest neighbor prediction
            matches = self.find_nearest_matches(input_params, n_matches=5)
            if matches:
                # Get predictions from nearest matches
                nn_predictions = [match['num'] for match in matches]
                nn_weights = [1 / (match['distance'] + 0.001) for match in matches]  # Inverse distance weighting
                
                # Weighted average prediction
                weighted_sum = sum(pred * weight for pred, weight in zip(nn_predictions, nn_weights))
                weight_sum = sum(nn_weights)
                nn_pred = 1 if (weighted_sum / weight_sum) > 0.5 else 0
                
                # Combine model and NN predictions (weighted average)
                final_pred = int(round((model_pred * 0.7) + (nn_pred * 0.3)))
                final_confidence = (model_confidence * 0.7) + (0.8 * 0.3)  # NN confidence assumed as 0.8
            else:
                final_pred = model_pred
                final_confidence = model_confidence
            
            return final_pred, final_confidence, matches
            
        except Exception as e:
            print(f"Error in prediction: {e}")
            return None, 0.0, []
    
    def save_model(self):
        """Save the trained model"""
        try:
            os.makedirs('models/saved_models', exist_ok=True)
            joblib.dump(self.model, 'models/saved_models/cholesterol_model.pkl')
            joblib.dump(self.scaler, 'models/saved_models/cholesterol_scaler.pkl')
            joblib.dump(self.features, 'models/saved_models/cholesterol_features.pkl')
            return True
        except Exception as e:
            print(f"Error saving model: {e}")
            return False
    
    def load_model(self):
        """Load the saved model"""
        try:
            model_path = 'models/saved_models/cholesterol_model.pkl'
            scaler_path = 'models/saved_models/cholesterol_scaler.pkl'
            features_path = 'models/saved_models/cholesterol_features.pkl'
            
            if os.path.exists(model_path) and os.path.exists(scaler_path) and os.path.exists(features_path):
                self.model = joblib.load(model_path)
                self.scaler = joblib.load(scaler_path)
                self.features = joblib.load(features_path)
                
                # Load dataset and setup NN model
                self.dataset = pd.read_csv('data/cholesterol.csv')
                X = self.dataset[self.features]
                X_scaled = self.scaler.transform(X)
                
                self.nn_model = NearestNeighbors(n_neighbors=5, metric='euclidean')
                self.nn_model.fit(X_scaled)
                
                return True
            return False
        except Exception as e:
            print(f"Error loading model: {e}")
            return False

def predict_cholesterol(parameters):
    """Main function to predict cholesterol risk"""
    predictor = CholesterolPredictor()
    
    # Try to load existing model, otherwise train new one
    if not predictor.load_model():
        print("Training new cholesterol model...")
        if not predictor.load_and_train():
            return None, 0.0
        predictor.save_model()
    
    # Make prediction
    prediction, confidence, matches = predictor.predict_with_matching(parameters)
    
    return prediction, confidence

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