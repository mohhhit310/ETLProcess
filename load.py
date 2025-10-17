import os
import logging
import sqlite3
from typing import Optional

import pandas as pd

# Importing transform will run its transformations and expose df_raw
from transform import df_raw

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def ensure_dir(path: str) -> None:
    d = os.path.dirname(path)
    if d and not os.path.exists(d):
        os.makedirs(d, exist_ok=True)


def validate(df: pd.DataFrame, required_cols: Optional[list] = None) -> None:
    if required_cols is None:
        required_cols = ["ID", "Name", "Email", "Age", "Subscription_Date", "Country"]
    missing = [c for c in required_cols if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")


def save_csv(df: pd.DataFrame, path: str) -> None:
    ensure_dir(path)
    df.to_csv(path, index=False)
    logging.info("Saved CSV -> %s", path)


def save_sqlite(df: pd.DataFrame, db_path: str, table_name: str = "customers") -> None:
    ensure_dir(db_path)
    conn = sqlite3.connect(db_path)
    try:
        # Let pandas infer types; replace table for idempotency
        df.to_sql(table_name, conn, if_exists="replace", index=False)
        logging.info("Saved SQLite -> %s (table: %s)", db_path, table_name)
    finally:
        conn.close()


def main() -> None:
    if df_raw is None or df_raw.empty:
        logging.error("No data available in transform.df_raw")
        return

    try:
        validate(df_raw)
    except Exception as e:
        logging.error("Validation failed: %s", e)
        return

    out_dir = "output"
    csv_path = os.path.join(out_dir, "clean_customer.csv")
    db_path = os.path.join(out_dir, "customers.db")

    save_csv(df_raw, csv_path)
    save_sqlite(df_raw, db_path)

    logging.info("Load complete. Rows=%d, Columns=%d", df_raw.shape[0], df_raw.shape[1])


if __name__ == "__main__":
    main()