import pandas as pd
import numpy as np
from src.config import REQUIRED_COLUMNS

def clean_data(df):
    df = df.copy()
    # Remove exact duplicate records
    df = df.drop_duplicates()

    # Filter out unrated / invalid rate values ('NEW', '-', or null)
    if "rate" in df.columns:
        df = df[df["rate"].notnull()]
        df = df[~df["rate"].isin(["NEW", "-"])]
        # Clean rate: '4.1/5' -> 4.1
        df["rating"] = df["rate"].astype(str).str.split("/").str[0].str.strip().astype(float)
    elif "rating" in df.columns:
        df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
        df = df.dropna(subset=["rating"])

    # Clean cost: remove commas and convert to float
    if "cost" in df.columns:
        df["cost"] = df["cost"].astype(str).str.replace(",", "").str.strip().astype(float)

    # Convert votes to integer
    if "votes" in df.columns:
        df["votes"] = pd.to_numeric(df["votes"], errors="coerce").fillna(0).astype(int)

    # Standardize text fields
    text_cols = ["restaurant_name", "online_order", "table_booking", "restaurant_type"]
    for col in text_cols:
        if col in df.columns:
            df[col] = df[col].astype("string").str.strip().str.title()
            df[col] = df[col].fillna("Unknown")

    # Keep only the required 7 columns in exact order
    df = df[REQUIRED_COLUMNS].reset_index(drop=True)
    df = df.drop_duplicates()

    print("\n--- CLEANING SUMMARY ---")
    print("Rows after cleaning:", len(df))
    print("Missing values after cleaning:\n", df.isnull().sum())
    return df
