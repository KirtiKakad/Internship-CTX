import pandas as pd

def clean_data(df):

    # Remove duplicates
    df = df.drop_duplicates()

    # Remove missing values
    df = df.dropna()

    # Convert columns
    df['age'] = df['age'].astype(int)
    df['survival_months'] = df['survival_months'].astype(int)

    return df