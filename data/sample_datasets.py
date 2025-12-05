import pandas as pd
import numpy as np
from sklearn.datasets import make_classification

def create_diabetes_dataset():
    """Create synthetic diabetes dataset based on PIMA Indians structure"""
    np.random.seed(42)
    n_samples = 768
    
    # Generate features
    pregnancies = np.random.randint(0, 18, n_samples)
    glucose = np.random.normal(120, 30, n_samples)
    blood_pressure = np.random.normal(70, 15, n_samples)
    skin_thickness = np.random.normal(20, 10, n_samples)
    insulin = np.random.normal(80, 40, n_samples)
    bmi = np.random.normal(32, 8, n_samples)
    diabetes_pedigree = np.random.uniform(0.08, 2.5, n_samples)
    age = np.random.randint(21, 82, n_samples)
    
    # Create outcome based on risk factors
    risk_score = (
        (glucose > 140) * 0.3 +
        (bmi > 30) * 0.2 +
        (age > 45) * 0.2 +
        (pregnancies > 5) * 0.1 +
        (blood_pressure > 80) * 0.1 +
        (diabetes_pedigree > 0.5) * 0.1
    )
    outcome = (risk_score + np.random.normal(0, 0.1, n_samples) > 0.4).astype(int)
    
    df = pd.DataFrame({
        'Pregnancies': pregnancies,
        'Glucose': np.clip(glucose, 0, 200),
        'BloodPressure': np.clip(blood_pressure, 0, 122),
        'SkinThickness': np.clip(skin_thickness, 0, 99),
        'Insulin': np.clip(insulin, 0, 846),
        'BMI': np.clip(bmi, 0, 67),
        'DiabetesPedigreeFunction': diabetes_pedigree,
        'Age': age,
        'Outcome': outcome
    })
    return df

def create_heart_dataset():
    """Create synthetic heart disease dataset"""
    np.random.seed(42)
    n_samples = 303
    
    age = np.random.randint(29, 78, n_samples)
    sex = np.random.randint(0, 2, n_samples)
    cp = np.random.randint(0, 4, n_samples)
    trestbps = np.random.normal(130, 20, n_samples)
    chol = np.random.normal(246, 50, n_samples)
    fbs = np.random.randint(0, 2, n_samples)
    restecg = np.random.randint(0, 3, n_samples)
    thalach = np.random.normal(150, 25, n_samples)
    exang = np.random.randint(0, 2, n_samples)
    oldpeak = np.random.uniform(0, 6.2, n_samples)
    slope = np.random.randint(0, 3, n_samples)
    ca = np.random.randint(0, 4, n_samples)
    thal = np.random.randint(0, 4, n_samples)
    
    # Create target based on risk factors
    risk_score = (
        (age > 55) * 0.2 +
        (sex == 1) * 0.15 +
        (cp == 0) * 0.2 +
        (trestbps > 140) * 0.15 +
        (chol > 240) * 0.1 +
        (thalach < 120) * 0.1 +
        (exang == 1) * 0.1
    )
    target = (risk_score + np.random.normal(0, 0.1, n_samples) > 0.4).astype(int)
    
    df = pd.DataFrame({
        'age': age,
        'sex': sex,
        'cp': cp,
        'trestbps': np.clip(trestbps, 94, 200),
        'chol': np.clip(chol, 126, 564),
        'fbs': fbs,
        'restecg': restecg,
        'thalach': np.clip(thalach, 71, 202),
        'exang': exang,
        'oldpeak': oldpeak,
        'slope': slope,
        'ca': ca,
        'thal': thal,
        'target': target
    })
    return df

def create_kidney_dataset():
    """Create synthetic kidney disease dataset"""
    np.random.seed(42)
    n_samples = 400
    
    age = np.random.randint(2, 90, n_samples)
    bp = np.random.normal(80, 15, n_samples)
    sg = np.random.choice([1.005, 1.010, 1.015, 1.020, 1.025], n_samples)
    al = np.random.randint(0, 6, n_samples)
    su = np.random.randint(0, 6, n_samples)
    rbc = np.random.choice([0, 1], n_samples)
    pc = np.random.choice([0, 1], n_samples)
    pcc = np.random.choice([0, 1], n_samples)
    ba = np.random.choice([0, 1], n_samples)
    bgr = np.random.normal(120, 40, n_samples)
    bu = np.random.normal(35, 20, n_samples)
    sc = np.random.normal(1.2, 0.8, n_samples)
    sod = np.random.normal(140, 10, n_samples)
    pot = np.random.normal(4.5, 1, n_samples)
    hemo = np.random.normal(12, 3, n_samples)
    pcv = np.random.normal(40, 8, n_samples)
    wc = np.random.normal(8000, 3000, n_samples)
    rc = np.random.normal(4.5, 1, n_samples)
    htn = np.random.choice([0, 1], n_samples)
    dm = np.random.choice([0, 1], n_samples)
    cad = np.random.choice([0, 1], n_samples)
    appet = np.random.choice([0, 1], n_samples)
    pe = np.random.choice([0, 1], n_samples)
    ane = np.random.choice([0, 1], n_samples)
    
    # Create classification based on risk factors
    risk_score = (
        (bp > 90) * 0.2 +
        (al > 2) * 0.2 +
        (sc > 1.5) * 0.2 +
        (hemo < 10) * 0.15 +
        (htn == 1) * 0.1 +
        (dm == 1) * 0.1 +
        (age > 60) * 0.05
    )
    classification = (risk_score + np.random.normal(0, 0.1, n_samples) > 0.4).astype(int)
    
    df = pd.DataFrame({
        'age': age, 'bp': np.clip(bp, 50, 180), 'sg': sg, 'al': al, 'su': su,
        'rbc': rbc, 'pc': pc, 'pcc': pcc, 'ba': ba, 'bgr': np.clip(bgr, 22, 490),
        'bu': np.clip(bu, 1.5, 391), 'sc': np.clip(sc, 0.4, 76), 'sod': np.clip(sod, 4.5, 163),
        'pot': np.clip(pot, 2.5, 47), 'hemo': np.clip(hemo, 3.1, 17.8), 'pcv': np.clip(pcv, 9, 54),
        'wc': np.clip(wc, 2200, 26400), 'rc': np.clip(rc, 2.1, 8), 'htn': htn, 'dm': dm,
        'cad': cad, 'appet': appet, 'pe': pe, 'ane': ane, 'classification': classification
    })
    return df

def create_liver_dataset():
    """Create synthetic liver disease dataset"""
    np.random.seed(42)
    n_samples = 583
    
    age = np.random.randint(4, 90, n_samples)
    gender = np.random.choice([0, 1], n_samples)
    total_bilirubin = np.random.uniform(0.4, 75, n_samples)
    direct_bilirubin = np.random.uniform(0.1, 19.7, n_samples)
    alkaline_phosphotase = np.random.uniform(63, 2110, n_samples)
    alamine_aminotransferase = np.random.uniform(10, 2000, n_samples)
    aspartate_aminotransferase = np.random.uniform(10, 4929, n_samples)
    total_protiens = np.random.uniform(2.7, 9.6, n_samples)
    albumin = np.random.uniform(0.9, 5.5, n_samples)
    albumin_globulin_ratio = np.random.uniform(0.3, 2.8, n_samples)
    
    # Create dataset based on liver function parameters
    risk_score = (
        (total_bilirubin > 1.2) * 0.2 +
        (alkaline_phosphotase > 147) * 0.15 +
        (alamine_aminotransferase > 56) * 0.2 +
        (aspartate_aminotransferase > 40) * 0.2 +
        (albumin < 3.5) * 0.15 +
        (age > 50) * 0.1
    )
    dataset = (risk_score + np.random.normal(0, 0.1, n_samples) > 0.4).astype(int)
    
    df = pd.DataFrame({
        'Age': age, 'Gender': gender, 'Total_Bilirubin': total_bilirubin,
        'Direct_Bilirubin': direct_bilirubin, 'Alkaline_Phosphotase': alkaline_phosphotase,
        'Alamine_Aminotransferase': alamine_aminotransferase, 'Aspartate_Aminotransferase': aspartate_aminotransferase,
        'Total_Protiens': total_protiens, 'Albumin': albumin, 'Albumin_and_Globulin_Ratio': albumin_globulin_ratio,
        'Dataset': dataset
    })
    return df

def create_parkinsons_dataset():
    """Create synthetic Parkinson's dataset"""
    np.random.seed(42)
    n_samples = 195
    
    mdvp_fo = np.random.uniform(88, 260, n_samples)
    mdvp_fhi = np.random.uniform(102, 592, n_samples)
    mdvp_flo = np.random.uniform(65, 239, n_samples)
    mdvp_jitter_percent = np.random.uniform(0.00168, 0.03316, n_samples)
    mdvp_jitter_abs = np.random.uniform(0.000007, 0.000260, n_samples)
    mdvp_rap = np.random.uniform(0.00068, 0.02144, n_samples)
    mdvp_ppq = np.random.uniform(0.00092, 0.01958, n_samples)
    jitter_ddp = np.random.uniform(0.00204, 0.06433, n_samples)
    mdvp_shimmer = np.random.uniform(0.00954, 0.11908, n_samples)
    mdvp_shimmer_db = np.random.uniform(0.085, 1.302, n_samples)
    shimmer_apq3 = np.random.uniform(0.00455, 0.05647, n_samples)
    shimmer_apq5 = np.random.uniform(0.00757, 0.07946, n_samples)
    mdvp_apq = np.random.uniform(0.00719, 0.13778, n_samples)
    shimmer_dda = np.random.uniform(0.01364, 0.16942, n_samples)
    nhr = np.random.uniform(0.00065, 0.31482, n_samples)
    hnr = np.random.uniform(8.441, 33.047, n_samples)
    rpde = np.random.uniform(0.256570, 0.685151, n_samples)
    dfa = np.random.uniform(0.574282, 0.825288, n_samples)
    spread1 = np.random.uniform(-7.964984, -2.434031, n_samples)
    spread2 = np.random.uniform(0.006274, 0.450493, n_samples)
    d2 = np.random.uniform(1.423287, 3.671155, n_samples)
    ppe = np.random.uniform(0.044539, 0.527367, n_samples)
    
    # Create status based on voice parameters
    risk_score = (
        (mdvp_jitter_percent > 0.01) * 0.2 +
        (mdvp_shimmer > 0.05) * 0.2 +
        (nhr > 0.1) * 0.15 +
        (hnr < 15) * 0.15 +
        (rpde > 0.5) * 0.15 +
        (dfa > 0.7) * 0.15
    )
    status = (risk_score + np.random.normal(0, 0.1, n_samples) > 0.4).astype(int)
    
    df = pd.DataFrame({
        'MDVP:Fo(Hz)': mdvp_fo, 'MDVP:Fhi(Hz)': mdvp_fhi, 'MDVP:Flo(Hz)': mdvp_flo,
        'MDVP:Jitter(%)': mdvp_jitter_percent, 'MDVP:Jitter(Abs)': mdvp_jitter_abs,
        'MDVP:RAP': mdvp_rap, 'MDVP:PPQ': mdvp_ppq, 'Jitter:DDP': jitter_ddp,
        'MDVP:Shimmer': mdvp_shimmer, 'MDVP:Shimmer(dB)': mdvp_shimmer_db,
        'Shimmer:APQ3': shimmer_apq3, 'Shimmer:APQ5': shimmer_apq5, 'MDVP:APQ': mdvp_apq,
        'Shimmer:DDA': shimmer_dda, 'NHR': nhr, 'HNR': hnr, 'RPDE': rpde, 'DFA': dfa,
        'spread1': spread1, 'spread2': spread2, 'D2': d2, 'PPE': ppe, 'status': status
    })
    return df

def save_all_datasets():
    """Save all datasets to CSV files"""
    datasets = {
        'diabetes.csv': create_diabetes_dataset(),
        'heart.csv': create_heart_dataset(),
        'kidney.csv': create_kidney_dataset(),
        'liver.csv': create_liver_dataset(),
        'parkinsons.csv': create_parkinsons_dataset()
    }
    
    for filename, df in datasets.items():
        df.to_csv(f'data/{filename}', index=False)
        print(f"Created {filename} with {len(df)} samples")

if __name__ == "__main__":
    save_all_datasets()