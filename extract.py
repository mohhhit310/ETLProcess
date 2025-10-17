import pandas as pd
import sqlite3

src_file = "raw_customer.csv"

try:
    df_raw = pd.read_csv(src_file)
    print(f"----------Extraction Complete {pd.DataFrame.shape(df_raw)}")
    print("Raw Data Head:")
    print(df_raw.head())
except FileNotFoundError:
    print(f"Error : {src_file} not found")


