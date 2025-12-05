import pandas as pd

# Load the kidney disease dataset
df = pd.read_csv('data/kidney_disease_dataset.csv')

print("Kidney Disease Dataset - Target Column Analysis")
print("=" * 50)

# Display unique values in Target column
print("\nUnique values in 'Target' column:")
target_values = df['Target'].unique()
for value in target_values:
    print(f"- {value}")

# Display value counts for Target column
print("\nTarget column distribution:")
target_counts = df['Target'].value_counts()
for target, count in target_counts.items():
    print(f"{target}: {count} cases")

# Display percentage distribution
print("\nTarget column percentage distribution:")
target_percentages = df['Target'].value_counts(normalize=True) * 100
for target, percentage in target_percentages.items():
    print(f"{target}: {percentage:.1f}%")

# Display first few rows with Target column
print("\nFirst 10 rows showing Target column:")
print(df[['Age of the patient', 'Blood pressure (mm/Hg)', 'Target']].head(10))

print(f"\nTotal number of records: {len(df)}")
print(f"Total number of columns: {len(df.columns)}")