import pandas as pd
import plotly.express as px
import streamlit as st

st.title("Superstore Sales Dashboard")
df = pd.read_csv("superstore_clean.csv")

regions = sorted(df["Region"].unique())
years = sorted(df["Year"].unique())
region = st.sidebar.multiselect("Region", regions, default=regions)
year = st.sidebar.multiselect("Year", years, default=years)
df = df[df["Region"].isin(region) & df["Year"].isin(year)]

col1, col2 = st.columns(2)
col1.metric("Total sales", f"{df['Sales'].sum():,.0f}")
col2.metric("Total profit", f"{df['Profit'].sum():,.0f}")

cat = df.groupby("Category", as_index=False)[["Sales", "Profit"]].sum()
st.plotly_chart(px.bar(cat, x="Category", y=["Sales", "Profit"], barmode="group"))

sub = df.groupby("Sub-Category", as_index=False)["Profit"].sum().sort_values("Profit")
st.plotly_chart(px.bar(sub, x="Sub-Category", y="Profit", title="Profit by sub-category"))

month = df.groupby(["Year", "Month"], as_index=False)["Sales"].sum()
st.plotly_chart(px.line(month, x="Month", y="Sales", color="Year", title="Monthly sales"))

disc = df.groupby("Discount", as_index=False)["Profit"].mean()
st.plotly_chart(px.bar(disc, x="Discount", y="Profit", title="Average profit by discount"))