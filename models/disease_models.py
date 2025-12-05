import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, roc_auc_score
import joblib
import os
import warnings
warnings.filterwarnings('ignore')

class DiseasePredictor:
    def __init__(self):
        self.models = {}
        self.scalers = {}
        self.feature_names = {}
        
    def load_data(self, disease_name, file_path):
        """Load and preprocess data for a specific disease"""
        df = pd.read_csv(file_path)
        
        if disease_name == 'diabetes':
            X = df.drop('Outcome', axis=1)
            y = df['Outcome']
        elif disease_name == 'heart':
            X = df.drop('target', axis=1)
            y = df['target']
        elif disease_name == 'kidney':
            X = df.drop('classification', axis=1)
            y = df['classification']
        elif disease_name == 'liver':
            X = df.drop('Dataset', axis=1)
            y = df['Dataset']
        elif disease_name == 'parkinsons':
            X = df.drop('status', axis=1)
            y = df['status']
        
        return X, y
    
    def train_model(self, disease_name, X, y):
        """Train and evaluate model for a specific disease"""
        print(f"\nTraining {disease_name.title()} Model...")
        print(f"Dataset shape: {X.shape}")
        print(f"Target distribution: {pd.Series(y).value_counts().to_dict()}")
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
        
        # Scale features
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        
        # Try multiple models and select best
        models_to_try = {
            'RandomForest': RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10),
            'GradientBoosting': GradientBoostingClassifier(n_estimators=100, random_state=42),
            'LogisticRegression': LogisticRegression(random_state=42, max_iter=1000)
        }
        
        best_model = None
        best_score = 0
        best_name = ""
        
        for name, model in models_to_try.items():
            # Cross-validation
            cv_scores = cross_val_score(model, X_train_scaled, y_train, cv=5, scoring='accuracy')
            mean_cv_score = cv_scores.mean()
            
            if mean_cv_score > best_score:
                best_score = mean_cv_score
                best_model = model
                best_name = name
        
        # Train best model
        best_model.fit(X_train_scaled, y_train)
        
        # Evaluate on test set
        y_pred = best_model.predict(X_test_scaled)
        y_pred_proba = best_model.predict_proba(X_test_scaled)[:, 1]
        
        accuracy = accuracy_score(y_test, y_pred)
        auc_score = roc_auc_score(y_test, y_pred_proba)
        
        # Store model and scaler
        self.models[disease_name] = best_model
        self.scalers[disease_name] = scaler
        self.feature_names[disease_name] = X.columns.tolist()
        
        print(f"Best Model: {best_name}")
        print(f"Cross-validation Score: {best_score:.4f}")
        print(f"Test Accuracy: {accuracy:.4f}")
        print(f"AUC Score: {auc_score:.4f}")
        
        # Feature importance for Random Forest
        if best_name == 'RandomForest':
            feature_importance = pd.DataFrame({
                'feature': X.columns,
                'importance': best_model.feature_importances_
            }).sort_values('importance', ascending=False)
            print(f"Top 5 Important Features:")
            for idx, row in feature_importance.head().iterrows():
                print(f"  {row['feature']}: {row['importance']:.4f}")
        
        return accuracy
    
    def predict(self, disease_name, input_data):
        """Make prediction for a specific disease"""
        if disease_name not in self.models:
            return None, None
        
        # Scale input data
        input_scaled = self.scalers[disease_name].transform([input_data])
        
        # Make prediction
        prediction = self.models[disease_name].predict(input_scaled)[0]
        probability = self.models[disease_name].predict_proba(input_scaled)[0]
        
        return prediction, max(probability)
    
    def save_models(self):
        """Save all trained models"""
        os.makedirs('models/saved_models', exist_ok=True)
        
        for disease_name in self.models:
            joblib.dump(self.models[disease_name], f'models/saved_models/{disease_name}_model.pkl')
            joblib.dump(self.scalers[disease_name], f'models/saved_models/{disease_name}_scaler.pkl')
            
        # Save feature names
        joblib.dump(self.feature_names, 'models/saved_models/feature_names.pkl')
    
    def load_models(self):
        """Load pre-trained models"""
        try:
            for disease in ['diabetes', 'heart', 'kidney', 'liver', 'parkinsons']:
                self.models[disease] = joblib.load(f'models/saved_models/{disease}_model.pkl')
                self.scalers[disease] = joblib.load(f'models/saved_models/{disease}_scaler.pkl')
            
            self.feature_names = joblib.load('models/saved_models/feature_names.pkl')
            return True
        except:
            return False

def train_all_models():
    """Train models for all diseases with comprehensive analysis"""
    predictor = DiseasePredictor()
    
    diseases = {
        'diabetes': 'data/diabetes.csv',
        'heart': 'data/heart.csv',
        'kidney': 'data/kidney.csv',
        'liver': 'data/liver.csv',
        'parkinsons': 'data/parkinsons.csv'
    }
    
    print("=" * 60)
    print("MEDICAL DISEASE PREDICTION - MODEL TRAINING")
    print("=" * 60)
    
    results = {}
    
    for disease_name, file_path in diseases.items():
        try:
            X, y = predictor.load_data(disease_name, file_path)
            accuracy = predictor.train_model(disease_name, X, y)
            results[disease_name] = accuracy
        except Exception as e:
            print(f"Error training {disease_name} model: {str(e)}")
            results[disease_name] = 0
    
    predictor.save_models()
    
    print("\n" + "=" * 60)
    print("TRAINING SUMMARY")
    print("=" * 60)
    for disease, accuracy in results.items():
        print(f"{disease.title():15}: {accuracy:.4f} ({accuracy*100:.2f}%)")
    
    avg_accuracy = np.mean(list(results.values()))
    print(f"\nAverage Accuracy: {avg_accuracy:.4f} ({avg_accuracy*100:.2f}%)")
    print("\nAll models trained and saved successfully!")
    return predictor

if __name__ == "__main__":
    train_all_models()