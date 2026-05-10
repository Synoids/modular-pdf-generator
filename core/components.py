"""
Reusable Component Builders (Functional Approach)
Instead of complex classes, these functions return ReportLab Flowables.
"""
from reportlab.platypus import Paragraph, Spacer, ListItem, ListFlowable, Table, TableStyle, PageBreak
from reportlab.lib.units import cm
from reportlab.lib import colors
from core.assets import load_image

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
    For more advanced tables, see core.tables.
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

def create_cover_page(data, styles):
    """
    Creates a standardized cover page.
    Requires data dict with: title, subtitle, company, year.
    Returns a list of flowables ending with a PageBreak.
    """
    flowables = []
    flowables.append(create_spacer(8))
    flowables.append(create_title(data.get('title', 'Document Title'), styles))
    flowables.append(create_spacer(1))
    flowables.append(create_heading(data.get('subtitle', ''), level=2, styles=styles))
    flowables.append(create_spacer(10))
    flowables.append(create_paragraph(data.get('company', ''), styles, is_bold=True))
    flowables.append(create_paragraph(str(data.get('year', '')), styles))
    flowables.append(PageBreak())
    return flowables

def create_callout(text, styles, callout_type='info'):
    """
    Creates a highlighted callout box (rendered as a 1x1 table with background).
    """
    bg_color = colors.HexColor("#E3F2FD") if callout_type == 'info' else colors.HexColor("#FFF3E0")
    border_color = colors.HexColor("#2196F3") if callout_type == 'info' else colors.HexColor("#FF9800")
    
    p = Paragraph(text, styles['Normal'])
    table = Table([[p]])
    t_style = [
        ('BACKGROUND', (0, 0), (-1, -1), bg_color),
        ('BOX', (0, 0), (-1, -1), 1, border_color),
        ('LEFTPADDING', (0, 0), (-1, -1), 15),
        ('RIGHTPADDING', (0, 0), (-1, -1), 15),
        ('TOPPADDING', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
    ]
    table.setStyle(TableStyle(t_style))
    return table

def create_quote(text, author, styles):
    """
    Creates a blockquote style paragraph.
    """
    quote_text = f"<i>\"{text}\"</i><br/><b>- {author}</b>"
    p = Paragraph(quote_text, styles['Normal'])
    table = Table([['', p]], colWidths=[0.2*cm, None])
    t_style = [
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor("#B0BEC5")),
        ('LEFTPADDING', (1, 0), (1, -1), 10),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
    ]
    table.setStyle(TableStyle(t_style))
    return table

def create_divider():
    """
    Creates a simple horizontal line divider.
    """
    table = Table([['']], colWidths=['100%'])
    t_style = [
        ('LINEBELOW', (0, 0), (-1, -1), 0.5, colors.HexColor("#E0E0E0")),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
    ]
    table.setStyle(TableStyle(t_style))
    return table

def create_code_block(code_text, styles):
    """
    Creates a code block with monospace font and gray background.
    """
    formatted_code = code_text.replace('\n', '<br/>').replace(' ', '&nbsp;')
    p = Paragraph(f"<font name='Courier'>{formatted_code}</font>", styles['Normal'])
    table = Table([[p]])
    t_style = [
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#F5F5F5")),
        ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor("#E0E0E0")),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('RIGHTPADDING', (0, 0), (-1, -1), 10),
        ('TOPPADDING', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
    ]
    table.setStyle(TableStyle(t_style))
    return table
