import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("data/processed/cleaned_seer.csv")

df['decade'] = (
    df['diagnosis_year'] // 10
) * 10

plt.figure(figsize=(12,6))

sns.lineplot(
    data=df,
    x='decade',
    y='survival_months'
)

plt.title("Survival Improvement Over Decades")

plt.show()