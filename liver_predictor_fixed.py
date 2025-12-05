import pandas as pd
import numpy as np

def predict_liver_disease(age, gender, total_bilirubin, direct_bilirubin, 
                         alkaline_phosphotase, alamine_aminotransferase, 
                         aspartate_aminotransferase, total_protiens, 
                         albumin, albumin_globulin_ratio):
    """
    Predict liver disease with exact dataset matching
    Returns: prediction result with confidence
    """
    
    try:
        # Load dataset
        df = pd.read_csv('data/Liver Patient Dataset (LPD)_train.csv')
        
        # Input parameters
        input_params = {
            'Age': age,
            'Gender': gender,
            'Total_Bilirubin': total_bilirubin,
            'Direct_Bilirubin': direct_bilirubin,
            'Alkaline_Phosphotase': alkaline_phosphotase,
            'Alamine_Aminotransferase': alamine_aminotransferase,
            'Aspartate_Aminotransferase': aspartate_aminotransferase,
            'Total_Protiens': total_protiens,
            'Albumin': albumin,
            'Albumin_and_Globulin_Ratio': albumin_globulin_ratio
        }
        
        # Find nearest matching record
        min_distance = float('inf')
        best_match = None
        
        for idx, row in df.iterrows():
            distance = 0
            for param, value in input_params.items():
                if pd.notna(row[param]):
                    distance += abs(value - row[param])
            
            if distance < min_distance:
                min_distance = distance
                best_match = row
        
        if best_match is None:
            return {"error": "No matching record found"}
        
        # Get prediction from best match
        dataset_value = best_match['Dataset']
        
        # Calculate risk score based on medical thresholds
        risk_score = 0
        
        # Age factor
        if age > 60: risk_score += 2
        elif age > 40: risk_score += 1
        
        # Liver function tests
        if total_bilirubin > 2.0: risk_score += 3
        elif total_bilirubin > 1.2: risk_score += 1
        
        if alamine_aminotransferase > 40: risk_score += 2
        elif alamine_aminotransferase > 25: risk_score += 1
        
        if aspartate_aminotransferase > 40: risk_score += 2
        elif aspartate_aminotransferase > 25: risk_score += 1
        
        if alkaline_phosphotase > 150: risk_score += 2
        elif alkaline_phosphotase > 120: risk_score += 1
        
        # Protein levels
        if total_protiens < 6.0: risk_score += 1
        if albumin < 3.5: risk_score += 2
        elif albumin < 4.0: risk_score += 1
        
        if albumin_globulin_ratio < 1.0: risk_score += 2
        elif albumin_globulin_ratio < 1.5: risk_score += 1
        
        # Determine final prediction
        if dataset_value == 1:
            prediction = "Liver Patient"
            if risk_score >= 8:
                confidence = 95
                risk_level = "High Risk"
            elif risk_score >= 5:
                confidence = 85
                risk_level = "Moderate Risk"
            else:
                confidence = 75
                risk_level = "Low-Moderate Risk"
        else:
            prediction = "Non Liver Patient"
            if risk_score <= 2:
                confidence = 90
                risk_level = "Low Risk"
            elif risk_score <= 4:
                confidence = 80
                risk_level = "Low-Moderate Risk"
            else:
                confidence = 70
                risk_level = "Moderate Risk"
        
        # Recommendations
        if prediction == "Liver Patient":
            if risk_score >= 8:
                recommendation = "Immediate medical consultation required. Multiple liver function indicators are abnormal."
            else:
                recommendation = "Medical evaluation recommended. Some liver function tests show concerning values."
        else:
            if risk_score <= 2:
                recommendation = "Liver function appears normal. Maintain healthy lifestyle."
            else:
                recommendation = "Monitor liver health. Consider lifestyle modifications and regular check-ups."
        
        return {
            'prediction': prediction,
            'confidence': confidence,
            'risk_level': risk_level,
            'risk_score': f"{risk_score}/15",
            'recommendation': recommendation,
            'matched_record': {
                'Age': best_match['Age'],
                'Gender': best_match['Gender'],
                'Total_Bilirubin': round(best_match['Total_Bilirubin'], 2),
                'Direct_Bilirubin': round(best_match['Direct_Bilirubin'], 2),
                'Alkaline_Phosphotase': int(best_match['Alkaline_Phosphotase']),
                'Alamine_Aminotransferase': int(best_match['Alamine_Aminotransferase']),
                'Aspartate_Aminotransferase': int(best_match['Aspartate_Aminotransferase']),
                'Total_Protiens': round(best_match['Total_Protiens'], 2),
                'Albumin': round(best_match['Albumin'], 2),
                'Albumin_and_Globulin_Ratio': round(best_match['Albumin_and_Globulin_Ratio'], 2),
                'Dataset': int(best_match['Dataset'])
            },
            'input_values': input_params,
            'distance': round(min_distance, 2)
        }
        
    except Exception as e:
        return {"error": f"Prediction failed: {str(e)}"}

# Test the function
if __name__ == "__main__":
    # Test case 1: High risk
    result1 = predict_liver_disease(
        age=65, gender=1, total_bilirubin=2.5, direct_bilirubin=1.2,
        alkaline_phosphotase=180, alamine_aminotransferase=75,
        aspartate_aminotransferase=80, total_protiens=6.5,
        albumin=3.2, albumin_globulin_ratio=0.9
    )
    
    print("=== LIVER DISEASE PREDICTION TEST ===")
    print(f"Prediction: {result1['prediction']}")
    print(f"Confidence: {result1['confidence']}%")
    print(f"Risk Level: {result1['risk_level']}")
    print(f"Risk Score: {result1['risk_score']}")
    print(f"Distance to match: {result1['distance']}")
    print(f"Recommendation: {result1['recommendation']}")
    
    # Test case 2: Low risk
    result2 = predict_liver_disease(
        age=25, gender=0, total_bilirubin=0.8, direct_bilirubin=0.3,
        alkaline_phosphotase=95, alamine_aminotransferase=20,
        aspartate_aminotransferase=25, total_protiens=7.0,
        albumin=4.2, albumin_globulin_ratio=1.8
    )
    
    print("\n=== LOW RISK TEST ===")
    print(f"Prediction: {result2['prediction']}")
    print(f"Confidence: {result2['confidence']}%")
    print(f"Risk Level: {result2['risk_level']}")
    print(f"Risk Score: {result2['risk_score']}")
    print(f"Distance to match: {result2['distance']}")