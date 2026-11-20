# ============================================================
# main.py  —  Zomato Restaurant Analysis Pipeline
# Run this file to execute the full project end-to-end:
#   python main.py
# ============================================================

from src.data_loader import load_data
from src.data_cleaning import clean_data
from src.data_transformation import transform_data
from src.analysis import analyze_data
from src.visualization import create_visualizations
from src.report import generate_pdf_report
from src.config import CLEAN_FILE, PROCESSED_FILE


def main():
    print("=" * 55)
    print("  ZOMATO RESTAURANT ANALYSIS — Starting Pipeline")
    print("=" * 55)

    # -------------------------------------------------
    # Step 1: Load raw data from data/raw/Zomato.csv
    # -------------------------------------------------
    print("\n[1/6] Loading raw data...")
    df_raw = load_data()

    # -------------------------------------------------
    # Step 2: Clean the data
    #   - Remove duplicates
    #   - Fix data types (rating, cost)
    #   - Drop invalid rows
    #   - Rename columns for clarity
    # -------------------------------------------------
    print("\n[2/6] Cleaning data...")
    df_clean = clean_data(df_raw)

    # -------------------------------------------------
    # Step 3: Add derived columns
    #   - rating_tier, cost_tier
    #   - has_online_order, has_table_booking
    # -------------------------------------------------
    print("\n[3/6] Transforming data...")
    df = transform_data(df_clean)

    # -------------------------------------------------
    # Step 4: Compute business insights & save to file
    # -------------------------------------------------
    print("\n[4/6] Running analysis...")
    summaries = analyze_data(df)

    # -------------------------------------------------
    # Step 5: Generate and save all 11 charts
    # -------------------------------------------------
    print("\n[5/6] Creating charts...")
    create_visualizations(df, summaries)

    # -------------------------------------------------
    # Step 6: Save processed datasets + PDF report
    # -------------------------------------------------
    print("\n[6/6] Saving outputs...")

    # Save cleaned/processed CSV files
    PROCESSED_FILE.parent.mkdir(parents=True, exist_ok=True)
    CLEAN_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_FILE, index=False)
    df.to_csv(CLEAN_FILE, index=False)
    print(f"   Processed CSV saved to: {PROCESSED_FILE}")
    print(f"   Cleaned CSV  saved to:  {CLEAN_FILE}")

    # Generate PDF report
    generate_pdf_report(df, summaries)

    # -------------------------------------------------
    # Done!
    # -------------------------------------------------
    print("\n" + "=" * 55)
    print("  PROJECT COMPLETED SUCCESSFULLY!")
    print("=" * 55)
    print(f"\n  Outputs:")
    print(f"    Charts    -> visualization/  &  outputs/graphs/")
    print(f"    Insights  -> outputs/analysis/business_insights.txt")
    print(f"    CSV       -> data/processed/Zomato_cleaned.csv")
    print(f"    PDF       -> reports/Zomato_Analysis_Report.pdf")
    print()


if __name__ == "__main__":
    main()
