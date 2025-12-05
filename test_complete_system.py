#!/usr/bin/env python3
"""
Complete System Test Script
Tests all components of the AI Medical Disease Prediction System
"""

import os
import sys
import sqlite3
import pandas as pd
import numpy as np
import joblib
from datetime import datetime
import json

def test_directory_structure():
    """Test if all required directories exist"""
    print("🔍 Testing directory structure...")
    
    required_dirs = [
        'data',
        'models',
        'models/saved_models',
        'utils',
        'reports',
        '.streamlit'
    ]
    
    missing_dirs = []
    for directory in required_dirs:
        if not os.path.exists(directory):
            missing_dirs.append(directory)
    
    if missing_dirs:
        print(f"❌ Missing directories: {missing_dirs}")
        return False
    else:
        print("✅ All directories exist")
        return True

def test_required_files():
    """Test if all required files exist"""
    print("🔍 Testing required files...")
    
    required_files = [
        'app.py',
        'setup_complete_system.py',
        'run_app.py',
        'requirements.txt',
        '.streamlit/config.toml'
    ]
    
    missing_files = []
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
    
    if missing_files:
        print(f"❌ Missing files: {missing_files}")
        return False
    else:
        print("✅ All required files exist")
        return True

def test_datasets():
    """Test if datasets exist and are valid"""
    print("🔍 Testing datasets...")
    
    datasets = {
        'diabetes': 'data/diabetes.csv',
        'heart_disease': 'data/Heart_Disease_Prediction.csv',
        'kidney_disease': 'data/kidney_disease_dataset.csv',
        'liver_disease': 'data/Liver Patient Dataset (LPD)_train.csv',
        'cholesterol': 'data/cholesterol.csv',
        'breast_cancer': 'data/breast-cancer.csv',
        'parkinsons': 'data/Parkinsson disease.csv'
    }
    
    dataset_status = {}
    
    for disease, file_path in datasets.items():
        try:
            if os.path.exists(file_path):
                df = pd.read_csv(file_path)
                dataset_status[disease] = {
                    'exists': True,
                    'shape': df.shape,
                    'columns': len(df.columns)
                }
                print(f"✅ {disease}: {df.shape[0]} rows, {df.shape[1]} columns")
            else:
                dataset_status[disease] = {'exists': False}
                print(f"❌ {disease}: File not found")
        except Exception as e:
            dataset_status[disease] = {'exists': False, 'error': str(e)}
            print(f"❌ {disease}: Error loading - {str(e)}")
    
    return dataset_status

def test_models():
    """Test if trained models exist and can be loaded"""
    print("🔍 Testing machine learning models...")
    
    diseases = ['diabetes', 'heart_disease', 'kidney_disease', 'liver_disease', 
                'cholesterol', 'breast_cancer', 'parkinsons']
    
    model_status = {}
    
    for disease in diseases:
        model_path = f'models/saved_models/{disease}_model.pkl'
        scaler_path = f'models/saved_models/{disease}_scaler.pkl'
        
        try:
            if os.path.exists(model_path) and os.path.exists(scaler_path):
                model = joblib.load(model_path)
                scaler = joblib.load(scaler_path)
                
                model_status[disease] = {
                    'model_exists': True,
                    'scaler_exists': True,
                    'model_type': type(model).__name__
                }
                print(f"✅ {disease}: Model and scaler loaded successfully")
            else:
                model_status[disease] = {
                    'model_exists': os.path.exists(model_path),
                    'scaler_exists': os.path.exists(scaler_path)
                }
                print(f"❌ {disease}: Missing model or scaler files")
                
        except Exception as e:
            model_status[disease] = {'error': str(e)}
            print(f"❌ {disease}: Error loading model - {str(e)}")
    
    return model_status

def test_database():
    """Test database functionality"""
    print("🔍 Testing database...")
    
    try:
        conn = sqlite3.connect('medical_predictions.db')
        c = conn.cursor()
        
        # Test if tables exist
        c.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = [row[0] for row in c.fetchall()]
        
        required_tables = ['predictions', 'chat_history']
        missing_tables = [table for table in required_tables if table not in tables]
        
        if missing_tables:
            print(f"❌ Missing database tables: {missing_tables}")
            conn.close()
            return False
        
        # Test inserting and retrieving data
        test_data = (
            'Test Patient', 30, 'Male', 'diabetes',
            '{"glucose": 120, "age": 30}', '0', 0.85,
            datetime.now().isoformat()
        )
        
        c.execute('''INSERT INTO predictions 
                     (patient_name, age, gender, disease_type, parameters, prediction, confidence, timestamp)
                     VALUES (?, ?, ?, ?, ?, ?, ?, ?)''', test_data)
        
        conn.commit()
        
        # Retrieve the data
        c.execute("SELECT * FROM predictions WHERE patient_name = 'Test Patient'")
        result = c.fetchone()
        
        if result:
            # Clean up test data
            c.execute("DELETE FROM predictions WHERE patient_name = 'Test Patient'")
            conn.commit()
            print("✅ Database operations working correctly")
            conn.close()
            return True
        else:
            print("❌ Database insert/retrieve failed")
            conn.close()
            return False
            
    except Exception as e:
        print(f"❌ Database error: {str(e)}")
        return False

def test_imports():
    """Test if all required packages can be imported"""
    print("🔍 Testing package imports...")
    
    required_packages = {
        'streamlit': 'st',
        'pandas': 'pd',
        'numpy': 'np',
        'sklearn': 'sklearn',
        'plotly': 'plotly',
        'joblib': 'joblib',
        'fpdf': 'FPDF',
        'sqlite3': 'sqlite3'
    }
    
    import_status = {}
    
    for package, alias in required_packages.items():
        try:
            if package == 'sklearn':
                from sklearn.ensemble import RandomForestClassifier
                from sklearn.preprocessing import StandardScaler
            elif package == 'plotly':
                import plotly.express as px
                import plotly.graph_objects as go
            elif package == 'fpdf':
                from fpdf import FPDF
            else:
                __import__(package)
            
            import_status[package] = True
            print(f"✅ {package}: Successfully imported")
            
        except ImportError as e:
            import_status[package] = False
            print(f"❌ {package}: Import failed - {str(e)}")
    
    return import_status

def test_sample_prediction():
    """Test a sample prediction workflow"""
    print("🔍 Testing sample prediction...")
    
    try:
        # Test diabetes prediction
        model_path = 'models/saved_models/diabetes_model.pkl'
        scaler_path = 'models/saved_models/diabetes_scaler.pkl'
        
        if os.path.exists(model_path) and os.path.exists(scaler_path):
            model = joblib.load(model_path)
            scaler = joblib.load(scaler_path)
            
            # Sample input data
            sample_data = np.array([[6, 148, 72, 35, 0, 33.6, 0.627, 50]])
            
            # Scale and predict
            scaled_data = scaler.transform(sample_data)
            prediction = model.predict(scaled_data)[0]
            confidence = model.predict_proba(scaled_data)[0].max()
            
            print(f"✅ Sample prediction successful: {prediction} (confidence: {confidence:.2%})")
            return True
        else:
            print("❌ Diabetes model files not found for testing")
            return False
            
    except Exception as e:
        print(f"❌ Prediction test failed: {str(e)}")
        return False

def run_comprehensive_test():
    """Run all tests and provide summary"""
    print("🏥 AI Medical Disease Prediction System - Comprehensive Test")
    print("=" * 60)
    print()
    
    test_results = {}
    
    # Run all tests
    test_results['directories'] = test_directory_structure()
    print()
    
    test_results['files'] = test_required_files()
    print()
    
    test_results['imports'] = test_imports()
    print()
    
    test_results['datasets'] = test_datasets()
    print()
    
    test_results['models'] = test_models()
    print()
    
    test_results['database'] = test_database()
    print()
    
    test_results['prediction'] = test_sample_prediction()
    print()
    
    # Summary
    print("=" * 60)
    print("📊 TEST SUMMARY")
    print("=" * 60)
    
    total_tests = len(test_results)
    passed_tests = sum(1 for result in test_results.values() if result)
    
    print(f"Total Tests: {total_tests}")
    print(f"Passed: {passed_tests}")
    print(f"Failed: {total_tests - passed_tests}")
    print(f"Success Rate: {(passed_tests/total_tests)*100:.1f}%")
    print()
    
    if passed_tests == total_tests:
        print("🎉 ALL TESTS PASSED!")
        print("✅ System is ready to use")
        print("🚀 Run: python run_app.py")
    else:
        print("⚠️ Some tests failed")
        print("💡 Run: python setup_complete_system.py")
        print("💡 Then try testing again")
    
    print()
    print("=" * 60)

def main():
    """Main test function"""
    run_comprehensive_test()

if __name__ == "__main__":
    main()