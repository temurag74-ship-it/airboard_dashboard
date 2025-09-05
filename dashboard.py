
import streamlit as st
import pandas as pd
import plotly.express as px

# Load data
df = pd.read_excel("Airboard Program Summary Data.xlsx", engine="openpyxl")

# Preprocess date
df["Project Completed"] = pd.to_datetime(df["Project Completed"])
df["Year"] = df["Project Completed"].dt.year

# Sidebar filters
st.sidebar.header("Filters")
programs = st.sidebar.multiselect("Select Incentive Program", options=df["Incentive Program"].unique(), default=df["Incentive Program"].unique())
equipment_types = st.sidebar.multiselect("Select Equipment Type", options=df["Equipment Type"].unique(), default=df["Equipment Type"].unique())

# Apply filters
filtered_df = df[df["Incentive Program"].isin(programs) & df["Equipment Type"].isin(equipment_types)]

# Title
st.title("Airboard Program Summary Dashboard")

# Executive Summary
st.subheader("Executive Summary")
st.markdown(f"**Total Records:** {len(filtered_df)}")
st.markdown(f"**Total Incentive Amount:** ${filtered_df['Incentive Amount'].sum():,.2f}")
st.markdown(f"**Average Incentive Amount:** ${filtered_df['Incentive Amount'].mean():,.2f}")

# Incentive Amount by Year
st.subheader("Yearly Incentive Amount Trend")
yearly_trend = filtered_df.groupby("Year")["Incentive Amount"].sum().reset_index()
fig_yearly = px.line(yearly_trend, x="Year", y="Incentive Amount", title="Total Incentive Amount by Year")
st.plotly_chart(fig_yearly)

# Distribution by Program
st.subheader("Distribution by Incentive Program")
program_dist = filtered_df["Incentive Program"].value_counts().reset_index()
program_dist.columns = ["Incentive Program", "Count"]
fig_program = px.bar(program_dist, x="Incentive Program", y="Count", title="Program Distribution")
st.plotly_chart(fig_program)

# Distribution by Equipment Type
st.subheader("Distribution by Equipment Type")
type_dist = filtered_df["Equipment Type"].value_counts().reset_index()
type_dist.columns = ["Equipment Type", "Count"]
fig_type = px.bar(type_dist, x="Equipment Type", y="Count", title="Equipment Type Distribution")
st.plotly_chart(fig_type)

# Old Equipment Make by Type
st.subheader("Old Equipment Make by Equipment Type")
old_make_dist = filtered_df.groupby(["Equipment Type", "Old Equipment Make"]).size().reset_index(name="Count")
fig_old_make = px.sunburst(old_make_dist, path=["Equipment Type", "Old Equipment Make"], values="Count", title="Old Equipment Make Distribution")
st.plotly_chart(fig_old_make)

# New Equipment Make by Type
st.subheader("New Equipment Make by Equipment Type")
new_make_dist = filtered_df.groupby(["Equipment Type", "New Equipment Make"]).size().reset_index(name="Count")
fig_new_make = px.sunburst(new_make_dist, path=["Equipment Type", "New Equipment Make"], values="Count", title="New Equipment Make Distribution")
st.plotly_chart(fig_new_make)

# Raw Data
st.subheader("Filtered Data Table")
st.dataframe(filtered_df)
