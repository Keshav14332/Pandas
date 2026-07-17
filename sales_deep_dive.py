import pandas as pd

df = pd.read_csv("messy_sales.csv")
print(df.tail(3))
df = df.drop_duplicates()
df = df.dropna(subset=["Price"])
df["Quantity"] = df["Quantity"].fillna(0)
df["Category"] = df["Category"].str.title()

print(f"2.Cleaned to {len(df)} rows")
 # Engineer new columns
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month_name()
df["Revenue"] = df["Quantity"] * df["Price"]
print("3.Added Month and Revenue columns")

# Summarize revenue by category
revenue_by_category = (
    df.groupby("Category")["Revenue"].sum().sort_values(ascending=False)
)
print("4.Revenue by Category",revenue_by_category)

print(f"\nTotal revenue: Rs {df['Revenue'].sum()}")

#output
df.to_csv("cleaned_sales.csv", index=False)
revenue_by_category.to_csv("revenue_by_category.csv")

print("\nSaved cleaned_sales.csv")
print("Saved revenue_by_category.csv")