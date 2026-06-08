from pathlib import Path
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak
)


def dataframe_to_table(df):
    """
    Convert pandas DataFrame to ReportLab Table.
    """

    data = [list(df.columns)]

    data += df.values.tolist()

    table = Table(data)

    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
                ("GRID", (0, 0), (-1, -1), 1, colors.black),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ]
        )
    )

    return table


def generate_pdf_report(
    question: str,
    sql: str,
    insight: str,
    df,
    output_path: str
):
    """
    Generate a PDF report.
    """

    Path(output_path).parent.mkdir(
        parents=True,
        exist_ok=True
    )

    doc = SimpleDocTemplate(
        output_path
    )

    styles = getSampleStyleSheet()

    content = []

    # -------------------------
    # Title
    # -------------------------

    content.append(
        Paragraph(
            "AI BI Analyst Report",
            styles["Title"]
        )
    )

    content.append(Spacer(1, 20))

    # -------------------------
    # Date
    # -------------------------

    report_date = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    content.append(
        Paragraph(
            f"<b>Generated:</b> {report_date}",
            styles["BodyText"]
        )
    )

    content.append(Spacer(1, 15))

    # -------------------------
    # Question
    # -------------------------

    content.append(
        Paragraph(
            "<b>Business Question</b>",
            styles["Heading2"]
        )
    )

    content.append(
        Paragraph(
            question,
            styles["BodyText"]
        )
    )

    content.append(Spacer(1, 10))

    # -------------------------
    # SQL
    # -------------------------

    content.append(
        Paragraph(
            "<b>Generated SQL</b>",
            styles["Heading2"]
        )
    )

    content.append(
        Paragraph(
            sql,
            styles["BodyText"]
        )
    )

    content.append(Spacer(1, 10))

    # -------------------------
    # Insight
    # -------------------------

    content.append(
        Paragraph(
            "<b>Business Insight</b>",
            styles["Heading2"]
        )
    )

    content.append(
        Paragraph(
            insight,
            styles["BodyText"]
        )
    )

    content.append(Spacer(1, 15))

    # -------------------------
    # Results
    # -------------------------

    content.append(
        Paragraph(
            "<b>Query Results</b>",
            styles["Heading2"]
        )
    )

    content.append(
        dataframe_to_table(df)
    )

    content.append(Spacer(1, 20))

    # -------------------------
    # End Page
    # -------------------------

    content.append(PageBreak())

    doc.build(content)

    return output_path