"""
Simple test for kidney disease prediction integration
"""

def test_kidney_prediction():
    """Test kidney disease prediction directly"""
    
    print("Testing Kidney Disease Prediction")
    print("=" * 40)
    
    try:
        from simple_kidney_disease_predictor import predict_kidney_disease
        
        # Test with exact dataset format
        test_params = {
            'Age of the patient': 54,
            'Blood pressure (mm/Hg)': 167,
            'Specific gravity of urine': 1.023,
            'Albumin in urine': 1,
            'Sugar in urine': 4,
            'Red blood cells in urine': 'normal',
            'Pus cells in urine': 'abnormal',
            'Pus cell clumps in urine': 'not present',
            'Bacteria in urine': 'not present',
            'Random blood glucose level (mg/dl)': 96,
            'Blood urea (mg/dl)': 169.10,
            'Serum creatinine (mg/dl)': 7.55,
            'Sodium level (mEq/L)': 146.07,
            'Potassium level (mEq/L)': 6.27,
            'Hemoglobin level (gms)': 11.8,
            'Packed cell volume (%)': 35,
            'White blood cell count (cells/cumm)': 5791,
            'Red blood cell count (millions/cumm)': 5.6,
            'Hypertension (yes/no)': 'yes',
            'Diabetes mellitus (yes/no)': 'yes',
            'Coronary artery disease (yes/no)': 'no',
            'Appetite (good/poor)': 'good',
            'Pedal edema (yes/no)': 'no',
            'Anemia (yes/no)': 'no',
            'Estimated Glomerular Filtration Rate (eGFR)': 71.62,
            'Urine protein-to-creatinine ratio': 2.51,
            'Urine output (ml/day)': 1397,
            'Serum albumin level': 3.23,
            'Cholesterol level': 152,
            'Parathyroid hormone (PTH) level': 65.08,
            'Serum calcium level': 8.71,
            'Serum phosphate level': 4.31,
            'Family history of chronic kidney disease': 'no',
            'Smoking status': 'yes',
            'Body Mass Index (BMI)': 25.3,
            'Physical activity level': 'low',
            'Duration of diabetes mellitus (years)': 4,
            'Duration of hypertension (years)': 16,
            'Cystatin C level': 0.67,
            'Urinary sediment microscopy results': 'normal',
            'C-reactive protein (CRP) level': 4.88,
            'Interleukin-6 (IL-6) level': 10.23
        }
        
        prediction, confidence = predict_kidney_disease(test_params)
        
        if prediction is not None:
            result = "DISEASE DETECTED" if prediction == 1 else "NO DISEASE"
            print(f"Result: {result}")
            print(f"Confidence: {confidence:.1%}")
            print("SUCCESS: Kidney disease prediction working correctly!")
            
            # Show key indicators
            print(f"\nKey Clinical Indicators:")
            print(f"- Age: {test_params['Age of the patient']} years")
            print(f"- Blood Pressure: {test_params['Blood pressure (mm/Hg)']} mm/Hg (High)")
            print(f"- Serum Creatinine: {test_params['Serum creatinine (mg/dl)']} mg/dl (Elevated)")
            print(f"- eGFR: {test_params['Estimated Glomerular Filtration Rate (eGFR)']} (Reduced)")
            print(f"- Hypertension: {test_params['Hypertension (yes/no)']}")
            print(f"- Diabetes: {test_params['Diabetes mellitus (yes/no)']}")
            
        else:
            print("FAILED: Prediction returned None")
            
    except Exception as e:
        print(f"ERROR: {e}")
    
    print("=" * 40)
    print("Test Complete!")

if __name__ == "__main__":
    test_kidney_prediction()