"""
Global Configuration for PDF Generator
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm

# Page Settings
PAGE_SIZE = A4
MARGIN_LEFT = 3 * cm
MARGIN_RIGHT = 2.5 * cm
MARGIN_TOP = 2.5 * cm
MARGIN_BOTTOM = 2.5 * cm

# Default Metadata
DEFAULT_AUTHOR = "Antigravity PDF System"
DEFAULT_CREATOR = "ReportLab"
