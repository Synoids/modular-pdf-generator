"""
Guide Document Template builder.
Expects a data dictionary describing the guide sections.
"""
from core.components import create_title, create_heading, create_paragraph, create_bullet_list, create_spacer
from core.layout import build_document
from core.themes import get_theme_styles

def build_guide_document(data, output_filename, theme='academic'):
    """
    Builds a guide document based on the provided data and theme.
    """
    styles = get_theme_styles(theme)
    story = []

    # Title Section
    if 'document_title' in data:
        story.append(create_title(data['document_title'], styles))
    if 'document_subtitle' in data:
        story.append(create_title(data['document_subtitle'], styles))
    story.append(create_spacer(0.5))

    # Intro
    if 'intro' in data:
        story.append(create_paragraph(data['intro'], styles))
        story.append(create_spacer(0.5))

    # Sections
    if 'sections' in data:
        for section in data['sections']:
            if 'title' in section:
                story.append(create_heading(section['title'], level=2, styles=styles))
            if section.get('subtitle'):
                story.append(create_paragraph(section['subtitle'], styles))
            if 'bullets' in section and section['bullets']:
                story.append(create_bullet_list(section['bullets'], styles))
            
            # Subsections
            if 'subsections' in section:
                for sub in section['subsections']:
                    if 'title' in sub:
                        story.append(create_heading(sub['title'], level=3, styles=styles))
                    if 'content' in sub:
                        paragraphs = sub['content'].split('<br/>')
                        for p in paragraphs:
                            story.append(create_paragraph(p, styles))
            
            story.append(create_spacer(0.5))

    header = data.get('header_text', 'Guide Document')
    footer = data.get('footer_text', '')

    return build_document(output_filename, story, header_text=header, footer_text=footer)
