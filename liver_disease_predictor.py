import pandas as pd
import numpy as np

def predict_liver_disease(age, gender, total_bilirubin, direct_bilirubin, 
                         alkaline_phosphotase, alamine_aminotransferase, 
                         aspartate_aminotransferase, total_protiens, 
                         albumin, albumin_globulin_ratio):
    """
    Predict liver disease based on input parameters
    
    Parameters:
    - age: Patient age (years)
    - gender: 0 = Female, 1 = Male
    - total_bilirubin: Total bilirubin level (mg/dL)
    - direct_bilirubin: Direct bilirubin level (mg/dL)
    - alkaline_phosphotase: Alkaline phosphatase level (IU/L)
    - alamine_aminotransferase: ALT level (IU/L)
    - aspartate_aminotransferase: AST level (IU/L)
    - total_protiens: Total proteins level (g/dL)
    - albumin: Albumin level (g/dL)
    - albumin_globulin_ratio: Albumin/Globulin ratio
    
    Returns:
    Dictionary with prediction results
    """
    
    # Load dataset
    try:
        df = pd.read_csv('data/Liver Patient Dataset (LPD)_train.csv')
    except:
        return {"error": "Dataset not found"}
    
    feature_names = ['Age', 'Gender', 'Total_Bilirubin', 'Direct_Bilirubin', 
                    'Alkaline_Phosphotase', 'Alamine_Aminotransferase', 
                    'Aspartate_Aminotransferase', 'Total_Protiens', 
                    'Albumin', 'Albumin_and_Globulin_Ratio']
    
    # Input values
    input_values = [age, gender, total_bilirubin, direct_bilirubin, 
                   alkaline_phosphotase, alamine_aminotransferase, 
                   aspartate_aminotransferase, total_protiens, 
                   albumin, albumin_globulin_ratio]
    
    # Find nearest values in dataset
    nearest_values = {}
    for i, feature in enumerate(feature_names):
        input_val = input_values[i]
        feature_values = df[feature].dropna()
        differences = np.abs(feature_values - input_val)
        closest_idx = differences.idxmin()
        nearest_val = feature_values[closest_idx]
        nearest_values[feature] = nearest_val
    
    # Calculate risk score based on medical thresholds
    risk_factors = 0
    
    # Age risk
    if nearest_values['Age'] > 60:
        risk_factors += 2
    elif nearest_values['Age'] > 40:
        risk_factors += 1
        
    # Bilirubin levels
    if nearest_values['Total_Bilirubin'] > 2.0:
        risk_factors += 2
    elif nearest_values['Total_Bilirubin'] > 1.2:
        risk_factors += 1
        
    # Liver enzymes
    if nearest_values['Alamine_Aminotransferase'] > 40:
        risk_factors += 2
    elif nearest_values['Alamine_Aminotransferase'] > 25:
        risk_factors += 1
        
    if nearest_values['Aspartate_Aminotransferase'] > 40:
        risk_factors += 2
    elif nearest_values['Aspartate_Aminotransferase'] > 25:
        risk_factors += 1
        
    # Alkaline Phosphatase
    if nearest_values['Alkaline_Phosphotase'] > 150:
        risk_factors += 2
    elif nearest_values['Alkaline_Phosphotase'] > 120:
        risk_factors += 1
        
    # Protein levels
    if nearest_values['Total_Protiens'] < 6.0:
        risk_factors += 1
        
    if nearest_values['Albumin'] < 3.5:
        risk_factors += 2
    elif nearest_values['Albumin'] < 4.0:
        risk_factors += 1
        
    # Albumin/Globulin ratio
    if nearest_values['Albumin_and_Globulin_Ratio'] < 1.0:
        risk_factors += 2
    elif nearest_values['Albumin_and_Globulin_Ratio'] < 1.5:
        risk_factors += 1
    
    # Determine prediction
    if risk_factors >= 8:
        prediction = "Liver Patient"
        risk_level = "High Risk"
        confidence = min(85 + risk_factors * 2, 95)
        recommendation = "Immediate medical consultation recommended. Multiple liver function indicators are abnormal."
    elif risk_factors >= 5:
        prediction = "Liver Patient"
        risk_level = "Moderate Risk"
        confidence = min(70 + risk_factors * 2, 85)
        recommendation = "Medical evaluation advised. Some liver function tests show concerning values."
    elif risk_factors >= 3:
        prediction = "Non Liver Patient"
        risk_level = "Low-Moderate Risk"
        confidence = min(60 + (10 - risk_factors) * 3, 75)
        recommendation = "Monitor liver health. Consider lifestyle modifications and regular check-ups."
    else:
        prediction = "Non Liver Patient"
        risk_level = "Low Risk"
        confidence = min(80 + (5 - risk_factors) * 4, 95)
        recommendation = "Liver function appears normal. Maintain healthy lifestyle."
    
    return {
        'prediction': prediction,
        'risk_level': risk_level,
        'confidence': round(confidence, 1),
        'risk_score': f"{risk_factors}/15",
        'recommendation': recommendation,
        'nearest_values_used': nearest_values,
        'input_values': dict(zip(feature_names, input_values)),
        'dataset_info': {
            'total_records': len(df),
            'liver_patients': len(df[df['Dataset'] == 1]),
            'non_liver_patients': len(df[df['Dataset'] == 2])
        }
    }

# Test function
if __name__ == "__main__":
    # Test with sample data
    result = predict_liver_disease(
        age=45, gender=1, total_bilirubin=1.5, direct_bilirubin=0.8,
        alkaline_phosphotase=130, alamine_aminotransferase=45,
        aspartate_aminotransferase=50, total_protiens=6.5,
        albumin=3.8, albumin_globulin_ratio=1.2
    )
    
    print("=== LIVER DISEASE PREDICTION ===")
    print(f"Prediction: {result['prediction']}")
    print(f"Risk Level: {result['risk_level']}")
    print(f"Confidence: {result['confidence']}%")
    print(f"Risk Score: {result['risk_score']}")
    print(f"Recommendation: {result['recommendation']}")