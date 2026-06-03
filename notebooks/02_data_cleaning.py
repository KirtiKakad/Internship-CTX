from src.loader import load_data
from src.cleaner import clean_data

df = load_data("data/raw/seer_data.csv")

df = clean_data(df)

print(df.info())

df.to_csv("data/processed/cleaned_seer.csv", index=False)