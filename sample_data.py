import pandas as pd
import os

data = {
    "age": [45, 60, 30, 55, 70],
    "sex": ["Male", "Female", "Female", "Male", "Female"],
    "race": ["White", "Black", "Asian", "White", "Asian"],
    "cancer_type": ["Lung", "Breast", "Skin", "Colon", "Liver"],
    "survival_months": [24, 60, 80, 40, 20]
}

df = pd.DataFrame(data)

os.makedirs("data/processed", exist_ok=True)

df.to_csv(
    "data/processed/cleaned_seer.csv",
    index=False
)

print("Dataset Created Successfully")