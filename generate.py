"""
Main CLI Entry Point for PDF Generator Workspace.
"""
import sys
import json
import os
from datetime import datetime

# Add the current directory to sys.path so we can import from core and templates
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from templates.guide_document import build_guide_document

def generate_filename(prefix):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return os.path.join('outputs', f"{prefix}_{timestamp}.pdf")

def load_data(json_path):
    with open(json_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def main():
    if len(sys.argv) < 2:
        print("Usage: python generate.py [template_name]")
        print("Example: python generate.py guide_document")
        sys.exit(1)
        
    template_name = sys.argv[1]
    
    # Ensure outputs directory exists
    os.makedirs('outputs', exist_ok=True)
    
    if template_name == 'guide_document':
        # Provide logic to read which data source. By default we read hutatus_coffee.json
        data_path = os.path.join('data', 'hutatus_coffee.json')
        if not os.path.exists(data_path):
            print(f"Data file not found: {data_path}")
            sys.exit(1)
            
        data = load_data(data_path)
        output_file = generate_filename("guide_document")
        
        print(f"Generating '{template_name}' using theme 'academic'...")
        build_guide_document(data, output_file, theme='academic')
        print(f"Success! File saved to: {output_file}")
    elif template_name == 'tech_report':
        data_path = os.path.join('data', 'tech_report_2026.json')
        if not os.path.exists(data_path):
            print(f"Data file not found: {data_path}")
            sys.exit(1)
            
        data = load_data(data_path)
        output_file = generate_filename("tech_report")
        
        print(f"Generating '{template_name}' using theme 'corporate'...")
        from templates.tech_report import build_tech_report
        build_tech_report(data, output_file, theme='corporate')
        print(f"Success! File saved to: {output_file}")
    else:
        print(f"Template '{template_name}' is not supported yet.")
        sys.exit(1)

if __name__ == '__main__':
    main()
