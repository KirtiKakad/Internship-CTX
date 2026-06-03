import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("data/processed/cleaned_seer.csv")

race_survival = (
    df.groupby('race')['survival_months']
    .mean()
    .sort_values()
)

race_survival.plot(
    kind='barh',
    figsize=(10,6)
)

plt.title("Survival by Race")

plt.xlabel("Months")

plt.show()