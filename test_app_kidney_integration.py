"""
Test kidney disease integration with main app
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Test the make_prediction function from app.py
def test_app_integration():
    """Test kidney disease prediction through app.py integration"""
    
    print("Testing Kidney Disease App Integration")
    print("=" * 40)
    
    # Mock predictor class for testing
    class MockPredictor:
        def predict(self, disease_key, parameters):
            return None, 0.0  # This will trigger the kidney disease predictor
    
    # Import the make_prediction function
    try:
        from app import make_prediction
        
        # Test parameters in exact format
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
            'Anemia (yes/no)': 'no'
        }
        
        # Test the prediction
        mock_predictor = MockPredictor()
        prediction, confidence = make_prediction('kidney_disease', test_params, mock_predictor)
        
        if prediction is not None:
            risk_level = "DISEASE DETECTED" if prediction == 1 else "NO DISEASE"
            print(f"App Integration Result: {risk_level}")
            print(f"Confidence: {confidence:.1%}")
            print("✅ Integration successful!")
        else:
            print("❌ Integration failed")
            
    except Exception as e:
        print(f"❌ Integration error: {e}")
    
    print("=" * 40)
    print("Integration Test Complete!")

if __name__ == "__main__":
    test_app_integration()