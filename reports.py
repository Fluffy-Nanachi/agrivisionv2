"""
==========================================================
AgriVision AI
Reports Module
Version 2.0
==========================================================
"""

import os
import pandas as pd

from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
    PageBreak
)

from recommendations import (
    get_recommendation,
    get_short_recommendation
)

# ==========================================================
# REPORT FOLDERS
# ==========================================================

REPORT_FOLDER = "reports"
PDF_FOLDER = os.path.join(REPORT_FOLDER, "pdf")
CSV_FOLDER = os.path.join(REPORT_FOLDER, "csv")

os.makedirs(PDF_FOLDER, exist_ok=True)
os.makedirs(CSV_FOLDER, exist_ok=True)

# ==========================================================
# STYLES
# ==========================================================

styles = getSampleStyleSheet()

TITLE_STYLE = styles["Title"]
TITLE_STYLE.alignment = TA_CENTER

HEADING_STYLE = styles["Heading1"]

SUBHEADING_STYLE = styles["Heading2"]

NORMAL_STYLE = styles["BodyText"]

# ==========================================================
# HELPERS
# ==========================================================

def report_timestamp():

    return datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )


def report_date():

    return datetime.now().strftime(
        "%B %d, %Y"
    )


def report_time():

    return datetime.now().strftime(
        "%I:%M:%S %p"
    )


def create_pdf_path():

    filename = (
        "AgriVision_Report_"
        + report_timestamp()
        + ".pdf"
    )

    return os.path.join(
        PDF_FOLDER,
        filename
    )


def create_csv_path():

    filename = (
        "AgriVision_Report_"
        + report_timestamp()
        + ".csv"
    )

    return os.path.join(
        CSV_FOLDER,
        filename
    )

# ==========================================================
# SESSION SUMMARY
# ==========================================================

def summarize_results(results):

    summary = {}

    healthy = 0

    for item in results:

        disease = item["disease"]

        summary[disease] = summary.get(
            disease,
            0
        ) + 1

        if disease == "Healthy":

            healthy += 1

    total = len(results)

    if total == 0:

        health = 100

    else:

        health = round(
            (healthy / total) * 100,
            1
        )

    return {

        "total": total,

        "healthy": healthy,

        "farm_health": health,

        "disease_summary": summary

    }

# ==========================================================
# PDF REPORT
# ==========================================================

def generate_pdf_report(
    results,
    session_info
):

    pdf_path = create_pdf_path()

    doc = SimpleDocTemplate(
        pdf_path
    )

    elements = []

    summary = summarize_results(
        results
    )
    
        # ======================================================
    # TITLE
    # ======================================================

    elements.append(

        Paragraph(

            "AgriVision AI",

            TITLE_STYLE

        )

    )

    elements.append(

        Paragraph(

            "Rice Disease Detection Report",

            HEADING_STYLE

        )

    )

    elements.append(

        Spacer(1, 0.25 * inch)

    )

    # ======================================================
    # FARM INFORMATION
    # ======================================================

    farmer_table = [

        ["Farmer Name", session_info["farmer"]],

        ["Farm Location", session_info["location"]],

        ["Rice Variety", session_info["variety"]],

        ["Notes", session_info["notes"]],

        ["Date", session_info["date"]],

        ["Time", session_info["time"]]

    ]

    table = Table(

        farmer_table,

        colWidths=[2.2 * inch, 4.3 * inch]

    )

    table.setStyle(

        TableStyle([

            ("GRID",(0,0),(-1,-1),1,colors.black),

            ("BACKGROUND",(0,0),(0,-1),colors.lightgreen),

            ("FONTNAME",(0,0),(-1,-1),"Helvetica"),

            ("FONTNAME",(0,0),(0,-1),"Helvetica-Bold"),

            ("BOTTOMPADDING",(0,0),(-1,-1),8),

            ("TOPPADDING",(0,0),(-1,-1),8),

            ("VALIGN",(0,0),(-1,-1),"MIDDLE")

        ])

    )

    elements.append(table)

    elements.append(

        Spacer(1,0.30*inch)

    )

    # ======================================================
    # FARM HEALTH SUMMARY
    # ======================================================

    elements.append(

        Paragraph(

            "Farm Analysis Summary",

            HEADING_STYLE

        )

    )

    summary_table = [

        ["Farm Health",f"{summary['farm_health']}%"],

        ["Total Leaves",summary["total"]],

        ["Healthy Leaves",summary["healthy"]],

        ["Diseases Detected",

         len(summary["disease_summary"])]

    ]

    table = Table(

        summary_table,

        colWidths=[2.7*inch,2.2*inch]

    )

    table.setStyle(

        TableStyle([

            ("GRID",(0,0),(-1,-1),1,colors.black),

            ("BACKGROUND",(0,0),(0,-1),colors.beige),

            ("FONTNAME",(0,0),(0,-1),"Helvetica-Bold"),

            ("BOTTOMPADDING",(0,0),(-1,-1),8),

            ("TOPPADDING",(0,0),(-1,-1),8)

        ])

    )

    elements.append(table)

    elements.append(

        Spacer(1,0.25*inch)

    )

    # ======================================================
    # DISEASE SUMMARY
    # ======================================================

    elements.append(

        Paragraph(

            "Disease Distribution",

            HEADING_STYLE

        )

    )

    disease_rows = [

        [

            "Disease",

            "Leaves"

        ]

    ]

    for disease,count in sorted(

        summary["disease_summary"].items()

    ):

        disease_rows.append(

            [

                disease,

                str(count)

            ]

        )

    disease_table = Table(

        disease_rows,

        colWidths=[4.5*inch,1.2*inch]

    )

    disease_table.setStyle(

        TableStyle([

            ("GRID",(0,0),(-1,-1),1,colors.black),

            ("BACKGROUND",(0,0),(-1,0),colors.green),

            ("TEXTCOLOR",(0,0),(-1,0),colors.white),

            ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),

            ("ALIGN",(1,1),(-1,-1),"CENTER"),

            ("BOTTOMPADDING",(0,0),(-1,-1),8),

            ("TOPPADDING",(0,0),(-1,-1),8)

        ])

    )

    elements.append(

        disease_table

    )

    elements.append(

        Spacer(1,0.30*inch)

    )

    # ======================================================
    # GENERATED INFORMATION
    # ======================================================

    elements.append(

        Paragraph(

            "<b>Generated By:</b> AgriVision AI Version 2.0",

            NORMAL_STYLE

        )

    )

    elements.append(

        Paragraph(

            "<b>Device:</b> Raspberry Pi 4 + USB Camera",

            NORMAL_STYLE

        )

    )

    elements.append(

        Paragraph(

            "<b>Generated On:</b> "

            + report_date()

            + " "

            + report_time(),

            NORMAL_STYLE

        )

    )

    elements.append(

        PageBreak()

    )
    
        # ======================================================
    # INDIVIDUAL LEAF REPORTS
    # ======================================================

    for index, item in enumerate(results, start=1):

        elements.append(

            Paragraph(

                f"Leaf #{index}",

                HEADING_STYLE

            )

        )

        elements.append(

            Spacer(1,0.15*inch)

        )

        # ----------------------------------------
        # IMAGE
        # ----------------------------------------

        if os.path.exists(item["image_path"]):

            try:

                leaf_image = Image(

                    item["image_path"],

                    width=3.5*inch,

                    height=3.5*inch

                )

                elements.append(leaf_image)

            except:

                elements.append(

                    Paragraph(

                        "Image unavailable.",

                        NORMAL_STYLE

                    )

                )

        else:

            elements.append(

                Paragraph(

                    "Image not found.",

                    NORMAL_STYLE

                )

            )

        elements.append(

            Spacer(1,0.20*inch)

        )

        # ----------------------------------------
        # LEAF INFORMATION
        # ----------------------------------------

        info = [

            [

                "Disease",

                item["disease"]

            ],

            [

                "Crop Age",

                f"{item['crop_age_days']} Days"

            ],

            [

                "AI Indicator",

                f"{item['level']}/9"

            ],

            [

                "Confidence",

                f"{item['confidence']}%"

            ]

        ]

        info_table = Table(

            info,

            colWidths=[2.5*inch,3.0*inch]

        )

        info_table.setStyle(

            TableStyle([

                ("GRID",(0,0),(-1,-1),1,colors.black),

                ("BACKGROUND",(0,0),(0,-1),colors.lightgrey),

                ("FONTNAME",(0,0),(0,-1),"Helvetica-Bold"),

                ("BOTTOMPADDING",(0,0),(-1,-1),8),

                ("TOPPADDING",(0,0),(-1,-1),8)

            ])

        )

        elements.append(info_table)

        elements.append(

            Spacer(1,0.20*inch)

        )

        # ----------------------------------------
        # RECOMMENDATION
        # ----------------------------------------

        elements.append(

            Paragraph(

                "Recommendation",

                SUBHEADING_STYLE

            )

        )

        recommendation = get_recommendation(

            item["disease"]

        )

        recommendation = recommendation.replace(

            "\n",

            "<br/>"

        )

        elements.append(

            Paragraph(

                recommendation,

                NORMAL_STYLE

            )

        )

        elements.append(

            Spacer(1,0.20*inch)

        )

        # ----------------------------------------
        # NOTES
        # ----------------------------------------

        elements.append(

            Paragraph(

                "Inspector Notes",

                SUBHEADING_STYLE

            )

        )

        notes_table = Table(

            [

                [

                    ""

                ]

            ],

            colWidths=[6.2*inch],

            rowHeights=[1.2*inch]

        )

        notes_table.setStyle(

            TableStyle([

                ("GRID",(0,0),(-1,-1),1,colors.black)

            ])

        )

        elements.append(notes_table)

        if index != len(results):

            elements.append(

                PageBreak()

            )
                # ======================================================
    # BUILD PDF
    # ======================================================

    doc.build(elements)

    return pdf_path


# ==========================================================
# CSV REPORT
# ==========================================================

def generate_csv_report(
    results,
    session_info
):

    csv_path = create_csv_path()

    summary = summarize_results(results)

    rows = []

    for index, item in enumerate(results, start=1):

        rows.append({

            "Leaf No.": index,

            "Farmer": session_info["farmer"],

            "Location": session_info["location"],

            "Rice Variety": session_info["variety"],

            "Notes": session_info["notes"],

            "Date": session_info["date"],

            "Time": session_info["time"],

            "Disease": item["disease"],

            "Crop Age (Days)": item["crop_age_days"],

            "AI Indicator": item["level"],

            "Confidence (%)": item["confidence"],

            "Recommendation": get_short_recommendation(
                item["disease"]
            ),

            "Image File": os.path.basename(
                item["image_path"]
            ),

            "Farm Health (%)": summary["farm_health"]

        })

    df = pd.DataFrame(rows)

    df.to_csv(

        csv_path,

        index=False,

        encoding="utf-8-sig"

    )

    return csv_path


# ==========================================================
# EXPORT BOTH
# ==========================================================

def generate_all_reports(
    results,
    session_info
):

    pdf = generate_pdf_report(

        results,

        session_info

    )

    csv = generate_csv_report(

        results,

        session_info

    )

    return pdf, csv


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    sample_results = [

        {

            "image_path": "sample.jpg",

            "crop_age_days": 35,

            "disease": "Brown Spot",

            "confidence": 96.4,

            "level": 8

        }

    ]

    sample_session = {

        "farmer": "Juan Dela Cruz",

        "location": "Nueva Ecija",

        "variety": "NSIC Rc222",

        "notes": "Sample Farm",

        "date": report_date(),

        "time": report_time(),

        "health": 82.5

    }

    pdf = generate_pdf_report(

        sample_results,

        sample_session

    )

    csv = generate_csv_report(

        sample_results,

        sample_session

    )

    print()

    print("PDF Report")

    print(pdf)

    print()

    print("CSV Report")

    print(csv)