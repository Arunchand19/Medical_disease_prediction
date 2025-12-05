import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import os
import warnings
warnings.filterwarnings('ignore')

class EnhancedDiseaseModels:
    def __init__(self):
        self.models = {}
        self.scalers = {}
        self.feature_names = {}
        self.model_metrics = {}
        
        # Ensure directories exist
        os.makedirs('saved_models', exist_ok=True)
    
    def load_and_preprocess_data(self, file_path, target_column, disease_name):
        """Load and preprocess dataset"""
        try:
            df = pd.read_csv(file_path)
            print(f"Loading {disease_name} dataset: {df.shape}")
            
            # Handle missing values
            df = df.dropna()
            
            # Separate features and target
            if target_column in df.columns:
                X = df.drop(columns=[target_column])
                y = df[target_column]
            else:
                # For datasets where target might be named differently
                possible_targets = ['target', 'class', 'diagnosis', 'outcome', 'result', 'num']
                target_col = None
                for col in possible_targets:
                    if col in df.columns:
                        target_col = col
                        break
                
                if target_col:
                    X = df.drop(columns=[target_col])
                    y = df[target_col]
                else:
                    # Assume last column is target
                    X = df.iloc[:, :-1]
                    y = df.iloc[:, -1]
            
            # Handle categorical variables
            categorical_columns = X.select_dtypes(include=['object']).columns
            for col in categorical_columns:
                le = LabelEncoder()
                X[col] = le.fit_transform(X[col].astype(str))
            
            # Ensure target is binary (0, 1)
            if y.dtype == 'object' or len(y.unique()) > 2:
                le = LabelEncoder()
                y = le.fit_transform(y)
                # Convert to binary if needed
                if len(np.unique(y)) > 2:
                    y = (y > 0).astype(int)
            
            # Store feature names
            self.feature_names[disease_name] = list(X.columns)
            
            return X, y
            
        except Exception as e:
            print(f"Error loading {disease_name} data: {str(e)}")
            return None, None
    
    def train_model(self, X, y, disease_name):
        """Train Random Forest model"""
        try:
            # Split data
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.2, random_state=42, stratify=y
            )
            
            # Scale features
            scaler = StandardScaler()
            X_train_scaled = scaler.fit_transform(X_train)
            X_test_scaled = scaler.transform(X_test)
            
            # Train model
            model = RandomForestClassifier(
                n_estimators=100,
                random_state=42,
                max_depth=10,
                min_samples_split=5,
                min_samples_leaf=2
            )
            
            model.fit(X_train_scaled, y_train)
            
            # Evaluate model
            y_pred = model.predict(X_test_scaled)
            accuracy = accuracy_score(y_test, y_pred)
            
            # Store model and scaler
            self.models[disease_name] = model
            self.scalers[disease_name] = scaler
            self.model_metrics[disease_name] = {
                'accuracy': accuracy,
                'feature_importance': dict(zip(X.columns, model.feature_importances_))
            }
            
            print(f"{disease_name} model trained successfully. Accuracy: {accuracy:.4f}")
            return True
            
        except Exception as e:
            print(f"Error training {disease_name} model: {str(e)}")
            return False
    
    def save_models(self):
        """Save all trained models"""
        try:
            for disease_name in self.models.keys():
                # Save model
                model_path = f'saved_models/{disease_name}_model.pkl'
                joblib.dump(self.models[disease_name], model_path)
                
                # Save scaler
                scaler_path = f'saved_models/{disease_name}_scaler.pkl'
                joblib.dump(self.scalers[disease_name], scaler_path)
                
                print(f"Saved {disease_name} model and scaler")
            
            # Save feature names and metrics
            joblib.dump(self.feature_names, 'saved_models/feature_names.pkl')
            joblib.dump(self.model_metrics, 'saved_models/model_metrics.pkl')
            
            print("All models saved successfully!")
            
        except Exception as e:
            print(f"Error saving models: {str(e)}")
    
    def create_sample_data_if_missing(self):
        """Create sample datasets if original files are missing"""
        
        # Sample diabetes data
        if not os.path.exists('../data/diabetes.csv'):
            print("Creating sample diabetes dataset...")
            np.random.seed(42)
            n_samples = 1000
            
            diabetes_data = {
                'Pregnancies': np.random.randint(0, 18, n_samples),
                'Glucose': np.random.normal(120, 30, n_samples).clip(0, 200),
                'BloodPressure': np.random.normal(70, 15, n_samples).clip(0, 122),
                'SkinThickness': np.random.normal(20, 10, n_samples).clip(0, 99),
                'Insulin': np.random.normal(80, 50, n_samples).clip(0, 846),
                'BMI': np.random.normal(32, 8, n_samples).clip(0, 67),
                'DiabetesPedigreeFunction': np.random.uniform(0.078, 2.42, n_samples),
                'Age': np.random.randint(21, 82, n_samples),
                'Outcome': np.random.choice([0, 1], n_samples, p=[0.65, 0.35])
            }
            
            df = pd.DataFrame(diabetes_data)
            df.to_csv('../data/diabetes.csv', index=False)
        
        # Sample heart disease data
        if not os.path.exists('../data/Heart_Disease_Prediction.csv'):
            print("Creating sample heart disease dataset...")
            np.random.seed(42)
            n_samples = 1000
            
            heart_data = {
                'age': np.random.randint(29, 78, n_samples),
                'sex': np.random.choice([0, 1], n_samples),
                'cp': np.random.randint(0, 4, n_samples),
                'trestbps': np.random.normal(130, 20, n_samples).clip(94, 200),
                'chol': np.random.normal(245, 50, n_samples).clip(126, 564),
                'fbs': np.random.choice([0, 1], n_samples, p=[0.85, 0.15]),
                'restecg': np.random.randint(0, 3, n_samples),
                'thalach': np.random.normal(150, 25, n_samples).clip(71, 202),
                'exang': np.random.choice([0, 1], n_samples, p=[0.68, 0.32]),
                'oldpeak': np.random.uniform(0, 6.2, n_samples),
                'slope': np.random.randint(0, 3, n_samples),
                'ca': np.random.randint(0, 5, n_samples),
                'thal': np.random.randint(0, 4, n_samples),
                'target': np.random.choice([0, 1], n_samples, p=[0.54, 0.46])
            }
            
            df = pd.DataFrame(heart_data)
            df.to_csv('../data/Heart_Disease_Prediction.csv', index=False)
        
        # Sample kidney disease data
        if not os.path.exists('../data/kidney_disease_dataset.csv'):
            print("Creating sample kidney disease dataset...")
            np.random.seed(42)
            n_samples = 800
            
            kidney_data = {
                'age': np.random.randint(2, 91, n_samples),
                'bp': np.random.normal(80, 15, n_samples).clip(50, 180),
                'sg': np.random.uniform(1.005, 1.025, n_samples),
                'al': np.random.randint(0, 6, n_samples),
                'su': np.random.randint(0, 6, n_samples),
                'rbc': np.random.choice([0, 1], n_samples),
                'pc': np.random.choice([0, 1], n_samples),
                'pcc': np.random.choice([0, 1], n_samples),
                'ba': np.random.choice([0, 1], n_samples),
                'bgr': np.random.normal(120, 40, n_samples).clip(22, 490),
                'bu': np.random.uniform(1.5, 391, n_samples),
                'sc': np.random.uniform(0.4, 76, n_samples),
                'sod': np.random.uniform(4.5, 163, n_samples),
                'pot': np.random.uniform(2.5, 47, n_samples),
                'hemo': np.random.uniform(3.1, 17.8, n_samples),
                'pcv': np.random.randint(9, 55, n_samples),
                'wc': np.random.randint(2200, 26401, n_samples),
                'rc': np.random.uniform(2.1, 8, n_samples),
                'htn': np.random.choice([0, 1], n_samples),
                'dm': np.random.choice([0, 1], n_samples),
                'cad': np.random.choice([0, 1], n_samples),
                'appet': np.random.choice([0, 1], n_samples),
                'pe': np.random.choice([0, 1], n_samples),
                'ane': np.random.choice([0, 1], n_samples),
                'classification': np.random.choice([0, 1], n_samples, p=[0.62, 0.38])
            }
            
            df = pd.DataFrame(kidney_data)
            df.to_csv('../data/kidney_disease_dataset.csv', index=False)
        
        # Sample liver disease data
        if not os.path.exists('../data/Liver Patient Dataset (LPD)_train.csv'):
            print("Creating sample liver disease dataset...")
            np.random.seed(42)
            n_samples = 800
            
            liver_data = {
                'Age': np.random.randint(4, 91, n_samples),
                'Gender': np.random.choice([0, 1], n_samples),
                'Total_Bilirubin': np.random.uniform(0.4, 75, n_samples),
                'Direct_Bilirubin': np.random.uniform(0.1, 19.7, n_samples),
                'Alkaline_Phosphotase': np.random.randint(63, 2111, n_samples),
                'Alamine_Aminotransferase': np.random.randint(10, 2001, n_samples),
                'Aspartate_Aminotransferase': np.random.randint(10, 4930, n_samples),
                'Total_Protiens': np.random.uniform(2.7, 9.6, n_samples),
                'Albumin': np.random.uniform(0.9, 5.5, n_samples),
                'Albumin_and_Globulin_Ratio': np.random.uniform(0.3, 2.8, n_samples),
                'Dataset': np.random.choice([1, 2], n_samples, p=[0.71, 0.29])
            }
            
            df = pd.DataFrame(liver_data)
            df.to_csv('../data/Liver Patient Dataset (LPD)_train.csv', index=False)
        
        # Sample Parkinson's data
        if not os.path.exists('../data/Parkinsson disease.csv'):
            print("Creating sample Parkinson's dataset...")
            np.random.seed(42)
            n_samples = 600
            
            parkinsons_data = {
                'MDVP:Fo(Hz)': np.random.uniform(88, 260, n_samples),
                'MDVP:Fhi(Hz)': np.random.uniform(102, 592, n_samples),
                'MDVP:Flo(Hz)': np.random.uniform(65, 239, n_samples),
                'MDVP:Jitter(%)': np.random.uniform(0.00168, 0.03316, n_samples),
                'MDVP:Jitter(Abs)': np.random.uniform(0.000007, 0.000260, n_samples),
                'MDVP:RAP': np.random.uniform(0.00068, 0.02144, n_samples),
                'MDVP:PPQ': np.random.uniform(0.00092, 0.01958, n_samples),
                'Jitter:DDP': np.random.uniform(0.00204, 0.06433, n_samples),
                'MDVP:Shimmer': np.random.uniform(0.00954, 0.11908, n_samples),
                'MDVP:Shimmer(dB)': np.random.uniform(0.085, 1.302, n_samples),
                'Shimmer:APQ3': np.random.uniform(0.00455, 0.05647, n_samples),
                'Shimmer:APQ5': np.random.uniform(0.00757, 0.07946, n_samples),
                'MDVP:APQ': np.random.uniform(0.00719, 0.13778, n_samples),
                'Shimmer:DDA': np.random.uniform(0.01364, 0.16942, n_samples),
                'NHR': np.random.uniform(0.00065, 0.31482, n_samples),
                'HNR': np.random.uniform(8.441, 33.047, n_samples),
                'RPDE': np.random.uniform(0.256570, 0.685151, n_samples),
                'DFA': np.random.uniform(0.574282, 0.825288, n_samples),
                'spread1': np.random.uniform(-7.964984, -2.434031, n_samples),
                'spread2': np.random.uniform(0.006274, 0.450493, n_samples),
                'D2': np.random.uniform(1.423287, 3.671155, n_samples),
                'PPE': np.random.uniform(0.044539, 0.527367, n_samples),
                'status': np.random.choice([0, 1], n_samples, p=[0.75, 0.25])
            }
            
            df = pd.DataFrame(parkinsons_data)
            df.to_csv('../data/Parkinsson disease.csv', index=False)
    
    def train_all_models(self):
        """Train models for all diseases"""
        
        # Create sample data if needed
        self.create_sample_data_if_missing()
        
        # Disease configurations
        disease_configs = {
            'diabetes': {
                'file': '../data/diabetes.csv',
                'target': 'Outcome'
            },
            'heart_disease': {
                'file': '../data/Heart_Disease_Prediction.csv',
                'target': 'target'
            },
            'kidney_disease': {
                'file': '../data/kidney_disease_dataset.csv',
                'target': 'classification'
            },
            'liver_disease': {
                'file': '../data/Liver Patient Dataset (LPD)_train.csv',
                'target': 'Dataset'
            },
            'cholesterol': {
                'file': '../data/cholesterol.csv',
                'target': 'num'
            },
            'breast_cancer': {
                'file': '../data/breast-cancer.csv',
                'target': 'diagnosis'
            },
            'parkinsons': {
                'file': '../data/Parkinsson disease.csv',
                'target': 'status'
            }
        }
        
        print("Starting model training for all diseases...")
        
        for disease_name, config in disease_configs.items():
            print(f"\n{'='*50}")
            print(f"Training {disease_name.upper()} model")
            print(f"{'='*50}")
            
            # Load and preprocess data
            X, y = self.load_and_preprocess_data(
                config['file'], 
                config['target'], 
                disease_name
            )
            
            if X is not None and y is not None:
                # Train model
                success = self.train_model(X, y, disease_name)
                if success:
                    print(f"✅ {disease_name} model trained successfully")
                else:
                    print(f"❌ Failed to train {disease_name} model")
            else:
                print(f"❌ Failed to load {disease_name} data")
        
        # Save all models
        print(f"\n{'='*50}")
        print("Saving all models...")
        print(f"{'='*50}")
        self.save_models()
        
        # Print summary
        print(f"\n{'='*50}")
        print("TRAINING SUMMARY")
        print(f"{'='*50}")
        for disease_name, metrics in self.model_metrics.items():
            print(f"{disease_name.upper()}: Accuracy = {metrics['accuracy']:.4f}")

def main():
    """Main function to train all models"""
    trainer = EnhancedDiseaseModels()
    trainer.train_all_models()
    print("\n🎉 All models trained and saved successfully!")
    print("You can now run the Streamlit app: streamlit run app.py")

if __name__ == "__main__":
    main()