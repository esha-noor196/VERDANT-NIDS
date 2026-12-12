
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def perform_eda(df):

    print("\nDATASET INFORMATION")
    df.info()

    print("\nSTATISTICAL SUMMARY")
    print(df.describe())

    # 1. Normal vs Attack traffic
    plt.figure(figsize=(7, 5))

    sns.countplot(data=df, x="label")

    plt.title("Normal vs Malicious Traffic")
    plt.xlabel("Traffic Label (0=Normal, 1=Attack)")
    plt.ylabel("Number of Records")

    plt.savefig("traffic_labels.png")
    plt.show()

    # 2. Attack categories
    plt.figure(figsize=(10, 5))

    sns.countplot(
        data=df,
        y="attack_cat",
        order=df["attack_cat"].value_counts().index
    )

    plt.title("Network Attack Categories")
    plt.savefig("attack_categories.png")
    plt.show()

    # 3. Network protocols
    plt.figure(figsize=(10, 5))

    df["proto"].value_counts().head(10).plot(
        kind="bar"
    )

    plt.title("Top 10 Network Protocols")
    plt.xlabel("Protocol")
    plt.ylabel("Records")

    plt.savefig("network_protocols.png")
    plt.show()

    print("\nEDA completed!")