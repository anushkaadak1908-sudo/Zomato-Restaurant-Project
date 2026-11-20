# ============================================================
# analysis.py
# Step 4: Compute business insights from the transformed data
# ============================================================

import pandas as pd
from pathlib import Path
from src.config import ANALYSIS_DIR


def analyze_data(df: pd.DataFrame) -> dict:
    """
    Compute key summaries and business insights.

    Saves a plain-text insights file to outputs/analysis/business_insights.txt.

    Parameters
    ----------
    df : pd.DataFrame
        Transformed Zomato dataframe

    Returns
    -------
    dict
        Dictionary containing all summary DataFrames and KPI values
    """

    # Ensure output directory exists
    ANALYSIS_DIR.mkdir(parents=True, exist_ok=True)

    # ----------------------------------------------------------
    # 1. Restaurant Type Breakdown
    # ----------------------------------------------------------
    type_counts    = df["restaurant_type"].value_counts()
    type_avg_rating = df.groupby("restaurant_type")["rating"].mean().round(2).sort_values(ascending=False)
    type_avg_cost   = df.groupby("restaurant_type")["cost"].mean().round(0).sort_values(ascending=False)

    # ----------------------------------------------------------
    # 2. Top Restaurants
    # ----------------------------------------------------------
    top_voted  = df.nlargest(10, "votes")[["restaurant_name", "rating", "votes", "cost"]]
    top_rated  = (
        df[df["votes"] >= 100]
        .nlargest(10, "rating")[["restaurant_name", "rating", "votes", "cost"]]
    )

    # ----------------------------------------------------------
    # 3. Rating & Cost Tier Summaries
    # ----------------------------------------------------------
    rating_tier_counts = df["rating_tier"].value_counts()
    cost_tier_summary  = (
        df.groupby("cost_tier", observed=True)
        .agg(count=("restaurant_name", "count"), avg_rating=("rating", "mean"))
        .round(2)
    )

    # ----------------------------------------------------------
    # 4. Online Order & Table Booking Impact
    # ----------------------------------------------------------
    online_vs_rating  = df.groupby("online_order")[["rating", "cost"]].mean().round(2)
    booking_vs_rating = df.groupby("table_booking")[["rating", "cost"]].mean().round(2)

    # ----------------------------------------------------------
    # 5. KPI Summary (single numbers)
    # ----------------------------------------------------------
    total_restaurants = len(df)
    avg_rating        = round(df["rating"].mean(), 2)
    avg_cost          = round(df["cost"].mean(), 0)
    total_votes       = int(df["votes"].sum())
    online_pct        = round(df["has_online_order"].mean() * 100, 1)
    booking_pct       = round(df["has_table_booking"].mean() * 100, 1)

    kpis = {
        "Total Restaurants"       : total_restaurants,
        "Average Rating"          : avg_rating,
        "Average Cost (for 2)"    : f"₹{int(avg_cost)}",
        "Total Votes"             : f"{total_votes:,}",
        "Online Ordering (%)"     : f"{online_pct}%",
        "Table Booking (%)"       : f"{booking_pct}%",
    }

    # ----------------------------------------------------------
    # 6. Bundle everything into a dictionary
    # ----------------------------------------------------------
    summaries = {
        "type_counts"       : type_counts,
        "type_avg_rating"   : type_avg_rating,
        "type_avg_cost"     : type_avg_cost,
        "top_voted"         : top_voted,
        "top_rated"         : top_rated,
        "rating_tier_counts": rating_tier_counts,
        "cost_tier_summary" : cost_tier_summary,
        "online_vs_rating"  : online_vs_rating,
        "booking_vs_rating" : booking_vs_rating,
        "kpis"              : kpis,
    }

    # ----------------------------------------------------------
    # 7. Write insights to a text file
    # ----------------------------------------------------------
    _write_insights(summaries, ANALYSIS_DIR / "business_insights.txt")

    print(f"   Analysis complete. Insights saved to: {ANALYSIS_DIR / 'business_insights.txt'}")
    return summaries


# ---------------------------------------------------------------
# Helper: write a human-readable insights text file
# ---------------------------------------------------------------
def _write_insights(summaries: dict, path: Path) -> None:
    lines = []

    def section(title):
        lines.append("\n" + "=" * 60)
        lines.append(f"  {title}")
        lines.append("=" * 60)

    lines.append("ZOMATO RESTAURANT ANALYSIS — BUSINESS INSIGHTS")
    lines.append("=" * 60)

    # KPIs
    section("KEY PERFORMANCE INDICATORS")
    for k, v in summaries["kpis"].items():
        lines.append(f"  {k:<30}: {v}")

    # Restaurant types
    section("RESTAURANT TYPE DISTRIBUTION")
    lines.append(summaries["type_counts"].to_string())

    section("AVERAGE RATING BY RESTAURANT TYPE")
    lines.append(summaries["type_avg_rating"].to_string())

    section("AVERAGE COST BY RESTAURANT TYPE")
    lines.append(summaries["type_avg_cost"].to_string())

    # Top restaurants
    section("TOP 10 RESTAURANTS BY VOTES")
    lines.append(summaries["top_voted"].to_string(index=False))

    section("TOP 10 HIGHEST-RATED RESTAURANTS (min 100 votes)")
    lines.append(summaries["top_rated"].to_string(index=False))

    # Tiers
    section("RATING TIER DISTRIBUTION")
    lines.append(summaries["rating_tier_counts"].to_string())

    section("COST TIER SUMMARY")
    lines.append(summaries["cost_tier_summary"].to_string())

    # Behavioural
    section("IMPACT OF ONLINE ORDERING (avg rating & cost)")
    lines.append(summaries["online_vs_rating"].to_string())

    section("IMPACT OF TABLE BOOKING (avg rating & cost)")
    lines.append(summaries["booking_vs_rating"].to_string())

    # Business recommendations
    section("BUSINESS RECOMMENDATIONS")
    lines += [
        "  1. Encourage more restaurants to enable online ordering —",
        "     online restaurants tend to have higher ratings.",
        "  2. Table-booking restaurants show premium pricing and higher",
        "     ratings; promote this feature to quality restaurants.",
        "  3. Focus marketing on 'Quick Bites' and 'Casual Dining' as",
        "     they are the most popular restaurant types.",
        "  4. Restaurants rated below 3.5 need quality improvement programs.",
        "  5. Mid-Range (₹400–₹800) segment has the most restaurants —",
        "     a high-competition zone worth watching.",
    ]

    path.write_text("\n".join(lines), encoding="utf-8")
