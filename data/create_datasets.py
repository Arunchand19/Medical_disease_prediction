import pandas as pd
import numpy as np

def create_diabetes_dataset():
    """Create diabetes dataset based on PIMA Indians Diabetes Database"""
    np.random.seed(42)
    n_samples = 768
    
    data = []
    for i in range(n_samples):
        # Generate correlated features for realistic data
        age = np.random.randint(21, 81)
        pregnancies = np.random.poisson(3) if age > 25 else np.random.poisson(1)
        pregnancies = min(pregnancies, 17)
        
        # BMI influences other parameters
        bmi = np.random.normal(32, 7)
        bmi = max(18, min(bmi, 67))
        
        # Glucose level influenced by age and BMI
        glucose_base = 100 + (age - 30) * 0.5 + (bmi - 25) * 1.2
        glucose = max(0, np.random.normal(glucose_base, 25))
        
        # Blood pressure influenced by age and BMI
        bp_base = 70 + (age - 30) * 0.3 + (bmi - 25) * 0.5
        blood_pressure = max(0, np.random.normal(bp_base, 12))
        
        skin_thickness = max(0, np.random.normal(20, 15))
        insulin = max(0, np.random.normal(79, 115))
        diabetes_pedigree = np.random.uniform(0.078, 2.42)
        
        # Outcome based on risk factors
        risk_score = 0
        if glucose > 140: risk_score += 0.4
        if bmi > 30: risk_score += 0.3
        if age > 45: risk_score += 0.2
        if pregnancies > 5: risk_score += 0.1
        if blood_pressure > 90: risk_score += 0.1
        if diabetes_pedigree > 0.5: risk_score += 0.1
        
        outcome = 1 if (risk_score + np.random.normal(0, 0.2)) > 0.5 else 0
        
        data.append([pregnancies, glucose, blood_pressure, skin_thickness, 
                    insulin, bmi, diabetes_pedigree, age, outcome])
    
    df = pd.DataFrame(data, columns=[
        'Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness',
        'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age', 'Outcome'
    ])
    
    return df

def create_heart_dataset():
    """Create heart disease dataset based on Cleveland Heart Disease Database"""
    np.random.seed(42)
    n_samples = 303
    
    data = []
    for i in range(n_samples):
        age = np.random.randint(29, 78)
        sex = np.random.choice([0, 1])  # 0: Female, 1: Male
        cp = np.random.choice([0, 1, 2, 3])  # Chest pain type
        
        # Resting blood pressure
        trestbps = max(94, np.random.normal(130, 17))
        
        # Cholesterol
        chol = max(126, np.random.normal(246, 51))
        
        fbs = 1 if np.random.random() < 0.15 else 0  # Fasting blood sugar > 120
        restecg = np.random.choice([0, 1, 2])  # Resting ECG
        
        # Maximum heart rate
        thalach_base = 220 - age - np.random.normal(0, 15)
        thalach = max(71, min(202, thalach_base))
        
        exang = 1 if np.random.random() < 0.32 else 0  # Exercise induced angina
        oldpeak = max(0, np.random.exponential(1))  # ST depression
        slope = np.random.choice([0, 1, 2])  # Slope of peak exercise ST
        ca = np.random.choice([0, 1, 2, 3])  # Number of major vessels
        thal = np.random.choice([0, 1, 2, 3])  # Thalassemia
        
        # Target based on risk factors
        risk_score = 0
        if age > 55: risk_score += 0.25
        if sex == 1: risk_score += 0.2  # Male higher risk
        if cp == 0: risk_score += 0.3  # Asymptomatic chest pain
        if trestbps > 140: risk_score += 0.15
        if chol > 240: risk_score += 0.1
        if thalach < 150: risk_score += 0.15
        if exang == 1: risk_score += 0.2
        if oldpeak > 2: risk_score += 0.15
        
        target = 1 if (risk_score + np.random.normal(0, 0.2)) > 0.5 else 0
        
        data.append([age, sex, cp, trestbps, chol, fbs, restecg, 
                    thalach, exang, oldpeak, slope, ca, thal, target])
    
    df = pd.DataFrame(data, columns=[
        'age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg',
        'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal', 'target'
    ])
    
    return df

def create_kidney_dataset():
    """Create kidney disease dataset"""
    np.random.seed(42)
    n_samples = 400
    
    data = []
    for i in range(n_samples):
        age = np.random.randint(2, 90)
        bp = max(50, np.random.normal(76, 13))  # Blood pressure
        sg = np.random.choice([1.005, 1.010, 1.015, 1.020, 1.025])  # Specific gravity
        al = np.random.choice([0, 1, 2, 3, 4, 5])  # Albumin
        su = np.random.choice([0, 1, 2, 3, 4, 5])  # Sugar
        rbc = np.random.choice([0, 1])  # Red blood cells
        pc = np.random.choice([0, 1])  # Pus cell
        pcc = np.random.choice([0, 1])  # Pus cell clumps
        ba = np.random.choice([0, 1])  # Bacteria
        
        bgr = max(22, np.random.normal(148, 79))  # Blood glucose random
        bu = max(1.5, np.random.normal(57, 50))  # Blood urea
        sc = max(0.4, np.random.normal(3, 5))  # Serum creatinine
        sod = max(4.5, np.random.normal(137, 10))  # Sodium
        pot = max(2.5, np.random.normal(4.6, 3.2))  # Potassium
        hemo = max(3.1, np.random.normal(12.5, 2.9))  # Hemoglobin
        pcv = max(9, np.random.normal(38, 8))  # Packed cell volume
        wc = max(2200, np.random.normal(8406, 2944))  # White blood cell count
        rc = max(2.1, np.random.normal(4.7, 1))  # Red blood cell count
        
        htn = np.random.choice([0, 1])  # Hypertension
        dm = np.random.choice([0, 1])  # Diabetes mellitus
        cad = np.random.choice([0, 1])  # Coronary artery disease
        appet = np.random.choice([0, 1])  # Appetite
        pe = np.random.choice([0, 1])  # Pedal edema
        ane = np.random.choice([0, 1])  # Anemia
        
        # Classification based on kidney function indicators
        risk_score = 0
        if sc > 1.2: risk_score += 0.3  # High creatinine
        if bu > 40: risk_score += 0.2  # High blood urea
        if hemo < 10: risk_score += 0.2  # Low hemoglobin
        if al > 0: risk_score += 0.15  # Albumin in urine
        if htn == 1: risk_score += 0.1  # Hypertension
        if dm == 1: risk_score += 0.1  # Diabetes
        if age > 60: risk_score += 0.05
        
        classification = 1 if (risk_score + np.random.normal(0, 0.15)) > 0.4 else 0
        
        data.append([age, bp, sg, al, su, rbc, pc, pcc, ba, bgr, bu, sc, sod, pot, 
                    hemo, pcv, wc, rc, htn, dm, cad, appet, pe, ane, classification])
    
    df = pd.DataFrame(data, columns=[
        'age', 'bp', 'sg', 'al', 'su', 'rbc', 'pc', 'pcc', 'ba', 'bgr', 'bu', 'sc',
        'sod', 'pot', 'hemo', 'pcv', 'wc', 'rc', 'htn', 'dm', 'cad', 'appet', 'pe', 'ane',
        'classification'
    ])
    
    return df

def create_liver_dataset():
    """Create liver disease dataset"""
    np.random.seed(42)
    n_samples = 583
    
    data = []
    for i in range(n_samples):
        age = np.random.randint(4, 90)
        gender = np.random.choice([0, 1])  # 0: Female, 1: Male
        
        # Liver function tests
        total_bilirubin = max(0.4, np.random.exponential(2) + 0.4)
        direct_bilirubin = min(total_bilirubin * 0.3, np.random.exponential(0.5) + 0.1)
        alkaline_phosphotase = max(63, np.random.normal(290, 242))
        alamine_aminotransferase = max(10, np.random.exponential(50) + 10)
        aspartate_aminotransferase = max(10, np.random.exponential(80) + 15)
        total_protiens = max(2.7, np.random.normal(6.4, 1))
        albumin = max(0.9, np.random.normal(3.1, 0.8))
        albumin_globulin_ratio = max(0.3, albumin / (total_protiens - albumin))
        
        # Dataset classification based on liver function
        risk_score = 0
        if total_bilirubin > 1.2: risk_score += 0.25
        if alkaline_phosphotase > 147: risk_score += 0.2
        if alamine_aminotransferase > 56: risk_score += 0.25
        if aspartate_aminotransferase > 40: risk_score += 0.25
        if albumin < 3.5: risk_score += 0.15
        if age > 50: risk_score += 0.1
        
        # Ensure balanced classes
        threshold = 0.35 if i < n_samples * 0.4 else 0.6
        dataset = 1 if (risk_score + np.random.normal(0, 0.15)) > threshold else 0
        
        data.append([age, gender, total_bilirubin, direct_bilirubin, alkaline_phosphotase,
                    alamine_aminotransferase, aspartate_aminotransferase, total_protiens,
                    albumin, albumin_globulin_ratio, dataset])
    
    df = pd.DataFrame(data, columns=[
        'Age', 'Gender', 'Total_Bilirubin', 'Direct_Bilirubin', 'Alkaline_Phosphotase',
        'Alamine_Aminotransferase', 'Aspartate_Aminotransferase', 'Total_Protiens',
        'Albumin', 'Albumin_and_Globulin_Ratio', 'Dataset'
    ])
    
    return df

def create_parkinsons_dataset():
    """Create Parkinson's dataset based on voice measurements"""
    np.random.seed(42)
    n_samples = 195
    
    data = []
    for i in range(n_samples):
        # Voice frequency measurements
        mdvp_fo = np.random.uniform(88, 260)  # Fundamental frequency
        mdvp_fhi = mdvp_fo + np.random.uniform(10, 200)  # Maximum frequency
        mdvp_flo = mdvp_fo - np.random.uniform(5, 50)  # Minimum frequency
        
        # Jitter measurements (frequency variation)
        mdvp_jitter_percent = np.random.uniform(0.00168, 0.03316)
        mdvp_jitter_abs = mdvp_jitter_percent * mdvp_fo / 100000
        mdvp_rap = mdvp_jitter_percent * np.random.uniform(0.5, 1.5)
        mdvp_ppq = mdvp_jitter_percent * np.random.uniform(0.8, 1.2)
        jitter_ddp = mdvp_rap * 3
        
        # Shimmer measurements (amplitude variation)
        mdvp_shimmer = np.random.uniform(0.00954, 0.11908)
        mdvp_shimmer_db = 20 * np.log10(1 + mdvp_shimmer)
        shimmer_apq3 = mdvp_shimmer * np.random.uniform(0.3, 0.7)
        shimmer_apq5 = mdvp_shimmer * np.random.uniform(0.5, 0.9)
        mdvp_apq = mdvp_shimmer * np.random.uniform(0.6, 1.4)
        shimmer_dda = shimmer_apq3 * 3
        
        # Noise measurements
        nhr = np.random.uniform(0.00065, 0.31482)  # Noise-to-harmonics ratio
        hnr = np.random.uniform(8.441, 33.047)  # Harmonics-to-noise ratio
        
        # Nonlinear dynamical complexity measures
        rpde = np.random.uniform(0.256570, 0.685151)
        dfa = np.random.uniform(0.574282, 0.825288)
        spread1 = np.random.uniform(-7.964984, -2.434031)
        spread2 = np.random.uniform(0.006274, 0.450493)
        d2 = np.random.uniform(1.423287, 3.671155)
        ppe = np.random.uniform(0.044539, 0.527367)
        
        # Status based on voice abnormalities
        risk_score = 0
        if mdvp_jitter_percent > 0.01: risk_score += 0.2
        if mdvp_shimmer > 0.05: risk_score += 0.2
        if nhr > 0.1: risk_score += 0.15
        if hnr < 15: risk_score += 0.15
        if rpde > 0.5: risk_score += 0.15
        if dfa > 0.7: risk_score += 0.15
        
        status = 1 if (risk_score + np.random.normal(0, 0.15)) > 0.4 else 0
        
        data.append([mdvp_fo, mdvp_fhi, mdvp_flo, mdvp_jitter_percent, mdvp_jitter_abs,
                    mdvp_rap, mdvp_ppq, jitter_ddp, mdvp_shimmer, mdvp_shimmer_db,
                    shimmer_apq3, shimmer_apq5, mdvp_apq, shimmer_dda, nhr, hnr,
                    rpde, dfa, spread1, spread2, d2, ppe, status])
    
    df = pd.DataFrame(data, columns=[
        'MDVP:Fo(Hz)', 'MDVP:Fhi(Hz)', 'MDVP:Flo(Hz)', 'MDVP:Jitter(%)', 'MDVP:Jitter(Abs)',
        'MDVP:RAP', 'MDVP:PPQ', 'Jitter:DDP', 'MDVP:Shimmer', 'MDVP:Shimmer(dB)',
        'Shimmer:APQ3', 'Shimmer:APQ5', 'MDVP:APQ', 'Shimmer:DDA', 'NHR', 'HNR',
        'RPDE', 'DFA', 'spread1', 'spread2', 'D2', 'PPE', 'status'
    ])
    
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
        print(f"Created {filename} with {len(df)} samples and {len(df.columns)} features")
        print(f"Target distribution: {df.iloc[:, -1].value_counts().to_dict()}")
        print("-" * 50)

if __name__ == "__main__":
    save_all_datasets()