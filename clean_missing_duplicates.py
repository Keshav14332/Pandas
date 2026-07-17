import pandas as pd

df = pd.read_csv("messy_sales.csv")

print("Starting rows",df.isnull().sum())
print(df.isnull().sum())
df = df.drop_duplicates()
df["Price"] = df["Price"].fillna(0)
Quantity= df["Quantity"].fillna(1)
Revenue = df["Quantity"] * df["Price"]

