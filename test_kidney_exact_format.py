"""
Test kidney disease prediction with exact dataset format
"""

from simple_kidney_disease_predictor import predict_kidney_disease

def test_exact_format():
    """Test with the exact format provided"""
    
    print("Testing Kidney Disease with Exact Dataset Format")
    print("=" * 50)
    
    # Test case with exact format from dataset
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
    
    print("Input Parameters:")
    for key, value in test_params.items():
        print(f"  {key}: {value}")
    
    print("\nMaking Prediction...")
    prediction, confidence = predict_kidney_disease(test_params)
    
    if prediction is not None:
        risk_level = "DISEASE DETECTED" if prediction == 1 else "NO DISEASE"
        print(f"\nPrediction: {risk_level}")
        print(f"Confidence: {confidence:.1%}")
        
        # Expected result from dataset: No_Disease
        print(f"Expected from dataset: No_Disease")
        
        # Show key parameters
        print(f"\nKey Clinical Parameters:")
        print(f"  Age: {test_params['Age of the patient']} years")
        print(f"  Blood Pressure: {test_params['Blood pressure (mm/Hg)']} mm/Hg")
        print(f"  Serum Creatinine: {test_params['Serum creatinine (mg/dl)']} mg/dl")
        print(f"  eGFR: {test_params['Estimated Glomerular Filtration Rate (eGFR)']}")
        print(f"  Blood Urea: {test_params['Blood urea (mg/dl)']} mg/dl")
        print(f"  Hemoglobin: {test_params['Hemoglobin level (gms)']} gms")
        
    else:
        print("Prediction: FAILED")
    
    print("\n" + "=" * 50)
    print("Test Complete!")

if __name__ == "__main__":
    test_exact_format()