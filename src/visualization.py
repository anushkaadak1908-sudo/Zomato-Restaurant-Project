# ============================================================
# visualization.py
# Step 5: Create and save all 11 charts
# ============================================================

import matplotlib
matplotlib.use("Agg")          # non-interactive backend (safe for scripts)

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from pathlib import Path
from src.config import GRAPH_DIR, OUTPUT_GRAPH_DIR


# Global style settings — apply once
sns.set_theme(style="whitegrid", palette="Set2")
plt.rcParams.update({"figure.dpi": 150, "figure.figsize": (10, 6)})


def _save(fig: plt.Figure, filename: str) -> None:
    """Save figure to both visualization/ and outputs/graphs/ directories."""
    for directory in [GRAPH_DIR, OUTPUT_GRAPH_DIR]:
        directory.mkdir(parents=True, exist_ok=True)
        fig.savefig(directory / filename, bbox_inches="tight")
    plt.close(fig)
    print(f"   Saved: {filename}")


def create_visualizations(df: pd.DataFrame, summaries: dict) -> None:
    """
    Generate and save all 11 charts.

    Parameters
    ----------
    df        : Transformed Zomato dataframe
    summaries : dict returned by analyze_data()
    """

    print("   Generating charts ...")

    # -----------------------------------------------------------
    # 1. Average Rating Distribution
    # -----------------------------------------------------------
    fig, ax = plt.subplots()
    sns.histplot(df["rating"], bins=20, kde=True, color="steelblue", ax=ax)
    ax.axvline(df["rating"].mean(),   color="red",    linestyle="--", label=f"Mean  {df['rating'].mean():.2f}")
    ax.axvline(df["rating"].median(), color="orange", linestyle="--", label=f"Median {df['rating'].median():.2f}")
    ax.set_title("Distribution of Restaurant Ratings")
    ax.set_xlabel("Rating")
    ax.set_ylabel("Count")
    ax.legend()
    _save(fig, "average_rating.png")

    # -----------------------------------------------------------
    # 2. Correlation Heatmap
    # -----------------------------------------------------------
    fig, ax = plt.subplots(figsize=(8, 6))
    num_cols = df[["rating", "votes", "cost", "has_online_order", "has_table_booking"]]
    sns.heatmap(num_cols.corr(), annot=True, fmt=".2f", cmap="coolwarm",
                linewidths=0.5, ax=ax)
    ax.set_title("Correlation Heatmap")
    _save(fig, "Correlation_Heatmap.png")

    # -----------------------------------------------------------
    # 3. Cost Distribution
    # -----------------------------------------------------------
    fig, ax = plt.subplots()
    sns.histplot(df["cost"], bins=30, kde=True, color="mediumpurple", ax=ax)
    ax.set_title("Distribution of Cost for Two People")
    ax.set_xlabel("Cost (₹)")
    ax.set_ylabel("Count")
    _save(fig, "Cost_Distribution.png")

    # -----------------------------------------------------------
    # 4. Cost vs Rating (scatter + regression line)
    # -----------------------------------------------------------
    fig, ax = plt.subplots()
    sns.regplot(data=df, x="cost", y="rating", scatter_kws={"alpha": 0.4},
                line_kws={"color": "red"}, ax=ax)
    ax.set_title("Cost vs Rating")
    ax.set_xlabel("Cost for Two (₹)")
    ax.set_ylabel("Rating")
    _save(fig, "Cost_vs_Rating.png")

    # -----------------------------------------------------------
    # 5. Online Ordering Distribution (Pie Chart)
    # -----------------------------------------------------------
    fig, ax = plt.subplots(figsize=(7, 7))
    counts = df["online_order"].value_counts()
    ax.pie(counts, labels=counts.index, autopct="%1.1f%%",
           colors=["#66b3ff", "#ff9999"], startangle=140)
    ax.set_title("Online Ordering Distribution")
    _save(fig, "Online_ordering_Distribution.png")

    # -----------------------------------------------------------
    # 6. Online Ordering vs Rating (Box Plot)
    # -----------------------------------------------------------
    fig, ax = plt.subplots()
    sns.boxplot(data=df, x="online_order", y="rating",
                hue="online_order", palette={"Yes": "#66b3ff", "No": "#ff9999"},
                legend=False, ax=ax)
    ax.set_title("Online Ordering vs Rating")
    ax.set_xlabel("Accepts Online Orders")
    ax.set_ylabel("Rating")
    _save(fig, "Ordering_vs_Rating.png")

    # -----------------------------------------------------------
    # 7. Restaurant Distribution by Rating Tier (Bar Chart)
    # -----------------------------------------------------------
    fig, ax = plt.subplots()
    order = ["Average", "Good", "Very Good", "Exceptional"]
    tier_counts = df["rating_tier"].value_counts().reindex(order, fill_value=0)
    colors = ["#ff6b6b", "#ffd93d", "#6bcb77", "#4d96ff"]
    tier_counts.plot(kind="bar", color=colors, edgecolor="black", ax=ax)
    ax.set_title("Restaurant Distribution by Rating Tier")
    ax.set_xlabel("Rating Tier")
    ax.set_ylabel("Number of Restaurants")
    ax.tick_params(axis="x", rotation=0)
    for bar in ax.patches:
        ax.text(bar.get_x() + bar.get_width() / 2,
                bar.get_height() + 1,
                str(int(bar.get_height())),
                ha="center", va="bottom", fontsize=10)
    _save(fig, "restaurant_Distribution.png")

    # -----------------------------------------------------------
    # 8. Restaurant Type Count (Horizontal Bar)
    # -----------------------------------------------------------
    fig, ax = plt.subplots(figsize=(10, 7))
    type_counts = summaries["type_counts"].head(10)
    sns.barplot(x=type_counts.values, y=type_counts.index,
                hue=type_counts.index, palette="Set2", legend=False, ax=ax)
    ax.set_title("Top 10 Restaurant Types")
    ax.set_xlabel("Count")
    ax.set_ylabel("Restaurant Type")
    _save(fig, "restaurant_type_count.png")

    # -----------------------------------------------------------
    # 9. Top 10 Restaurants by Votes
    # -----------------------------------------------------------
    fig, ax = plt.subplots(figsize=(12, 6))
    top_voted = summaries["top_voted"]
    sns.barplot(data=top_voted, x="votes", y="restaurant_name",
                hue="restaurant_name", palette="Blues_r", legend=False, ax=ax)
    ax.set_title("Top 10 Restaurants by Votes")
    ax.set_xlabel("Total Votes")
    ax.set_ylabel("Restaurant Name")
    _save(fig, "Restaurants_by_Votes.png")

    # -----------------------------------------------------------
    # 10. Table Booking Distribution (Pie Chart)
    # -----------------------------------------------------------
    fig, ax = plt.subplots(figsize=(7, 7))
    tb_counts = df["table_booking"].value_counts()
    ax.pie(tb_counts, labels=tb_counts.index, autopct="%1.1f%%",
           colors=["#99ff99", "#ffcc99"], startangle=90)
    ax.set_title("Table Booking Distribution")
    _save(fig, "Table_Booking_Distribution.png")

    # -----------------------------------------------------------
    # 11. Table Booking vs Rating (Box Plot)
    # -----------------------------------------------------------
    fig, ax = plt.subplots()
    sns.boxplot(data=df, x="table_booking", y="rating",
                hue="table_booking", palette={"Yes": "#99ff99", "No": "#ffcc99"},
                legend=False, ax=ax)
    ax.set_title("Table Booking vs Rating")
    ax.set_xlabel("Allows Table Booking")
    ax.set_ylabel("Rating")
    _save(fig, "TableBooking_vs_Rating.png")

    print(f"   All 11 charts saved to:\n"
          f"     {GRAPH_DIR}\n"
          f"     {OUTPUT_GRAPH_DIR}")
