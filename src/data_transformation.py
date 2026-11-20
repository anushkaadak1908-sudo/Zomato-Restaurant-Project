# ============================================================
# data_transformation.py
# Step 3: Add helpful new columns to the cleaned dataset
# ============================================================

import pandas as pd


def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Add derived (calculated) columns to make analysis easier.

    New columns added:
    - rating_tier   : Label like "Good", "Very Good", etc.
    - cost_tier     : Label like "Budget", "Mid-Range", etc.
    - has_online_order  : 1 if restaurant accepts online orders, else 0
    - has_table_booking : 1 if restaurant allows table booking, else 0

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned Zomato dataframe (output of clean_data)

    Returns
    -------
    pd.DataFrame
        Dataframe with extra columns added
    """

    df = df.copy()  # never modify the original dataframe

    # ----------------------------------------------------------
    # 1. Rating Tier
    #    Group restaurants by their rating score
    # ----------------------------------------------------------
    df["rating_tier"] = pd.cut(
        df["rating"],
        bins=[0, 3.4, 3.9, 4.4, 5.0],
        labels=["Average", "Good", "Very Good", "Exceptional"],
        include_lowest=True
    )

    # ----------------------------------------------------------
    # 2. Cost Tier
    #    Group restaurants by cost for two people (in rupees)
    # ----------------------------------------------------------
    df["cost_tier"] = pd.cut(
        df["cost"],
        bins=[0, 400, 800, 1500, 999_999],
        labels=["Budget", "Mid-Range", "Premium", "Luxury"],
        include_lowest=True
    )

    # ----------------------------------------------------------
    # 3. Binary flags for online ordering and table booking
    #    1 = Yes, 0 = No
    # ----------------------------------------------------------
    df["has_online_order"] = (df["online_order"] == "Yes").astype(int)
    df["has_table_booking"] = (df["table_booking"] == "Yes").astype(int)

    print(f"   Transformation complete. Shape: {df.shape}")
    print(f"   Rating tiers:\n{df['rating_tier'].value_counts().to_string()}")
    print(f"\n   Cost tiers:\n{df['cost_tier'].value_counts().to_string()}")

    return df
