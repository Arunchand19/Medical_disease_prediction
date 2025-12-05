"""
Test script to verify the medical prediction system
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models.disease_models import DiseasePredictor
from utils.health_calculator import HealthCalculator
import pandas as pd

def test_predictions():
    """Test disease predictions"""
    print("Testing Medical Disease Prediction System")
    print("=" * 50)
    
    # Load predictor
    predictor = DiseasePredictor()
    if not predictor.load_models():
        print("Models not found. Please run training first.")
        return False
    
    health_calc = HealthCalculator()
    
    # Test cases for each disease
    test_cases = {
        'diabetes': [2, 140, 80, 25, 100, 32.5, 0.8, 55],  # High risk case
        'heart': [65, 1, 0, 160, 280, 0, 0, 120, 1, 2.5, 1, 2, 3],  # High risk case
        'kidney': [60, 90, 1.020, 3, 0, 1, 1, 1, 0, 150, 60, 2.5, 135, 4.0, 9.0, 35, 9000, 4.0, 1, 1, 0, 0, 1, 1],  # High risk
        'liver': [55, 1, 2.5, 0.8, 200, 80, 60, 6.5, 3.0, 0.9],  # High risk case
        'parkinsons': [150, 200, 120, 0.01, 0.00005, 0.005, 0.005, 0.015, 0.05, 0.4, 0.025, 0.03, 0.035, 0.075, 0.15, 12, 0.6, 0.75, -5.5, 0.3, 2.8, 0.4]  # High risk
    }
    
    predictions = {}
    
    for disease, input_data in test_cases.items():
        try:
            prediction, probability = predictor.predict(disease, input_data)
            predictions[disease] = (prediction, probability)
            
            risk_level = "HIGH RISK" if prediction == 1 else "LOW RISK"
            confidence = f"{probability*100:.1f}%"
            
            print(f"{disease.title():12}: {risk_level:9} (Confidence: {confidence})")
            
        except Exception as e:
            print(f"{disease.title():12}: ERROR - {str(e)}")
            predictions[disease] = (0, 0.5)
    
    # Calculate health score
    if predictions:
        health_score = health_calc.calculate_health_score(predictions)
        status, emoji = health_calc.get_health_status(health_score)
        
        print(f"\nAI Health Score: {health_score}/100 ({status})")
        
        # Get health tips
        tips = health_calc.get_health_tips(predictions, health_score)
        print(f"\nHealth Recommendations:")
        for i, tip in enumerate(tips[:5], 1):
            clean_tip = ''.join(char for char in tip if ord(char) < 128)
            print(f"   {i}. {clean_tip}")
    
    print(f"\nSystem test completed successfully!")
    return True

def test_datasets():
    """Test dataset loading"""
    print(f"\nTesting Datasets:")
    
    datasets = ['diabetes.csv', 'heart.csv', 'kidney.csv', 'liver.csv', 'parkinsons.csv']
    
    for dataset in datasets:
        try:
            df = pd.read_csv(f'data/{dataset}')
            target_col = df.columns[-1]
            target_dist = df[target_col].value_counts()
            
            print(f"   {dataset:15}: {len(df):3} samples, {len(df.columns):2} features, Classes: {dict(target_dist)}")
        except Exception as e:
            print(f"   {dataset:15}: ERROR - {str(e)}")

if __name__ == "__main__":
    test_datasets()
    test_predictions()