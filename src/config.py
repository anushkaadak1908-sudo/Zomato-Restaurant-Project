from pathlib import Path

# Project root is the parent folder of src/
ROOT_DIR = Path(__file__).resolve().parents[1]

RAW_FILE = ROOT_DIR / "data" / "raw" / "Zomato.csv"
CLEAN_FILE = ROOT_DIR / "data" / "clean" / "Zomato_cleaned.csv"
PROCESSED_FILE = ROOT_DIR / "data" / "processed" / "Zomato_cleaned.csv"
GRAPH_DIR = ROOT_DIR / "visualization"
OUTPUT_GRAPH_DIR = ROOT_DIR / "outputs" / "graphs"
REPORT_DIR = ROOT_DIR / "reports"
ANALYSIS_DIR  = ROOT_DIR / "outputs" / "analysis"
INSIGHTS_FILE = ANALYSIS_DIR / "business_insights.txt"
PDF_FILE = REPORT_DIR / "Zomato_Analysis_Report.pdf"

# Standard names used by the remaining modules
REQUIRED_COLUMNS = [
    "restaurant_name", "online_order", "table_booking",
    "rating", "votes", "restaurant_type", "cost"
]

# Input aliases: common source headers -> standard column names
COLUMN_ALIASES = {
    "name": "restaurant_name",
    "restaurant name": "restaurant_name",
    "restaurant_name": "restaurant_name",
    "online_order": "online_order",
    "online order": "online_order",
    "book_table": "table_booking",
    "table_booking": "table_booking",
    "table booking": "table_booking",
    "rate": "rate",
    "rating": "rating",
    "votes": "votes",
    "rest_type": "restaurant_type",
    "restaurant_type": "restaurant_type",
    "restaurant type": "restaurant_type",
    "approx_cost(for two people)": "cost",
    "approx_cost(for_two_people)": "cost",   # underscore variant in some CSVs
    "approx cost": "cost",
    "cost": "cost",
    # table_booking alias (underscore form from raw CSV)
    "book_table": "table_booking",
    # restaurant_type alias
    "rest_type": "restaurant_type",
}
