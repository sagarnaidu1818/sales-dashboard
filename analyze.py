import pandas as pd

df = pd.read_csv("superstore_clean.csv")

print("Total sales:", round(df["Sales"].sum()))
print("Total profit:", round(df["Profit"].sum()))

for col in ["Category", "Region", "Year"]:
    print()
    print(df.groupby(col)[["Sales", "Profit"]].sum().round())

print("\nProfit by sub-category")
print(df.groupby("Sub-Category")["Profit"].sum().sort_values().round())

print("\nAverage profit by discount")
print(df.groupby("Discount")["Profit"].mean().round(1))