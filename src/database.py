import sqlite3
import pandas as pd

def store_data(df):

    print("Connecting to SQLite...")

    conn = sqlite3.connect("database/verdant.db")

    df.to_sql(
        "network_traffic",
        conn,
        if_exists="replace",
        index=False
    )

    print("Data successfully stored!")

    # Check database records
    result = pd.read_sql(
        "SELECT COUNT(*) AS total_records FROM network_traffic",
        conn
    )

    print(result)

    conn.close()