import pandas as pd

df = pd.read_csv("messy_sales.csv")

df["Revenue"] = df["Quantity"] * df["Price"] #column from 2 column
df["Date"] = pd.to_datetime(df['Date']) #text-> real date
df["Month"] = df["Date"].dt.month_name() #pull the month out
df["Category"] = df["Category"].str.title() #tidy text case
by_cat = df.groupby("Category")["Revenue"].sum()
print(by_cat.sort_values(ascending = False))
by_month = df.groupby("Month")["Revenue"].sum()
print(by_month.sort_values(ascending = False))
by_cat.to_csv("revenue_by_category.csv")