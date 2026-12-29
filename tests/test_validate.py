import pandas as pd
import pytest

from src.validate import (validate_schema, validate_data_types, generate_quality_report, validate_rank)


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

def test_validate_data_types_valid(valid_df):
    validate_data_types(valid_df)

@pytest.mark.parametrize(
    "column, invalid_type",
    [
        ("Global_Sales", str),
        ("Rank", float),
        ("NA_Sales", str),
        ("EU_Sales", str),
        ("JP_Sales", str),
        ("Other_Sales", str),
        ("Year", str),
        ("Global_Sales", bool),
    ]
)
def test_validate_data_types_invalid(
    valid_df,
    column,
    invalid_type
):
    valid_df[column] = valid_df[column].astype(invalid_type)

    with pytest.raises(
        ValueError,
        match=rf"Invalid data types in columns: \['{column}'\]"
    ):
        validate_data_types(valid_df)

def test_quality_report_missing_values(valid_df):
    valid_df.loc[0, "Publisher"] = None

    report = generate_quality_report(valid_df)

    assert report.loc["Publisher", "null_count"] == 1
    
    assert report.loc["Publisher", "unique_pct"] == 50.0

def test_quality_report_unique_values(valid_df):
    valid_df["Name"] = ["Game A", "Game A"]

    report = generate_quality_report(valid_df)
    assert report.loc["Name", "unique_count"] == 1
    
    assert report.loc["Name", "unique_pct"] == 50.0

def test_validate_rank_valid(valid_df):
    validate_rank(valid_df)

def test_validate_rank_duplicates(valid_df):
    valid_df["Rank"] = [1,1]

    with pytest.raises(
        ValueError,
        match="DQ001: Rank contains duplicate values"
    ):
        validate_rank(valid_df)

def test_validate_rank_missing(valid_df):
    valid_df["Rank"] = pd.Series(
    [1, pd.NA],
    dtype="Int64"
    )
    with pytest.raises(
    ValueError,
    match="DQ002: Rank contains missing values"
    ):
        validate_rank(valid_df)