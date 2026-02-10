import pandas as pd
import os

# Absolute path (use your exact path)
file_path = r"C:\projects\Brain_Metastasis_AI\Brain_Metastasis_AI\data\raw\GSE36278_series_matrix.txt"

# Check file exists
print("File exists:", os.path.exists(file_path))

# Load dataset
data = pd.read_csv(
    file_path,
    sep="\t",
    comment="!",
    low_memory=False
)

print("\nDataset loaded successfully!")
print("Dataset shape:", data.shape)
print(data.head())

print("\nCleaning dataset...")

# Remove empty rows
data = data.dropna(how='all')

# Remove empty columns
data = data.dropna(axis=1, how='all')

# Replace missing values with 0
data = data.fillna(0)

print("After cleaning shape:", data.shape)
print("\nTransposing dataset...")

# First column = gene identifier
data = data.set_index(data.columns[0])

# Transpose dataset
data = data.transpose()

print("After transpose shape:", data.shape)
print(data.head())
print("\nCreating initial metastasis risk label...")

# Simple proxy label based on methylation mean
data['metastasis_risk'] = (
    data.mean(axis=1) > data.mean(axis=1).median()
).astype(int)

print(data['metastasis_risk'].value_counts())
output_path = r"C:\projects\Brain_Metastasis_AI\Brain_Metastasis_AI\data\processed\clean_methylation.csv"

data.to_csv(output_path, index=False)

print("\nProcessed dataset saved at:")
print(output_path)

