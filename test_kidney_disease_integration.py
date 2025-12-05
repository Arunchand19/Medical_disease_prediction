"""
Complete Kidney Disease Prediction Test
Tests the integration with the main app system
"""

import pandas as pd
from simple_kidney_disease_predictor import predict_kidney_disease

def test_kidney_disease_predictions():
    """Test kidney disease predictions with various scenarios"""
    
    print("Kidney Disease Prediction System Test")
    print("=" * 40)
    
    # Load the dataset to verify structure
    try:
        df = pd.read_csv('data/kidney_disease_dataset.csv')
        print(f"Dataset loaded: {len(df)} records")
        print(f"Features: {len(df.columns)} columns")
        print(f"Target values: {df['Target'].value_counts().to_dict()}")
        print()
    except Exception as e:
        print(f"Error loading dataset: {e}")
        return
    
    # Test cases with different risk profiles
    test_cases = [
        {
            'name': 'High Risk Patient',
            'params': {
                'Age of the patient': 65,
                'Blood pressure (mm/Hg)': 160,
                'Specific gravity of urine': 1.005,
                'Albumin in urine': 4,
                'Sugar in urine': 3,
                'Red blood cells in urine': 'abnormal',
                'Pus cells in urine': 'abnormal',
                'Pus cell clumps in urine': 'present',
                'Bacteria in urine': 'present',
                'Random blood glucose level (mg/dl)': 200,
                'Blood urea (mg/dl)': 80,
                'Serum creatinine (mg/dl)': 3.5,
                'Sodium level (mEq/L)': 130,
                'Potassium level (mEq/L)': 5.5,
                'Hemoglobin level (gms)': 8.0,
                'Packed cell volume (%)': 25,
                'White blood cell count (cells/cumm)': 12000,
                'Red blood cell count (millions/cumm)': 3.0,
                'Hypertension (yes/no)': 'yes',
                'Diabetes mellitus (yes/no)': 'yes',
                'Coronary artery disease (yes/no)': 'yes',
                'Appetite (good/poor)': 'poor',
                'Pedal edema (yes/no)': 'yes',
                'Anemia (yes/no)': 'yes'
            }
        },
        {
            'name': 'Low Risk Patient',
            'params': {
                'Age of the patient': 30,
                'Blood pressure (mm/Hg)': 110,
                'Specific gravity of urine': 1.020,
                'Albumin in urine': 0,
                'Sugar in urine': 0,
                'Red blood cells in urine': 'normal',
                'Pus cells in urine': 'normal',
                'Pus cell clumps in urine': 'not present',
                'Bacteria in urine': 'not present',
                'Random blood glucose level (mg/dl)': 90,
                'Blood urea (mg/dl)': 25,
                'Serum creatinine (mg/dl)': 1.0,
                'Sodium level (mEq/L)': 140,
                'Potassium level (mEq/L)': 4.0,
                'Hemoglobin level (gms)': 14.0,
                'Packed cell volume (%)': 42,
                'White blood cell count (cells/cumm)': 7000,
                'Red blood cell count (millions/cumm)': 4.5,
                'Hypertension (yes/no)': 'no',
                'Diabetes mellitus (yes/no)': 'no',
                'Coronary artery disease (yes/no)': 'no',
                'Appetite (good/poor)': 'good',
                'Pedal edema (yes/no)': 'no',
                'Anemia (yes/no)': 'no'
            }
        },
        {
            'name': 'Moderate Risk Patient',
            'params': {
                'Age of the patient': 50,
                'Blood pressure (mm/Hg)': 140,
                'Specific gravity of urine': 1.015,
                'Albumin in urine': 2,
                'Sugar in urine': 1,
                'Red blood cells in urine': 'abnormal',
                'Pus cells in urine': 'normal',
                'Pus cell clumps in urine': 'not present',
                'Bacteria in urine': 'present',
                'Random blood glucose level (mg/dl)': 130,
                'Blood urea (mg/dl)': 40,
                'Serum creatinine (mg/dl)': 1.5,
                'Sodium level (mEq/L)': 135,
                'Potassium level (mEq/L)': 4.5,
                'Hemoglobin level (gms)': 11.0,
                'Packed cell volume (%)': 33,
                'White blood cell count (cells/cumm)': 9000,
                'Red blood cell count (millions/cumm)': 4.0,
                'Hypertension (yes/no)': 'yes',
                'Diabetes mellitus (yes/no)': 'no',
                'Coronary artery disease (yes/no)': 'no',
                'Appetite (good/poor)': 'good',
                'Pedal edema (yes/no)': 'yes',
                'Anemia (yes/no)': 'no'
            }
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"{i}. Testing {test_case['name']}")
        print("-" * 30)
        
        prediction, confidence = predict_kidney_disease(test_case['params'])
        
        if prediction is not None:
            risk_level = "HIGH RISK" if prediction == 1 else "LOW RISK"
            print(f"Prediction: {risk_level}")
            print(f"Confidence: {confidence:.1%}")
            
            # Show key risk factors
            params = test_case['params']
            risk_factors = []
            
            if params.get('Age of the patient', 0) > 60:
                risk_factors.append("Advanced age")
            if params.get('Blood pressure (mm/Hg)', 0) > 140:
                risk_factors.append("High blood pressure")
            if params.get('Serum creatinine (mg/dl)', 0) > 1.5:
                risk_factors.append("Elevated creatinine")
            if params.get('Blood urea (mg/dl)', 0) > 50:
                risk_factors.append("High blood urea")
            if params.get('Albumin in urine', 0) > 2:
                risk_factors.append("Proteinuria")
            if params.get('Hemoglobin level (gms)', 0) < 10:
                risk_factors.append("Anemia")
            if params.get('Hypertension (yes/no)') == 'yes':
                risk_factors.append("Hypertension")
            if params.get('Diabetes mellitus (yes/no)') == 'yes':
                risk_factors.append("Diabetes")
            if params.get('Red blood cells in urine') == 'abnormal':
                risk_factors.append("Hematuria")
            if params.get('Pedal edema (yes/no)') == 'yes':
                risk_factors.append("Edema")
            
            if risk_factors:
                print(f"Risk Factors: {', '.join(risk_factors)}")
            else:
                print("Risk Factors: None identified")
        
        else:
            print("Prediction: FAILED")
        
        print()
    
    print("=" * 40)
    print("Kidney Disease Prediction Test Complete!")
    print("\nNote: This system uses nearest neighbor matching")
    print("Predictions are based on similarity to dataset cases")
    print("Text values are properly mapped to numeric equivalents")

if __name__ == "__main__":
    test_kidney_disease_predictions()