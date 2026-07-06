import pandas as pd

df = pd.read_csv("data.csv")

print("Original Data")
print(df)

df = df.drop_duplicates()

df["Age"] = df["Age"].fillna(df["Age"].mean())
df["City"] = df["City"].fillna("Unknown")
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

df["Age"] = df["Age"].astype(int)
df["Salary"] = df["Salary"].astype(int)

df.to_csv("cleaned_data.csv", index=False)

print("Cleaning Completed Successfully")