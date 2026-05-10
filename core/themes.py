"""
Centralized Theme and Styling Management
Provides functional access to ParagraphStyles based on themes.
"""
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

_BASE_STYLES = getSampleStyleSheet()

# Predefined Color Palettes
PALETTES = {
    'academic': {
        'primary': colors.HexColor("#000000"),
        'secondary': colors.HexColor("#333333"),
        'text': colors.HexColor("#000000"),
        'background': colors.HexColor("#FFFFFF"),
    },
    'corporate': {
        'primary': colors.HexColor("#1A237E"),
        'secondary': colors.HexColor("#3F51B5"),
        'text': colors.HexColor("#212121"),
        'background': colors.HexColor("#F5F5F5"),
    },
    'minimalist': {
        'primary': colors.HexColor("#2C3E50"),
        'secondary': colors.HexColor("#7F8C8D"),
        'text': colors.HexColor("#34495E"),
        'background': colors.HexColor("#FFFFFF"),
    }
}

def get_theme_styles(theme_name='academic'):
    """
    Returns a dictionary of ParagraphStyle objects for the requested theme.
    Functional approach to styling.
    """
    palette = PALETTES.get(theme_name, PALETTES['academic'])
    
    styles = {}
    
    styles['Title'] = ParagraphStyle(
        'ThemeTitle',
        parent=_BASE_STYLES['Heading1'],
        fontSize=18,
        textColor=palette['primary'],
        alignment=1, # Center
        spaceAfter=20,
        fontName='Helvetica-Bold',
        leading=24
    )
    
    styles['Heading1'] = ParagraphStyle(
        'ThemeHeading1',
        parent=_BASE_STYLES['Heading1'],
        fontSize=16,
        textColor=palette['primary'],
        spaceBefore=15,
        spaceAfter=12,
        fontName='Helvetica-Bold'
    )
    
    styles['Heading2'] = ParagraphStyle(
        'ThemeHeading2',
        parent=_BASE_STYLES['Heading2'],
        fontSize=14,
        textColor=palette['primary'],
        spaceBefore=12,
        spaceAfter=8,
        fontName='Helvetica-Bold'
    )
    
    styles['Heading3'] = ParagraphStyle(
        'ThemeHeading3',
        parent=_BASE_STYLES['Heading3'],
        fontSize=12,
        textColor=palette['secondary'],
        spaceBefore=10,
        spaceAfter=6,
        fontName='Helvetica-Bold'
    )

    styles['Normal'] = ParagraphStyle(
        'ThemeNormal',
        parent=_BASE_STYLES['Normal'],
        fontSize=11,
        leading=16,
        alignment=4, # Justify
        textColor=palette['text'],
        fontName='Helvetica',
        spaceAfter=8
    )
    
    styles['NormalBold'] = ParagraphStyle(
        'ThemeNormalBold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold'
    )

    return styles
