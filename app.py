import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Title
st.title("🧬 Cancer Survival Rate Analysis")

# Load Dataset
df = pd.read_csv("data/processed/cleaned_seer.csv")

# Show Dataset
st.subheader("Dataset Preview")
st.write(df.head())

# Dataset Info
st.subheader("Dataset Shape")
st.write(df.shape)

# Gender Survival Analysis
st.subheader("Average Survival by Gender")

gender_survival = df.groupby("sex")["survival_months"].mean()

fig, ax = plt.subplots()

gender_survival.plot(kind="bar", ax=ax)

plt.ylabel("Survival Months")

st.pyplot(fig)

# Age Distribution
st.subheader("Age Distribution")

fig2, ax2 = plt.subplots(figsize=(8,5))

sns.histplot(df["age"], bins=30, kde=True, ax=ax2)

st.pyplot(fig2)

# Race Analysis
st.subheader("Survival by Race")

fig3, ax3 = plt.subplots(figsize=(10,5))

sns.boxplot(
    data=df,
    x="race",
    y="survival_months",
    ax=ax3
)

plt.xticks(rotation=45)

st.pyplot(fig3)

# Cancer Type Analysis
st.subheader("Top Cancer Types")

top_cancers = (
    df.groupby("cancer_type")["survival_months"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

fig4, ax4 = plt.subplots(figsize=(10,5))

top_cancers.plot(kind="bar", ax=ax4)

plt.xticks(rotation=45)

st.pyplot(fig4)

st.success("Dashboard Loaded Successfully 🚀")