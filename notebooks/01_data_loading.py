from src.loader import load_data

df = load_data("data/raw/seer_data.csv")

print(df.head())

print(df.shape)