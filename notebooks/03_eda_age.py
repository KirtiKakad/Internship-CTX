# =========================================================
# 📓 Notebook 3 — Age Analysis
# File: notebooks/03_eda_age.ipynb
# =========================================================

# =========================
# 1. Import Libraries
# =========================

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# Style Settings
sns.set_style("whitegrid")

# =========================
# 2. Load Dataset
# =========================

df = pd.read_csv("data/processed/cleaned_seer.csv")

# =========================
# 3. Dataset Overview
# =========================

print("✅ Dataset Loaded Successfully")

print("\nShape of Dataset:")
print(df.shape)

print("\nFirst 5 Rows:")
print(df.head())

print("\nColumn Names:")
print(df.columns)

print("\nMissing Values:")
print(df.isnull().sum())

# =========================
# 4. Age Statistics
# =========================

print("\n📊 Age Statistics")

print(df["age"].describe())

# =========================================================
# 📊 5. Age Distribution Histogram
# =========================================================

plt.figure(figsize=(12,6))

sns.histplot(
    data=df,
    x="age",
    bins=30,
    kde=True,
    color="skyblue"
)

plt.title(
    "Distribution of Patient Age",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Age")

plt.ylabel("Number of Patients")

plt.tight_layout()

plt.show()

# =========================================================
# 📊 6. Age vs Survival Scatter Plot
# =========================================================

plt.figure(figsize=(12,6))

sns.scatterplot(
    data=df,
    x="age",
    y="survival_months",
    hue="sex",
    alpha=0.7
)

plt.title(
    "Age vs Survival Months",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Age")

plt.ylabel("Survival Months")

plt.tight_layout()

plt.show()

# =========================================================
# 📊 7. Average Survival by Age Group
# =========================================================

# Create Age Groups

df["age_group"] = pd.cut(
    df["age"],
    bins=[0,20,40,60,80,100],
    labels=[
        "0-20",
        "21-40",
        "41-60",
        "61-80",
        "81-100"
    ]
)

# Group Data

age_survival = (
    df.groupby("age_group")["survival_months"]
    .mean()
)

print("\n📈 Average Survival by Age Group")

print(age_survival)

# Plot

plt.figure(figsize=(10,5))

sns.barplot(
    x=age_survival.index,
    y=age_survival.values,
    palette="viridis"
)

plt.title(
    "Average Survival by Age Group",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Age Group")

plt.ylabel("Average Survival Months")

plt.tight_layout()

plt.show()

# =========================================================
# 📊 8. Boxplot — Age Group vs Survival
# =========================================================

plt.figure(figsize=(12,6))

sns.boxplot(
    data=df,
    x="age_group",
    y="survival_months",
    palette="coolwarm"
)

plt.title(
    "Survival Distribution Across Age Groups",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Age Group")

plt.ylabel("Survival Months")

plt.tight_layout()

plt.show()

# =========================================================
# 📊 9. Correlation Between Age & Survival
# =========================================================

correlation = df["age"].corr(
    df["survival_months"]
)

print("\n🔍 Correlation Between Age and Survival:")

print(round(correlation, 3))

# =========================================================
# 📊 10. Heatmap
# =========================================================

numeric_df = df.select_dtypes(
    include=np.number
)

plt.figure(figsize=(8,5))

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title(
    "Correlation Heatmap",
    fontsize=16,
    fontweight="bold"
)

plt.tight_layout()

plt.show()

# =========================================================
# 📌 11. Key Insights
# =========================================================

print("\n🧠 Key Insights")

print("""
1. Most cancer patients fall within middle-to-old age groups.

2. Younger patients often show higher survival months.

3. Older patients may show lower survival outcomes.

4. Scatter plot helps identify relationship patterns.

5. Age can influence prognosis and treatment outcomes.
""")