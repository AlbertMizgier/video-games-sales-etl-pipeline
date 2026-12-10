import pandas as pd
from pathlib import Path


def extract_data(file_path: Path) -> pd.DataFrame:
    """Load data from a CSV file."""

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if not file_path.is_file():
        raise ValueError(f"Path is not a file: {file_path}")

    if file_path.suffix.lower() != ".csv":
        raise ValueError(f"Unsupported file format: {file_path.suffix}")

    #TRY 
    try:
        df = pd.read_csv(file_path)

    except pd.errors.EmptyDataError as empty:
        raise ValueError(f"CSV file is empty: {file_path}") from empty
    
    except pd.errors.ParserError as parse:
        raise ValueError(f"CSV file has invalid structure: {file_path}") from parse
    
    except UnicodeDecodeError as decode:
        raise ValueError(f"CSV file has invalid encoding: {file_path}") from decode

    except PermissionError as permiss:
        raise ValueError(f"CSV file permission denied: {file_path}") from permiss

    if df.empty:
        raise ValueError(f"CSV file contains no records: {file_path}")

    return df