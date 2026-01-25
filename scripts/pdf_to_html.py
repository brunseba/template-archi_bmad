#!/usr/bin/env python3
# /// script
# dependencies = [
#   "pdfplumber>=0.11.0",
# ]
# ///
"""
Convert PDF to HTML
"""
import sys
from pathlib import Path
import pdfplumber

def convert_pdf_to_html(pdf_path: str, output_path: str = None):
    """Convert PDF to HTML format"""
    
    pdf_file = Path(pdf_path)
    if not pdf_file.exists():
        print(f"Error: PDF file '{pdf_path}' not found", file=sys.stderr)
        sys.exit(1)
    
    if output_path is None:
        output_path = pdf_file.stem + ".html"
    
    output_file = Path(output_path)
    
    print(f"Converting {pdf_file} to HTML...")
    
    html_content = []
    html_content.append("<!DOCTYPE html>")
    html_content.append("<html>")
    html_content.append("<head>")
    html_content.append("    <meta charset='UTF-8'>")
    html_content.append(f"    <title>{pdf_file.stem}</title>")
    html_content.append("    <style>")
    html_content.append("        body { font-family: Arial, sans-serif; margin: 40px; line-height: 1.6; }")
    html_content.append("        .page { margin-bottom: 40px; padding: 20px; border: 1px solid #ddd; }")
    html_content.append("        .page-number { color: #666; font-style: italic; margin-bottom: 10px; }")
    html_content.append("        pre { white-space: pre-wrap; word-wrap: break-word; }")
    html_content.append("    </style>")
    html_content.append("</head>")
    html_content.append("<body>")
    html_content.append(f"    <h1>{pdf_file.stem}</h1>")
    
    with pdfplumber.open(pdf_file) as pdf:
        total_pages = len(pdf.pages)
        print(f"Processing {total_pages} pages...")
        
        for i, page in enumerate(pdf.pages, 1):
            print(f"  Page {i}/{total_pages}", end='\r')
            text = page.extract_text()
            
            if text:
                html_content.append(f"    <div class='page'>")
                html_content.append(f"        <div class='page-number'>Page {i}</div>")
                # Escape HTML special characters
                text = text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
                html_content.append(f"        <pre>{text}</pre>")
                html_content.append(f"    </div>")
    
    html_content.append("</body>")
    html_content.append("</html>")
    
    # Write to file
    output_file.write_text('\n'.join(html_content), encoding='utf-8')
    print(f"\n✓ Conversion complete: {output_file}")
    print(f"  Output size: {output_file.stat().st_size:,} bytes")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python pdf_to_html.py <pdf_file> [output_file.html]")
        sys.exit(1)
    
    pdf_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    
    convert_pdf_to_html(pdf_path, output_path)
