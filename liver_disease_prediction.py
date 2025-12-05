import pandas as pd
import numpy as np

def liver_disease_prediction(input_data):
    """
    Liver Disease Prediction Function
    Returns: (prediction_result, confidence_percentage)
    """
    try:
        # Load dataset
        df = pd.read_csv('data/Liver Patient Dataset (LPD)_train.csv')
        
        # Convert input to numpy array
        input_array = np.array(input_data).reshape(1, -1)
        
        # Find nearest matching record
        min_distance = float('inf')
        best_match_idx = 0
        
        for idx, row in df.iterrows():
            # Calculate distance for all features
            distance = 0
            for i, feature in enumerate(['Age', 'Gender', 'Total_Bilirubin', 'Direct_Bilirubin', 
                                       'Alkaline_Phosphotase', 'Alamine_Aminotransferase', 
                                       'Aspartate_Aminotransferase', 'Total_Protiens', 
                                       'Albumin', 'Albumin_and_Globulin_Ratio']):
                if pd.notna(row[feature]):
                    distance += abs(input_data[i] - row[feature])
            
            if distance < min_distance:
                min_distance = distance
                best_match_idx = idx
        
        # Get prediction from best match
        dataset_value = df.iloc[best_match_idx]['Dataset']
        
        # Calculate confidence based on distance
        if min_distance < 50:
            confidence = 95
        elif min_distance < 100:
            confidence = 85
        elif min_distance < 200:
            confidence = 75
        else:
            confidence = 65
        
        # Return result based on Dataset column
        if dataset_value == 1:
            return "Liver Patient", confidence
        else:
            return "Non Liver Patient", confidence
            
    except Exception as e:
        return "Error in prediction", 0

def get_liver_prediction_result(age, gender, total_bilirubin, direct_bilirubin, 
                               alkaline_phosphotase, alamine_aminotransferase, 
                               aspartate_aminotransferase, total_protiens, 
                               albumin, albumin_globulin_ratio):
    """
    Get liver disease prediction result
    Returns formatted result for display
    """
    
    # Prepare input data
    input_data = [age, gender, total_bilirubin, direct_bilirubin, 
                  alkaline_phosphotase, alamine_aminotransferase, 
                  aspartate_aminotransferase, total_protiens, 
                  albumin, albumin_globulin_ratio]
    
    # Get prediction
    prediction, confidence = liver_disease_prediction(input_data)
    
    return prediction, confidence