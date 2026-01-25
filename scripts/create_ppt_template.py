#!/usr/bin/env python3
# /// script
# dependencies = [
#   "python-pptx>=0.6.0",
# ]
# ///
"""
Create PowerPoint template for ArchiMate customer presentations
"""
import sys
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def create_archimate_ppt_template(output_path: str = "archimate-customer-template.pptx"):
    """Create comprehensive PowerPoint template for ArchiMate presentations"""
    
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Define colors matching ArchiMate layers
    colors = {
        'strategy': RGBColor(255, 244, 195),
        'business': RGBColor(255, 230, 204),
        'application': RGBColor(179, 229, 252),
        'technology': RGBColor(200, 230, 201),
        'dark': RGBColor(74, 74, 74),
        'accent': RGBColor(41, 128, 185)
    }
    
    # Slide 1: Title Slide
    slide1 = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    
    title_box = slide1.shapes.add_textbox(Inches(1), Inches(2.5), Inches(8), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "ArchiMate Architecture\nCustomer Information Capture"
    title_frame.paragraphs[0].font.size = Pt(44)
    title_frame.paragraphs[0].font.bold = True
    title_frame.paragraphs[0].font.color.rgb = colors['dark']
    title_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    subtitle_box = slide1.shapes.add_textbox(Inches(1), Inches(4.5), Inches(8), Inches(0.5))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "[Customer Name] | [Date]"
    subtitle_frame.paragraphs[0].font.size = Pt(20)
    subtitle_frame.paragraphs[0].font.color.rgb = colors['accent']
    subtitle_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # Slide 2: Agenda
    slide2 = prs.slides.add_slide(prs.slide_layouts[6])
    
    title2 = slide2.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.6))
    title2.text_frame.text = "Agenda"
    title2.text_frame.paragraphs[0].font.size = Pt(32)
    title2.text_frame.paragraphs[0].font.bold = True
    title2.text_frame.paragraphs[0].font.color.rgb = colors['dark']
    
    agenda_box = slide2.shapes.add_textbox(Inches(1.5), Inches(1.5), Inches(7), Inches(4.5))
    agenda_text = agenda_box.text_frame
    agenda_items = [
        "1. Introduction to ArchiMate",
        "2. Strategy Layer - Goals & Capabilities",
        "3. Business Layer - Processes & Services",
        "4. Application Layer - Systems & Data",
        "5. Technology Layer - Infrastructure",
        "6. Relationships & Dependencies",
        "7. Next Steps"
    ]
    
    for i, item in enumerate(agenda_items):
        if i > 0:
            agenda_text.add_paragraph()
        p = agenda_text.paragraphs[i]
        p.text = item
        p.font.size = Pt(20)
        p.space_before = Pt(12)
        p.font.color.rgb = colors['dark']
    
    # Slide 3: ArchiMate Overview
    slide3 = prs.slides.add_slide(prs.slide_layouts[6])
    
    title3 = slide3.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.6))
    title3.text_frame.text = "ArchiMate Framework Overview"
    title3.text_frame.paragraphs[0].font.size = Pt(32)
    title3.text_frame.paragraphs[0].font.bold = True
    title3.text_frame.paragraphs[0].font.color.rgb = colors['dark']
    
    # Layer boxes
    layer_data = [
        ("Strategy Layer", "Goals, Capabilities, Resources", 1.5, colors['strategy']),
        ("Business Layer", "Actors, Processes, Services", 2.5, colors['business']),
        ("Application Layer", "Applications, Interfaces, Data", 3.5, colors['application']),
        ("Technology Layer", "Servers, Networks, Infrastructure", 4.5, colors['technology'])
    ]
    
    for layer_name, layer_desc, y_pos, color in layer_data:
        box = slide3.shapes.add_shape(1, Inches(1), Inches(y_pos), Inches(8), Inches(0.8))
        box.fill.solid()
        box.fill.fore_color.rgb = color
        box.line.color.rgb = colors['dark']
        
        text_frame = box.text_frame
        text_frame.text = f"{layer_name}\n{layer_desc}"
        text_frame.paragraphs[0].font.size = Pt(16)
        text_frame.paragraphs[0].font.bold = True
        text_frame.paragraphs[1].font.size = Pt(12)
    
    # Slide 4: Strategy Layer Template
    slide4 = prs.slides.add_slide(prs.slide_layouts[6])
    
    title4 = slide4.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.6))
    title4.text_frame.text = "Strategy Layer - Goals & Capabilities"
    title4.text_frame.paragraphs[0].font.size = Pt(28)
    title4.text_frame.paragraphs[0].font.bold = True
    title4.text_frame.paragraphs[0].font.color.rgb = colors['dark']
    
    # Strategy elements
    strategy_elements = [
        ("Business Goals", 1.5, 1.5),
        ("Stakeholders", 4, 1.5),
        ("Capabilities", 6.5, 1.5),
        ("Drivers", 1.5, 3.5),
        ("Resources", 4, 3.5),
        ("Course of Action", 6.5, 3.5)
    ]
    
    for elem_name, x_pos, y_pos in strategy_elements:
        box = slide4.shapes.add_shape(1, Inches(x_pos), Inches(y_pos), Inches(2), Inches(1.2))
        box.fill.solid()
        box.fill.fore_color.rgb = colors['strategy']
        box.line.color.rgb = colors['dark']
        
        text_frame = box.text_frame
        text_frame.text = f"{elem_name}\n\n[Enter details]"
        text_frame.paragraphs[0].font.size = Pt(14)
        text_frame.paragraphs[0].font.bold = True
        text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # Slide 5: Business Layer Template
    slide5 = prs.slides.add_slide(prs.slide_layouts[6])
    
    title5 = slide5.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.6))
    title5.text_frame.text = "Business Layer - Processes & Services"
    title5.text_frame.paragraphs[0].font.size = Pt(28)
    title5.text_frame.paragraphs[0].font.bold = True
    title5.text_frame.paragraphs[0].font.color.rgb = colors['dark']
    
    # Business elements
    business_box = slide5.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8), Inches(5))
    business_text = business_box.text_frame
    business_sections = [
        "Business Actors & Roles:",
        "• [Actor/Role 1]",
        "• [Actor/Role 2]",
        "",
        "Core Business Processes:",
        "• [Process 1]",
        "• [Process 2]",
        "",
        "Business Services:",
        "• [Service 1]",
        "• [Service 2]",
        "",
        "Key Business Objects:",
        "• [Object 1]",
        "• [Object 2]"
    ]
    
    for i, line in enumerate(business_sections):
        if i > 0:
            business_text.add_paragraph()
        p = business_text.paragraphs[i]
        p.text = line
        if ":" in line and not line.startswith("•"):
            p.font.size = Pt(16)
            p.font.bold = True
            p.space_before = Pt(12)
        else:
            p.font.size = Pt(14)
        p.font.color.rgb = colors['dark']
    
    # Slide 6: Application Layer Template
    slide6 = prs.slides.add_slide(prs.slide_layouts[6])
    
    title6 = slide6.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.6))
    title6.text_frame.text = "Application Layer - Systems & Data"
    title6.text_frame.paragraphs[0].font.size = Pt(28)
    title6.text_frame.paragraphs[0].font.bold = True
    title6.text_frame.paragraphs[0].font.color.rgb = colors['dark']
    
    # Application grid
    app_elements = [
        ("Application\nComponents", 1.5, 1.8),
        ("Application\nServices", 4.5, 1.8),
        ("Application\nInterfaces", 7, 1.8),
        ("Data Objects", 2.75, 4),
        ("Application\nFunctions", 5.5, 4)
    ]
    
    for elem_name, x_pos, y_pos in app_elements:
        box = slide6.shapes.add_shape(1, Inches(x_pos), Inches(y_pos), Inches(2), Inches(1.5))
        box.fill.solid()
        box.fill.fore_color.rgb = colors['application']
        box.line.color.rgb = colors['dark']
        
        text_frame = box.text_frame
        text_frame.text = f"{elem_name}\n\n[Enter details]"
        text_frame.paragraphs[0].font.size = Pt(13)
        text_frame.paragraphs[0].font.bold = True
        text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # Slide 7: Technology Layer Template
    slide7 = prs.slides.add_slide(prs.slide_layouts[6])
    
    title7 = slide7.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.6))
    title7.text_frame.text = "Technology Layer - Infrastructure"
    title7.text_frame.paragraphs[0].font.size = Pt(28)
    title7.text_frame.paragraphs[0].font.bold = True
    title7.text_frame.paragraphs[0].font.color.rgb = colors['dark']
    
    tech_box = slide7.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8), Inches(5))
    tech_text = tech_box.text_frame
    tech_sections = [
        "Infrastructure Nodes:",
        "• [Server/Node 1]",
        "• [Server/Node 2]",
        "",
        "Devices & Equipment:",
        "• [Device 1]",
        "• [Device 2]",
        "",
        "System Software:",
        "• [Software 1]",
        "• [Software 2]",
        "",
        "Networks & Communication:",
        "• [Network 1]",
        "• [Network 2]"
    ]
    
    for i, line in enumerate(tech_sections):
        if i > 0:
            tech_text.add_paragraph()
        p = tech_text.paragraphs[i]
        p.text = line
        if ":" in line and not line.startswith("•"):
            p.font.size = Pt(16)
            p.font.bold = True
            p.space_before = Pt(12)
        else:
            p.font.size = Pt(14)
        p.font.color.rgb = colors['dark']
    
    # Slide 8: Relationships & Dependencies
    slide8 = prs.slides.add_slide(prs.slide_layouts[6])
    
    title8 = slide8.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.6))
    title8.text_frame.text = "Relationships & Dependencies"
    title8.text_frame.paragraphs[0].font.size = Pt(28)
    title8.text_frame.paragraphs[0].font.bold = True
    title8.text_frame.paragraphs[0].font.color.rgb = colors['dark']
    
    rel_box = slide8.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8), Inches(5))
    rel_text = rel_box.text_frame
    rel_text.text = "Key Relationships:"
    rel_text.paragraphs[0].font.size = Pt(18)
    rel_text.paragraphs[0].font.bold = True
    
    # Add table for relationships
    table = slide8.shapes.add_table(5, 4, Inches(1), Inches(2.2), Inches(8), Inches(3.5)).table
    
    # Table headers
    headers = ["Source", "Relationship", "Target", "Description"]
    for i, header in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = header
        cell.text_frame.paragraphs[0].font.bold = True
        cell.text_frame.paragraphs[0].font.size = Pt(12)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(220, 220, 220)
    
    # Sample data
    sample_data = [
        ["[Element 1]", "Serves", "[Element 2]", ""],
        ["[Element 3]", "Realizes", "[Element 4]", ""],
        ["[Element 5]", "Assignment", "[Element 6]", ""],
        ["[Element 7]", "Flow", "[Element 8]", ""]
    ]
    
    for row_idx, row_data in enumerate(sample_data, start=1):
        for col_idx, cell_data in enumerate(row_data):
            cell = table.cell(row_idx, col_idx)
            cell.text = cell_data
            cell.text_frame.paragraphs[0].font.size = Pt(10)
    
    # Slide 9: Next Steps
    slide9 = prs.slides.add_slide(prs.slide_layouts[6])
    
    title9 = slide9.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.6))
    title9.text_frame.text = "Next Steps & Action Items"
    title9.text_frame.paragraphs[0].font.size = Pt(32)
    title9.text_frame.paragraphs[0].font.bold = True
    title9.text_frame.paragraphs[0].font.color.rgb = colors['dark']
    
    next_box = slide9.shapes.add_textbox(Inches(1.5), Inches(2), Inches(7), Inches(4))
    next_text = next_box.text_frame
    next_items = [
        "☐ Complete information gathering for all layers",
        "☐ Validate relationships and dependencies",
        "☐ Review with stakeholders",
        "☐ Document assumptions and constraints",
        "☐ Define architecture principles",
        "☐ Create detailed viewpoint diagrams",
        "☐ Schedule follow-up workshop"
    ]
    
    for i, item in enumerate(next_items):
        if i > 0:
            next_text.add_paragraph()
        p = next_text.paragraphs[i]
        p.text = item
        p.font.size = Pt(18)
        p.space_before = Pt(10)
        p.font.color.rgb = colors['dark']
    
    # Save presentation
    output_file = Path(output_path)
    prs.save(output_file)
    print(f"✓ PowerPoint template created: {output_file}")
    print(f"  File size: {output_file.stat().st_size:,} bytes")
    print(f"  Slides: {len(prs.slides)}")

if __name__ == "__main__":
    output_path = sys.argv[1] if len(sys.argv) > 1 else "archimate-customer-template.pptx"
    create_archimate_ppt_template(output_path)
