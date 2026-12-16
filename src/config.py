from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data"

BRONZE_DIR = DATA_DIR / "bronze"
SILVER_DIR = DATA_DIR / "silver"
GOLD_DIR = DATA_DIR / "gold"
REJECTED_DIR = DATA_DIR / "rejected"

SOURCE_FILE = BRONZE_DIR / "vgsales.csv"

# Data quality configuration

REQUIRED_COLUMNS = [
    "Rank",
    "Name",
    "Platform",
    "Year",
    "Genre",
    "Publisher",
    "NA_Sales",
    "EU_Sales",
    "JP_Sales",
    "Other_Sales",
    "Global_Sales",
]

REGIONAL_SALES_COLUMNS = [
    "NA_Sales",
    "EU_Sales",
    "JP_Sales",
    "Other_Sales",
]

SALES_COLUMNS = REGIONAL_SALES_COLUMNS + [
    "Global_Sales"
]

SALES_TOLERANCE = 0.02

# Data types

INTEGER_COLUMNS = [
    "Rank",
]

STRING_COLUMNS = [
    "Name",
    "Platform",
    "Genre",
    "Publisher",
]

NUMERIC_COLUMNS = ["Year"] + SALES_COLUMNS