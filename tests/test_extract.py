import pandas as pd
import pytest

from src.extract import extract_data


def test_extract_valid_csv(tmp_path):

    file_path = tmp_path / "test.csv"

    file_path.write_text(
        "Name,Platform,Year\n"
        "GTA V,PS4,2014\n"
        "FIFA 20,PC,2019\n",
        encoding="utf-8"
    )

    result = extract_data(file_path)

    assert isinstance(result, pd.DataFrame)
    assert len(result) == 2
    assert len(result.columns) == 3
    assert result.iloc[0]["Name"] == "GTA V"

def test_extract_missing_file(tmp_path):

    file_path = tmp_path / "nonexistent.csv"

    with pytest.raises(
        FileNotFoundError,
        match="File not found"
    ):
        extract_data(file_path)