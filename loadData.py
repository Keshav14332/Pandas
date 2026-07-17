import pandas as pd

df = pd.read_csv("messy_sales.csv")
print(df.head())
print(df.shape) # tells (rows,column)
print(df.columns) #the column names
print(df.info()) #types + non null counts
print(df) #the entire dataframe