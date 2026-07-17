import pandas as pd

df = pd.read_csv("messy_sales.csv")
'''
print(df.tail(3))
print(df.shape)
print(df["Product"].nunique())
'''
print(df.isnull().sum()) # empty cell per column
print(df.duplicated().sum) #repeated rows
df = df.drop_duplicates() #17 -> 15
df = df.dropna(subset=["Price"]) #Drop rows with no price
df["Quantity"] = df["Quantity"].fillna(0) # fill missing quantity with 0
print(df.shape) # (14,6)

