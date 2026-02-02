from datetime import datetime
from flask import current_app
from reportlab.platypus import Paragraph, Spacer, PageBreak

from .base import create_buffer, create_document, build_pdf
from .styles import title_style, heading_style, normal_style, footer_style
from .tables import welfare_fee_table

def generate():
    buffer = create_buffer()
    doc = create_document(buffer, "Mzugoss Welfare Rules")

    story = []

    story.append(Paragraph("Mzugoss Welfare Rules & Guidelines", title_style()))
    story.append(Paragraph(
        f"Last Updated: {datetime.now().strftime('%Y-%m-%d')}",
        normal_style()
    ))
    story.append(Spacer(1, 20))

    story.append(Paragraph("Quick Summary", heading_style()))
    story.append(welfare_fee_table())
    story.append(PageBreak())

    story.append(Paragraph(
        "Confidential – For Mzugoss Members Only",
        footer_style()
    ))

    return build_pdf(doc, story, buffer)
