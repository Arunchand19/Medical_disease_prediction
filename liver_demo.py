from liver_disease_predictor import predict_liver_disease

def run_liver_prediction_demo():
    """Demonstrate liver disease prediction with various test cases"""
    
    print("🏥 LIVER DISEASE PREDICTION SYSTEM")
    print("=" * 60)
    print("Dataset: Liver Patient Dataset (LPD) - 1000 records")
    print("Target: 1 = Liver Patient, 2 = Non Liver Patient")
    print("Algorithm: Risk-based scoring with nearest value matching")
    print("=" * 60)
    
    # Test cases with different risk levels
    test_cases = [
        {
            'name': 'High Risk Patient',
            'description': 'Elderly male with elevated liver enzymes',
            'params': {
                'age': 65, 'gender': 1, 'total_bilirubin': 2.3, 'direct_bilirubin': 1.2,
                'alkaline_phosphotase': 187, 'alamine_aminotransferase': 80,
                'aspartate_aminotransferase': 85, 'total_protiens': 6.8,
                'albumin': 3.2, 'albumin_globulin_ratio': 0.9
            }
        },
        {
            'name': 'Moderate Risk Patient',
            'description': 'Middle-aged male with some abnormal values',
            'params': {
                'age': 45, 'gender': 1, 'total_bilirubin': 1.5, 'direct_bilirubin': 0.8,
                'alkaline_phosphotase': 130, 'alamine_aminotransferase': 45,
                'aspartate_aminotransferase': 50, 'total_protiens': 6.5,
                'albumin': 3.8, 'albumin_globulin_ratio': 1.2
            }
        },
        {
            'name': 'Low Risk Patient',
            'description': 'Young female with normal values',
            'params': {
                'age': 25, 'gender': 0, 'total_bilirubin': 0.8, 'direct_bilirubin': 0.3,
                'alkaline_phosphotase': 95, 'alamine_aminotransferase': 25,
                'aspartate_aminotransferase': 30, 'total_protiens': 7.2,
                'albumin': 4.1, 'albumin_globulin_ratio': 1.8
            }
        },
        {
            'name': 'Borderline Case',
            'description': 'Patient with mixed normal/abnormal values',
            'params': {
                'age': 55, 'gender': 0, 'total_bilirubin': 1.1, 'direct_bilirubin': 0.5,
                'alkaline_phosphotase': 110, 'alamine_aminotransferase': 35,
                'aspartate_aminotransferase': 38, 'total_protiens': 6.2,
                'albumin': 3.6, 'albumin_globulin_ratio': 1.4
            }
        }
    ]
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n📋 TEST CASE {i}: {case['name']}")
        print(f"Description: {case['description']}")
        print("-" * 40)
        
        # Make prediction
        result = predict_liver_disease(**case['params'])
        
        # Display results
        print(f"🔍 PREDICTION: {result['prediction']}")
        print(f"⚠️  RISK LEVEL: {result['risk_level']}")
        print(f"📊 CONFIDENCE: {result['confidence']}%")
        print(f"🎯 RISK SCORE: {result['risk_score']}")
        print(f"💡 RECOMMENDATION: {result['recommendation']}")
        
        # Show key parameters
        print("\n📈 KEY PARAMETERS:")
        key_params = ['Age', 'Total_Bilirubin', 'Alamine_Aminotransferase', 
                     'Aspartate_Aminotransferase', 'Albumin']
        for param in key_params:
            input_val = result['input_values'][param]
            nearest_val = result['nearest_values_used'][param]
            print(f"  {param}: {input_val} → {nearest_val:.2f}")
        
        print("=" * 60)
    
    # Show dataset statistics
    sample_result = predict_liver_disease(30, 1, 1.0, 0.4, 100, 30, 35, 7.0, 4.0, 1.5)
    dataset_info = sample_result['dataset_info']
    
    print(f"\n📊 DATASET STATISTICS:")
    print(f"Total Records: {dataset_info['total_records']}")
    print(f"Liver Patients: {dataset_info['liver_patients']} ({dataset_info['liver_patients']/dataset_info['total_records']*100:.1f}%)")
    print(f"Non-Liver Patients: {dataset_info['non_liver_patients']} ({dataset_info['non_liver_patients']/dataset_info['total_records']*100:.1f}%)")
    
    print(f"\n🔬 MEDICAL PARAMETERS REFERENCE:")
    print("Normal Ranges:")
    print("• Total Bilirubin: 0.3-1.2 mg/dL")
    print("• ALT (Alamine Aminotransferase): 7-40 IU/L")
    print("• AST (Aspartate Aminotransferase): 10-40 IU/L")
    print("• Alkaline Phosphatase: 44-147 IU/L")
    print("• Total Proteins: 6.0-8.3 g/dL")
    print("• Albumin: 3.5-5.0 g/dL")
    print("• Albumin/Globulin Ratio: 1.1-2.5")
    
    print(f"\n⚠️  DISCLAIMER:")
    print("This prediction system is for educational purposes only.")
    print("Always consult healthcare professionals for medical diagnosis.")

if __name__ == "__main__":
    run_liver_prediction_demo()