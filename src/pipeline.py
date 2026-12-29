from src.config import SOURCE_FILE
from src.extract import extract_data
from src.validate import (validate_schema, generate_quality_report, validate_data_types, validate_rank, detect_negative_sales)


def main() -> None:

    # Extract
    df = extract_data(SOURCE_FILE)
    
    print(f"Extracted rows: {len(df)}")
    print(f"Extracted columns: {len(df.columns)}")
    
    # Validate
    validate_schema(df)

    print("Schema validation passed.")

    #Columnt data types
    validate_data_types(df)
    print("Data type validation passed.")

    #Quality
    quality_report = generate_quality_report(df)
    print(quality_report)

    # Business rules validation
    validate_rank(df)
    print("Rank validation passed.")

    negative_sales_mask = detect_negative_sales(df)
    print(f"DQ003 - Negative sales records: {negative_sales_mask.sum()}")

if __name__ == "__main__":
    main()