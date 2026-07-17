import pandas as pd

df = pd.read_csv("messy_sales.csv")
print("Electronics rows:",df["Product"])
print[df["Product","Price"]()]
print(df["Category"].str.lower() == "electronics")