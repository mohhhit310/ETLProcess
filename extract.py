import pandas as pd
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

DATA_PATH = Path("raw_customer.csv")

# load at module-level so other stages can import df_raw
def _load_df(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)

try:
    df_raw: pd.DataFrame = _load_df(DATA_PATH)
except Exception:
    df_raw = pd.DataFrame()  # fail-safe empty DF
    logging.exception("Failed to load raw data")

def main() -> None:
    logging.info("Extract complete. Rows=%d", len(df_raw))