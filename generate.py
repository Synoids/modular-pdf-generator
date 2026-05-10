"""
Main CLI Entry Point for Modular PDF Generator Workspace.
"""
import sys
import json
import os
import argparse
from datetime import datetime

# Add the current directory to sys.path so we can import from core and templates
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from templates.guide_document import build_guide_document
from templates.guide_document import build_guide_document
from templates.tech_report import build_tech_report
from templates.json_document import build_json_document
from templates.markdown_document import build_markdown_document
from templates.invoice_document import build_invoice_document

def generate_filename(prefix, custom_name=None):
    if custom_name:
        if not custom_name.endswith('.pdf'):
            custom_name += '.pdf'
        return os.path.join('outputs', custom_name)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return os.path.join('outputs', f"{prefix}_{timestamp}.pdf")

def load_data(json_path):
    with open(json_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def load_config():
    config_path = 'pdfgen.config.json'
    if os.path.exists(config_path):
        with open(config_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def main():
    config = load_config()
    default_theme = config.get('default_theme', 'academic')
    out_dir = config.get('output_directory', 'outputs')
    
    parser = argparse.ArgumentParser(
        description="Modular PDF Generator Workspace",
        formatter_class=argparse.RawTextHelpFormatter,
        epilog="Examples:\n"
               "  python generate.py template guide_document --theme corporate\n"
               "  python generate.py template tech_report --output my_report.pdf"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # 1. Template Command
    template_parser = subparsers.add_parser("template", help="Generate PDF from a predefined python template")
    template_parser.add_argument("name", help="Name of the template (e.g., guide_document, tech_report)")
    template_parser.add_argument("--data", help="Path to JSON data file", default=None)
    template_parser.add_argument("--theme", help="Theme to apply (academic, corporate, minimalist)", default=default_theme)
    template_parser.add_argument("--output", help="Custom output filename", default=None)

    # 2. JSON Command
    json_parser = subparsers.add_parser("json", help="Generate PDF dynamically from a JSON structured file")
    json_parser.add_argument("filepath", help="Path to the JSON file")
    json_parser.add_argument("--theme", help="Theme to apply", default=default_theme)
    json_parser.add_argument("--output", help="Custom output filename", default=None)

    # 3. Markdown Command
    markdown_parser = subparsers.add_parser("markdown", help="Generate PDF from a Markdown file")
    markdown_parser.add_argument("filepath", help="Path to the Markdown file")
    markdown_parser.add_argument("--theme", help="Theme to apply", default=default_theme)
    markdown_parser.add_argument("--output", help="Custom output filename", default=None)
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
        
    os.makedirs('outputs', exist_ok=True)
    
    if args.command == "template":
        template_name = args.name
        output_file = generate_filename(template_name, args.output)
        
        if template_name == 'guide_document':
            data_path = args.data if args.data else os.path.join('data', 'academic_dummy.json')
            if not os.path.exists(data_path):
                print(f"Error: Data file not found: {data_path}")
                sys.exit(1)
            data = load_data(data_path)
            print(f"Generating '{template_name}' using theme '{args.theme}'...")
            build_guide_document(data, output_file, theme=args.theme)
            print(f"Success! File saved to: {output_file}")
            
        elif template_name == 'tech_report':
            data_path = args.data if args.data else os.path.join('data', 'tech_report_2026.json')
            if not os.path.exists(data_path):
                print(f"Error: Data file not found: {data_path}")
                sys.exit(1)
            data = load_data(data_path)
            print(f"Generating '{template_name}' using theme '{args.theme}'...")
            build_tech_report(data, output_file, theme=args.theme)
            print(f"Success! File saved to: {output_file}")
            
        elif template_name == 'invoice_document':
            data_path = args.data if args.data else os.path.join('examples', 'invoice', 'invoice.json')
            if not os.path.exists(data_path):
                print(f"Error: Data file not found: {data_path}")
                sys.exit(1)
            data = load_data(data_path)
            print(f"Generating '{template_name}' using theme '{args.theme}'...")
            build_invoice_document(data, output_file, theme=args.theme)
            print(f"Success! File saved to: {output_file}")
            
        else:
            print(f"Error: Template '{template_name}' is not supported yet.")
            sys.exit(1)
            
    elif args.command == "json":
        data_path = args.filepath
        if not os.path.exists(data_path):
            print(f"Error: JSON file not found: {data_path}")
            sys.exit(1)
            
        data = load_data(data_path)
        output_file = generate_filename("json_document", args.output)
        
        print(f"Generating PDF from JSON using theme '{args.theme}'...")
        build_json_document(data, output_file, theme=args.theme)
        print(f"Success! File saved to: {output_file}")
        
    elif args.command == "markdown":
        data_path = args.filepath
        if not os.path.exists(data_path):
            print(f"Error: Markdown file not found: {data_path}")
            sys.exit(1)
            
        with open(data_path, 'r', encoding='utf-8') as f:
            md_text = f.read()
            
        output_file = generate_filename("markdown_document", args.output)
        
        print(f"Generating PDF from Markdown using theme '{args.theme}'...")
        build_markdown_document(md_text, output_file, theme=args.theme)
        print(f"Success! File saved to: {output_file}")

if __name__ == '__main__':
    main()
