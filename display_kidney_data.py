import pandas as pd
import numpy as np

# Load the fixed dataset
df = pd.read_csv('data/kidney_disease_dataset_fixed.csv')

print("=== KIDNEY DISEASE DATASET ANALYSIS ===\n")

# Basic info
print(f"Dataset Shape: {df.shape}")
print(f"Total Records: {len(df)}")
print(f"Features: {len(df.columns)}")

# Display first few rows
print("\n=== SAMPLE DATA ===")
print(df.head(10).to_string(index=False))

# Classification distribution
print("\n=== DISEASE DISTRIBUTION ===")
disease_counts = df['classification'].value_counts()
print(disease_counts)
print(f"\nCKD Cases: {disease_counts.get('ckd', 0)}")
print(f"Non-CKD Cases: {disease_counts.get('notckd', 0)}")

# Missing values
print("\n=== MISSING VALUES ===")
missing = df.isnull().sum()
print(missing[missing > 0])

# Basic statistics for numeric columns
print("\n=== NUMERIC FEATURES SUMMARY ===")
numeric_cols = ['age', 'bp', 'bgr', 'bu', 'sc', 'sod', 'pot', 'hemo', 'pcv', 'wc', 'rc']
for col in numeric_cols:
    if col in df.columns:
        valid_data = df[col].dropna()
        if len(valid_data) > 0:
            print(f"{col}: Mean={valid_data.mean():.2f}, Min={valid_data.min()}, Max={valid_data.max()}")