#!/usr/bin/env python3
# /// script
# dependencies = [
#   "python-pptx>=0.6.0",
# ]
# ///
"""
Create PowerPoint template for TOGAF/Open Group Strategy
"""
import sys
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def create_opengroup_ppt_template(output_path: str = "opengroup-strategy-presentation.pptx"):
    """Create PowerPoint template for TOGAF/Open Group Strategy"""
    
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Define colors for TOGAF phases
    colors = {
        'vision': RGBColor(255, 249, 196),
        'business': RGBColor(255, 224, 178),
        'information': RGBColor(187, 222, 251),
        'technology': RGBColor(209, 196, 233),
        'migration': RGBColor(178, 223, 219),
        'governance': RGBColor(207, 216, 220),
        'dark': RGBColor(74, 74, 74),
        'accent': RGBColor(33, 150, 243)
    }
    
    # Slide 1: Title
    slide1 = prs.slides.add_slide(prs.slide_layouts[6])
    title_box = slide1.shapes.add_textbox(Inches(1), Inches(2.5), Inches(8), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.text = "TOGAF Enterprise Architecture\nStrategy and Implementation"
    title_frame.paragraphs[0].font.size = Pt(44)
    title_frame.paragraphs[0].font.bold = True
    title_frame.paragraphs[0].font.color.rgb = colors['dark']
    title_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    subtitle = slide1.shapes.add_textbox(Inches(1), Inches(4.5), Inches(8), Inches(0.5))
    subtitle.text_frame.text = "[Organization Name] | [Date]"
    subtitle.text_frame.paragraphs[0].font.size = Pt(20)
    subtitle.text_frame.paragraphs[0].font.color.rgb = colors['accent']
    subtitle.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # Slide 2: TOGAF ADM Overview
    slide2 = prs.slides.add_slide(prs.slide_layouts[6])
    title2 = slide2.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.6))
    title2.text_frame.text = "TOGAF Architecture Development Method (ADM)"
    title2.text_frame.paragraphs[0].font.size = Pt(28)
    title2.text_frame.paragraphs[0].font.bold = True
    
    # ADM Circle center
    center_x, center_y, radius = 5, 4, 2
    
    # Requirements Management (center)
    req_box = slide2.shapes.add_shape(1, Inches(center_x - 0.8), Inches(center_y - 0.4), Inches(1.6), Inches(0.8))
    req_box.fill.solid()
    req_box.fill.fore_color.rgb = RGBColor(207, 216, 220)
    req_box.text_frame.text = "Requirements\nManagement"
    req_box.text_frame.paragraphs[0].font.size = Pt(10)
    req_box.text_frame.paragraphs[0].font.bold = True
    req_box.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # ADM Phases around circle
    phases = [
        ("Preliminary", 1.5, 1.2, RGBColor(232, 245, 233)),
        ("A: Vision", 3.5, 0.8, colors['vision']),
        ("B: Business", 5.5, 1.2, colors['business']),
        ("C: Information", 7, 2.5, colors['information']),
        ("D: Technology", 7, 4.5, colors['technology']),
        ("E: Opportunities", 5.5, 5.8, RGBColor(248, 187, 208)),
        ("F: Migration", 3.5, 6.2, colors['migration']),
        ("G: Governance", 1.5, 5.8, colors['governance']),
        ("H: Change", 1, 4, RGBColor(207, 216, 220))
    ]
    
    for phase_name, x, y, color in phases:
        phase_box = slide2.shapes.add_shape(1, Inches(x), Inches(y), Inches(1.4), Inches(0.7))
        phase_box.fill.solid()
        phase_box.fill.fore_color.rgb = color
        phase_box.line.color.rgb = colors['dark']
        phase_box.text_frame.text = phase_name
        phase_box.text_frame.paragraphs[0].font.size = Pt(10)
        phase_box.text_frame.paragraphs[0].font.bold = True
        phase_box.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # Slide 3: Phase A - Architecture Vision
    slide3 = prs.slides.add_slide(prs.slide_layouts[6])
    title3 = slide3.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.6))
    title3.text_frame.text = "Phase A: Architecture Vision"
    title3.text_frame.paragraphs[0].font.size = Pt(28)
    title3.text_frame.paragraphs[0].font.bold = True
    
    # Phase A content box
    phase_a_bg = slide3.shapes.add_shape(1, Inches(0.8), Inches(1.3), Inches(8.4), Inches(5.5))
    phase_a_bg.fill.solid()
    phase_a_bg.fill.fore_color.rgb = colors['vision']
    
    content_a = slide3.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8), Inches(5))
    text_a = content_a.text_frame
    
    sections_a = [
        "Key Objectives:",
        "• Define scope and identify stakeholders",
        "• Establish architecture vision and principles",
        "• Obtain management commitment",
        "",
        "Deliverables:",
        "• Statement of Architecture Work",
        "• Architecture Vision document",
        "• Business drivers and goals",
        "• Architecture principles",
        "",
        "Success Criteria:",
        "• Executive sponsorship secured",
        "• Clear scope and constraints defined",
        "• Stakeholder buy-in achieved"
    ]
    
    for i, line in enumerate(sections_a):
        if i > 0:
            text_a.add_paragraph()
        p = text_a.paragraphs[i]
        p.text = line
        if ":" in line and not line.startswith("•"):
            p.font.size = Pt(18)
            p.font.bold = True
            p.space_before = Pt(12)
        else:
            p.font.size = Pt(14)
    
    # Slide 4: Phase B - Business Architecture
    slide4 = prs.slides.add_slide(prs.slide_layouts[6])
    title4 = slide4.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.6))
    title4.text_frame.text = "Phase B: Business Architecture"
    title4.text_frame.paragraphs[0].font.size = Pt(28)
    title4.text_frame.paragraphs[0].font.bold = True
    
    phase_b_bg = slide4.shapes.add_shape(1, Inches(0.8), Inches(1.3), Inches(8.4), Inches(5.5))
    phase_b_bg.fill.solid()
    phase_b_bg.fill.fore_color.rgb = colors['business']
    
    # Business capabilities grid
    cap_items = [
        ("Customer\nManagement", 1.5, 2),
        ("Product\nManagement", 3.5, 2),
        ("Order\nProcessing", 5.5, 2),
        ("Financial\nManagement", 7.5, 2),
        ("Supply Chain", 1.5, 4),
        ("HR\nManagement", 3.5, 4),
        ("IT Services", 5.5, 4),
        ("Analytics", 7.5, 4)
    ]
    
    for cap_name, x, y in cap_items:
        cap_box = slide4.shapes.add_shape(1, Inches(x), Inches(y), Inches(1.6), Inches(1.2))
        cap_box.fill.solid()
        cap_box.fill.fore_color.rgb = RGBColor(255, 243, 224)
        cap_box.line.color.rgb = colors['dark']
        cap_box.text_frame.text = cap_name
        cap_box.text_frame.paragraphs[0].font.size = Pt(11)
        cap_box.text_frame.paragraphs[0].font.bold = True
        cap_box.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # Slide 5: Phase C - Information Systems
    slide5 = prs.slides.add_slide(prs.slide_layouts[6])
    title5 = slide5.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.6))
    title5.text_frame.text = "Phase C: Information Systems Architecture"
    title5.text_frame.paragraphs[0].font.size = Pt(28)
    title5.text_frame.paragraphs[0].font.bold = True
    
    phase_c_bg = slide5.shapes.add_shape(1, Inches(0.8), Inches(1.3), Inches(8.4), Inches(2.5))
    phase_c_bg.fill.solid()
    phase_c_bg.fill.fore_color.rgb = colors['information']
    
    # Applications layer
    apps = [
        ("CRM", 1.5, 1.8),
        ("ERP", 3.2, 1.8),
        ("Analytics", 4.9, 1.8),
        ("Portal", 6.6, 1.8),
        ("Mobile", 8.3, 1.8)
    ]
    
    for app_name, x, y in apps:
        app_box = slide5.shapes.add_shape(1, Inches(x), Inches(y), Inches(1.4), Inches(1.2))
        app_box.fill.solid()
        app_box.fill.fore_color.rgb = RGBColor(227, 242, 253)
        app_box.line.color.rgb = colors['dark']
        app_box.text_frame.text = app_name
        app_box.text_frame.paragraphs[0].font.size = Pt(14)
        app_box.text_frame.paragraphs[0].font.bold = True
        app_box.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # Data layer
    data_bg = slide5.shapes.add_shape(1, Inches(0.8), Inches(4.3), Inches(8.4), Inches(2.5))
    data_bg.fill.solid()
    data_bg.fill.fore_color.rgb = RGBColor(227, 242, 253)
    
    data_label = slide5.shapes.add_textbox(Inches(1), Inches(4.5), Inches(8), Inches(0.4))
    data_label.text_frame.text = "Data Architecture"
    data_label.text_frame.paragraphs[0].font.size = Pt(16)
    data_label.text_frame.paragraphs[0].font.bold = True
    
    data_items = [
        ("Customer\nData", 2, 5.2),
        ("Product\nData", 4, 5.2),
        ("Transaction\nData", 6, 5.2),
        ("Analytics\nData", 8, 5.2)
    ]
    
    for data_name, x, y in data_items:
        data_box = slide5.shapes.add_shape(1, Inches(x), Inches(y), Inches(1.5), Inches(1))
        data_box.fill.solid()
        data_box.fill.fore_color.rgb = RGBColor(179, 229, 252)
        data_box.line.color.rgb = colors['dark']
        data_box.text_frame.text = data_name
        data_box.text_frame.paragraphs[0].font.size = Pt(11)
        data_box.text_frame.paragraphs[0].font.bold = True
        data_box.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # Slide 6: Phase D - Technology Architecture
    slide6 = prs.slides.add_slide(prs.slide_layouts[6])
    title6 = slide6.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.6))
    title6.text_frame.text = "Phase D: Technology Architecture"
    title6.text_frame.paragraphs[0].font.size = Pt(28)
    title6.text_frame.paragraphs[0].font.bold = True
    
    phase_d_bg = slide6.shapes.add_shape(1, Inches(0.8), Inches(1.3), Inches(8.4), Inches(5.5))
    phase_d_bg.fill.solid()
    phase_d_bg.fill.fore_color.rgb = colors['technology']
    
    # Technology stack
    tech_layers = [
        ("Cloud Platform (AWS / Azure / GCP)", 2, 2, RGBColor(225, 190, 231)),
        ("Containers & Orchestration (Kubernetes)", 2, 3.2, RGBColor(225, 190, 231)),
        ("Integration & API Gateway", 2, 4.4, RGBColor(225, 190, 231)),
        ("Security & Identity Management", 2, 5.6, RGBColor(225, 190, 231))
    ]
    
    for layer_name, x, y, color in tech_layers:
        layer_box = slide6.shapes.add_shape(1, Inches(x), Inches(y), Inches(6), Inches(0.9))
        layer_box.fill.solid()
        layer_box.fill.fore_color.rgb = color
        layer_box.line.color.rgb = colors['dark']
        layer_box.text_frame.text = layer_name
        layer_box.text_frame.paragraphs[0].font.size = Pt(14)
        layer_box.text_frame.paragraphs[0].font.bold = True
        layer_box.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # Slide 7: Migration Planning
    slide7 = prs.slides.add_slide(prs.slide_layouts[6])
    title7 = slide7.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.6))
    title7.text_frame.text = "Phase F: Migration Planning"
    title7.text_frame.paragraphs[0].font.size = Pt(28)
    title7.text_frame.paragraphs[0].font.bold = True
    
    # Roadmap table
    table = slide7.shapes.add_table(6, 5, Inches(1), Inches(1.5), Inches(8), Inches(5)).table
    
    headers = ["Work Package", "Q1 2026", "Q2 2026", "Q3 2026", "Q4 2026"]
    for i, header in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = header
        cell.text_frame.paragraphs[0].font.bold = True
        cell.text_frame.paragraphs[0].font.size = Pt(12)
        cell.fill.solid()
        cell.fill.fore_color.rgb = colors['migration']
    
    roadmap_data = [
        ["Infrastructure Setup", "Plan", "Execute", "", ""],
        ["Application Migration", "", "Design", "Build", "Deploy"],
        ["Data Migration", "", "", "Plan", "Execute"],
        ["Integration Layer", "", "Design", "Build", "Deploy"],
        ["Training & Adoption", "", "", "Plan", "Execute"]
    ]
    
    for row_idx, row_data in enumerate(roadmap_data, start=1):
        for col_idx, cell_data in enumerate(row_data):
            cell = table.cell(row_idx, col_idx)
            cell.text = cell_data
            cell.text_frame.paragraphs[0].font.size = Pt(11)
            if cell_data:
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(225, 245, 254)
    
    # Slide 8: Capability Assessment
    slide8 = prs.slides.add_slide(prs.slide_layouts[6])
    title8 = slide8.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.6))
    title8.text_frame.text = "Capability Maturity Assessment"
    title8.text_frame.paragraphs[0].font.size = Pt(28)
    title8.text_frame.paragraphs[0].font.bold = True
    
    # Maturity matrix
    cap_table = slide8.shapes.add_table(6, 4, Inches(1), Inches(1.5), Inches(8), Inches(5)).table
    
    cap_headers = ["Capability", "Current", "Target", "Gap"]
    for i, header in enumerate(cap_headers):
        cell = cap_table.cell(0, i)
        cell.text = header
        cell.text_frame.paragraphs[0].font.bold = True
        cell.text_frame.paragraphs[0].font.size = Pt(12)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(178, 223, 219)
    
    cap_data = [
        ["Customer Management", "Level 2", "Level 4", "Large"],
        ["Data Analytics", "Level 1", "Level 3", "Large"],
        ["Cloud Operations", "Level 2", "Level 4", "Medium"],
        ["API Management", "Level 1", "Level 3", "Large"],
        ["Security", "Level 3", "Level 4", "Small"]
    ]
    
    for row_idx, row_data in enumerate(cap_data, start=1):
        for col_idx, cell_data in enumerate(row_data):
            cell = cap_table.cell(row_idx, col_idx)
            cell.text = cell_data
            cell.text_frame.paragraphs[0].font.size = Pt(11)
    
    # Slide 9: Architecture Governance
    slide9 = prs.slides.add_slide(prs.slide_layouts[6])
    title9 = slide9.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.6))
    title9.text_frame.text = "Phase G: Architecture Governance"
    title9.text_frame.paragraphs[0].font.size = Pt(28)
    title9.text_frame.paragraphs[0].font.bold = True
    
    gov_bg = slide9.shapes.add_shape(1, Inches(0.8), Inches(1.3), Inches(8.4), Inches(5.5))
    gov_bg.fill.solid()
    gov_bg.fill.fore_color.rgb = colors['governance']
    
    gov_content = slide9.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8), Inches(5))
    gov_text = gov_content.text_frame
    
    gov_sections = [
        "Architecture Review Board:",
        "• Review all architecture decisions",
        "• Ensure compliance with principles",
        "• Approve exceptions and waivers",
        "",
        "Key Metrics:",
        "• Architecture compliance rate",
        "• Time to decision",
        "• Project success rate",
        "• Technical debt reduction",
        "",
        "Governance Activities:",
        "• Weekly architecture reviews",
        "• Monthly portfolio assessment",
        "• Quarterly standards updates"
    ]
    
    for i, line in enumerate(gov_sections):
        if i > 0:
            gov_text.add_paragraph()
        p = gov_text.paragraphs[i]
        p.text = line
        if ":" in line and not line.startswith("•"):
            p.font.size = Pt(18)
            p.font.bold = True
            p.space_before = Pt(12)
        else:
            p.font.size = Pt(14)
    
    # Slide 10: Next Steps
    slide10 = prs.slides.add_slide(prs.slide_layouts[6])
    title10 = slide10.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.6))
    title10.text_frame.text = "Next Steps and Action Items"
    title10.text_frame.paragraphs[0].font.size = Pt(28)
    title10.text_frame.paragraphs[0].font.bold = True
    
    next_box = slide10.shapes.add_textbox(Inches(1.5), Inches(2), Inches(7), Inches(4.5))
    next_text = next_box.text_frame
    
    next_items = [
        "1. Obtain executive approval for architecture vision",
        "2. Establish Architecture Review Board",
        "3. Complete detailed architecture designs (Phases B-D)",
        "4. Finalize migration planning and roadmap",
        "5. Secure funding and resources",
        "6. Begin Phase E: Opportunities and Solutions",
        "7. Implement governance framework",
        "8. Initiate first wave of projects"
    ]
    
    for i, item in enumerate(next_items):
        if i > 0:
            next_text.add_paragraph()
        p = next_text.paragraphs[i]
        p.text = item
        p.font.size = Pt(16)
        p.space_before = Pt(10)
    
    # Save presentation
    output_file = Path(output_path)
    prs.save(output_file)
    print(f"✓ TOGAF/Open Group PowerPoint template created: {output_file}")
    print(f"  File size: {output_file.stat().st_size:,} bytes")
    print(f"  Slides: {len(prs.slides)}")

if __name__ == "__main__":
    output_path = sys.argv[1] if len(sys.argv) > 1 else "opengroup-strategy-presentation.pptx"
    create_opengroup_ppt_template(output_path)
