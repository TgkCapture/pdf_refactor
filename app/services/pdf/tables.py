from reportlab.platypus import Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.units import inch

def welfare_fee_table():
    data = [
        ["Service", "Amount", "Period"],
        ["Monthly Contribution", "K1,000", "per month"],
        ["Funeral Support", "K50,000", "per incident"],
        ["Wedding Support", "K80,000", "per wedding"],
        ["Sickness Support", "K15,000", "per admission"],
        ["Member Death Support", "K80,000", "per member"],
    ]

    table = Table(data, colWidths=[2.5*inch, 1.5*inch, 1.5*inch])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2563eb")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
        ("GRID", (0, 0), (-1, -1), 1, colors.HexColor("#cbd5e1")),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ]))
    return table
