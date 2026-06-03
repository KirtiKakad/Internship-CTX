import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("data/processed/cleaned_seer.csv")

gender_survival = df.groupby('sex')['survival_months'].mean()

print(gender_survival)

gender_survival.plot(kind='bar')

plt.title("Average Survival by Gender")

plt.ylabel("Months")

plt.show()