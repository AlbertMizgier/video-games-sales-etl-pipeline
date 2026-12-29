import pandas as pd
from src.config import (REQUIRED_COLUMNS, INTEGER_COLUMNS, STRING_COLUMNS, NUMERIC_COLUMNS)
from pandas.api.types import (is_integer_dtype, is_numeric_dtype, is_string_dtype, is_bool_dtype)

def validate_schema(df: pd.DataFrame) -> None:
    """Validate required columns in the input DataFrame."""

    missing_columns = set(REQUIRED_COLUMNS) - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {sorted(missing_columns)}"
        )

def generate_quality_report(df: pd.DataFrame) -> pd.DataFrame:
    """Generate a column-level data quality report."""

    #Quality vars
    data_type = df.dtypes
    row_count = len(df)
    null_count = df.isna().sum()
    null_pct = (df.isna().mean() *100).round(2)
    unique_count = df.nunique()
    unique_pct = ((unique_count/row_count) *100).round(2)

    #Quality report
    quality_report = pd.DataFrame({
    "data_type": data_type,
    "row_count" : row_count,
    "null_count": null_count,
    "null_pct": null_pct,
    "unique_count": unique_count,
    "unique_pct" : unique_pct
    })
    quality_report.index.name = "column_name"

    return quality_report

def validate_data_types(df: pd.DataFrame) -> None:
    """Validate expected data types in the input DataFrame."""

    invalid_columns = []

    for column in INTEGER_COLUMNS:

        if not is_integer_dtype(df[column]):
            invalid_columns.append(column)

    for column in STRING_COLUMNS:

        if not is_string_dtype(df[column].dropna()):
            invalid_columns.append(column)

    for column in NUMERIC_COLUMNS:

        if (
            not is_numeric_dtype(df[column])
            or is_bool_dtype(df[column])
        ):
            invalid_columns.append(column)

    if invalid_columns:
        raise ValueError(
            f"Invalid data types in columns: {invalid_columns}"
        )

def validate_rank(df: pd.DataFrame) -> None:
    """Validate Rank completeness and uniqueness."""
    if df["Rank"].duplicated().any():
        raise ValueError(
            "DQ001: Rank contains duplicate values"
        )
    
    if df["Rank"].isna().any():
        raise ValueError(
            "DQ002: Rank contains missing values"
        )

