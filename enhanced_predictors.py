import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier

def predict_liver_disease_enhanced(user_params):
    """Enhanced liver disease prediction with better accuracy"""
    try:
        # Load liver dataset
        df = pd.read_csv('data/Liver Patient Dataset (LPD)_train.csv')
        
        # Extract features
        features = ['Age', 'Gender', 'Total_Bilirubin', 'Direct_Bilirubin', 
                   'Alkaline_Phosphotase', 'Alamine_Aminotransferase', 
                   'Aspartate_Aminotransferase', 'Total_Protiens', 
                   'Albumin', 'Albumin_and_Globulin_Ratio']
        
        # Prepare data
        X = df[features].values
        y = (df['Dataset'] == 1).astype(int).values  # 1 = Liver Patient, 0 = Healthy
        
        # Scale features
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        
        # Create user input array and scale it
        user_values = np.array([user_params.get(f, 0) for f in features]).reshape(1, -1)
        user_scaled = scaler.transform(user_values)
        
        # Use KNN with optimal parameters
        knn = KNeighborsClassifier(n_neighbors=7, weights='distance')
        knn.fit(X_scaled, y)
        
        # Make prediction
        prediction = knn.predict(user_scaled)[0]
        probabilities = knn.predict_proba(user_scaled)[0]
        confidence = probabilities[prediction]
        
        return int(prediction), float(confidence)
        
    except Exception as e:
        print(f"Error in enhanced liver disease prediction: {e}")
        return None, 0.0

def predict_parkinsons_enhanced(user_params):
    """Enhanced Parkinson's disease prediction with better accuracy"""
    try:
        # Load Parkinson's dataset
        df = pd.read_csv('data/Parkinsson disease.csv')
        
        # Extract features (all columns except 'status')
        features = ['MDVP:Fo(Hz)', 'MDVP:Fhi(Hz)', 'MDVP:Flo(Hz)', 'MDVP:Jitter(%)', 
                   'MDVP:Jitter(Abs)', 'MDVP:RAP', 'MDVP:PPQ', 'Jitter:DDP', 
                   'MDVP:Shimmer', 'MDVP:Shimmer(dB)', 'Shimmer:APQ3', 'Shimmer:APQ5', 
                   'MDVP:APQ', 'Shimmer:DDA', 'NHR', 'HNR', 'RPDE', 'DFA', 
                   'spread1', 'spread2', 'D2', 'PPE']
        
        # Prepare data
        X = df[features].values
        y = df['status'].astype(int).values  # 1 = Parkinson's, 0 = Healthy
        
        # Scale features
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        
        # Create user input array and scale it
        user_values = np.array([user_params.get(f, 0) for f in features]).reshape(1, -1)
        user_scaled = scaler.transform(user_values)
        
        # Use KNN with optimal parameters
        knn = KNeighborsClassifier(n_neighbors=9, weights='distance')
        knn.fit(X_scaled, y)
        
        # Make prediction
        prediction = knn.predict(user_scaled)[0]
        probabilities = knn.predict_proba(user_scaled)[0]
        confidence = probabilities[prediction]
        
        return int(prediction), float(confidence)
        
    except Exception as e:
        print(f"Error in enhanced Parkinson's disease prediction: {e}")
        return None, 0.0

def test_enhanced_predictions():
    """Test the enhanced predictions"""
    print("=== Testing Enhanced Predictions ===")
    
    # Test Liver Disease
    print("\n--- Liver Disease ---")
    liver_df = pd.read_csv('data/Liver Patient Dataset (LPD)_train.csv')
    
    # Test with liver patient
    liver_patient = liver_df[liver_df['Dataset'] == 1].iloc[5]  # Different sample
    liver_params = {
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
    
    pred, conf = predict_liver_disease_enhanced(liver_params)
    print(f"Liver Patient Test: Prediction={pred} (Expected: 1), Confidence={conf:.2%}")
    
    # Test with healthy person
    healthy_person = liver_df[liver_df['Dataset'] == 2].iloc[5]
    healthy_params = {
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
    
    pred_h, conf_h = predict_liver_disease_enhanced(healthy_params)
    print(f"Healthy Person Test: Prediction={pred_h} (Expected: 0), Confidence={conf_h:.2%}")
    
    # Test Parkinson's Disease
    print("\n--- Parkinson's Disease ---")
    parkinsons_df = pd.read_csv('data/Parkinsson disease.csv')
    
    # Test with Parkinson's patient
    parkinsons_patient = parkinsons_df[parkinsons_df['status'] == 1].iloc[5]
    parkinsons_params = {}
    features = ['MDVP:Fo(Hz)', 'MDVP:Fhi(Hz)', 'MDVP:Flo(Hz)', 'MDVP:Jitter(%)', 
               'MDVP:Jitter(Abs)', 'MDVP:RAP', 'MDVP:PPQ', 'Jitter:DDP', 
               'MDVP:Shimmer', 'MDVP:Shimmer(dB)', 'Shimmer:APQ3', 'Shimmer:APQ5', 
               'MDVP:APQ', 'Shimmer:DDA', 'NHR', 'HNR', 'RPDE', 'DFA', 
               'spread1', 'spread2', 'D2', 'PPE']
    
    for feature in features:
        parkinsons_params[feature] = parkinsons_patient[feature]
    
    pred_p, conf_p = predict_parkinsons_enhanced(parkinsons_params)
    print(f"Parkinson's Patient Test: Prediction={pred_p} (Expected: 1), Confidence={conf_p:.2%}")
    
    # Test with healthy person
    healthy_parkinsons = parkinsons_df[parkinsons_df['status'] == 0].iloc[5]
    healthy_parkinsons_params = {}
    
    for feature in features:
        healthy_parkinsons_params[feature] = healthy_parkinsons[feature]
    
    pred_hp, conf_hp = predict_parkinsons_enhanced(healthy_parkinsons_params)
    print(f"Healthy Person Test: Prediction={pred_hp} (Expected: 0), Confidence={conf_hp:.2%}")

if __name__ == "__main__":
    test_enhanced_predictions()