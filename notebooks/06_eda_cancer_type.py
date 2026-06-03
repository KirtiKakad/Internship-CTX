import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/processed/cleaned_seer.csv")

top_cancers = (
    df.groupby('cancer_type')['survival_months']
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

top_cancers.plot(
    kind='bar',
    figsize=(12,6)
)

plt.title("Top Cancer Types by Survival")

plt.ylabel("Months")

plt.xticks(rotation=45)

plt.show()