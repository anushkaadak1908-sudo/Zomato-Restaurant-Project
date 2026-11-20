# ============================================================
# data_loader.py
# Step 1: Load the raw CSV and standardize column names
# ============================================================

import pandas as pd
from src.config import RAW_FILE, COLUMN_ALIASES


def load_data() -> pd.DataFrame:
    """
    Load Zomato.csv from data/raw/ and rename columns to standard names.

    The raw file may have various column names like:
      'name', 'book_table', 'rest_type', 'approx_cost(for two people)', etc.
    These are all mapped to clean names via COLUMN_ALIASES in config.py.

    Returns
    -------
    pd.DataFrame
        Dataframe with standardized column names
    """

    if not RAW_FILE.exists():
        raise FileNotFoundError(
            f"Raw CSV not found: {RAW_FILE}\n"
            "Please add Zomato.csv to the data/raw/ folder."
        )

    df = pd.read_csv(RAW_FILE, encoding="utf-8-sig")

    # Build a rename mapping for every column in the file
    rename_map = {}
    for col in df.columns:
        # Try multiple normalization styles to match COLUMN_ALIASES keys
        candidates = [
            col.strip(),                                       # original
            col.strip().lower(),                               # lowercase
            col.strip().lower().replace("_", " "),             # underscores -> spaces
            col.strip().lower().replace(" ", "_"),             # spaces -> underscores
        ]
        matched = None
        for candidate in candidates:
            if candidate in COLUMN_ALIASES:
                matched = COLUMN_ALIASES[candidate]
                break
        if matched:
            rename_map[col] = matched
        else:
            # Fallback: just lowercase + replace spaces with underscores
            rename_map[col] = col.strip().lower().replace(" ", "_")

    df = df.rename(columns=rename_map)

    # Print a quick overview so the user can see what was loaded
    print("\n--- DATA OVERVIEW ---")
    print("Shape:", df.shape)
    print("\nColumns:", df.columns.tolist())
    print("\nData types:\n", df.dtypes.to_string())
    print("\nFirst 5 rows:\n", df.head().to_string())
    print("\nMissing values:\n", df.isnull().sum().to_string())
    print("\nDuplicate rows:", df.duplicated().sum())

    return df
