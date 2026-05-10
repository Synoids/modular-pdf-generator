"""
Reusable Component Builders (Functional Approach)
Instead of complex classes, these functions return ReportLab Flowables.
"""
from reportlab.platypus import Paragraph, Spacer, ListItem, ListFlowable, Table, TableStyle
from reportlab.lib.units import cm

def create_title(text, styles):
    return Paragraph(text, styles['Title'])

def create_heading(text, level, styles):
    if level == 1:
        return Paragraph(text, styles['Heading1'])
    elif level == 2:
        return Paragraph(text, styles['Heading2'])
    else:
        return Paragraph(text, styles['Heading3'])

def create_paragraph(text, styles, is_bold=False):
    style_key = 'NormalBold' if is_bold else 'Normal'
    return Paragraph(text, styles[style_key])

def create_bullet_list(items, styles, bullet_type='bullet'):
    list_items = [ListItem(Paragraph(str(item), styles['Normal'])) for item in items]
    return ListFlowable(list_items, bulletType=bullet_type, leftIndent=15)

def create_spacer(height_cm=0.5):
    return Spacer(1, height_cm * cm)

def create_table(data, col_widths=None):
    """
    Basic functional table builder. Data is a list of lists.
    The first row is considered the header.
    """
    table = Table(data, colWidths=col_widths)
    t_style = [
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('GRID', (0, 0), (-1, -1), 0.5, '#CCCCCC'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'), # Header bold
        ('BACKGROUND', (0, 0), (-1, 0), '#EEEEEE'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
    ]
    table.setStyle(TableStyle(t_style))
    return table
