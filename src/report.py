# ============================================================
# report.py
# Step 6: Generate a PDF report using ReportLab
# ============================================================

import pandas as pd
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, Image, HRFlowable,
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT

from src.config import REPORT_DIR, GRAPH_DIR


def generate_pdf_report(df: pd.DataFrame, summaries: dict) -> None:
    """
    Build and save the PDF analysis report.

    Parameters
    ----------
    df        : Transformed Zomato dataframe
    summaries : dict returned by analyze_data()
    """

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = REPORT_DIR / "Zomato_Analysis_Report.pdf"

    # ----------------------------------------------------------
    # Styles
    # ----------------------------------------------------------
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "Title", parent=styles["Title"],
        fontSize=24, spaceAfter=10, alignment=TA_CENTER,
        textColor=colors.HexColor("#E23744"),   # Zomato red
    )
    subtitle_style = ParagraphStyle(
        "Subtitle", parent=styles["Normal"],
        fontSize=12, spaceAfter=20, alignment=TA_CENTER,
        textColor=colors.grey,
    )
    section_style = ParagraphStyle(
        "Section", parent=styles["Heading2"],
        fontSize=14, spaceBefore=16, spaceAfter=8,
        textColor=colors.HexColor("#333333"),
    )
    body_style = ParagraphStyle(
        "Body", parent=styles["Normal"],
        fontSize=10, spaceAfter=6, leading=14,
    )

    # ----------------------------------------------------------
    # Story (list of flowables to render)
    # ----------------------------------------------------------
    story = []
    kpis  = summaries["kpis"]

    # ---- Cover Page ----
    story.append(Spacer(1, 2 * cm))
    story.append(Paragraph("🍽 Zomato Restaurant Analysis", title_style))
    story.append(Paragraph("Automated Business Intelligence Report", subtitle_style))
    story.append(HRFlowable(width="100%", color=colors.HexColor("#E23744"), thickness=2))
    story.append(Spacer(1, 0.5 * cm))

    # KPI Table
    story.append(Paragraph("Key Performance Indicators", section_style))
    kpi_data = [["Metric", "Value"]] + [[k, str(v)] for k, v in kpis.items()]
    kpi_table = Table(kpi_data, colWidths=[10 * cm, 6 * cm])
    kpi_table.setStyle(TableStyle([
        ("BACKGROUND",   (0, 0), (-1, 0), colors.HexColor("#E23744")),
        ("TEXTCOLOR",    (0, 0), (-1, 0), colors.white),
        ("FONTNAME",     (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE",     (0, 0), (-1, 0), 11),
        ("ALIGN",        (0, 0), (-1, -1), "LEFT"),
        ("FONTNAME",     (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE",     (0, 1), (-1, -1), 10),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#FFF5F5")]),
        ("GRID",         (0, 0), (-1, -1), 0.5, colors.grey),
        ("LEFTPADDING",  (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING",   (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING",(0, 0), (-1, -1), 6),
    ]))
    story.append(kpi_table)

    # ---- Key Findings ----
    story.append(PageBreak())
    story.append(Paragraph("Key Business Findings", section_style))
    story.append(HRFlowable(width="100%", color=colors.HexColor("#E23744"), thickness=1))
    story.append(Spacer(1, 0.3 * cm))

    findings = [
        ("Most Common Restaurant Type",
         str(summaries["type_counts"].idxmax()) +
         f" ({summaries['type_counts'].iloc[0]} restaurants)"),
        ("Highest Rated Restaurant Type",
         str(summaries["type_avg_rating"].idxmax()) +
         f" (avg {summaries['type_avg_rating'].iloc[0]:.2f})"),
        ("Most Expensive Restaurant Type",
         str(summaries["type_avg_cost"].idxmax()) +
         f" (avg ₹{summaries['type_avg_cost'].iloc[0]:.0f})"),
        ("Most Restaurants in Rating Tier",
         str(summaries["rating_tier_counts"].idxmax())),
        ("Online Ordering Penetration",
         kpis["Online Ordering (%)"]),
        ("Table Booking Penetration",
         kpis["Table Booking (%)"]),
    ]

    for label, value in findings:
        story.append(Paragraph(f"<b>{label}:</b> {value}", body_style))

    # Recommendations
    story.append(Spacer(1, 0.5 * cm))
    story.append(Paragraph("Recommendations", section_style))
    recs = [
        "1. Encourage more restaurants to adopt online ordering — higher ratings observed.",
        "2. Promote table booking to quality restaurants — correlated with premium pricing.",
        "3. Focus marketing efforts on Quick Bites and Casual Dining segments.",
        "4. Launch quality improvement programmes for restaurants rated below 3.5.",
        "5. Mid-Range (₹400–₹800) is the most competitive segment — monitor carefully.",
    ]
    for rec in recs:
        story.append(Paragraph(rec, body_style))

    # ---- Visual Analysis ----
    story.append(PageBreak())
    story.append(Paragraph("Visual Analysis", section_style))
    story.append(HRFlowable(width="100%", color=colors.HexColor("#E23744"), thickness=1))
    story.append(Spacer(1, 0.3 * cm))

    # Chart metadata: (filename, caption)
    charts = [
        ("average_rating.png",                "1. Rating Distribution"),
        ("Correlation_Heatmap.png",            "2. Correlation Heatmap"),
        ("Cost_Distribution.png",              "3. Cost Distribution"),
        ("Cost_vs_Rating.png",                 "4. Cost vs Rating"),
        ("Online_ordering_Distribution.png",   "5. Online Ordering Distribution"),
        ("Ordering_vs_Rating.png",             "6. Online Ordering vs Rating"),
        ("restaurant_Distribution.png",        "7. Restaurant Distribution by Rating Tier"),
        ("restaurant_type_count.png",          "8. Top 10 Restaurant Types"),
        ("Restaurants_by_Votes.png",           "9. Top 10 Restaurants by Votes"),
        ("Table_Booking_Distribution.png",     "10. Table Booking Distribution"),
        ("TableBooking_vs_Rating.png",         "11. Table Booking vs Rating"),
    ]

    for filename, caption in charts:
        img_path = GRAPH_DIR / filename
        if img_path.exists():
            story.append(Paragraph(f"<b>{caption}</b>", body_style))
            story.append(Image(str(img_path), width=15 * cm, height=9 * cm))
            story.append(Spacer(1, 0.4 * cm))
        else:
            story.append(Paragraph(f"[Chart not found: {filename}]", body_style))

    # ---- Executive Summary (last page) ----
    story.append(PageBreak())
    story.append(Paragraph("Executive Summary", section_style))
    story.append(HRFlowable(width="100%", color=colors.HexColor("#E23744"), thickness=1))
    story.append(Spacer(1, 0.3 * cm))

    exec_text = (
        f"This report analysed <b>{kpis['Total Restaurants']}</b> restaurants from the Zomato dataset. "
        f"The average restaurant rating is <b>{kpis['Average Rating']}</b> and the average cost for two people "
        f"is <b>{kpis['Average Cost (for 2)']}</b>. A total of <b>{kpis['Total Votes']}</b> votes were cast, "
        f"reflecting strong customer engagement. <b>{kpis['Online Ordering (%)']}</b> of restaurants accept "
        f"online orders, and <b>{kpis['Table Booking (%)']}</b> offer table booking. "
        "The analysis reveals that online ordering and table booking are both positively correlated with "
        "higher customer ratings. Quick Bites and Casual Dining dominate the market by count, while "
        "Fine Dining restaurants command premium prices and higher ratings. "
        "Restaurants in the 'Very Good' rating tier (3.9–4.4) form the largest segment, suggesting that "
        "most restaurants deliver a satisfactory experience, with room for improvement at the lower end."
    )
    story.append(Paragraph(exec_text, body_style))

    # ----------------------------------------------------------
    # Build the PDF
    # ----------------------------------------------------------
    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        rightMargin=2 * cm,
        leftMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm,
    )
    doc.build(story)
    print(f"   PDF report saved to: {output_path}")
