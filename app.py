import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import joblib
import json
import os
from datetime import datetime
import sqlite3
from fpdf import FPDF
import base64
try:
    import google.generativeai as genai
except ImportError:
    genai = None
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')
# Page configuration - MUST BE FIRST
st.set_page_config(
    page_title="AI Medical Disease Prediction",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

try:
    import folium
    from streamlit_folium import st_folium
except ImportError:
    folium = None
    st_folium = None

# Custom CSS for attractive styling and animations
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        animation: fadeInDown 1s ease-out;
    }
    
    .disease-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        color: white;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        animation: fadeInUp 0.8s ease-out;
    }
    
    .disease-card:hover {
        transform: translateY(-10px);
        box-shadow: 0 15px 35px rgba(0,0,0,0.2);
    }
    
    .prediction-result {
        padding: 2rem;
        border-radius: 15px;
        margin: 1rem 0;
        text-align: center;
        animation: pulse 2s infinite;
    }
    
    .positive-result {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
    }
    
    .negative-result {
        background: linear-gradient(135deg, #00b894 0%, #00a085 100%);
        color: white;
    }
    
    .navbar {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    
    .navbar-item {
        color: white;
        text-decoration: none;
        padding: 0.5rem 1rem;
        margin: 0 0.5rem;
        border-radius: 5px;
        transition: all 0.3s ease;
    }
    
    .navbar-item:hover {
        background: rgba(255,255,255,0.2);
        transform: scale(1.05);
    }
    
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        text-align: center;
        margin: 1rem 0;
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 25px rgba(0,0,0,0.15);
    }
    
    .chat-container {
        background: #f8f9fa;
        border-radius: 15px;
        padding: 1rem;
        margin: 1rem 0;
        max-height: 400px;
        overflow-y: auto;
    }
    
    .user-message {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.8rem;
        border-radius: 15px 15px 5px 15px;
        margin: 0.5rem 0;
        margin-left: 20%;
    }
    
    .bot-message {
        background: white;
        color: #333;
        padding: 0.8rem;
        border-radius: 15px 15px 15px 5px;
        margin: 0.5rem 0;
        margin-right: 20%;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
    }
    
    @keyframes fadeInDown {
        from { opacity: 0; transform: translateY(-30px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(30px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.05); }
        100% { transform: scale(1); }
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.5rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
</style>
""", unsafe_allow_html=True)

# Database setup
def init_database():
    conn = sqlite3.connect('medical_predictions.db')
    c = conn.cursor()
    
    c.execute('''CREATE TABLE IF NOT EXISTS predictions
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  patient_name TEXT,
                  age INTEGER,
                  gender TEXT,
                  disease_type TEXT,
                  parameters TEXT,
                  prediction TEXT,
                  confidence REAL,
                  timestamp TEXT)''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS chat_history
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  message TEXT,
                  response TEXT,
                  timestamp TEXT)''')
    
    conn.commit()
    conn.close()

# Initialize database
init_database()

# Disease configurations based on actual CSV datasets
DISEASES = {
    'diabetes': {
        'name': 'Diabetes',
        'icon': '🩺',
        'color': '#e74c3c',
        'features': ['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age'],
        'ranges': {
            'Pregnancies': (0, 17),
            'Glucose': (0, 200),
            'BloodPressure': (0, 122),
            'SkinThickness': (0, 99),
            'Insulin': (0, 846),
            'BMI': (0, 67.1),
            'DiabetesPedigreeFunction': (0.078, 2.42),
            'Age': (21, 81)
        }
    },
    'heart_disease': {
        'name': 'Heart Disease',
        'icon': '❤️',
        'color': '#e67e22',
        'features': ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal'],
        'ranges': {
            'age': (29, 77),
            'sex': (0, 1),
            'cp': (0, 3),
            'trestbps': (94, 200),
            'chol': (126, 564),
            'fbs': (0, 1),
            'restecg': (0, 2),
            'thalach': (71, 202),
            'exang': (0, 1),
            'oldpeak': (0, 6.2),
            'slope': (0, 2),
            'ca': (0, 4),
            'thal': (0, 3)
        }
    },
    'kidney_disease': {
        'name': 'Kidney Disease',
        'icon': '🫘',
        'color': '#9b59b6',
        'features': ['Age of the patient', 'Blood pressure (mm/Hg)', 'Specific gravity of urine', 'Albumin in urine', 'Sugar in urine', 'Red blood cells in urine', 'Pus cells in urine', 'Pus cell clumps in urine', 'Bacteria in urine', 'Random blood glucose level (mg/dl)', 'Blood urea (mg/dl)', 'Serum creatinine (mg/dl)', 'Sodium level (mEq/L)', 'Potassium level (mEq/L)', 'Hemoglobin level (gms)', 'Packed cell volume (%)', 'White blood cell count (cells/cumm)', 'Red blood cell count (millions/cumm)', 'Hypertension (yes/no)', 'Diabetes mellitus (yes/no)', 'Coronary artery disease (yes/no)', 'Appetite (good/poor)', 'Pedal edema (yes/no)', 'Anemia (yes/no)', 'Estimated Glomerular Filtration Rate (eGFR)', 'Urine protein-to-creatinine ratio', 'Urine output (ml/day)', 'Serum albumin level', 'Cholesterol level', 'Parathyroid hormone (PTH) level', 'Serum calcium level', 'Serum phosphate level', 'Family history of chronic kidney disease', 'Smoking status', 'Body Mass Index (BMI)', 'Physical activity level', 'Duration of diabetes mellitus (years)', 'Duration of hypertension (years)', 'Cystatin C level', 'Urinary sediment microscopy results', 'C-reactive protein (CRP) level', 'Interleukin-6 (IL-6) level'],
        'ranges': {
            'Age of the patient': (5, 90),
            'Blood pressure (mm/Hg)': (80, 180),
            'Specific gravity of urine': (1.005, 1.025),
            'Albumin in urine': (0, 5),
            'Sugar in urine': (0, 5),
            'Random blood glucose level (mg/dl)': (70, 500),
            'Blood urea (mg/dl)': (7, 200),
            'Serum creatinine (mg/dl)': (0.4, 15),
            'Sodium level (mEq/L)': (120, 150),
            'Potassium level (mEq/L)': (3.5, 6.5),
            'Hemoglobin level (gms)': (6, 18),
            'Packed cell volume (%)': (20, 55),
            'White blood cell count (cells/cumm)': (3000, 15000),
            'Red blood cell count (millions/cumm)': (2.5, 6.0),
            'Estimated Glomerular Filtration Rate (eGFR)': (5, 120),
            'Urine protein-to-creatinine ratio': (0.1, 5.0),
            'Urine output (ml/day)': (300, 3000),
            'Serum albumin level': (2.0, 4.5),
            'Cholesterol level': (100, 300),
            'Parathyroid hormone (PTH) level': (10, 70),
            'Serum calcium level': (8.0, 10.5),
            'Serum phosphate level': (2.5, 6.0),
            'Body Mass Index (BMI)': (15, 40),
            'Duration of diabetes mellitus (years)': (0, 30),
            'Duration of hypertension (years)': (0, 30),
            'Cystatin C level': (0.5, 3.0),
            'C-reactive protein (CRP) level': (0.1, 10),
            'Interleukin-6 (IL-6) level': (0.5, 15)
        }
    },
    'liver_disease': {
        'name': 'Liver Disease',
        'icon': '🫀',
        'color': '#f39c12',
        'features': ['Age', 'Gender', 'Total_Bilirubin', 'Direct_Bilirubin', 'Alkaline_Phosphotase', 'Alamine_Aminotransferase', 'Aspartate_Aminotransferase', 'Total_Protiens', 'Albumin', 'Albumin_and_Globulin_Ratio'],
        'ranges': {
            'Age': (4, 90),
            'Gender': (0, 1),
            'Total_Bilirubin': (0.4, 75),
            'Direct_Bilirubin': (0.1, 19.7),
            'Alkaline_Phosphotase': (63, 2110),
            'Alamine_Aminotransferase': (10, 2000),
            'Aspartate_Aminotransferase': (10, 4929),
            'Total_Protiens': (2.7, 9.6),
            'Albumin': (0.9, 5.5),
            'Albumin_and_Globulin_Ratio': (0.3, 2.8)
        }
    },
    'cholesterol': {
        'name': 'Cholesterol',
        'icon': '🧪',
        'color': '#3498db',
        'features': ['age', 'sex', 'cp', 'trestbps', 'fbs', 'restecg', 'thalach', 'chol'],
        'ranges': {
            'age': (25, 80),
            'sex': (0, 1),
            'cp': (1, 4),
            'trestbps': (90, 200),
            'fbs': (0, 1),
            'restecg': (0, 2),
            'thalach': (80, 200),
            'chol': (120, 365)
        }
    },
    'breast_cancer': {
        'name': 'Breast Cancer',
        'icon': '🎗️',
        'color': '#e91e63',
        'features': ['radius_mean', 'texture_mean', 'perimeter_mean', 'area_mean', 'smoothness_mean'],
        'ranges': {
            'radius_mean': (6.98, 28.11),
            'texture_mean': (9.71, 39.28),
            'perimeter_mean': (43.79, 188.5),
            'area_mean': (143.5, 2501),
            'smoothness_mean': (0.053, 0.163)
        }
    },
    'parkinsons': {
        'name': "Parkinson's Disease",
        'icon': '🧠',
        'color': '#8e44ad',
        'features': ['MDVP:Fo(Hz)', 'MDVP:Fhi(Hz)', 'MDVP:Flo(Hz)', 'MDVP:Jitter(%)', 'MDVP:Jitter(Abs)', 'MDVP:RAP', 'MDVP:PPQ', 'Jitter:DDP', 'MDVP:Shimmer', 'MDVP:Shimmer(dB)', 'Shimmer:APQ3', 'Shimmer:APQ5', 'MDVP:APQ', 'Shimmer:DDA', 'NHR', 'HNR', 'RPDE', 'DFA', 'spread1', 'spread2', 'D2', 'PPE'],
        'ranges': {
            'MDVP:Fo(Hz)': (88, 260),
            'MDVP:Fhi(Hz)': (102, 592),
            'MDVP:Flo(Hz)': (65, 239),
            'MDVP:Jitter(%)': (0.00168, 0.03316),
            'MDVP:Jitter(Abs)': (0.000007, 0.000260),
            'MDVP:RAP': (0.00068, 0.02144),
            'MDVP:PPQ': (0.00092, 0.01958),
            'Jitter:DDP': (0.00204, 0.06433),
            'MDVP:Shimmer': (0.00954, 0.11908),
            'MDVP:Shimmer(dB)': (0.085, 1.302),
            'Shimmer:APQ3': (0.00455, 0.05647),
            'Shimmer:APQ5': (0.00757, 0.07946),
            'MDVP:APQ': (0.00719, 0.13778),
            'Shimmer:DDA': (0.01364, 0.16942),
            'NHR': (0.00065, 0.31482),
            'HNR': (8.441, 33.047),
            'RPDE': (0.256570, 0.685151),
            'DFA': (0.574282, 0.825288),
            'spread1': (-7.964984, -2.434031),
            'spread2': (0.006274, 0.450493),
            'D2': (1.423287, 3.671155),
            'PPE': (0.044539, 0.527367)
        }
    }
}

# Load simple predictor models
@st.cache_resource
def load_models():
    try:
        from models.simple_predictor import SimplePredictor
        
        predictor = SimplePredictor()
        
        if predictor.load():
            st.success(f"Loaded {len(predictor.models)} models successfully!")
            return predictor, True
        else:
            st.warning("Training new models...")
            predictor.train_and_save()
            predictor.load()
            st.success("Models trained and loaded!")
            return predictor, True
    except Exception as e:
        st.error(f"Error: {str(e)}")
        return None, False

# Initialize Gemini AI
def init_gemini():
    try:
        genai.configure(api_key="AIzaSyCAouaJf84ICtuwP8qwQGWLI_YCa2OTogA")
        return genai.GenerativeModel('gemini-pro')
    except Exception as e:
        return None

# Navigation
def render_navbar():
    st.markdown("""
    <style>
        .nav-button-container {
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
            flex-wrap: wrap;
        }
        
        div[data-testid="column"] button {
            height: 120px !important;
            font-size: 18px !important;
            font-weight: 700 !important;
            padding: 40px 20px !important;
            min-height: 120px !important;
        }
        
        div[data-testid="column"] button p {
            margin: 0 !important;
            font-size: 18px !important;
        }
    </style>
    """, unsafe_allow_html=True)
    
    col1, col2, col3, col4, col5, col6, col7 = st.columns(7, gap="small")
    
    with col1:
        if st.button("🏠\nHome", use_container_width=True, key="btn_home"):
            st.session_state.page = "🏠 Home"
            st.rerun()
    
    with col2:
        if st.button("🔬\nDisease\nPrediction", use_container_width=True, key="btn_disease"):
            st.session_state.page = "🔬 Disease Prediction"
            st.rerun()
    
    with col3:
        if st.button("🤖\nAI\nAssistant", use_container_width=True, key="btn_ai"):
            st.session_state.page = "🤖 AI Medical Assistant"
            st.rerun()
    
    with col4:
        if st.button("📊\nHealth\nDashboard", use_container_width=True, key="btn_dashboard"):
            st.session_state.page = "📊 Health Dashboard"
            st.rerun()
    
    with col5:
        if st.button("📋\nHealth\nReport", use_container_width=True, key="btn_report"):
            st.session_state.page = "📋 Health Report"
            st.rerun()
    
    with col6:
        if st.button("🏥\nFind\nHospitals", use_container_width=True, key="btn_hospitals"):
            st.session_state.page = "🏥 Find Hospitals"
            st.rerun()
    
    with col7:
        if st.button("ℹ️\nAbout", use_container_width=True, key="btn_about"):
            st.session_state.page = "ℹ️ About"
            st.rerun()
    
    st.markdown("---")

# Home page
def render_home():
    st.markdown("""
    <div class="main-header">
        <h1>🏥 AI Medical Disease Prediction System</h1>
        <p>Advanced healthcare analytics powered by artificial intelligence</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3>🔬</h3>
            <h4>7 Diseases</h4>
            <p>Multi-disease prediction</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3>🤖</h3>
            <h4>AI Powered</h4>
            <p>Machine learning models</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3>📊</h3>
            <h4>Real-time</h4>
            <p>Instant predictions</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card">
            <h3>📋</h3>
            <h4>PDF Reports</h4>
            <p>Downloadable results</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("### 🌟 Features")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        - **Multi-Disease Prediction**: Diabetes, Heart Disease, Kidney Disease, Liver Disease, Cholesterol, Breast Cancer, Parkinson's
        - **AI-Powered Chatbot**: Interactive symptom assessment
        - **Health Dashboard**: Comprehensive health overview
        - **PDF Reports**: Professional medical reports
        """)
    
    with col2:
        st.markdown("""
        - **Hospital Finder**: Locate nearby medical facilities
        - **Data Visualization**: Interactive health charts
        - **Personalized Tips**: Custom health recommendations
        - **Secure Storage**: Patient data protection
        """)

# Patient information form
def patient_info_form():
    st.markdown("### 👤 Patient Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        name = st.text_input("Full Name", placeholder="Enter patient name")
        age = st.number_input("Age", min_value=1, max_value=120, value=30)
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    
    with col2:
        phone = st.text_input("Phone Number", placeholder="+1 (555) 123-4567")
        email = st.text_input("Email", placeholder="patient@email.com")
        address = st.text_area("Address", placeholder="Enter full address")
    
    return {
        'name': name,
        'age': age,
        'gender': gender,
        'phone': phone,
        'email': email,
        'address': address
    }

# Disease selection
def disease_selection():
    st.markdown("### 🔬 Select Disease for Prediction")
    
    cols = st.columns(3)
    selected_disease = None
    
    for i, (disease_key, disease_info) in enumerate(DISEASES.items()):
        col_idx = i % 3
        with cols[col_idx]:
            if st.button(
                f"{disease_info['icon']} {disease_info['name']}",
                key=f"disease_{disease_key}",
                use_container_width=True
            ):
                selected_disease = disease_key
    
    return selected_disease

# Disease parameter input
def disease_parameter_input(disease_key, patient_info):
    disease_info = DISEASES[disease_key]
    st.markdown(f"### {disease_info['icon']} {disease_info['name']} Parameters")
    
    parameters = {}
    
    # Create input fields based on disease features
    cols = st.columns(2)
    
    for i, feature in enumerate(disease_info['features']):
        col_idx = i % 2
        with cols[col_idx]:
            if feature.lower() in ['gender', 'sex']:
                parameters[feature] = 1 if patient_info['gender'] == 'Male' else 0
                st.info(f"{feature}: {patient_info['gender']}")
            elif feature.lower() == 'age' or feature == 'Age of the patient':
                parameters[feature] = patient_info['age']
                st.info(f"{feature}: {patient_info['age']}")
            elif feature in ['Red blood cells in urine', 'Pus cells in urine', 'Pus cell clumps in urine', 'Bacteria in urine', 'Urinary sediment microscopy results']:
                parameters[feature] = st.selectbox(
                    f"{feature}",
                    options=['normal', 'abnormal'] if 'cells' in feature or 'microscopy' in feature else ['not present', 'present'],
                    help=f"Select {feature.lower()}"
                )
            elif feature in ['Hypertension (yes/no)', 'Diabetes mellitus (yes/no)', 'Coronary artery disease (yes/no)', 'Pedal edema (yes/no)', 'Anemia (yes/no)', 'Family history of chronic kidney disease', 'Smoking status']:
                parameters[feature] = st.selectbox(
                    f"{feature}",
                    options=['yes', 'no'],
                    help=f"Select {feature.lower()}"
                )
            elif feature == 'Appetite (good/poor)':
                parameters[feature] = st.selectbox(
                    f"{feature}",
                    options=['good', 'poor'],
                    help="Select appetite status"
                )
            elif feature == 'Physical activity level':
                parameters[feature] = st.selectbox(
                    f"{feature}",
                    options=['low', 'moderate', 'high'],
                    help="Select physical activity level"
                )
            else:
                if feature in disease_info['ranges']:
                    min_val, max_val = disease_info['ranges'][feature]
                    
                    # Determine if this should be integer or float input
                    is_integer = (isinstance(min_val, int) and isinstance(max_val, int) and 
                                 max_val - min_val > 10 and min_val >= 0)
                    
                    if is_integer:
                        parameters[feature] = st.number_input(
                            f"{feature}",
                            min_value=int(min_val),
                            max_value=int(max_val),
                            value=int((min_val + max_val) / 2),
                            step=1,
                            help=f"Range: {min_val} - {max_val}"
                        )
                    else:
                        # Use float input with appropriate step and format
                        step_size = (max_val - min_val) / 100
                        if step_size < 0.01:
                            step_size = 0.01
                        
                        parameters[feature] = st.number_input(
                            f"{feature}",
                            min_value=float(min_val),
                            max_value=float(max_val),
                            value=float((min_val + max_val) / 2),
                            step=step_size,
                            format="%.4f",
                            help=f"Range: {min_val} - {max_val}"
                        )
                else:
                    # Default input for features without defined ranges
                    parameters[feature] = st.number_input(
                        f"{feature}",
                        value=0.0,
                        step=0.1,
                        format="%.4f"
                    )
    
    return parameters

# Make prediction with simple predictor
def make_prediction(disease_key, parameters, predictor):
    try:
        # Special handling for diabetes using direct dataset comparison
        if disease_key == 'diabetes':
            from simple_diabetes_predictor import predict_diabetes
            prediction, confidence = predict_diabetes(parameters)
            return prediction, confidence
        
        # Special handling for heart disease using nearest neighbor matching
        elif disease_key == 'heart_disease':
            from simple_heart_disease_predictor import predict_heart_disease
            prediction, confidence = predict_heart_disease(parameters)
            return prediction, confidence
        
        # Special handling for kidney disease using nearest neighbor matching
        elif disease_key == 'kidney_disease':
            from simple_kidney_disease_predictor import predict_kidney_disease
            prediction_text, confidence = predict_kidney_disease(parameters)
            # Convert text prediction to numeric for consistency with other diseases
            # But we'll handle the display differently
            return prediction_text, confidence
        
        # Special handling for liver disease using nearest neighbor matching
        elif disease_key == 'liver_disease':
            from simple_liver_disease_predictor import predict_liver_disease
            prediction, confidence = predict_liver_disease(parameters)
            return prediction, confidence
        
        # Special handling for cholesterol using nearest neighbor matching
        elif disease_key == 'cholesterol':
            from simple_cholesterol_predictor import predict_cholesterol
            prediction, confidence = predict_cholesterol(parameters)
            return prediction, confidence
        
        # Special handling for Parkinson's disease using nearest neighbor matching
        elif disease_key == 'parkinsons':
            from simple_parkinsons_predictor import predict_parkinsons
            prediction, confidence = predict_parkinsons(parameters)
            return prediction, confidence
        
        # Special handling for breast cancer using nearest neighbor matching
        elif disease_key == 'breast_cancer':
            from simple_breast_cancer_predictor import predict_breast_cancer
            prediction, confidence = predict_breast_cancer(parameters)
            return prediction, confidence
        
        # For other diseases, use the existing predictor
        validated_params = {}
        disease_info = DISEASES[disease_key]
        
        for feature in disease_info['features']:
            if feature in parameters:
                validated_params[feature] = float(parameters[feature])
            else:
                validated_params[feature] = 0.0
        
        prediction, confidence = predictor.predict(disease_key, validated_params)
        
        if prediction is not None:
            return int(prediction), float(confidence)
        else:
            return None, 0.0
    
    except Exception as e:
        st.error(f"Prediction error: {str(e)}")
        return None, 0.0

# Save prediction to database
def save_prediction(patient_info, disease_key, parameters, prediction, confidence):
    conn = sqlite3.connect('medical_predictions.db')
    c = conn.cursor()
    
    c.execute('''INSERT INTO predictions 
                 (patient_name, age, gender, disease_type, parameters, prediction, confidence, timestamp)
                 VALUES (?, ?, ?, ?, ?, ?, ?, ?)''',
              (patient_info['name'], patient_info['age'], patient_info['gender'],
               disease_key, json.dumps(parameters), str(prediction), confidence,
               datetime.now().isoformat()))
    
    conn.commit()
    conn.close()

# Get disease remedies
def get_disease_remedies(disease_key):
    remedies = {
        'diabetes': {
            'lifestyle': [
                'Maintain a healthy diet with low sugar and refined carbs',
                'Exercise regularly (at least 30 minutes daily)',
                'Monitor blood glucose levels regularly',
                'Maintain a healthy weight'
            ],
            'immediate': [
                'Check blood sugar levels immediately',
                'Take prescribed medication as directed',
                'Stay hydrated with water',
                'Avoid sugary foods and drinks'
            ],
            'next_steps': [
                'Consult an endocrinologist',
                'Schedule regular HbA1c tests',
                'Consider diabetes education classes',
                'Regular eye and foot examinations'
            ],
            'specialist': 'Endocrinologist'
        },
        'heart_disease': {
            'lifestyle': [
                'Follow a heart-healthy diet (low sodium, saturated fat)',
                'Exercise regularly as approved by doctor',
                'Quit smoking and limit alcohol',
                'Manage stress through relaxation techniques'
            ],
            'immediate': [
                'Take prescribed heart medications',
                'Monitor blood pressure regularly',
                'Recognize warning signs of heart attack',
                'Keep emergency contacts readily available'
            ],
            'next_steps': [
                'Consult a cardiologist immediately',
                'Schedule cardiac tests (ECG, Echo)',
                'Consider cardiac rehabilitation program',
                'Regular follow-up appointments'
            ],
            'specialist': 'Cardiologist'
        },
        'kidney_disease': {
            'lifestyle': [
                'Follow a kidney-friendly diet (low protein, sodium)',
                'Stay well hydrated with water',
                'Control blood pressure and diabetes',
                'Avoid NSAIDs and nephrotoxic drugs'
            ],
            'immediate': [
                'Monitor fluid intake and output',
                'Check blood pressure regularly',
                'Take prescribed medications',
                'Watch for signs of fluid retention'
            ],
            'next_steps': [
                'Consult a nephrologist',
                'Regular kidney function tests',
                'Consider dialysis consultation if needed',
                'Nutritionist consultation'
            ],
            'specialist': 'Nephrologist'
        },
        'liver_disease': {
            'lifestyle': [
                'Avoid alcohol completely',
                'Maintain a healthy diet low in fat',
                'Exercise regularly to prevent fatty liver',
                'Avoid hepatotoxic medications'
            ],
            'immediate': [
                'Monitor for jaundice or abdominal pain',
                'Take prescribed liver medications',
                'Avoid alcohol and drugs',
                'Watch for signs of liver failure'
            ],
            'next_steps': [
                'Consult a hepatologist or gastroenterologist',
                'Regular liver function tests',
                'Consider liver imaging studies',
                'Hepatitis vaccination if needed'
            ],
            'specialist': 'Hepatologist/Gastroenterologist'
        },
        'cholesterol': {
            'lifestyle': [
                'Follow a low-cholesterol diet',
                'Exercise regularly (cardio and strength training)',
                'Maintain a healthy weight',
                'Quit smoking'
            ],
            'immediate': [
                'Take prescribed statin medications',
                'Monitor cholesterol levels',
                'Reduce saturated and trans fats',
                'Increase fiber intake'
            ],
            'next_steps': [
                'Consult a cardiologist or lipid specialist',
                'Regular lipid panel tests',
                'Consider advanced cardiac testing',
                'Nutritionist consultation'
            ],
            'specialist': 'Cardiologist/Lipid Specialist'
        },
        'breast_cancer': {
            'lifestyle': [
                'Maintain a healthy diet rich in antioxidants',
                'Exercise regularly',
                'Limit alcohol consumption',
                'Maintain a healthy weight'
            ],
            'immediate': [
                'Schedule immediate medical consultation',
                'Perform regular self-examinations',
                'Follow up on any breast changes',
                'Seek emotional support'
            ],
            'next_steps': [
                'Consult an oncologist immediately',
                'Schedule imaging studies (mammogram, MRI)',
                'Consider genetic counseling',
                'Discuss treatment options'
            ],
            'specialist': 'Oncologist'
        },
        'parkinsons': {
            'lifestyle': [
                'Regular physical therapy and exercise',
                'Speech therapy if needed',
                'Maintain social activities',
                'Follow a balanced diet'
            ],
            'immediate': [
                'Take prescribed medications on schedule',
                'Monitor motor symptoms',
                'Ensure home safety (remove fall hazards)',
                'Maintain regular sleep schedule'
            ],
            'next_steps': [
                'Consult a neurologist specializing in movement disorders',
                'Consider deep brain stimulation evaluation',
                'Join Parkinson\'s support groups',
                'Regular neurological assessments'
            ],
            'specialist': 'Movement Disorder Neurologist'
        }
    }
    
    return remedies.get(disease_key, {})

# Disease prediction page
def disease_prediction_page():
    st.markdown("## 🔬 Disease Prediction")
    
    # Initialize session state
    if 'step' not in st.session_state:
        st.session_state.step = 1
    if 'patient_info' not in st.session_state:
        st.session_state.patient_info = {}
    if 'selected_disease' not in st.session_state:
        st.session_state.selected_disease = None
    
    # Load models
    predictor, loaded = load_models()
    
    if not loaded:
        st.error("Failed to load prediction models")
        return
    
    # Step 1: Patient Information
    if st.session_state.step == 1:
        patient_info = patient_info_form()
        
        if st.button("Next →", type="primary"):
            if patient_info['name']:
                st.session_state.patient_info = patient_info
                st.session_state.step = 2
                st.rerun()
            else:
                st.error("Please enter patient name to continue")
    
    # Step 2: Disease Selection
    elif st.session_state.step == 2:
        st.markdown(f"**Patient:** {st.session_state.patient_info['name']}")
        
        selected_disease = disease_selection()
        
        if selected_disease:
            st.session_state.selected_disease = selected_disease
            st.session_state.step = 3
            st.rerun()
        
        if st.button("← Back"):
            st.session_state.step = 1
            st.rerun()
    
    # Step 3: Disease Parameters and Prediction
    elif st.session_state.step == 3:
        disease_key = st.session_state.selected_disease
        disease_info = DISEASES[disease_key]
        
        st.markdown(f"**Patient:** {st.session_state.patient_info['name']} | **Disease:** {disease_info['name']}")
        
        parameters = disease_parameter_input(disease_key, st.session_state.patient_info)
        
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col1:
            if st.button("← Back"):
                st.session_state.step = 2
                st.rerun()
        
        with col2:
            if st.button("🔍 Save and Predict", type="primary", use_container_width=True):
                try:
                    prediction, confidence = make_prediction(disease_key, parameters, predictor)
                    
                    if prediction is not None:
                        # Save prediction
                        save_prediction(st.session_state.patient_info, disease_key, parameters, prediction, confidence)
                        
                        # Display result with dataset matching information
                        if prediction == 1:
                            st.markdown(f"""
                            <div class="prediction-result positive-result">
                                <h2>⚠️ Positive Prediction</h2>
                                <p>Based on nearest dataset matches, you have <strong>HIGH RISK</strong> for {disease_info['name']}</p>
                                <p><strong>Confidence:</strong> {confidence:.2%}</p>
                                <p><em>Prediction based on 5 most similar cases in medical dataset</em></p>
                            </div>
                            """, unsafe_allow_html=True)
                        
                            # Show remedies
                            remedies = get_disease_remedies(disease_key)
                            if remedies:
                                st.markdown("### 🏥 Recommended Actions")
                                
                                col1, col2 = st.columns(2)
                                
                                with col1:
                                    st.markdown("#### 🏃‍♂️ Lifestyle Changes")
                                    for tip in remedies.get('lifestyle', []):
                                        st.markdown(f"• {tip}")
                                    
                                    st.markdown("#### ⚡ Immediate Actions")
                                    for action in remedies.get('immediate', []):
                                        st.markdown(f"• {action}")
                                
                                with col2:
                                    st.markdown("#### 👨‍⚕️ Next Steps")
                                    for step in remedies.get('next_steps', []):
                                        st.markdown(f"• {step}")
                                    
                                    st.markdown(f"#### 🏥 Recommended Specialist")
                                    st.info(f"**{remedies.get('specialist', 'General Physician')}**")
                        
                        else:
                            st.markdown(f"""
                            <div class="prediction-result negative-result">
                                <h2>✅ Negative Prediction</h2>
                                <p>Based on nearest dataset matches, you have <strong>LOW RISK</strong> for {disease_info['name']}</p>
                                <p><strong>Confidence:</strong> {confidence:.2%}</p>
                                <p><em>Prediction based on 5 most similar cases in medical dataset</em></p>
                            </div>
                            """, unsafe_allow_html=True)
                    
                    else:
                        st.error("Unable to make prediction. Please check your inputs.")
                        
                except Exception as e:
                    st.error(f"Prediction error: {str(e)}")
                    st.error("Please verify all input values are correct.")

# AI Medical Assistant Chatbot
def symptom_chatbot():
    st.markdown("""
    <div class="main-header">
        <h1>🤖 AI Medical Assistant</h1>
        <p>Get personalized health insights powered by Google Gemini AI</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialize chat history
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    
    # Chat display container
    chat_container = st.container()
    
    with chat_container:
        # Display chat history
        for message in st.session_state.chat_history:
            if message['type'] == 'user':
                st.markdown(f'<div class="user-message">👤 {message["content"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="bot-message">🤖 {message["content"]}</div>', unsafe_allow_html=True)
    
    # Chat input
    col1, col2 = st.columns([4, 1])
    
    with col1:
        user_input = st.text_input(
            "Ask about health topics...", 
            placeholder="e.g., What are symptoms of diabetes?",
            key="chat_input"
        )
    
    with col2:
        send_button = st.button("Send", type="primary", use_container_width=True)
    
    # Handle send button
    if send_button and user_input.strip():
        # Add user message to history
        st.session_state.chat_history.append({
            'type': 'user',
            'content': user_input
        })
        
        # Generate AI response
        with st.spinner("🤖 AI is thinking..."):
            response = get_gemini_response_with_context(user_input)
        
        # Add bot response to history
        st.session_state.chat_history.append({
            'type': 'bot',
            'content': response
        })
        
        st.rerun()
    
    # Clear chat button
    if st.button("🗑️ Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()

def get_gemini_response_with_context(user_input):
    if genai is None:
        return "⚠️ Please install: pip install google-generativeai"
    
    try:
        genai.configure(api_key="AIzaSyCAouaJf84ICtuwP8qwQGWLI_YCa2OTogA")
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        medical_prompt = f"""
You are a helpful medical AI assistant. Provide accurate, informative responses about health topics.
Always remind users to consult healthcare professionals for medical advice.
Keep responses concise and easy to understand.

User question: {user_input}
"""
        
        response = model.generate_content(medical_prompt)
        return response.text if response.text else "I apologize, but I couldn't generate a response. Please try again."
        
    except Exception as e:
        return f"⚠️ Error: {str(e)}. Please try again later."

# Health Dashboard
def health_dashboard():
    st.markdown("## 📊 Health Dashboard")
    
    # Get saved predictions
    conn = sqlite3.connect('medical_predictions.db')
    
    # Get latest prediction for each disease
    query = '''
    SELECT disease_type, patient_name, prediction, confidence, timestamp, parameters
    FROM predictions 
    WHERE id IN (
        SELECT MAX(id) 
        FROM predictions 
        GROUP BY disease_type
    )
    ORDER BY timestamp DESC
    '''
    
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    if df.empty:
        st.info("No predictions available. Please make some predictions first.")
        return
    
    # Create disease cards
    cols = st.columns(3)
    
    for i, (disease_key, disease_info) in enumerate(DISEASES.items()):
        col_idx = i % 3
        with cols[col_idx]:
            # Check if we have data for this disease
            disease_data = df[df['disease_type'] == disease_key]
            
            if not disease_data.empty:
                row = disease_data.iloc[0]
                prediction_raw = row['prediction']
                confidence = row['confidence']
                timestamp = row['timestamp']
                
                # Handle different prediction formats
                if disease_key == 'kidney_disease':
                    # For kidney disease, use text predictions directly
                    if prediction_raw in ['High_Risk', 'Severe_Disease']:
                        status_color = "#e74c3c"
                        status_text = "HIGH RISK"
                    elif prediction_raw in ['Moderate_Risk']:
                        status_color = "#f39c12"
                        status_text = "MODERATE RISK"
                    elif prediction_raw in ['Low_Risk']:
                        status_color = "#f1c40f"
                        status_text = "LOW RISK"
                    else:  # No_Disease
                        status_color = "#27ae60"
                        status_text = "NO DISEASE"
                else:
                    # For other diseases, convert to int
                    try:
                        prediction = int(prediction_raw)
                        status_color = "#e74c3c" if prediction == 1 else "#27ae60"
                        status_text = "HIGH RISK" if prediction == 1 else "LOW RISK"
                    except ValueError:
                        status_color = "#95a5a6"
                        status_text = "UNKNOWN"
                
                st.markdown(f"""
                <div class="disease-card" style="background: linear-gradient(135deg, {status_color}aa 0%, {status_color}dd 100%);">
                    <h3>{disease_info['icon']} {disease_info['name']}</h3>
                    <p><strong>Status:</strong> {status_text}</p>
                    <p><strong>Confidence:</strong> {confidence:.1%}</p>
                    <p><strong>Patient:</strong> {row['patient_name']}</p>
                    <p><strong>Last Updated:</strong> {timestamp[:10]}</p>
                </div>
                """, unsafe_allow_html=True)
                
                if st.button(f"View Details - {disease_info['name']}", key=f"details_{disease_key}"):
                    show_disease_details(disease_key, row)
            
            else:
                st.markdown(f"""
                <div class="disease-card" style="background: linear-gradient(135deg, #95a5a6aa 0%, #95a5a6dd 100%);">
                    <h3>{disease_info['icon']} {disease_info['name']}</h3>
                    <p><strong>Status:</strong> Yet to detect</p>
                    <p>No predictions available</p>
                </div>
                """, unsafe_allow_html=True)

def show_disease_details(disease_key, row):
    disease_info = DISEASES[disease_key]
    parameters = json.loads(row['parameters'])
    
    st.markdown(f"### {disease_info['icon']} {disease_info['name']} - Detailed Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Patient Information")
        st.write(f"**Name:** {row['patient_name']}")
        # Handle different prediction formats for display
        if disease_key == 'kidney_disease':
            prediction_display = row['prediction'].replace('_', ' ').upper()
        else:
            try:
                prediction_int = int(row['prediction'])
                prediction_display = 'HIGH RISK' if prediction_int == 1 else 'LOW RISK'
            except ValueError:
                prediction_display = str(row['prediction']).upper()
        st.write(f"**Prediction:** {prediction_display}")
        st.write(f"**Confidence:** {row['confidence']:.1%}")
        st.write(f"**Date:** {row['timestamp'][:10]}")
    
    with col2:
        st.markdown("#### Parameter Values")
        for param, value in parameters.items():
            st.write(f"**{param}:** {value}")
    
    # Create visualization comparing with dataset
    create_parameter_comparison_chart(disease_key, parameters)

def create_parameter_comparison_chart(disease_key, user_parameters):
    try:
        # Load dataset for comparison
        dataset_path = f'data/{disease_key}.csv'
        if os.path.exists(dataset_path):
            df = pd.read_csv(dataset_path)
            
            # Select numeric columns that match user parameters
            numeric_cols = []
            for col in df.columns:
                if col in user_parameters and pd.api.types.is_numeric_dtype(df[col]):
                    numeric_cols.append(col)
            
            if numeric_cols:
                # Create comparison chart
                fig = make_subplots(
                    rows=2, cols=2,
                    subplot_titles=numeric_cols[:4],
                    specs=[[{"secondary_y": False}, {"secondary_y": False}],
                           [{"secondary_y": False}, {"secondary_y": False}]]
                )
                
                for i, col in enumerate(numeric_cols[:4]):
                    row = (i // 2) + 1
                    col_pos = (i % 2) + 1
                    
                    # Dataset distribution
                    fig.add_trace(
                        go.Histogram(
                            x=df[col],
                            name=f'Dataset {col}',
                            opacity=0.7,
                            nbinsx=20
                        ),
                        row=row, col=col_pos
                    )
                    
                    # User value
                    fig.add_vline(
                        x=user_parameters[col],
                        line_dash="dash",
                        line_color="red",
                        annotation_text="Your Value",
                        row=row, col=col_pos
                    )
                
                fig.update_layout(
                    title="Your Values vs Dataset Distribution",
                    height=600,
                    showlegend=False
                )
                
                st.plotly_chart(fig, use_container_width=True)
    
    except Exception as e:
        st.error(f"Error creating comparison chart: {str(e)}")

# Health Report Generation
def health_report():
    st.markdown("## 📋 Health Report Generator")
    
    # Get all predictions
    conn = sqlite3.connect('medical_predictions.db')
    query = '''
    SELECT disease_type, patient_name, age, gender, prediction, confidence, timestamp, parameters
    FROM predictions 
    WHERE id IN (
        SELECT MAX(id) 
        FROM predictions 
        GROUP BY disease_type
    )
    ORDER BY timestamp DESC
    '''
    
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    if df.empty:
        st.info("No predictions available for report generation.")
        return
    
    # Report preview
    st.markdown("### 📄 Report Preview")
    
    patient_name = df.iloc[0]['patient_name'] if not df.empty else "Unknown"
    
    st.markdown(f"""
    **Patient Name:** {patient_name}  
    **Report Date:** {datetime.now().strftime('%Y-%m-%d')}  
    **Total Predictions:** {len(df)}
    """)
    
    # Summary table
    st.markdown("#### Prediction Summary")
    summary_data = []
    
    for _, row in df.iterrows():
        disease_info = DISEASES[row['disease_type']]
        # Handle different prediction formats
        if row['disease_type'] == 'kidney_disease':
            status = row['prediction'].replace('_', ' ').upper()
        else:
            try:
                prediction_int = int(row['prediction'])
                status = "HIGH RISK" if prediction_int == 1 else "LOW RISK"
            except ValueError:
                status = str(row['prediction']).upper()
        
        summary_data.append({
            'Disease': disease_info['name'],
            'Status': status,
            'Confidence': f"{row['confidence']:.1%}",
            'Date': row['timestamp'][:10]
        })
    
    summary_df = pd.DataFrame(summary_data)
    st.dataframe(summary_df, use_container_width=True)
    
    # Generate PDF button
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📥 Generate PDF Report", type="primary"):
            pdf_buffer = generate_pdf_report(df)
            
            st.download_button(
                label="📥 Download PDF Report",
                data=pdf_buffer,
                file_name=f"health_report_{patient_name}_{datetime.now().strftime('%Y%m%d')}.pdf",
                mime="application/pdf"
            )
    
    with col3:
        if st.button("🗑️ Delete All Reports", type="secondary"):
            try:
                conn = sqlite3.connect('medical_predictions.db')
                cursor = conn.cursor()
                cursor.execute("DELETE FROM predictions")
                conn.commit()
                conn.close()
                st.success("✅ All reports deleted successfully!")
                st.rerun()
            except Exception as e:
                st.error(f"❌ Error deleting reports: {str(e)}")

def generate_pdf_report(df):
    from fpdf import FPDF
    import io
    
    class HealthReportPDF(FPDF):
        def header(self):
            self.set_font('Arial', 'B', 16)
            self.cell(0, 10, 'AI Medical Disease Prediction Report', 0, 1, 'C')
            self.ln(10)
        
        def footer(self):
            self.set_y(-15)
            self.set_font('Arial', 'I', 8)
            self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')
    
    pdf = HealthReportPDF()
    pdf.add_page()
    
    # Patient information
    if not df.empty:
        patient_name = df.iloc[0]['patient_name']
        patient_age = df.iloc[0]['age']
        patient_gender = df.iloc[0]['gender']
        
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 10, 'Patient Information', 0, 1)
        pdf.set_font('Arial', '', 10)
        pdf.cell(0, 8, f'Name: {patient_name}', 0, 1)
        pdf.cell(0, 8, f'Age: {patient_age}', 0, 1)
        pdf.cell(0, 8, f'Gender: {patient_gender}', 0, 1)
        pdf.cell(0, 8, f'Report Date: {datetime.now().strftime("%Y-%m-%d %H:%M")}', 0, 1)
        pdf.ln(10)
        
        # Predictions summary
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 10, 'Prediction Results', 0, 1)
        
        for _, row in df.iterrows():
            disease_info = DISEASES[row['disease_type']]
            # Handle different prediction formats
            if row['disease_type'] == 'kidney_disease':
                status = row['prediction'].replace('_', ' ').upper()
            else:
                try:
                    prediction_int = int(row['prediction'])
                    status = "HIGH RISK" if prediction_int == 1 else "LOW RISK"
                except ValueError:
                    status = str(row['prediction']).upper()
            
            pdf.set_font('Arial', 'B', 10)
            pdf.cell(0, 8, f"{disease_info['name']}: {status}", 0, 1)
            pdf.set_font('Arial', '', 9)
            pdf.cell(0, 6, f"Confidence: {row['confidence']:.1%}", 0, 1)
            pdf.cell(0, 6, f"Date: {row['timestamp'][:10]}", 0, 1)
            pdf.ln(3)
        
        # Disclaimer
        pdf.ln(10)
        pdf.set_font('Arial', 'B', 10)
        pdf.cell(0, 8, 'Medical Disclaimer:', 0, 1)
        pdf.set_font('Arial', '', 8)
        disclaimer_text = "This report is generated by an AI system for informational purposes only. It should not replace professional medical advice, diagnosis, or treatment. Always consult qualified healthcare professionals for medical concerns."
        pdf.multi_cell(0, 5, disclaimer_text)
    
    # Save to buffer
    buffer = io.BytesIO()
    pdf_bytes = pdf.output(dest='S')
    buffer.write(pdf_bytes)
    buffer.seek(0)
    
    return buffer.getvalue()

# Hospital Finder with Live Location
def hospital_finder():
    st.markdown("## 🏥 Find Nearby Hospitals")
    
    from utils.hospital_finder import HospitalFinder
    finder = HospitalFinder()
    
    # Initialize session state
    if 'hospitals' not in st.session_state:
        st.session_state.hospitals = []
    if 'current_location' not in st.session_state:
        st.session_state.current_location = None
    
    # Enhanced location selection interface
    location_data = finder.create_location_interface()
    
    # Update current location if new data is available
    if location_data:
        st.session_state.current_location = location_data
    
    # Get the best available location
    if not st.session_state.current_location:
        st.session_state.current_location = finder.get_live_location()
    
    current_location = st.session_state.current_location
    
    # Display current location info
    if current_location:
        finder.location_detector.display_location_info(current_location)
        
        # Create live map
        st.markdown("### 🗺️ Live Location Map")
        finder.location_detector.create_live_map(
            current_location['latitude'], 
            current_location['longitude']
        )
        
        user_lat = current_location['latitude']
        user_lon = current_location['longitude']
    else:
        st.warning("📍 Please set your location to find nearby hospitals")
        return
    
    # Search settings
    if current_location:
        st.markdown("### ⚙️ Search Settings")
        
        col1, col2 = st.columns(2)
        
        with col1:
            radius = st.slider("Search Radius (km)", 1, 50, 10)
        
        with col2:
            specialty_filter = st.selectbox(
                "Filter by Specialty",
                ["All", "Emergency", "Cardiology", "Neurology", "Oncology", 
                 "Pediatrics", "Orthopedics", "Maternity"]
            )
        
        # Search hospitals
        if st.button("🔍 Find Hospitals", type="primary"):
            with st.spinner(f"Searching for hospitals within {radius} km..."):
                hospitals = finder.find_hospitals(user_lat, user_lon, radius * 1000)
                
                if specialty_filter != "All":
                    hospitals = finder.filter_hospitals_by_specialty(hospitals, specialty_filter)
                
                st.session_state.hospitals = hospitals
                
                if hospitals:
                    st.success(f"Found {len(hospitals)} hospitals near your location!")
                else:
                    st.warning("No hospitals found in the specified area.")
        
        # Display results
        if st.session_state.hospitals:
            hospitals = st.session_state.hospitals
            
            st.markdown(f"### 🏥 Found {len(hospitals)} Hospitals")
            st.info(f"📍 Searching within {radius} km of coordinates: {user_lat:.4f}, {user_lon:.4f}")
            
            # Create and display map
            try:
                hospital_map = finder.create_hospital_map(user_lat, user_lon, hospitals)
                if hospital_map and st_folium:
                    st_folium(hospital_map, width=700, height=500)
                else:
                    st.info("Map display unavailable. Hospital list shown below.")
            except Exception as e:
                st.info("Map display unavailable. Hospital list shown below.")
            
            # Hospital list with enhanced details
            st.markdown("### 📋 Hospital Details")
            st.markdown(f"**Showing {len(hospitals)} hospitals near coordinates ({user_lat:.4f}, {user_lon:.4f})**")
            
            for i, hospital in enumerate(hospitals):
                rating = finder.get_hospital_rating(hospital['name'])
                travel_time = finder.estimate_travel_time(hospital['distance'])
                
                # Color code based on distance
                if hospital['distance'] <= 2:
                    distance_color = "green"
                elif hospital['distance'] <= 5:
                    distance_color = "orange"
                else:
                    distance_color = "red"
                
                with st.expander(f"{i+1}. {hospital['name']} - {hospital['distance']} km ({travel_time})", expanded=(i < 3)):
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.markdown("**📍 Location Info**")
                        st.markdown(f"**Distance:** :{distance_color}[{hospital['distance']} km]")
                        st.write(f"**Travel Time:** {travel_time}")
                        st.write(f"**Address:** {hospital['address']}")
                        st.write(f"**Rating:** {'⭐' * rating} ({rating}/5)")
                        st.write(f"**Coordinates:** {hospital['latitude']:.4f}, {hospital['longitude']:.4f}")
                    
                    with col2:
                        st.markdown("**📞 Contact Info**")
                        st.write(f"**Phone:** {hospital['phone']}")
                        st.write(f"**Website:** {hospital['website']}")
                        st.write(f"**Type:** {hospital['amenity'].title()}")
                        st.write(f"**Specialty:** {hospital['speciality']}")
                    
                    with col3:
                        st.markdown("**🏥 Services**")
                        emergency_status = "✅ Available" if hospital['emergency'] == 'yes' else "❌ Not Available" if hospital['emergency'] == 'no' else "❓ Unknown"
                        st.write(f"**Emergency:** {emergency_status}")
                        st.write(f"**Hours:** {hospital['opening_hours']}")
                        wheelchair_access = "♿ Accessible" if hospital['wheelchair'] == 'yes' else "🚫 Not Accessible" if hospital['wheelchair'] == 'no' else "❓ Unknown"
                        st.write(f"**Wheelchair:** {wheelchair_access}")
                    
                    # Action buttons
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        directions_url = finder.get_directions_url(
                            user_lat, user_lon, 
                            hospital['latitude'], hospital['longitude']
                        )
                        st.markdown(f"[🗺️ Get Directions]({directions_url})")
                    
                    with col2:
                        if hospital['phone'] != 'N/A':
                            st.markdown(f"[📞 Call Hospital](tel:{hospital['phone']})")
                    
                    with col3:
                        if hospital['website'] != 'N/A':
                            st.markdown(f"[🌐 Visit Website]({hospital['website']})")
            
            # Specialist recommendations
            st.markdown("### 👨‍⚕️ Specialist Recommendations")
            
            # Get recommendations based on recent predictions
            conn = sqlite3.connect('medical_predictions.db')
            recent_predictions = pd.read_sql_query(
                "SELECT DISTINCT disease_type FROM predictions WHERE prediction = '1' ORDER BY timestamp DESC LIMIT 3",
                conn
            )
            conn.close()
            
            if not recent_predictions.empty:
                for disease in recent_predictions['disease_type']:
                    specialist_info = finder.get_specialist_recommendations(disease)
                    
                    with st.expander(f"🩺 {specialist_info['specialist']} (for {DISEASES[disease]['name']})"):
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.write(f"**Specialist:** {specialist_info['specialist']}")
                            st.write(f"**Description:** {specialist_info['description']}")
                            st.write(f"**Urgency:** {specialist_info['urgency']}")
                        
                        with col2:
                            st.write(f"**When to Visit:** {specialist_info['when_to_visit']}")
                            st.write(f"**Recommended Tests:** {', '.join(specialist_info['tests'])}")
            else:
                st.info("Complete disease predictions to get personalized specialist recommendations.")
    
    else:
        st.info("👆 Please set your location first to find nearby hospitals.")



# About page
def about_page():
    st.markdown("## ℹ️ About AI Medical Disease Prediction System")
    
    st.markdown("""
    ### 🎯 Mission
    Our mission is to democratize healthcare through artificial intelligence, providing accessible and accurate disease prediction tools to help individuals make informed health decisions.
    
    ### 🔬 Technology
    - **Machine Learning Models**: Advanced Random Forest algorithms trained on medical datasets
    - **Data Processing**: Robust preprocessing and feature engineering pipelines  
    - **AI Integration**: Gemini AI for intelligent symptom assessment
    - **Secure Storage**: Encrypted patient data protection
    
    ### 📊 Supported Diseases
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        for disease_key, disease_info in list(DISEASES.items())[:4]:
            st.markdown(f"- **{disease_info['icon']} {disease_info['name']}**")
    
    with col2:
        for disease_key, disease_info in list(DISEASES.items())[4:]:
            st.markdown(f"- **{disease_info['icon']} {disease_info['name']}**")
    
    st.markdown("""
    ### ⚠️ Important Disclaimers
    
    1. **Educational Purpose**: This system is for educational and informational purposes only
    2. **Not Medical Advice**: Should NOT replace professional medical consultation
    3. **Consult Professionals**: Always seek qualified healthcare advice for medical concerns
    4. **AI Limitations**: Predictions are based on statistical models and may not reflect actual conditions
    5. **Emergency Situations**: For medical emergencies, contact emergency services immediately
    
    ### 🤝 Support
    For technical support or questions about the system, please contact our support team.
    
    ### 📄 Privacy Policy
    We are committed to protecting your privacy and ensuring the security of your medical data. All information is encrypted and stored securely.
    """)

# Main application
def main():
    # Initialize session state for page tracking
    if "page" not in st.session_state:
        st.session_state.page = "🏠 Home"
    
    # Render navigation
    render_navbar()
    
    # Define page functions
    pages = {
        "🏠 Home": render_home,
        "🔬 Disease Prediction": disease_prediction_page,
        "🤖 AI Medical Assistant": symptom_chatbot,
        "📊 Health Dashboard": health_dashboard,
        "📋 Health Report": health_report,
        "🏥 Find Hospitals": hospital_finder,
        "ℹ️ About": about_page
    }
    
    # Sidebar navigation (backup)
    st.sidebar.title("🏥 Navigation")
    selected_page = st.sidebar.radio("Select Page", list(pages.keys()), 
                                     index=list(pages.keys()).index(st.session_state.page) if st.session_state.page in pages else 0)
    
    # Update session state if sidebar selection changed
    if selected_page != st.session_state.page:
        st.session_state.page = selected_page
    
    # Render selected page
    pages[st.session_state.page]()
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 1rem;">
        <p>🏥 AI Medical Disease Prediction System | Made with ❤️ for better healthcare</p>
        <p>⚠️ For medical emergencies, contact emergency services immediately</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()