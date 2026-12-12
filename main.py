from src.ingestion import load_data
from src.cleaning import clean_data
from src.validation import validate_data
from src.database import store_data
from src.analysis import perform_eda

def main():

    print("  VERDANT NETWORK SECURITY")

    # Step 1: Ingestion
    train, test = load_data()

    # Step 2: Combine datasets
    df = __import__("pandas").concat(
        [train, test],
        ignore_index=True
    )

    # Step 3: Cleaning
    df = clean_data(df)

    # Step 4: Validation
    is_valid = validate_data(df)

    if not is_valid:
        raise ValueError("Data validation failed!")

    # Step 5: Database
    store_data(df)

    # Step 6: EDA
    perform_eda(df)

    print("\nVERDANT PIPELINE COMPLETED!")

if __name__ == "__main__":
    main()