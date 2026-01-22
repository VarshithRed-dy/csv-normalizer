import pandas as pd


def validate_dataframe(df: pd.DataFrame):
    errors = []

    if df.empty:
        errors.append("Dataset is empty")

    null_ratio = df.isnull().mean().mean()
    if null_ratio > 0.3:
        errors.append("High percentage of missing values")

    if df.shape[1] == 0:
        errors.append("No columns found")

    return errors
