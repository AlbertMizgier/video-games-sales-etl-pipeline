from src.config import SOURCE_FILE
from src.extract import extract_data


def main() -> None:

    df = extract_data(SOURCE_FILE)

    print(f"Extracted rows: {len(df)}")
    print(f"Extracted columns: {len(df.columns)}")

    print(df.head())


if __name__ == "__main__":
    main()