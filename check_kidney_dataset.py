import pandas as pd

# Load the kidney disease dataset
df = pd.read_csv('data/kidney_disease_dataset.csv')

print("Dataset shape:", df.shape)
print("\nColumn names:")
print(df.columns.tolist())
print("\nTarget column unique values:")
print(df['Target'].unique())
print("\nFirst 3 rows:")
print(df.head(3))