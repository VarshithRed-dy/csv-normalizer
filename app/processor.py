import pandas as pd
import numpy as np
import time
from app.logger import logger


def load_csv(file_path: str) -> pd.DataFrame:
    logger.info(f"Loading CSV file: {file_path}")
    return pd.read_csv(file_path)


def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    logger.info("Normalizing column names")
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )
    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    logger.info("Cleaning data")

    # Replace common missing tokens
    df.replace(["NA", "N/A", "", "null"], np.nan, inplace=True)

    # Remove duplicates
    before = len(df)
    df.drop_duplicates(inplace=True)
    after = len(df)

    logger.info(f"Removed {before - after} duplicate rows")
    return df


def process_csv(file_path: str) -> pd.DataFrame:
    start = time.time()
    df = load_csv(file_path)
    print("Load time:", time.time() - start)

    start = time.time()
    df = normalize_columns(df)
    print("Normalize time:", time.time() - start)

    start = time.time()
    df = clean_data(df)
    print("Clean time:", time.time() - start)

    return df
