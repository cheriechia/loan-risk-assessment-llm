import sqlite3
import pandas as pd
from pathlib import Path

DB_PATH = {
    "credit_scores": "data/credit_scores.db",
    "account_status": "data/account_status.db",
    "pr_status": "data/government_pr_status.db",
}

CSV_FILES = {
    "credit_scores": "data/credit_scores.csv",
    "account_status": "data/account_status.csv",
    "pr_status": "data/government_pr_status.csv",
}

def main():
    for db_table_name, db_path in DB_PATH.items():
        conn = sqlite3.connect(db_path)

        for csv_table_name, csv_path in CSV_FILES.items():
            if (csv_table_name == db_table_name):
                print(f"Loading {csv_path} → table '{csv_table_name}'")
                df = pd.read_csv(csv_path)
                df.to_sql(csv_table_name, conn, if_exists="replace", index=False)

        conn.close()
    print("✅ CSV files converted to SQLite database.")

if __name__ == "__main__":
    main()
