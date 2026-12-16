import pandas as pd
import pytest

from src.validate import (validate_schema, validate_data_types, generate_quality_report)


@pytest.fixture
def valid_df():

    return pd.DataFrame({
        "Rank": [1, 2],
        "Name": ["Game A", "Game B"],
        "Platform": ["PS4", "PC"],
        "Year": [2015, 2020],
        "Genre": ["Action", "Sports"],
        "Publisher": ["Publisher A", "Publisher B"],
        "NA_Sales": [1.0, 2.0],
        "EU_Sales": [0.5, 1.0],
        "JP_Sales": [0.2, 0.3],
        "Other_Sales": [0.3, 0.7],
        "Global_Sales": [2.0, 4.0],
    })

def test_validate_schema_valid(valid_df):

    validate_schema(valid_df)

def test_validate_schema_missing_column(valid_df):

    invalid_df = valid_df.drop(
        columns=["Global_Sales"]
    )

    with pytest.raises(
        ValueError,
        match="Missing required columns"
    ):
        validate_schema(invalid_df)

def test_generate_quality_report(valid_df):

    report = generate_quality_report(valid_df)

    assert isinstance(report, pd.DataFrame)

    assert len(report) == 11

    assert report.loc["Rank", "row_count"] == 2

    assert report.loc["Rank", "null_count"] == 0

    assert report.loc["Rank", "unique_pct"] == 100.0