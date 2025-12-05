import pandas as pd
import numpy as np

class LiverDiseasePredictor:
    def __init__(self):
        self.df = pd.read_csv('data/Liver Patient Dataset (LPD)_train.csv')
        self.feature_names = ['Age', 'Gender', 'Total_Bilirubin', 'Direct_Bilirubin', 
                             'Alkaline_Phosphotase', 'Alamine_Aminotransferase', 
                             'Aspartate_Aminotransferase', 'Total_Protiens', 
                             'Albumin', 'Albumin_and_Globulin_Ratio']
        print(f"Dataset loaded: {len(self.df)} records")
        print(f"Liver patients: {len(self.df[self.df['Dataset'] == 1])}")
        print(f"Non-liver patients: {len(self.df[self.df['Dataset'] == 2])}")
    
    def find_nearest_values(self, input_values):
        """Find nearest values in dataset for each feature"""
        nearest_values = {}
        
        for i, feature in enumerate(self.feature_names):
            input_val = input_values[i]
            feature_values = self.df[feature].dropna()
            
            # Find closest value
            differences = np.abs(feature_values - input_val)
            closest_idx = differences.idxmin()
            nearest_val = feature_values[closest_idx]
            nearest_values[feature] = nearest_val
            
        return nearest_values
    
    def calculate_risk_score(self, values):
        """Calculate risk score based on medical thresholds"""
        risk_factors = 0
        
        # Age risk (higher age = higher risk)
        if values['Age'] > 60:
            risk_factors += 2
        elif values['Age'] > 40:
            risk_factors += 1
            
        # Bilirubin levels (elevated = liver damage)
        if values['Total_Bilirubin'] > 2.0:
            risk_factors += 2
        elif values['Total_Bilirubin'] > 1.2:
            risk_factors += 1
            
        # Liver enzymes (elevated = liver damage)
        if values['Alamine_Aminotransferase'] > 40:
            risk_factors += 2
        elif values['Alamine_Aminotransferase'] > 25:
            risk_factors += 1
            
        if values['Aspartate_Aminotransferase'] > 40:
            risk_factors += 2
        elif values['Aspartate_Aminotransferase'] > 25:
            risk_factors += 1
            
        # Alkaline Phosphatase (elevated = liver issues)
        if values['Alkaline_Phosphotase'] > 150:
            risk_factors += 2
        elif values['Alkaline_Phosphotase'] > 120:
            risk_factors += 1
            
        # Protein levels (low = liver dysfunction)
        if values['Total_Protiens'] < 6.0:
            risk_factors += 1
            
        if values['Albumin'] < 3.5:
            risk_factors += 2
        elif values['Albumin'] < 4.0:
            risk_factors += 1
            
        # Albumin/Globulin ratio (low = liver issues)
        if values['Albumin_and_Globulin_Ratio'] < 1.0:
            risk_factors += 2
        elif values['Albumin_and_Globulin_Ratio'] < 1.5:
            risk_factors += 1
            
        return risk_factors
    
    def predict_liver_disease(self, age, gender, total_bilirubin, direct_bilirubin, 
                             alkaline_phosphotase, alamine_aminotransferase, 
                             aspartate_aminotransferase, total_protiens, 
                             albumin, albumin_globulin_ratio):
        
        # Input values
        input_values = [age, gender, total_bilirubin, direct_bilirubin, 
                       alkaline_phosphotase, alamine_aminotransferase, 
                       aspartate_aminotransferase, total_protiens, 
                       albumin, albumin_globulin_ratio]
        
        # Find nearest values
        nearest_values = self.find_nearest_values(input_values)
        
        # Calculate risk score
        risk_score = self.calculate_risk_score(nearest_values)
        
        # Determine prediction based on risk score
        if risk_score >= 8:
            prediction = "Liver Patient"
            risk_level = "High Risk"
            confidence = min(85 + risk_score * 2, 95)
        elif risk_score >= 5:
            prediction = "Liver Patient"
            risk_level = "Moderate Risk"
            confidence = min(70 + risk_score * 2, 85)
        elif risk_score >= 3:
            prediction = "Non Liver Patient"
            risk_level = "Low-Moderate Risk"
            confidence = min(60 + (10 - risk_score) * 3, 75)
        else:
            prediction = "Non Liver Patient"
            risk_level = "Low Risk"
            confidence = min(80 + (5 - risk_score) * 4, 95)
        
        return {
            'prediction': prediction,
            'risk_level': risk_level,
            'confidence': confidence,
            'risk_score': risk_score,
            'nearest_values_used': nearest_values,
            'input_values': dict(zip(self.feature_names, input_values))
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
        # Moderate risk case
        {
            'age': 45, 'gender': 1, 'total_bilirubin': 1.5, 'direct_bilirubin': 0.8,
            'alkaline_phosphotase': 130, 'alamine_aminotransferase': 45,
            'aspartate_aminotransferase': 50, 'total_protiens': 6.5,
            'albumin': 3.8, 'albumin_globulin_ratio': 1.2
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
        print(f"Risk Score: {result['risk_score']}/15")
        
        print("\nInput Values:")
        for feature, value in result['input_values'].items():
            print(f"  {feature}: {value}")
            
        print("\nNearest Values Used:")
        for feature, value in result['nearest_values_used'].items():
            print(f"  {feature}: {value}")
        print("-" * 60)