import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

class LiverDiseasePredictor:
    def __init__(self):
        self.model = None
        self.scaler = StandardScaler()
        self.feature_names = ['Age', 'Gender', 'Total_Bilirubin', 'Direct_Bilirubin', 
                             'Alkaline_Phosphotase', 'Alamine_Aminotransferase', 
                             'Aspartate_Aminotransferase', 'Total_Protiens', 
                             'Albumin', 'Albumin_and_Globulin_Ratio']
        self.load_and_train()
    
    def load_and_train(self):
        # Load dataset
        df = pd.read_csv('data/Liver Patient Dataset (LPD)_train.csv')
        
        # Prepare features and target
        X = df[self.feature_names]
        y = df['Dataset']  # 1 = Liver Patient, 2 = Non Liver Patient
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train model
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.model.fit(X_train_scaled, y_train)
        
        # Calculate accuracy
        y_pred = self.model.predict(X_test_scaled)
        accuracy = accuracy_score(y_test, y_pred)
        print(f"Model Accuracy: {accuracy:.2%}")
        
        # Save model
        joblib.dump(self.model, 'models/liver_model.pkl')
        joblib.dump(self.scaler, 'models/liver_scaler.pkl')
    
    def find_nearest_values(self, input_values, df):
        """Find nearest values in dataset for each feature"""
        nearest_values = {}
        
        for i, feature in enumerate(self.feature_names):
            input_val = input_values[i]
            feature_values = df[feature].dropna()
            
            # Find closest value
            closest_idx = np.abs(feature_values - input_val).idxmin()
            nearest_val = feature_values[closest_idx]
            nearest_values[feature] = nearest_val
            
        return nearest_values
    
    def predict_liver_disease(self, age, gender, total_bilirubin, direct_bilirubin, 
                             alkaline_phosphotase, alamine_aminotransferase, 
                             aspartate_aminotransferase, total_protiens, 
                             albumin, albumin_globulin_ratio):
        
        # Load dataset for nearest value matching
        df = pd.read_csv('data/Liver Patient Dataset (LPD)_train.csv')
        
        # Input values
        input_values = [age, gender, total_bilirubin, direct_bilirubin, 
                       alkaline_phosphotase, alamine_aminotransferase, 
                       aspartate_aminotransferase, total_protiens, 
                       albumin, albumin_globulin_ratio]
        
        # Find nearest values if exact match not found
        nearest_values = self.find_nearest_values(input_values, df)
        
        # Create input array with nearest values
        input_array = np.array([[nearest_values[feature] for feature in self.feature_names]])
        
        # Scale input
        input_scaled = self.scaler.transform(input_array)
        
        # Make prediction
        prediction = self.model.predict(input_scaled)[0]
        probability = self.model.predict_proba(input_scaled)[0]
        
        # Get confidence score
        confidence = max(probability) * 100
        
        # Interpret result
        if prediction == 1:
            result = "Liver Patient"
            risk_level = "High Risk"
        else:
            result = "Non Liver Patient"
            risk_level = "Low Risk"
        
        return {
            'prediction': result,
            'risk_level': risk_level,
            'confidence': confidence,
            'nearest_values_used': nearest_values,
            'probability_liver': probability[0] * 100 if prediction == 1 else probability[1] * 100,
            'probability_non_liver': probability[1] * 100 if prediction == 1 else probability[0] * 100
        }

# Test the predictor
if __name__ == "__main__":
    predictor = LiverDiseasePredictor()
    
    # Test cases
    test_cases = [
        # High risk case
        {
            'age': 65, 'gender': 1, 'total_bilirubin': 2.3, 'direct_bilirubin': 1.2,
            'alkaline_phosphotase': 187, 'alamine_aminotransferase': 80,
            'aspartate_aminotransferase': 85, 'total_protiens': 6.8,
            'albumin': 3.2, 'albumin_globulin_ratio': 0.9
        },
        # Low risk case
        {
            'age': 25, 'gender': 0, 'total_bilirubin': 0.8, 'direct_bilirubin': 0.3,
            'alkaline_phosphotase': 95, 'alamine_aminotransferase': 25,
            'aspartate_aminotransferase': 30, 'total_protiens': 7.2,
            'albumin': 4.1, 'albumin_globulin_ratio': 1.8
        }
    ]
    
    print("\n=== LIVER DISEASE PREDICTION RESULTS ===\n")
    
    for i, case in enumerate(test_cases, 1):
        print(f"Test Case {i}:")
        result = predictor.predict_liver_disease(**case)
        
        print(f"Prediction: {result['prediction']}")
        print(f"Risk Level: {result['risk_level']}")
        print(f"Confidence: {result['confidence']:.1f}%")
        print(f"Liver Disease Probability: {result['probability_liver']:.1f}%")
        print(f"Non-Liver Disease Probability: {result['probability_non_liver']:.1f}%")
        print("\nNearest Values Used:")
        for feature, value in result['nearest_values_used'].items():
            print(f"  {feature}: {value}")
        print("-" * 50)