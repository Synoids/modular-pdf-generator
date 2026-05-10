"""
Simple Markdown Parser for ReportLab.
Converts basic markdown text into ReportLab Flowables without heavy dependencies.
"""
from core.components import (
    create_heading, create_paragraph, create_bullet_list,
    create_quote, create_code_block, create_spacer
)
import re

def parse_markdown(md_text, styles):
    lines = md_text.split('\n')
    flowables = []
    
    in_code_block = False
    code_content = []
    
    in_list = False
    list_items = []
    list_type = 'bullet'
    
    def _flush_list():
        nonlocal in_list, list_items
        if in_list and list_items:
            flowables.append(create_bullet_list(list_items, styles, bullet_type=list_type))
            flowables.append(create_spacer(0.3))
            list_items = []
            in_list = False
            
    for line in lines:
        stripped = line.strip()
        
        # Handle Code Blocks
        if stripped.startswith('```'):
            if in_code_block:
                flowables.append(create_code_block('\n'.join(code_content), styles))
                flowables.append(create_spacer(0.5))
                in_code_block = False
                code_content = []
            else:
                _flush_list()
                in_code_block = True
            continue
            
        if in_code_block:
            code_content.append(line)
            continue
            
        # Empty lines
        if not stripped:
            _flush_list()
            continue
            
        # Handle Headings
        if stripped.startswith('#'):
            _flush_list()
            match = re.match(r'^(#+)\s+(.*)', stripped)
            if match:
                level = min(len(match.group(1)), 3)
                text = match.group(2)
                flowables.append(create_heading(text, level, styles))
                flowables.append(create_spacer(0.2))
            continue
            
        # Handle Blockquotes
        if stripped.startswith('>'):
            _flush_list()
            text = stripped[1:].strip()
            flowables.append(create_quote(text, "Author", styles))
            flowables.append(create_spacer(0.3))
            continue
            
        # Handle Bullet Lists
        if stripped.startswith('- ') or stripped.startswith('* '):
            if not in_list or list_type != 'bullet':
                _flush_list()
                in_list = True
                list_type = 'bullet'
            item_text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', stripped[2:])
            list_items.append(item_text)
            continue
            
        # Handle Numbered Lists
        match_num = re.match(r'^(\d+)\.\s+(.*)', stripped)
        if match_num:
            if not in_list or list_type != '1':
                _flush_list()
                in_list = True
                list_type = '1'
            item_text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', match_num.group(2))
            list_items.append(item_text)
            continue
            
        # Standard Paragraph
        _flush_list()
        
        p_text = stripped
        p_text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', p_text)
        p_text = re.sub(r'\*(.*?)\*', r'<i>\1</i>', p_text)
        p_text = re.sub(r'__(.*?)__', r'<b>\1</b>', p_text)
        p_text = re.sub(r'_(.*?)_', r'<i>\1</i>', p_text)
        p_text = re.sub(r'`(.*?)`', r'<font name="Courier">\1</font>', p_text)
        
        flowables.append(create_paragraph(p_text, styles))
        flowables.append(create_spacer(0.3))
        
    _flush_list()
    return flowables
