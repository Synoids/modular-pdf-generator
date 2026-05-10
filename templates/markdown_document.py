"""
Markdown Document Template builder.
"""
from core.markdown import parse_markdown
from core.layout import build_document
from core.themes import get_theme_styles

def build_markdown_document(md_text, output_filename, theme='academic'):
    styles = get_theme_styles(theme)
    story = parse_markdown(md_text, styles)
    
    header_text = "Markdown Document"
    footer_text = ""
    
    return build_document(output_filename, story, header_text=header_text, footer_text=footer_text)
