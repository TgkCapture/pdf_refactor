from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER

styles = getSampleStyleSheet()

def title_style():
    return ParagraphStyle(
        "Title",
        parent=styles["Heading1"],
        fontSize=24,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#2563eb"),
        fontName="Helvetica-Bold",
        spaceAfter=30
    )

def heading_style():
    return ParagraphStyle(
        "Heading",
        parent=styles["Heading2"],
        fontSize=16,
        fontName="Helvetica-Bold",
        textColor=colors.HexColor("#1e293b"),
        spaceAfter=12
    )

def normal_style():
    return ParagraphStyle(
        "NormalText",
        parent=styles["Normal"],
        fontSize=11,
        leading=14,
        textColor=colors.HexColor("#4b5563"),
        spaceAfter=8
    )

def footer_style():
    return ParagraphStyle(
        "Footer",
        parent=styles["Normal"],
        fontSize=8,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#666666")
    )
