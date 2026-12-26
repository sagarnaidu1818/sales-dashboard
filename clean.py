import pandas as pd

df = pd.read_csv("superstore.csv", encoding="latin-1")

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month

df.to_csv("superstore_clean.csv", index=False)

print("Rows and columns:", df.shape)
print("From", df["Order Date"].min(), "to", df["Order Date"].max())