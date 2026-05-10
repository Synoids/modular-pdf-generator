"""
Invoice Document Template builder.
A lightweight preset for rendering invoices.
"""
from core.components import create_title, create_heading, create_paragraph, create_spacer, create_divider
from core.tables import create_styled_table
from core.layout import build_document
from core.themes import get_theme_styles, PALETTES
from reportlab.platypus import Table, TableStyle
from reportlab.lib import colors

def build_invoice_document(data, output_filename, theme='minimalist'):
    styles = get_theme_styles(theme)
    palette = PALETTES.get(theme, PALETTES['minimalist'])
    story = []

    # Header section
    story.append(create_title("INVOICE", styles))
    story.append(create_spacer(1))

    # Info table (To, From, Details)
    to_info = data.get('bill_to', '')
    from_info = data.get('from', '')
    details = f"Invoice #: {data.get('invoice_number', '')}\nDate: {data.get('date', '')}\nDue Date: {data.get('due_date', '')}"
    
    info_data = [
        [create_paragraph(f"<b>From:</b><br/>{from_info.replace(chr(10), '<br/>')}", styles),
         create_paragraph(f"<b>Bill To:</b><br/>{to_info.replace(chr(10), '<br/>')}", styles),
         create_paragraph(details.replace('\n', '<br/>'), styles)]
    ]
    
    info_table = Table(info_data, colWidths=['35%', '35%', '30%'])
    info_table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    
    story.append(info_table)
    story.append(create_spacer(1))
    story.append(create_divider())
    story.append(create_spacer(0.5))

    # Items Table
    items_data = [["Item Description", "Qty", "Unit Price", "Total"]]
    for item in data.get('items', []):
        items_data.append([
            item.get('description', ''),
            str(item.get('qty', 0)),
            item.get('price', ''),
            item.get('total', '')
        ])
    
    # Summary rows (Subtotal, Tax, Total)
    # We append them to the table but style them differently, or just use a separate table aligned to the right.
    items_table = create_styled_table(items_data, theme_palette=palette)
    story.append(items_table)
    story.append(create_spacer(0.5))
    
    summary_data = [
        ["Subtotal:", data.get('subtotal', '')],
        ["Tax:", data.get('tax', '')],
        ["Total:", data.get('total', '')]
    ]
    
    # We create a simple right-aligned table for summary
    summary_table = Table(summary_data, colWidths=[None, '20%'], hAlign='RIGHT')
    summary_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (0, -1), 'RIGHT'),
        ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
        ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
    ]))
    
    story.append(summary_table)
    story.append(create_spacer(1))
    
    # Notes
    if 'notes' in data:
        story.append(create_heading("Notes / Terms", level=3, styles=styles))
        story.append(create_paragraph(data['notes'], styles))

    return build_document(output_filename, story, header_text="", footer_text="Thank you for your business.")
