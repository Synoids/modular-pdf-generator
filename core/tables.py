"""
Functional table builders with theme support.
"""
from reportlab.platypus import Table, TableStyle
from reportlab.lib import colors

def create_styled_table(data, col_widths=None, theme_palette=None):
    """
    Creates a nicely formatted table using the theme's color palette with zebra striping.
    """
    if not data:
        return None
        
    primary_color = theme_palette.get('primary', colors.HexColor("#000000")) if theme_palette else colors.HexColor("#1A237E")
    bg_color = theme_palette.get('background', colors.HexColor("#FFFFFF")) if theme_palette else colors.white
    alt_bg_color = theme_palette.get('table_alt', colors.HexColor("#F5F5F5")) if theme_palette else colors.whitesmoke
    
    table = Table(data, colWidths=col_widths)
    
    style_cmds = [
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        # Header styling
        ('BACKGROUND', (0, 0), (-1, 0), primary_color),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
        ('TOPPADDING', (0, 0), (-1, 0), 10),
    ]
    
    # Zebra striping for data rows
    for i in range(1, len(data)):
        if i % 2 == 0:
            style_cmds.append(('BACKGROUND', (0, i), (-1, i), alt_bg_color))
        else:
            style_cmds.append(('BACKGROUND', (0, i), (-1, i), bg_color))
            
        style_cmds.append(('BOTTOMPADDING', (0, i), (-1, i), 8))
        style_cmds.append(('TOPPADDING', (0, i), (-1, i), 8))
        
    style_cmds.append(('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#CCCCCC")))
    
    table.setStyle(TableStyle(style_cmds))
    return table
