import pandas as pd

# Load dataset
df = pd.read_csv("../dataset/credit_data.csv")

# Display first rows
print(df.head())

# Dataset info
print(df.info())

# Missing values
print(df.isnull().sum())