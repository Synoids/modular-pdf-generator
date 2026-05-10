"""
Generic JSON-Driven Template builder.
Parses a predefined JSON schema and dynamically calls components.
"""
from core.components import (
    create_title, create_heading, create_paragraph, 
    create_bullet_list, create_spacer, create_cover_page,
    create_callout, create_quote, create_divider, create_code_block
)
from core.tables import create_styled_table
from core.layout import build_document
from core.themes import get_theme_styles, PALETTES
from reportlab.platypus import PageBreak

def build_json_document(data, output_filename, theme='academic'):
    styles = get_theme_styles(theme)
    palette = PALETTES.get(theme, PALETTES['academic'])
    story = []

    # Optional Cover Page
    if 'cover' in data:
        story.extend(create_cover_page(data['cover'], styles))

    # Document Sections
    for section in data.get('sections', []):
        type_ = section.get('type')
        
        if type_ == 'title':
            story.append(create_title(section.get('content', ''), styles))
        elif type_ == 'heading':
            story.append(create_heading(section.get('content', ''), level=section.get('level', 1), styles=styles))
        elif type_ == 'paragraph':
            story.append(create_paragraph(section.get('content', ''), styles, is_bold=section.get('bold', False)))
        elif type_ == 'bullets':
            story.append(create_bullet_list(section.get('items', []), styles))
        elif type_ == 'table':
            story.append(create_styled_table(section.get('data', []), theme_palette=palette))
        elif type_ == 'callout':
            story.append(create_callout(section.get('content', ''), styles, callout_type=section.get('callout_type', 'info')))
        elif type_ == 'quote':
            story.append(create_quote(section.get('content', ''), section.get('author', ''), styles))
        elif type_ == 'code':
            story.append(create_code_block(section.get('content', ''), styles))
        elif type_ == 'divider':
            story.append(create_divider())
        elif type_ == 'pagebreak':
            story.append(PageBreak())
        elif type_ == 'spacer':
            story.append(create_spacer(section.get('height', 0.5)))
            
        story.append(create_spacer(0.3))

    header_text = data.get('header', '')
    footer_text = data.get('footer', '')

    return build_document(output_filename, story, header_text=header_text, footer_text=footer_text)
