import io
from reportlab.platypus import SimpleDocTemplate
from reportlab.lib.pagesizes import A4

def create_buffer():
    return io.BytesIO()

def create_document(buffer, title, margins=(50, 50, 50, 50)):
    left, right, top, bottom = margins
    return SimpleDocTemplate(
        buffer,
        pagesize=A4,
        leftMargin=left,
        rightMargin=right,
        topMargin=top,
        bottomMargin=bottom,
        title=title
    )

def build_pdf(doc, story, buffer):
    doc.build(story)
    pdf = buffer.getvalue()
    buffer.close()
    return pdf
