import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, roc_auc_score
import joblib
import os
import warnings
warnings.filterwarnings('ignore')

class CorrectedDiseasePredictor:
    def __init__(self):
        self.models = {}
        self.scalers = {}
        self.feature_names = {}
        self.label_encoders = {}
        
    def load_and_preprocess_data(self, disease_name, file_path):
        """Load and preprocess data for each disease based on actual CSV structure"""
        df = pd.read_csv(file_path)
        
        if disease_name == 'diabetes':
            # Diabetes dataset: Pregnancies,Glucose,BloodPressure,SkinThickness,Insulin,BMI,DiabetesPedigreeFunction,Age,Outcome
            X = df.drop('Outcome', axis=1)
            y = df['Outcome']
            
        elif disease_name == 'heart_disease':
            # Heart Disease: age,sex,cp,trestbps,chol,fbs,restecg,thalach,exang,oldpeak,slope,ca,thal,target
            X = df.drop('target', axis=1)
            y = df['target']
            
        elif disease_name == 'kidney_disease':
            # Kidney Disease: age,bp,sg,al,su,rbc,pc,pcc,ba,bgr,bu,sc,sod,pot,hemo,pcv,wc,rc,htn,dm,cad,appet,pe,ane,classification
            X = df.drop('classification', axis=1)
            y = df['classification']
            
        elif disease_name == 'liver_disease':
            # Liver Disease: Age,Gender,Total_Bilirubin,Direct_Bilirubin,Alkaline_Phosphotase,Alamine_Aminotransferase,Aspartate_Aminotransferase,Total_Protiens,Albumin,Albumin_and_Globulin_Ratio,Dataset
            X = df.drop('Dataset', axis=1)
            y = df['Dataset']
            
        elif disease_name == 'parkinsons':
            # Parkinson's: MDVP:Fo(Hz),MDVP:Fhi(Hz),...,status
            X = df.drop('status', axis=1)
            y = df['status']
            
        elif disease_name == 'breast_cancer':
            # Breast Cancer dataset structure (if available)
            if 'diagnosis' in df.columns:
                X = df.drop('diagnosis', axis=1)
                y = df['diagnosis']
            else:
                # Assume last column is target
                X = df.iloc[:, :-1]
                y = df.iloc[:, -1]
                
        elif disease_name == 'cholesterol':
            # Cholesterol dataset structure
            if 'target' in df.columns:
                X = df.drop('target', axis=1)
                y = df['target']
            else:
                # Assume last column is target
                X = df.iloc[:, :-1]
                y = df.iloc[:, -1]
        
        # Handle missing values
        X = X.fillna(X.median())
        
        # Encode categorical variables if any
        le = LabelEncoder()
        for col in X.columns:
            if X[col].dtype == 'object':
                X[col] = le.fit_transform(X[col].astype(str))
        
        # Ensure target is binary
        if y.dtype == 'object':
            y = le.fit_transform(y)
        
        return X, y
    
    def train_model(self, disease_name, X, y):
        """Train Random Forest model for disease prediction"""
        print(f"\nTraining {disease_name.replace('_', ' ').title()} Model...")
        print(f"Dataset shape: {X.shape}")
        print(f"Features: {list(X.columns)}")
        print(f"Target distribution: {pd.Series(y).value_counts().to_dict()}")
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Scale features
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        
        # Train Random Forest model
        model = RandomForestClassifier(
            n_estimators=100, 
            random_state=42, 
            max_depth=10,
            min_samples_split=5,
            min_samples_leaf=2
        )
        
        # Cross-validation
        cv_scores = cross_val_score(model, X_train_scaled, y_train, cv=5, scoring='accuracy')
        
        # Train final model
        model.fit(X_train_scaled, y_train)
        
        # Evaluate
        y_pred = model.predict(X_test_scaled)
        y_pred_proba = model.predict_proba(X_test_scaled)[:, 1]
        
        accuracy = accuracy_score(y_test, y_pred)
        auc_score = roc_auc_score(y_test, y_pred_proba)
        
        # Store model components
        self.models[disease_name] = model
        self.scalers[disease_name] = scaler
        self.feature_names[disease_name] = list(X.columns)
        
        print(f"Cross-validation Score: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")
        print(f"Test Accuracy: {accuracy:.4f}")
        print(f"AUC Score: {auc_score:.4f}")
        
        # Feature importance
        feature_importance = pd.DataFrame({
            'feature': X.columns,
            'importance': model.feature_importances_
        }).sort_values('importance', ascending=False)
        
        print(f"Top 5 Important Features:")
        for idx, row in feature_importance.head().iterrows():
            print(f"  {row['feature']}: {row['importance']:.4f}")
        
        return accuracy
    
    def predict(self, disease_name, input_data):
        """Make prediction for given input"""
        if disease_name not in self.models:
            return None, None
        
        # Ensure input_data is in correct format
        if isinstance(input_data, dict):
            feature_names = self.feature_names[disease_name]
            input_array = [input_data.get(feature, 0) for feature in feature_names]
        else:
            input_array = input_data
        
        # Scale input
        input_scaled = self.scalers[disease_name].transform([input_array])
        
        # Make prediction
        prediction = self.models[disease_name].predict(input_scaled)[0]
        probabilities = self.models[disease_name].predict_proba(input_scaled)[0]
        confidence = max(probabilities)
        
        return int(prediction), float(confidence)
    
    def save_models(self):
        """Save all trained models"""
        os.makedirs('models/saved_models', exist_ok=True)
        
        for disease_name in self.models:
            joblib.dump(self.models[disease_name], f'models/saved_models/{disease_name}_model.pkl')
            joblib.dump(self.scalers[disease_name], f'models/saved_models/{disease_name}_scaler.pkl')
        
        # Save feature names and metrics
        joblib.dump(self.feature_names, 'models/saved_models/feature_names.pkl')
        
        print("\nAll models saved successfully!")
    
    def load_models(self):
        """Load pre-trained models"""
        try:
            diseases = ['diabetes', 'heart_disease', 'kidney_disease', 'liver_disease', 'parkinsons', 'breast_cancer', 'cholesterol']
            
            for disease in diseases:
                model_path = f'models/saved_models/{disease}_model.pkl'
                scaler_path = f'models/saved_models/{disease}_scaler.pkl'
                
                if os.path.exists(model_path) and os.path.exists(scaler_path):
                    self.models[disease] = joblib.load(model_path)
                    self.scalers[disease] = joblib.load(scaler_path)
            
            if os.path.exists('models/saved_models/feature_names.pkl'):
                self.feature_names = joblib.load('models/saved_models/feature_names.pkl')
            
            return True
        except Exception as e:
            print(f"Error loading models: {e}")
            return False

def train_all_corrected_models():
    """Train models for all available diseases"""
    predictor = CorrectedDiseasePredictor()
    
    # Map disease names to actual CSV files
    disease_files = {
        'diabetes': 'data/diabetes.csv',
        'heart_disease': 'data/Heart_Disease_Prediction.csv',
        'kidney_disease': 'data/kidney_disease_dataset.csv',
        'liver_disease': 'data/Liver Patient Dataset (LPD)_train.csv',
        'parkinsons': 'data/Parkinsson disease.csv',
        'breast_cancer': 'data/breast-cancer.csv',
        'cholesterol': 'data/cholesterol.csv'
    }
    
    print("=" * 70)
    print("CORRECTED MEDICAL DISEASE PREDICTION - MODEL TRAINING")
    print("=" * 70)
    
    results = {}
    
    for disease_name, file_path in disease_files.items():
        try:
            if os.path.exists(file_path):
                X, y = predictor.load_and_preprocess_data(disease_name, file_path)
                accuracy = predictor.train_model(disease_name, X, y)
                results[disease_name] = accuracy
            else:
                print(f"File not found: {file_path}")
                results[disease_name] = 0
        except Exception as e:
            print(f"Error training {disease_name} model: {str(e)}")
            results[disease_name] = 0
    
    # Save all models
    predictor.save_models()
    
    # Print summary
    print("\n" + "=" * 70)
    print("TRAINING SUMMARY")
    print("=" * 70)
    
    for disease, accuracy in results.items():
        status = "✓" if accuracy > 0 else "✗"
        print(f"{status} {disease.replace('_', ' ').title():20}: {accuracy:.4f} ({accuracy*100:.2f}%)")
    
    successful_models = [acc for acc in results.values() if acc > 0]
    if successful_models:
        avg_accuracy = np.mean(successful_models)
        print(f"\nAverage Accuracy: {avg_accuracy:.4f} ({avg_accuracy*100:.2f}%)")
    
    print(f"\nModels trained: {len(successful_models)}/{len(results)}")
    return predictor

if __name__ == "__main__":
    train_all_corrected_models()