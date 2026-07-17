import pandas as pd

df = pd.read_csv("messy_sales.csv")
print(df["Price>200"])
print(df["Category"].str.lower() == "grocery")