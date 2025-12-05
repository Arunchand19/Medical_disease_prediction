from liver_predictor_fixed import predict_liver_disease

def run_comprehensive_liver_demo():
    """Run comprehensive liver disease prediction demo"""
    
    print("LIVER DISEASE PREDICTION SYSTEM - COMPREHENSIVE DEMO")
    print("=" * 65)
    print("Dataset: Liver Patient Dataset (LPD) - 1000 records")
    print("Target: 1 = Liver Patient, 2 = Non Liver Patient")
    print("Algorithm: Nearest record matching + Risk scoring")
    print("=" * 65)
    
    # Test cases covering different scenarios
    test_cases = [
        {
            'name': 'Severe Liver Disease Case',
            'description': 'Elderly male with very high liver enzymes',
            'params': {
                'age': 65, 'gender': 1, 'total_bilirubin': 3.5, 'direct_bilirubin': 2.0,
                'alkaline_phosphotase': 200, 'alamine_aminotransferase': 120,
                'aspartate_aminotransferase': 150, 'total_protiens': 5.5,
                'albumin': 2.8, 'albumin_globulin_ratio': 0.7
            }
        },
        {
            'name': 'Moderate Risk Case',
            'description': 'Middle-aged patient with elevated enzymes',
            'params': {
                'age': 45, 'gender': 1, 'total_bilirubin': 1.8, 'direct_bilirubin': 0.9,
                'alkaline_phosphotase': 140, 'alamine_aminotransferase': 55,
                'aspartate_aminotransferase': 60, 'total_protiens': 6.2,
                'albumin': 3.6, 'albumin_globulin_ratio': 1.3
            }
        },
        {
            'name': 'Borderline Case',
            'description': 'Patient with mixed normal/abnormal values',
            'params': {
                'age': 35, 'gender': 0, 'total_bilirubin': 1.3, 'direct_bilirubin': 0.6,
                'alkaline_phosphotase': 125, 'alamine_aminotransferase': 35,
                'aspartate_aminotransferase': 40, 'total_protiens': 6.8,
                'albumin': 3.9, 'albumin_globulin_ratio': 1.6
            }
        },
        {
            'name': 'Healthy Individual',
            'description': 'Young person with normal liver function',
            'params': {
                'age': 28, 'gender': 0, 'total_bilirubin': 0.9, 'direct_bilirubin': 0.3,
                'alkaline_phosphotase': 85, 'alamine_aminotransferase': 18,
                'aspartate_aminotransferase': 22, 'total_protiens': 7.2,
                'albumin': 4.3, 'albumin_globulin_ratio': 2.1
            }
        },
        {
            'name': 'Exact Dataset Match Test',
            'description': 'Using exact values from dataset record',
            'params': {
                'age': 62, 'gender': 0, 'total_bilirubin': 41.17, 'direct_bilirubin': 3.83,
                'alkaline_phosphotase': 1793, 'alamine_aminotransferase': 1717,
                'aspartate_aminotransferase': 182, 'total_protiens': 5.11,
                'albumin': 1.24, 'albumin_globulin_ratio': 1.02
            }
        }
    ]
    
    for i, case in enumerate(test_cases, 1):
        print(f"\nTEST CASE {i}: {case['name']}")
        print(f"Description: {case['description']}")
        print("-" * 50)
        
        # Make prediction
        result = predict_liver_disease(**case['params'])
        
        if 'error' in result:
            print(f"ERROR: {result['error']}")
            continue
        
        # Display results
        print(f"PREDICTION: {result['prediction']}")
        print(f"CONFIDENCE: {result['confidence']}%")
        print(f"RISK LEVEL: {result['risk_level']}")
        print(f"RISK SCORE: {result['risk_score']}")
        print(f"RECOMMENDATION: {result['recommendation']}")
        print(f"MATCH DISTANCE: {result['distance']}")
        
        # Show input vs matched values for key parameters
        print("\nKEY PARAMETERS COMPARISON:")
        key_params = ['Age', 'Total_Bilirubin', 'Alamine_Aminotransferase', 
                     'Aspartate_Aminotransferase', 'Albumin']
        
        for param in key_params:
            input_val = result['input_values'][param]
            matched_val = result['matched_record'][param]
            print(f"  {param}: {input_val} -> {matched_val}")
        
        print(f"\nMATCHED RECORD CLASSIFICATION: {result['matched_record']['Dataset']} " +
              f"({'Liver Patient' if result['matched_record']['Dataset'] == 1 else 'Non Liver Patient'})")
        
        print("=" * 65)
    
    # Show normal reference ranges
    print("\nMEDICAL REFERENCE RANGES:")
    print("Normal Values:")
    print("• Age: Any (risk increases with age)")
    print("• Gender: 0=Female, 1=Male")
    print("• Total Bilirubin: 0.3-1.2 mg/dL")
    print("• Direct Bilirubin: 0.1-0.4 mg/dL")
    print("• Alkaline Phosphatase: 44-147 IU/L")
    print("• ALT (Alamine Aminotransferase): 7-40 IU/L")
    print("• AST (Aspartate Aminotransferase): 10-40 IU/L")
    print("• Total Proteins: 6.0-8.3 g/dL")
    print("• Albumin: 3.5-5.0 g/dL")
    print("• Albumin/Globulin Ratio: 1.1-2.5")
    
    print(f"\nDATASET STATISTICS:")
    print("• Total Records: 1000 patients")
    print("• Liver Patients (Dataset=1): ~734 records")
    print("• Non-Liver Patients (Dataset=2): ~266 records")
    
    print(f"\nALGORITHM DETAILS:")
    print("1. Finds nearest matching record in dataset using distance calculation")
    print("2. Calculates medical risk score (0-15 points) based on clinical thresholds")
    print("3. Combines dataset classification with risk assessment")
    print("4. Provides confidence level and personalized recommendations")
    
    print(f"\nDISCLAIMER:")
    print("This system is for educational and research purposes only.")
    print("Always consult qualified healthcare professionals for medical diagnosis.")

if __name__ == "__main__":
    run_comprehensive_liver_demo()