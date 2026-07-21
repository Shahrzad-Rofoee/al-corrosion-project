import pandas as pd

df = pd.read_csv("../data/corrosion_literature_dataset.csv")

print("Number of rows:", len(df))
print("Number of columns:", len(df.columns))
print("\nColumn names:")
print(df.columns.tolist())
print("\nFirst 5 rows:")
print(df.head())