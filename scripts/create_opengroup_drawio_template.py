#!/usr/bin/env -S uv run --quiet --script
# /// script
# dependencies = []
# ///

"""
TOGAF/Open Group Strategy DrawIO Template Generator
Creates a comprehensive DrawIO template for TOGAF ADM with multiple layers
"""

import xml.etree.ElementTree as ET
from pathlib import Path
import sys


def create_togaf_drawio_template() -> str:
    """
    Create a DrawIO XML template for TOGAF/Open Group strategy.
    Includes TOGAF ADM cycle, architecture domains, and capability assessment.
    """
    
    # DrawIO XML structure with multiple tabs
    mxfile = ET.Element('mxfile', host="app.diagrams.net", type="device")
    
    # Tab 1: TOGAF ADM Cycle
    diagram1 = ET.SubElement(mxfile, 'diagram', id="adm-cycle", name="TOGAF ADM Cycle")
    mxGraphModel1 = ET.SubElement(diagram1, 'mxGraphModel', dx="1422", dy="794", grid="1", 
                                   gridSize="10", guides="1", tooltips="1", connect="1", 
                                   arrows="1", fold="1", page="1", pageScale="1", pageWidth="1169", 
                                   pageHeight="827")
    root1 = ET.SubElement(mxGraphModel1, 'root')
    ET.SubElement(root1, 'mxCell', id="0")
    ET.SubElement(root1, 'mxCell', id="1", parent="0")
    
    # Layers for ADM Cycle
    layer1_1 = ET.SubElement(root1, 'mxCell', id="layer-adm-phases", value="ADM Phases", parent="0")
    layer1_2 = ET.SubElement(root1, 'mxCell', id="layer-adm-relationships", value="Relationships", parent="0")
    layer1_3 = ET.SubElement(root1, 'mxCell', id="layer-adm-notes", value="Notes and Annotations", parent="0")
    
    # Title
    title_id = "adm-title"
    ET.SubElement(root1, 'mxCell', id=title_id, value="TOGAF ADM Cycle", 
                  style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;whiteSpace=wrap;rounded=0;fontSize=24;fontStyle=1", 
                  vertex="1", parent="layer-adm-phases")
    ET.SubElement(root1, 'mxGeometry', **{"as": "geometry", "x": "400", "y": "30", "width": "369", "height": "40"}, parent=title_id)
    
    # Central Requirements Management
    req_id = "adm-req"
    ET.SubElement(root1, 'mxCell', id=req_id, value="Requirements\\nManagement", 
                  style="ellipse;whiteSpace=wrap;html=1;aspect=fixed;fillColor=#f5f5f5;strokeColor=#666666;fontStyle=1;fontSize=14", 
                  vertex="1", parent="layer-adm-phases")
    ET.SubElement(root1, 'mxGeometry', **{"as": "geometry", "x": "484", "y": "313", "width": "200", "height": "200"}, parent=req_id)
    
    # ADM Phases in a circle
    phases = [
        ("Preliminary", "A0", 584, 133, "#E1F5FF"),
        ("A: Vision", "A", 734, 213, "#FFF9C4"),
        ("B: Business", "B", 784, 363, "#FFE0B2"),
        ("C: Information Systems", "C", 734, 513, "#BBDEFB"),
        ("D: Technology", "D", 584, 593, "#D1C4E9"),
        ("E: Opportunities", "E", 434, 593, "#C8E6C9"),
        ("F: Migration Planning", "F", 284, 513, "#B2DFDB"),
        ("G: Governance", "G", 234, 363, "#CFD8DC"),
        ("H: Architecture Change", "H", 284, 213, "#FFCCBC")
    ]
    
    phase_cells = {}
    for name, pid, x, y, color in phases:
        cell_id = f"adm-phase-{pid}"
        phase_cells[pid] = cell_id
        ET.SubElement(root1, 'mxCell', id=cell_id, value=name, 
                      style=f"rounded=1;whiteSpace=wrap;html=1;fillColor={color};strokeColor=#666666;fontStyle=1;fontSize=12", 
                      vertex="1", parent="layer-adm-phases")
        ET.SubElement(root1, 'mxGeometry', **{"as": "geometry", "x": str(x), "y": str(y), "width": "120", "height": "60"}, parent=cell_id)
    
    # Arrows connecting phases (on relationships layer)
    connections = [
        ("A0", "A"), ("A", "B"), ("B", "C"), ("C", "D"), 
        ("D", "E"), ("E", "F"), ("F", "G"), ("G", "H"), ("H", "A0")
    ]
    
    arrow_count = 0
    for source, target in connections:
        arrow_id = f"adm-arrow-{arrow_count}"
        arrow_count += 1
        ET.SubElement(root1, 'mxCell', id=arrow_id, value="", 
                      style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeWidth=2;endArrow=classic;endFill=1", 
                      edge="1", parent="layer-adm-relationships", source=phase_cells[source], target=phase_cells[target])
        ET.SubElement(root1, 'mxGeometry', **{"as": "geometry", "relative": "1"}, parent=arrow_id)
    
    # Notes box
    notes_id = "adm-notes"
    ET.SubElement(root1, 'mxCell', id=notes_id, value="Notes:\\n- Click phase boxes to add details\\n- Requirements Management is central to all phases\\n- Use layers to organize content", 
                  style="shape=note;whiteSpace=wrap;html=1;backgroundOutline=1;darkOpacity=0.05;fillColor=#ffffcc;strokeColor=#B8B800;align=left;verticalAlign=top;fontSize=11", 
                  vertex="1", parent="layer-adm-notes")
    ET.SubElement(root1, 'mxGeometry', **{"as": "geometry", "x": "50", "y": "50", "width": "250", "height": "120"}, parent=notes_id)
    
    # Tab 2: Architecture Domains
    diagram2 = ET.SubElement(mxfile, 'diagram', id="arch-domains", name="Architecture Domains")
    mxGraphModel2 = ET.SubElement(diagram2, 'mxGraphModel', dx="1422", dy="794", grid="1", 
                                   gridSize="10", guides="1", tooltips="1", connect="1", 
                                   arrows="1", fold="1", page="1", pageScale="1", pageWidth="1169", 
                                   pageHeight="827")
    root2 = ET.SubElement(mxGraphModel2, 'root')
    ET.SubElement(root2, 'mxCell', id="0")
    ET.SubElement(root2, 'mxCell', id="1", parent="0")
    
    # Layers for Architecture Domains
    layer2_1 = ET.SubElement(root2, 'mxCell', id="layer-business", value="Business Architecture", parent="0")
    layer2_2 = ET.SubElement(root2, 'mxCell', id="layer-data", value="Data Architecture", parent="0")
    layer2_3 = ET.SubElement(root2, 'mxCell', id="layer-application", value="Application Architecture", parent="0")
    layer2_4 = ET.SubElement(root2, 'mxCell', id="layer-technology", value="Technology Architecture", parent="0")
    layer2_5 = ET.SubElement(root2, 'mxCell', id="layer-cross-domain", value="Cross-Domain Relationships", parent="0")
    
    # Title
    title2_id = "domains-title"
    ET.SubElement(root2, 'mxCell', id=title2_id, value="Architecture Domains - TOGAF", 
                  style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;whiteSpace=wrap;rounded=0;fontSize=24;fontStyle=1", 
                  vertex="1", parent="layer-business")
    ET.SubElement(root2, 'mxGeometry', **{"as": "geometry", "x": "350", "y": "30", "width": "469", "height": "40"}, parent=title2_id)
    
    # Four domain boxes
    domains = [
        ("Business Architecture", "business", 100, 120, "#FFE0B2", 
         "Business processes\\nOrganizational structure\\nBusiness capabilities\\nValue streams"),
        ("Data Architecture", "data", 620, 120, "#BBDEFB", 
         "Data entities\\nData relationships\\nData flows\\nData governance"),
        ("Application Architecture", "application", 100, 460, "#D1C4E9", 
         "Application portfolio\\nApplication interfaces\\nApplication integrations\\nServices"),
        ("Technology Architecture", "technology", 620, 460, "#B2DFDB", 
         "Infrastructure\\nPlatforms\\nNetworks\\nCloud services")
    ]
    
    domain_cells = {}
    for name, did, x, y, color, content in domains:
        cell_id = f"domain-{did}"
        domain_cells[did] = cell_id
        ET.SubElement(root2, 'mxCell', id=cell_id, value=f"{name}\\n\\n{content}", 
                      style=f"rounded=1;whiteSpace=wrap;html=1;fillColor={color};strokeColor=#666666;fontStyle=1;fontSize=13;align=center;verticalAlign=top", 
                      vertex="1", parent=f"layer-{did}")
        ET.SubElement(root2, 'mxGeometry', **{"as": "geometry", "x": str(x), "y": str(y), "width": "400", "height": "250"}, parent=cell_id)
    
    # Cross-domain relationships
    cross_connections = [
        ("business", "data", "Defines data requirements"),
        ("business", "application", "Supported by applications"),
        ("data", "application", "Accessed via applications"),
        ("application", "technology", "Runs on technology"),
        ("data", "technology", "Stored on infrastructure")
    ]
    
    cross_count = 0
    for source, target, label in cross_connections:
        cross_id = f"cross-{cross_count}"
        cross_count += 1
        ET.SubElement(root2, 'mxCell', id=cross_id, value=label, 
                      style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeWidth=2;endArrow=classic;endFill=1;dashed=1", 
                      edge="1", parent="layer-cross-domain", source=domain_cells[source], target=domain_cells[target])
        ET.SubElement(root2, 'mxGeometry', **{"as": "geometry", "relative": "1"}, parent=cross_id)
    
    # Tab 3: Capability Assessment
    diagram3 = ET.SubElement(mxfile, 'diagram', id="capability-assessment", name="Capability Assessment")
    mxGraphModel3 = ET.SubElement(diagram3, 'mxGraphModel', dx="1422", dy="794", grid="1", 
                                   gridSize="10", guides="1", tooltips="1", connect="1", 
                                   arrows="1", fold="1", page="1", pageScale="1", pageWidth="1169", 
                                   pageHeight="827")
    root3 = ET.SubElement(mxGraphModel3, 'root')
    ET.SubElement(root3, 'mxCell', id="0")
    ET.SubElement(root3, 'mxCell', id="1", parent="0")
    
    # Layers for Capability Assessment
    layer3_1 = ET.SubElement(root3, 'mxCell', id="layer-current-state", value="Current State", parent="0")
    layer3_2 = ET.SubElement(root3, 'mxCell', id="layer-target-state", value="Target State", parent="0")
    layer3_3 = ET.SubElement(root3, 'mxCell', id="layer-gaps", value="Gaps and Actions", parent="0")
    
    # Title
    title3_id = "capability-title"
    ET.SubElement(root3, 'mxCell', id=title3_id, value="Capability Assessment and Maturity", 
                  style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;whiteSpace=wrap;rounded=0;fontSize=24;fontStyle=1", 
                  vertex="1", parent="layer-current-state")
    ET.SubElement(root3, 'mxGeometry', **{"as": "geometry", "x": "300", "y": "30", "width": "569", "height": "40"}, parent=title3_id)
    
    # Legend - Maturity Levels
    legend_id = "cap-legend"
    ET.SubElement(root3, 'mxCell', id=legend_id, value="Maturity Levels:\\nLevel 1: Initial\\nLevel 2: Managed\\nLevel 3: Defined\\nLevel 4: Quantitatively Managed\\nLevel 5: Optimizing", 
                  style="rounded=1;whiteSpace=wrap;html=1;fillColor=#f5f5f5;strokeColor=#666666;align=left;verticalAlign=top;fontSize=11;fontStyle=1", 
                  vertex="1", parent="layer-current-state")
    ET.SubElement(root3, 'mxGeometry', **{"as": "geometry", "x": "50", "y": "100", "width": "250", "height": "140"}, parent=legend_id)
    
    # Capability matrix
    capabilities = [
        ("Enterprise Architecture", 2, 4),
        ("Solution Architecture", 3, 4),
        ("Business Architecture", 2, 4),
        ("Data Architecture", 2, 3),
        ("Application Architecture", 3, 5),
        ("Technology Architecture", 3, 4),
        ("Architecture Governance", 2, 3),
        ("Standards Management", 1, 3),
        ("Portfolio Management", 2, 4),
        ("Change Management", 3, 4)
    ]
    
    y_offset = 100
    for idx, (cap_name, current, target) in enumerate(capabilities):
        y_pos = y_offset + (idx * 65)
        
        # Capability name
        name_id = f"cap-name-{idx}"
        ET.SubElement(root3, 'mxCell', id=name_id, value=cap_name, 
                      style="rounded=0;whiteSpace=wrap;html=1;fillColor=#e1f5fe;strokeColor=#666666;fontStyle=1;fontSize=12;align=left", 
                      vertex="1", parent="layer-current-state")
        ET.SubElement(root3, 'mxGeometry', **{"as": "geometry", "x": "350", "y": str(y_pos), "width": "200", "height": "50"}, parent=name_id)
        
        # Current state
        current_color = "#ffccbc" if current <= 2 else "#fff9c4"
        current_id = f"cap-current-{idx}"
        ET.SubElement(root3, 'mxCell', id=current_id, value=f"Current: L{current}", 
                      style=f"rounded=0;whiteSpace=wrap;html=1;fillColor={current_color};strokeColor=#666666;fontSize=11", 
                      vertex="1", parent="layer-current-state")
        ET.SubElement(root3, 'mxGeometry', **{"as": "geometry", "x": "570", "y": str(y_pos), "width": "120", "height": "50"}, parent=current_id)
        
        # Target state
        target_color = "#c8e6c9" if target >= 4 else "#fff9c4"
        target_id = f"cap-target-{idx}"
        ET.SubElement(root3, 'mxCell', id=target_id, value=f"Target: L{target}", 
                      style=f"rounded=0;whiteSpace=wrap;html=1;fillColor={target_color};strokeColor=#666666;fontSize=11", 
                      vertex="1", parent="layer-target-state")
        ET.SubElement(root3, 'mxGeometry', **{"as": "geometry", "x": "710", "y": str(y_pos), "width": "120", "height": "50"}, parent=target_id)
        
        # Gap indicator
        if target > current:
            gap_id = f"cap-gap-{idx}"
            ET.SubElement(root3, 'mxCell', id=gap_id, value=f"Gap: +{target - current}", 
                          style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffebee;strokeColor=#c62828;fontSize=10;fontStyle=1", 
                          vertex="1", parent="layer-gaps")
            ET.SubElement(root3, 'mxGeometry', **{"as": "geometry", "x": "850", "y": str(y_pos + 10), "width": "100", "height": "30"}, parent=gap_id)
    
    # Tab 4: Migration Roadmap
    diagram4 = ET.SubElement(mxfile, 'diagram', id="migration-roadmap", name="Migration Roadmap")
    mxGraphModel4 = ET.SubElement(diagram4, 'mxGraphModel', dx="1422", dy="794", grid="1", 
                                   gridSize="10", guides="1", tooltips="1", connect="1", 
                                   arrows="1", fold="1", page="1", pageScale="1", pageWidth="1169", 
                                   pageHeight="827")
    root4 = ET.SubElement(mxGraphModel4, 'root')
    ET.SubElement(root4, 'mxCell', id="0")
    ET.SubElement(root4, 'mxCell', id="1", parent="0")
    
    # Layers for Migration Roadmap
    layer4_1 = ET.SubElement(root4, 'mxCell', id="layer-timeline", value="Timeline", parent="0")
    layer4_2 = ET.SubElement(root4, 'mxCell', id="layer-initiatives", value="Initiatives", parent="0")
    layer4_3 = ET.SubElement(root4, 'mxCell', id="layer-dependencies", value="Dependencies", parent="0")
    
    # Title
    title4_id = "roadmap-title"
    ET.SubElement(root4, 'mxCell', id=title4_id, value="Architecture Migration Roadmap", 
                  style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;whiteSpace=wrap;rounded=0;fontSize=24;fontStyle=1", 
                  vertex="1", parent="layer-timeline")
    ET.SubElement(root4, 'mxGeometry', **{"as": "geometry", "x": "350", "y": "30", "width": "469", "height": "40"}, parent=title4_id)
    
    # Timeline quarters
    quarters = ["Q1 2025", "Q2 2025", "Q3 2025", "Q4 2025"]
    for idx, quarter in enumerate(quarters):
        q_id = f"quarter-{idx}"
        x_pos = 100 + (idx * 250)
        ET.SubElement(root4, 'mxCell', id=q_id, value=quarter, 
                      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#e3f2fd;strokeColor=#1976D2;fontStyle=1;fontSize=14", 
                      vertex="1", parent="layer-timeline")
        ET.SubElement(root4, 'mxGeometry', **{"as": "geometry", "x": str(x_pos), "y": "100", "width": "220", "height": "40"}, parent=q_id)
    
    # Work packages / initiatives
    initiatives = [
        ("Foundation Phase:\\nEA Framework Setup", 0, "#C8E6C9"),
        ("Assessment:\\nCurrent State Analysis", 0, "#FFE0B2"),
        ("Target Architecture:\\nBusiness and Data", 1, "#BBDEFB"),
        ("Target Architecture:\\nApplication and Tech", 1, "#D1C4E9"),
        ("Gap Analysis and\\nMigration Planning", 2, "#FFF9C4"),
        ("Implementation\\nPhase 1", 2, "#B2DFDB"),
        ("Implementation\\nPhase 2", 3, "#B2DFDB"),
        ("Governance and\\nContinuous Improvement", 3, "#CFD8DC")
    ]
    
    initiative_cells = {}
    for idx, (init_name, quarter_idx, color) in enumerate(initiatives):
        init_id = f"initiative-{idx}"
        initiative_cells[idx] = init_id
        x_pos = 100 + (quarter_idx * 250)
        y_pos = 180 + ((idx % 4) * 120)
        
        ET.SubElement(root4, 'mxCell', id=init_id, value=init_name, 
                      style=f"rounded=1;whiteSpace=wrap;html=1;fillColor={color};strokeColor=#666666;fontSize=11;fontStyle=1", 
                      vertex="1", parent="layer-initiatives")
        ET.SubElement(root4, 'mxGeometry', **{"as": "geometry", "x": str(x_pos), "y": str(y_pos), "width": "220", "height": "80"}, parent=init_id)
    
    # Dependencies between initiatives
    dependencies = [
        (0, 1), (1, 2), (1, 3), (2, 4), (3, 4), (4, 5), (5, 6), (6, 7)
    ]
    
    dep_count = 0
    for source_idx, target_idx in dependencies:
        dep_id = f"dep-{dep_count}"
        dep_count += 1
        ET.SubElement(root4, 'mxCell', id=dep_id, value="", 
                      style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeWidth=2;endArrow=classic;endFill=1;strokeColor=#666666", 
                      edge="1", parent="layer-dependencies", source=initiative_cells[source_idx], target=initiative_cells[target_idx])
        ET.SubElement(root4, 'mxGeometry', **{"as": "geometry", "relative": "1"}, parent=dep_id)
    
    # Tab 5: Questionnaire
    diagram5 = ET.SubElement(mxfile, 'diagram', id="questionnaire", name="Customer Questionnaire")
    mxGraphModel5 = ET.SubElement(diagram5, 'mxGraphModel', dx="1422", dy="794", grid="1", 
                                   gridSize="10", guides="1", tooltips="1", connect="1", 
                                   arrows="1", fold="1", page="1", pageScale="1", pageWidth="1169", 
                                   pageHeight="827")
    root5 = ET.SubElement(mxGraphModel5, 'root')
    ET.SubElement(root5, 'mxCell', id="0")
    ET.SubElement(root5, 'mxCell', id="1", parent="0")
    
    # Single layer for questionnaire
    layer5_1 = ET.SubElement(root5, 'mxCell', id="layer-questions", value="Questions", parent="0")
    
    # Title
    title5_id = "quest-title"
    ET.SubElement(root5, 'mxCell', id=title5_id, value="TOGAF Strategy Questionnaire", 
                  style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;whiteSpace=wrap;rounded=0;fontSize=24;fontStyle=1", 
                  vertex="1", parent="layer-questions")
    ET.SubElement(root5, 'mxGeometry', **{"as": "geometry", "x": "350", "y": "30", "width": "469", "height": "40"}, parent=title5_id)
    
    # Question categories
    questions = [
        ("Business Context", [
            "What are your key business drivers?",
            "What are your strategic goals for the next 3-5 years?",
            "What are the main business challenges?"
        ], "#FFE0B2"),
        ("Current Architecture", [
            "What is your current architecture maturity level?",
            "What documentation exists for current architecture?",
            "What are the key pain points in current architecture?"
        ], "#BBDEFB"),
        ("Target State", [
            "What are your architecture principles?",
            "What capabilities need to be developed?",
            "What technology trends are you considering?"
        ], "#C8E6C9"),
        ("Governance and Resources", [
            "Who are the key stakeholders?",
            "What is the budget for transformation?",
            "What governance processes exist?"
        ], "#CFD8DC")
    ]
    
    y_offset = 100
    for cat_idx, (category, question_list, color) in enumerate(questions):
        y_pos = y_offset + (cat_idx * 160)
        
        # Category header
        cat_id = f"quest-cat-{cat_idx}"
        ET.SubElement(root5, 'mxCell', id=cat_id, value=category, 
                      style=f"rounded=1;whiteSpace=wrap;html=1;fillColor={color};strokeColor=#666666;fontStyle=1;fontSize=14", 
                      vertex="1", parent="layer-questions")
        ET.SubElement(root5, 'mxGeometry', **{"as": "geometry", "x": "100", "y": str(y_pos), "width": "250", "height": "40"}, parent=cat_id)
        
        # Questions in category
        questions_text = "\\n".join([f"• {q}" for q in question_list])
        quest_id = f"quest-list-{cat_idx}"
        ET.SubElement(root5, 'mxCell', id=quest_id, value=questions_text, 
                      style="rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#666666;align=left;verticalAlign=top;fontSize=11", 
                      vertex="1", parent="layer-questions")
        ET.SubElement(root5, 'mxGeometry', **{"as": "geometry", "x": "380", "y": str(y_pos), "width": "700", "height": "120"}, parent=quest_id)
    
    # Convert to string
    tree = ET.ElementTree(mxfile)
    ET.indent(tree, space="  ")
    
    # Return as string
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(mxfile, encoding='unicode')


def main():
    if len(sys.argv) != 2:
        print("Usage: create_opengroup_drawio_template.py <output_path>")
        sys.exit(1)
    
    output_path = Path(sys.argv[1])
    
    # Generate DrawIO content
    drawio_content = create_togaf_drawio_template()
    
    # Write to file
    output_path.write_text(drawio_content, encoding='utf-8')
    
    file_size = output_path.stat().st_size
    print(f"✓ TOGAF/Open Group DrawIO template created: {output_path}")
    print(f"  File size: {file_size:,} bytes")
    print(f"  Tabs: 5 (ADM Cycle, Architecture Domains, Capability Assessment, Migration Roadmap, Questionnaire)")


if __name__ == "__main__":
    main()
