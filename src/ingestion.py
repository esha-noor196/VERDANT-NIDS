import pandas as pd

def load_data():

    print("Loading network traffic dataset...")

    train = pd.read_csv(
        "data/raw/UNSW_NB15_training-set.csv"
    )

    test = pd.read_csv(
        "data/raw/UNSW_NB15_testing-set.csv"
    )

    print("Training data:", train.shape)
    print("Testing data:", test.shape)

    return train, test


if __name__ == "__main__":
    train, test = load_data()

    print(train.head())
    print(test.head())
    print(train.info())
    print(test.info())