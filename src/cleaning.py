
import pandas as pd

def clean_data(df):

    print("Starting data cleaning...")

    # Check missing values
    print("Missing values:")
    print(df.isnull().sum())

    # Check duplicate records
    print("Duplicates:", df.duplicated().sum())

    # Remove duplicate records
    df = df.drop_duplicates().copy()

    # Remove leading/trailing spaces from column names
    df.columns = df.columns.str.strip()

    # Standardize categorical text
    for col in ["proto", "service", "state", "attack_cat"]:
        if col in df.columns:
            df[col] = df[col].apply(
                lambda x: x.strip() if isinstance(x, str) else x
            )

    # Save cleaned dataset
    df.to_csv(
        "data/processed/cleaned_network_data.csv",
        index=False
    )

    print("Cleaning completed!")

    return df