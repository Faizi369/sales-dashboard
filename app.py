import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Sales Data Analyst Dashboard", layout="wide")
st.title("📊 Sales Data Analyst Dashboard")
st.write("Live Interactive Model - Built for Fiverr Portfolio")

# Create Fake Sales Data
np.random.seed(42)
dates = pd.date_range("2023-01-01", "2025-12-31", freq="D")
categories = ["Electronics", "Clothing", "Furniture", "Groceries"]
regions = ["North", "South", "East", "West"]

data = {
    "Date": np.random.choice(dates, 1000),
    "Category": np.random.choice(categories, 1000),
    "Region": np.random.choice(regions, 1000),
    "Sales": np.random.randint(100, 5000, 1000),
    "Profit": np.random.randint(10, 1500, 1000),
    "Product": np.random.choice(["Laptop", "Shirt", "Chair", "Milk", "Phone", "Table", "Shoes", "TV"], 1000)
}
df = pd.DataFrame(data)
df["Year"] = pd.to_datetime(df["Date"]).dt.year
df["Month"] = pd.to_datetime(df["Date"]).dt.month

# Filters
st.sidebar.header("Filter Data")
year = st.sidebar.multiselect("Select Year", sorted(df["Year"].unique()), default=sorted(df["Year"].unique()))
region = st.sidebar.multiselect("Select Region", regions, default=regions)
category = st.sidebar.multiselect("Select Category", categories, default=categories)

filtered = df[(df["Year"].isin(year)) & (df["Region"].isin(region)) & (df["Category"].isin(category))]

# Top Numbers
col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"${filtered['Sales'].sum():,}")
col2.metric("Total Profit", f"${filtered['Profit'].sum():,}")
col3.metric("Total Orders", len(filtered))

# Graphs - Using Built-in Charts (No Plotly)
st.subheader("Sales by Category")
st.bar_chart(filtered.groupby("Category")["Sales"].sum())

st.subheader("Sales by Region")
st.bar_chart(filtered.groupby("Region")["Sales"].sum())

st.subheader("Monthly Sales Trend")
st.line_chart(filtered.groupby("Month")["Sales"].sum())

st.subheader("Top 10 Products by Sales")
st.dataframe(filtered.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(10))

st.download_button("Download Filtered Data as CSV", filtered.to_csv(index=False), "sales_data.csv")
