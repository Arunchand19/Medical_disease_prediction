import pandas as pd
from simple_liver_disease_predictor import predict_liver_disease
from simple_parkinsons_predictor import predict_parkinsons

def test_liver_prediction():
    """Test liver disease prediction with actual dataset values"""
    print("=== Testing Liver Disease Prediction ===")
    
    # Load actual dataset to get real values
    df = pd.read_csv('data/Liver Patient Dataset (LPD)_train.csv')
    
    # Test with a known liver patient (Dataset = 1)
    liver_patient = df[df['Dataset'] == 1].iloc[0]
    test_params = {
        'Age': liver_patient['Age'],
        'Gender': liver_patient['Gender'],
        'Total_Bilirubin': liver_patient['Total_Bilirubin'],
        'Direct_Bilirubin': liver_patient['Direct_Bilirubin'],
        'Alkaline_Phosphotase': liver_patient['Alkaline_Phosphotase'],
        'Alamine_Aminotransferase': liver_patient['Alamine_Aminotransferase'],
        'Aspartate_Aminotransferase': liver_patient['Aspartate_Aminotransferase'],
        'Total_Protiens': liver_patient['Total_Protiens'],
        'Albumin': liver_patient['Albumin'],
        'Albumin_and_Globulin_Ratio': liver_patient['Albumin_and_Globulin_Ratio']
    }
    
    print(f"Testing with known liver patient (Dataset = {liver_patient['Dataset']}):")
    print(f"Parameters: {test_params}")
    
    pred, conf = predict_liver_disease(test_params)
    print(f"Prediction: {pred} (Expected: 1), Confidence: {conf:.2%}")
    print()
    
    # Test with a known healthy person (Dataset = 2)
    healthy_person = df[df['Dataset'] == 2].iloc[0]
    test_params_healthy = {
        'Age': healthy_person['Age'],
        'Gender': healthy_person['Gender'],
        'Total_Bilirubin': healthy_person['Total_Bilirubin'],
        'Direct_Bilirubin': healthy_person['Direct_Bilirubin'],
        'Alkaline_Phosphotase': healthy_person['Alkaline_Phosphotase'],
        'Alamine_Aminotransferase': healthy_person['Alamine_Aminotransferase'],
        'Aspartate_Aminotransferase': healthy_person['Aspartate_Aminotransferase'],
        'Total_Protiens': healthy_person['Total_Protiens'],
        'Albumin': healthy_person['Albumin'],
        'Albumin_and_Globulin_Ratio': healthy_person['Albumin_and_Globulin_Ratio']
    }
    
    print(f"Testing with known healthy person (Dataset = {healthy_person['Dataset']}):")
    print(f"Parameters: {test_params_healthy}")
    
    pred_healthy, conf_healthy = predict_liver_disease(test_params_healthy)
    print(f"Prediction: {pred_healthy} (Expected: 0), Confidence: {conf_healthy:.2%}")
    print()

def test_parkinsons_prediction():
    """Test Parkinson's disease prediction with actual dataset values"""
    print("=== Testing Parkinson's Disease Prediction ===")
    
    # Load actual dataset to get real values
    df = pd.read_csv('data/Parkinsson disease.csv')
    
    # Test with a known Parkinson's patient (status = 1)
    parkinsons_patient = df[df['status'] == 1].iloc[0]
    test_params = {}
    features = ['MDVP:Fo(Hz)', 'MDVP:Fhi(Hz)', 'MDVP:Flo(Hz)', 'MDVP:Jitter(%)', 
               'MDVP:Jitter(Abs)', 'MDVP:RAP', 'MDVP:PPQ', 'Jitter:DDP', 
               'MDVP:Shimmer', 'MDVP:Shimmer(dB)', 'Shimmer:APQ3', 'Shimmer:APQ5', 
               'MDVP:APQ', 'Shimmer:DDA', 'NHR', 'HNR', 'RPDE', 'DFA', 
               'spread1', 'spread2', 'D2', 'PPE']
    
    for feature in features:
        test_params[feature] = parkinsons_patient[feature]
    
    print(f"Testing with known Parkinson's patient (status = {parkinsons_patient['status']}):")
    print(f"Sample parameters: MDVP:Fo(Hz)={test_params['MDVP:Fo(Hz)']:.2f}, HNR={test_params['HNR']:.2f}")
    
    pred, conf = predict_parkinsons(test_params)
    print(f"Prediction: {pred} (Expected: 1), Confidence: {conf:.2%}")
    print()
    
    # Test with a known healthy person (status = 0)
    healthy_person = df[df['status'] == 0].iloc[0]
    test_params_healthy = {}
    
    for feature in features:
        test_params_healthy[feature] = healthy_person[feature]
    
    print(f"Testing with known healthy person (status = {healthy_person['status']}):")
    print(f"Sample parameters: MDVP:Fo(Hz)={test_params_healthy['MDVP:Fo(Hz)']:.2f}, HNR={test_params_healthy['HNR']:.2f}")
    
    pred_healthy, conf_healthy = predict_parkinsons(test_params_healthy)
    print(f"Prediction: {pred_healthy} (Expected: 0), Confidence: {conf_healthy:.2%}")
    print()

def show_dataset_stats():
    """Show dataset statistics for verification"""
    print("=== Dataset Statistics ===")
    
    # Liver dataset
    liver_df = pd.read_csv('data/Liver Patient Dataset (LPD)_train.csv')
    print(f"Liver Dataset:")
    print(f"- Total samples: {len(liver_df)}")
    print(f"- Dataset value counts:")
    print(liver_df['Dataset'].value_counts().sort_index())
    print()
    
    # Parkinson's dataset
    parkinsons_df = pd.read_csv('data/Parkinsson disease.csv')
    print(f"Parkinson's Dataset:")
    print(f"- Total samples: {len(parkinsons_df)}")
    print(f"- Status value counts:")
    print(parkinsons_df['status'].value_counts().sort_index())
    print()

if __name__ == "__main__":
    show_dataset_stats()
    test_liver_prediction()
    test_parkinsons_prediction()