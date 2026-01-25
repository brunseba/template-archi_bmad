#!/usr/bin/env -S uv run --quiet --script
# /// script
# dependencies = []
# ///

"""
TOGAF/Open Group Strategy DrawIO Template Generator - Enhanced V2
Creates a comprehensive DrawIO template with MAXIMIZED layer usage for better organization
"""

import xml.etree.ElementTree as ET
from pathlib import Path
import sys


def create_togaf_drawio_template_v2() -> str:
    """
    Create an enhanced DrawIO XML template for TOGAF with MAXIMIZED layers.
    Each diagram has 6-8 layers for optimal organization.
    """
    
    mxfile = ET.Element('mxfile', host="app.diagrams.net", type="device")
    
    # =============================================================================
    # TAB 1: TOGAF ADM CYCLE - Enhanced with 7 layers
    # =============================================================================
    diagram1 = ET.SubElement(mxfile, 'diagram', id="adm-cycle", name="TOGAF ADM Cycle")
    mxGraphModel1 = ET.SubElement(diagram1, 'mxGraphModel', dx="1422", dy="794", grid="1", 
                                   gridSize="10", guides="1", tooltips="1", connect="1", 
                                   arrows="1", fold="1", page="1", pageScale="1", pageWidth="1169", 
                                   pageHeight="827")
    root1 = ET.SubElement(mxGraphModel1, 'root')
    ET.SubElement(root1, 'mxCell', id="0")
    ET.SubElement(root1, 'mxCell', id="1", parent="0")
    
    # 7 Layers for ADM Cycle - Using UserObject for proper layer support
    layer1 = ET.SubElement(root1, 'UserObject', label="Preliminary Phase", id="layer-adm-preliminary")
    ET.SubElement(layer1, 'mxCell', parent="0")
    
    layer2 = ET.SubElement(root1, 'UserObject', label="Phases A-B (Vision and Business)", id="layer-adm-vision-business")
    ET.SubElement(layer2, 'mxCell', parent="0")
    
    layer3 = ET.SubElement(root1, 'UserObject', label="Phases C-D (Systems and Technology)", id="layer-adm-systems-tech")
    ET.SubElement(layer3, 'mxCell', parent="0")
    
    layer4 = ET.SubElement(root1, 'UserObject', label="Phases E-F (Implementation)", id="layer-adm-implementation")
    ET.SubElement(layer4, 'mxCell', parent="0")
    
    layer5 = ET.SubElement(root1, 'UserObject', label="Phases G-H (Governance and Change)", id="layer-adm-governance")
    ET.SubElement(layer5, 'mxCell', parent="0")
    
    layer6 = ET.SubElement(root1, 'UserObject', label="Requirements Management", id="layer-adm-requirements")
    ET.SubElement(layer6, 'mxCell', parent="0")
    
    layer7 = ET.SubElement(root1, 'UserObject', label="Notes and Documentation", id="layer-adm-annotations")
    ET.SubElement(layer7, 'mxCell', parent="0")
    
    # Title
    title_id = "adm-title"
    ET.SubElement(root1, 'mxCell', id=title_id, value="TOGAF ADM Cycle - Enhanced View", 
                  style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;whiteSpace=wrap;rounded=0;fontSize=24;fontStyle=1", 
                  vertex="1", parent="layer-adm-vision-business")
    ET.SubElement(root1, 'mxGeometry', **{"as": "geometry", "x": "350", "y": "20", "width": "469", "height": "40"}, parent=title_id)
    
    # Central Requirements Management (on its own layer)
    req_id = "adm-req"
    ET.SubElement(root1, 'mxCell', id=req_id, value="Requirements\\nManagement\\n(Central to all phases)", 
                  style="ellipse;whiteSpace=wrap;html=1;aspect=fixed;fillColor=#f5f5f5;strokeColor=#666666;fontStyle=1;fontSize=13", 
                  vertex="1", parent="layer-adm-requirements")
    ET.SubElement(root1, 'mxGeometry', **{"as": "geometry", "x": "484", "y": "313", "width": "200", "height": "200"}, parent=req_id)
    
    # ADM Phases organized by layer
    phases = [
        # Layer 1: Preliminary
        ("Preliminary", "A0", 584, 133, "#E1F5FF", "layer-adm-preliminary"),
        # Layer 2: Vision & Business
        ("A: Vision", "A", 734, 213, "#FFF9C4", "layer-adm-vision-business"),
        ("B: Business", "B", 784, 363, "#FFE0B2", "layer-adm-vision-business"),
        # Layer 3: Systems & Technology
        ("C: Information\\nSystems", "C", 734, 513, "#BBDEFB", "layer-adm-systems-tech"),
        ("D: Technology", "D", 584, 593, "#D1C4E9", "layer-adm-systems-tech"),
        # Layer 4: Implementation
        ("E: Opportunities", "E", 434, 593, "#C8E6C9", "layer-adm-implementation"),
        ("F: Migration\\nPlanning", "F", 284, 513, "#B2DFDB", "layer-adm-implementation"),
        # Layer 5: Governance
        ("G: Governance", "G", 234, 363, "#CFD8DC", "layer-adm-governance"),
        ("H: Architecture\\nChange", "H", 284, 213, "#FFCCBC", "layer-adm-governance")
    ]
    
    phase_cells = {}
    for name, pid, x, y, color, layer in phases:
        cell_id = f"adm-phase-{pid}"
        phase_cells[pid] = cell_id
        ET.SubElement(root1, 'mxCell', id=cell_id, value=name, 
                      style=f"rounded=1;whiteSpace=wrap;html=1;fillColor={color};strokeColor=#666666;fontStyle=1;fontSize=11", 
                      vertex="1", parent=layer)
        ET.SubElement(root1, 'mxGeometry', **{"as": "geometry", "x": str(x), "y": str(y), "width": "120", "height": "60"}, parent=cell_id)
    
    # Arrows with labels - organized on appropriate layers
    connections = [
        ("A0", "A", "Define\\nScope", "layer-adm-vision-business"),
        ("A", "B", "Business\\nRequirements", "layer-adm-vision-business"),
        ("B", "C", "Application\\nNeeds", "layer-adm-systems-tech"),
        ("C", "D", "Technology\\nRequirements", "layer-adm-systems-tech"),
        ("D", "E", "Solution\\nOptions", "layer-adm-implementation"),
        ("E", "F", "Migration\\nPlan", "layer-adm-implementation"),
        ("F", "G", "Implement\\nand Govern", "layer-adm-governance"),
        ("G", "H", "Change\\nRequests", "layer-adm-governance"),
        ("H", "A0", "Update\\nFramework", "layer-adm-preliminary")
    ]
    
    arrow_count = 0
    for source, target, label, layer in connections:
        arrow_id = f"adm-arrow-{arrow_count}"
        arrow_count += 1
        ET.SubElement(root1, 'mxCell', id=arrow_id, value=label, 
                      style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeWidth=2;endArrow=classic;endFill=1;fontSize=9", 
                      edge="1", parent=layer, source=phase_cells[source], target=phase_cells[target])
        ET.SubElement(root1, 'mxGeometry', **{"as": "geometry", "relative": "1"}, parent=arrow_id)
    
    # Documentation notes
    notes_id = "adm-notes"
    ET.SubElement(root1, 'mxCell', id=notes_id, 
                  value="Layer Organization:\\n• Layer 1: Preliminary (Foundation)\\n• Layer 2: Vision and Business (A-B)\\n• Layer 3: Systems and Tech (C-D)\\n• Layer 4: Implementation (E-F)\\n• Layer 5: Governance (G-H)\\n• Layer 6: Requirements (Central)\\n• Layer 7: Documentation", 
                  style="shape=note;whiteSpace=wrap;html=1;backgroundOutline=1;darkOpacity=0.05;fillColor=#ffffcc;strokeColor=#B8B800;align=left;verticalAlign=top;fontSize=10", 
                  vertex="1", parent="layer-adm-annotations")
    ET.SubElement(root1, 'mxGeometry', **{"as": "geometry", "x": "50", "y": "50", "width": "280", "height": "150"}, parent=notes_id)
    
    # Key deliverables legend
    legend_id = "adm-legend"
    ET.SubElement(root1, 'mxCell', id=legend_id, 
                  value="Key Deliverables per Phase:\\nA: Architecture Vision, Stakeholder Map\\nB: Business Architecture, Capability Model\\nC: Application Architecture, Data Model\\nD: Technology Architecture, Standards\\nE: Solution Concepts, Work Packages\\nF: Migration Roadmap, Timeline\\nG: Architecture Contracts, Compliance\\nH: Change Requests, Updates", 
                  style="rounded=1;whiteSpace=wrap;html=1;fillColor=#e8f5e9;strokeColor=#4CAF50;align=left;verticalAlign=top;fontSize=10", 
                  vertex="1", parent="layer-adm-annotations")
    ET.SubElement(root1, 'mxGeometry', **{"as": "geometry", "x": "50", "y": "650", "width": "300", "height": "150"}, parent=legend_id)
    
    # =============================================================================
    # TAB 2: ARCHITECTURE DOMAINS - Enhanced with 8 layers
    # =============================================================================
    diagram2 = ET.SubElement(mxfile, 'diagram', id="arch-domains", name="Architecture Domains")
    mxGraphModel2 = ET.SubElement(diagram2, 'mxGraphModel', dx="1422", dy="794", grid="1", 
                                   gridSize="10", guides="1", tooltips="1", connect="1", 
                                   arrows="1", fold="1", page="1", pageScale="1", pageWidth="1169", 
                                   pageHeight="827")
    root2 = ET.SubElement(mxGraphModel2, 'root')
    ET.SubElement(root2, 'mxCell', id="0")
    ET.SubElement(root2, 'mxCell', id="1", parent="0")
    
    # 8 Layers for Architecture Domains - Using UserObject
    l1 = ET.SubElement(root2, 'UserObject', label="Business - Structure", id="layer-business-structure")
    ET.SubElement(l1, 'mxCell', parent="0")
    
    l2 = ET.SubElement(root2, 'UserObject', label="Business - Processes", id="layer-business-processes")
    ET.SubElement(l2, 'mxCell', parent="0")
    
    l3 = ET.SubElement(root2, 'UserObject', label="Data - Entities and Models", id="layer-data-entities")
    ET.SubElement(l3, 'mxCell', parent="0")
    
    l4 = ET.SubElement(root2, 'UserObject', label="Data - Flows and Governance", id="layer-data-flows")
    ET.SubElement(l4, 'mxCell', parent="0")
    
    l5 = ET.SubElement(root2, 'UserObject', label="Application - Portfolio", id="layer-application-portfolio")
    ET.SubElement(l5, 'mxCell', parent="0")
    
    l6 = ET.SubElement(root2, 'UserObject', label="Application - Integration", id="layer-application-integration")
    ET.SubElement(l6, 'mxCell', parent="0")
    
    l7 = ET.SubElement(root2, 'UserObject', label="Technology - Infrastructure", id="layer-technology-infrastructure")
    ET.SubElement(l7, 'mxCell', parent="0")
    
    l8 = ET.SubElement(root2, 'UserObject', label="Cross-Domain Relationships", id="layer-cross-domain-links")
    ET.SubElement(l8, 'mxCell', parent="0")
    
    # Title
    title2_id = "domains-title"
    ET.SubElement(root2, 'mxCell', id=title2_id, value="Architecture Domains - Enhanced Layer View", 
                  style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;whiteSpace=wrap;rounded=0;fontSize=24;fontStyle=1", 
                  vertex="1", parent="layer-business-structure")
    ET.SubElement(root2, 'mxGeometry', **{"as": "geometry", "x": "300", "y": "20", "width": "569", "height": "40"}, parent=title2_id)
    
    # Business Architecture - Split into structure and processes
    # Business Structure Layer
    biz_struct_id = "biz-struct"
    ET.SubElement(root2, 'mxCell', id=biz_struct_id, value="Business Architecture\\n\\nStructure:\\n• Organizational units\\n• Business roles\\n• Business actors\\n• Locations", 
                  style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFE0B2;strokeColor=#666666;fontStyle=1;fontSize=12;align=left;verticalAlign=top", 
                  vertex="1", parent="layer-business-structure")
    ET.SubElement(root2, 'mxGeometry', **{"as": "geometry", "x": "100", "y": "100", "width": "400", "height": "150"}, parent=biz_struct_id)
    
    # Business Processes Layer
    biz_proc_id = "biz-proc"
    ET.SubElement(root2, 'mxCell', id=biz_proc_id, value="Business Processes:\\n• Business processes\\n• Business functions\\n• Business services\\n• Value streams\\n• Business capabilities", 
                  style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFCC80;strokeColor=#666666;fontSize=11;align=left;verticalAlign=top", 
                  vertex="1", parent="layer-business-processes")
    ET.SubElement(root2, 'mxGeometry', **{"as": "geometry", "x": "100", "y": "270", "width": "400", "height": "120"}, parent=biz_proc_id)
    
    # Data Architecture - Split into entities and flows
    # Data Entities Layer
    data_ent_id = "data-ent"
    ET.SubElement(root2, 'mxCell', id=data_ent_id, value="Data Architecture\\n\\nEntities and Models:\\n• Data entities\\n• Data objects\\n• Logical data model\\n• Data dictionary", 
                  style="rounded=1;whiteSpace=wrap;html=1;fillColor=#BBDEFB;strokeColor=#666666;fontStyle=1;fontSize=12;align=left;verticalAlign=top", 
                  vertex="1", parent="layer-data-entities")
    ET.SubElement(root2, 'mxGeometry', **{"as": "geometry", "x": "620", "y": "100", "width": "400", "height": "150"}, parent=data_ent_id)
    
    # Data Flows Layer
    data_flow_id = "data-flow"
    ET.SubElement(root2, 'mxCell', id=data_flow_id, value="Data Flows and Governance:\\n• Data flows\\n• Data lifecycle\\n• Data quality\\n• Data security\\n• Master data management", 
                  style="rounded=1;whiteSpace=wrap;html=1;fillColor=#90CAF9;strokeColor=#666666;fontSize=11;align=left;verticalAlign=top", 
                  vertex="1", parent="layer-data-flows")
    ET.SubElement(root2, 'mxGeometry', **{"as": "geometry", "x": "620", "y": "270", "width": "400", "height": "120"}, parent=data_flow_id)
    
    # Application Architecture - Split into portfolio and integration
    # Application Portfolio Layer
    app_port_id = "app-port"
    ET.SubElement(root2, 'mxCell', id=app_port_id, value="Application Architecture\\n\\nPortfolio:\\n• Application components\\n• Application services\\n• Application interfaces\\n• Application landscape", 
                  style="rounded=1;whiteSpace=wrap;html=1;fillColor=#D1C4E9;strokeColor=#666666;fontStyle=1;fontSize=12;align=left;verticalAlign=top", 
                  vertex="1", parent="layer-application-portfolio")
    ET.SubElement(root2, 'mxGeometry', **{"as": "geometry", "x": "100", "y": "480", "width": "400", "height": "150"}, parent=app_port_id)
    
    # Application Integration Layer
    app_int_id = "app-int"
    ET.SubElement(root2, 'mxCell', id=app_int_id, value="Integration:\\n• Integration patterns\\n• APIs and web services\\n• Middleware\\n• Message queues\\n• Service orchestration", 
                  style="rounded=1;whiteSpace=wrap;html=1;fillColor=#B39DDB;strokeColor=#666666;fontSize=11;align=left;verticalAlign=top", 
                  vertex="1", parent="layer-application-integration")
    ET.SubElement(root2, 'mxGeometry', **{"as": "geometry", "x": "100", "y": "650", "width": "400", "height": "120"}, parent=app_int_id)
    
    # Technology Architecture - Infrastructure layer
    tech_infra_id = "tech-infra"
    ET.SubElement(root2, 'mxCell', id=tech_infra_id, value="Technology Architecture\\n\\nInfrastructure:\\n• Servers and compute\\n• Storage systems\\n• Networks\\n• Cloud platforms (IaaS, PaaS, SaaS)\\n• System software\\n• Security infrastructure\\n• Monitoring and operations", 
                  style="rounded=1;whiteSpace=wrap;html=1;fillColor=#B2DFDB;strokeColor=#666666;fontStyle=1;fontSize=12;align=left;verticalAlign=top", 
                  vertex="1", parent="layer-technology-infrastructure")
    ET.SubElement(root2, 'mxGeometry', **{"as": "geometry", "x": "620", "y": "480", "width": "400", "height": "290"}, parent=tech_infra_id)
    
    # Cross-domain relationships with detailed labels
    cross_relations = [
        ("biz-struct", "biz-proc", "organizes\\nand executes"),
        ("biz-proc", "data-ent", "creates and\\nuses data"),
        ("biz-proc", "app-port", "supported by\\napplications"),
        ("data-ent", "data-flow", "managed\\nthrough"),
        ("data-ent", "app-port", "accessed\\nvia apps"),
        ("app-port", "app-int", "integrated\\nthrough"),
        ("app-port", "tech-infra", "deployed\\non"),
        ("data-flow", "tech-infra", "stored and\\nprocessed on")
    ]
    
    cross_count = 0
    for source, target, label in cross_relations:
        cross_id = f"cross-{cross_count}"
        cross_count += 1
        ET.SubElement(root2, 'mxCell', id=cross_id, value=label, 
                      style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeWidth=2;endArrow=classic;endFill=1;dashed=1;fontSize=9", 
                      edge="1", parent="layer-cross-domain-links", source=source, target=target)
        ET.SubElement(root2, 'mxGeometry', **{"as": "geometry", "relative": "1"}, parent=cross_id)
    
    # =============================================================================
    # TAB 3: CAPABILITY ASSESSMENT - Enhanced with 6 layers
    # =============================================================================
    diagram3 = ET.SubElement(mxfile, 'diagram', id="capability-assessment", name="Capability Assessment")
    mxGraphModel3 = ET.SubElement(diagram3, 'mxGraphModel', dx="1422", dy="794", grid="1", 
                                   gridSize="10", guides="1", tooltips="1", connect="1", 
                                   arrows="1", fold="1", page="1", pageScale="1", pageWidth="1169", 
                                   pageHeight="827")
    root3 = ET.SubElement(mxGraphModel3, 'root')
    ET.SubElement(root3, 'mxCell', id="0")
    ET.SubElement(root3, 'mxCell', id="1", parent="0")
    
    
    # 6 Layers for Capability Assessment - Using UserObject
    c1 = ET.SubElement(root3, 'UserObject', label="Enterprise Architecture Capabilities", id="layer-cap-ea")
    ET.SubElement(c1, 'mxCell', parent="0")
    
    c2 = ET.SubElement(root3, 'UserObject', label="Domain Architecture Capabilities", id="layer-cap-domain")
    ET.SubElement(c2, 'mxCell', parent="0")
    
    c3 = ET.SubElement(root3, 'UserObject', label="Governance Capabilities", id="layer-cap-governance")
    ET.SubElement(c3, 'mxCell', parent="0")
    
    c4 = ET.SubElement(root3, 'UserObject', label="Delivery Capabilities", id="layer-cap-delivery")
    ET.SubElement(c4, 'mxCell', parent="0")
    
    c5 = ET.SubElement(root3, 'UserObject', label="Gap Analysis", id="layer-cap-gaps")
    ET.SubElement(c5, 'mxCell', parent="0")
    
    c6 = ET.SubElement(root3, 'UserObject', label="Action Plans", id="layer-cap-actions")
    ET.SubElement(c6, 'mxCell', parent="0")
    
    # Title
    title3_id = "capability-title"
    ET.SubElement(root3, 'mxCell', id=title3_id, value="Capability Maturity Assessment - By Layer", 
                  style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;whiteSpace=wrap;rounded=0;fontSize=22;fontStyle=1", 
                  vertex="1", parent="layer-cap-ea")
    ET.SubElement(root3, 'mxGeometry', **{"as": "geometry", "x": "250", "y": "20", "width": "669", "height": "40"}, parent=title3_id)
    
    # Maturity legend
    legend_id = "cap-legend"
    ET.SubElement(root3, 'mxCell', id=legend_id, 
                  value="Maturity Levels:\\nLevel 1: Initial (Ad-hoc)\\nLevel 2: Managed (Repeatable)\\nLevel 3: Defined (Standardized)\\nLevel 4: Quantitatively Managed (Measured)\\nLevel 5: Optimizing (Continuous Improvement)", 
                  style="rounded=1;whiteSpace=wrap;html=1;fillColor=#f5f5f5;strokeColor=#666666;align=left;verticalAlign=top;fontSize=10;fontStyle=1", 
                  vertex="1", parent="layer-cap-ea")
    ET.SubElement(root3, 'mxGeometry', **{"as": "geometry", "x": "50", "y": "80", "width": "280", "height": "130"}, parent=legend_id)
    
    # EA Capabilities
    ea_caps = [
        ("Enterprise Architecture Practice", 2, 4, "layer-cap-ea", 380, 80),
        ("Architecture Framework Management", 2, 3, "layer-cap-ea", 380, 150)
    ]
    
    # Domain Capabilities
    domain_caps = [
        ("Business Architecture", 2, 4, "layer-cap-domain", 380, 220),
        ("Data Architecture", 2, 3, "layer-cap-domain", 380, 290),
        ("Application Architecture", 3, 5, "layer-cap-domain", 380, 360),
        ("Technology Architecture", 3, 4, "layer-cap-domain", 380, 430)
    ]
    
    # Governance Capabilities
    gov_caps = [
        ("Architecture Governance", 2, 3, "layer-cap-governance", 380, 500),
        ("Standards Management", 1, 3, "layer-cap-governance", 380, 570),
        ("Compliance Management", 2, 4, "layer-cap-governance", 380, 640)
    ]
    
    # Delivery Capabilities
    delivery_caps = [
        ("Solution Architecture", 3, 4, "layer-cap-delivery", 380, 710),
        ("Portfolio Management", 2, 4, "layer-cap-delivery", 50, 240),
        ("Change Management", 3, 4, "layer-cap-delivery", 50, 310)
    ]
    
    all_caps = ea_caps + domain_caps + gov_caps + delivery_caps
    
    idx = 0
    for cap_name, current, target, layer, x_pos, y_pos in all_caps:
        # Capability name
        name_id = f"cap-name-{idx}"
        ET.SubElement(root3, 'mxCell', id=name_id, value=cap_name, 
                      style="rounded=0;whiteSpace=wrap;html=1;fillColor=#e1f5fe;strokeColor=#666666;fontStyle=1;fontSize=11;align=left", 
                      vertex="1", parent=layer)
        ET.SubElement(root3, 'mxGeometry', **{"as": "geometry", "x": str(x_pos), "y": str(y_pos), "width": "220", "height": "50"}, parent=name_id)
        
        # Current state
        current_color = "#ffccbc" if current <= 2 else "#fff9c4"
        current_id = f"cap-current-{idx}"
        ET.SubElement(root3, 'mxCell', id=current_id, value=f"Current\\nL{current}", 
                      style=f"rounded=0;whiteSpace=wrap;html=1;fillColor={current_color};strokeColor=#666666;fontSize=10;fontStyle=1", 
                      vertex="1", parent=layer)
        ET.SubElement(root3, 'mxGeometry', **{"as": "geometry", "x": str(x_pos + 240), "y": str(y_pos), "width": "80", "height": "50"}, parent=current_id)
        
        # Target state
        target_color = "#c8e6c9" if target >= 4 else "#fff9c4"
        target_id = f"cap-target-{idx}"
        ET.SubElement(root3, 'mxCell', id=target_id, value=f"Target\\nL{target}", 
                      style=f"rounded=0;whiteSpace=wrap;html=1;fillColor={target_color};strokeColor=#666666;fontSize=10;fontStyle=1", 
                      vertex="1", parent=layer)
        ET.SubElement(root3, 'mxGeometry', **{"as": "geometry", "x": str(x_pos + 340), "y": str(y_pos), "width": "80", "height": "50"}, parent=target_id)
        
        # Gap indicator on gap layer
        if target > current:
            gap_id = f"cap-gap-{idx}"
            gap_value = target - current
            gap_color = "#ffebee" if gap_value >= 2 else "#fff3e0"
            ET.SubElement(root3, 'mxCell', id=gap_id, value=f"Gap: +{gap_value}\\nlevels", 
                          style=f"rounded=1;whiteSpace=wrap;html=1;fillColor={gap_color};strokeColor=#c62828;fontSize=9;fontStyle=1", 
                          vertex="1", parent="layer-cap-gaps")
            ET.SubElement(root3, 'mxGeometry', **{"as": "geometry", "x": str(x_pos + 440), "y": str(y_pos + 5), "width": "90", "height": "40"}, parent=gap_id)
            
            # Action needed on actions layer
            action_id = f"cap-action-{idx}"
            action_text = "High Priority" if gap_value >= 2 else "Plan upgrade"
            ET.SubElement(root3, 'mxCell', id=action_id, value=action_text, 
                          style="rounded=1;whiteSpace=wrap;html=1;fillColor=#e3f2fd;strokeColor=#1976D2;fontSize=9", 
                          vertex="1", parent="layer-cap-actions")
            ET.SubElement(root3, 'mxGeometry', **{"as": "geometry", "x": str(x_pos + 550), "y": str(y_pos + 10), "width": "100", "height": "30"}, parent=action_id)
        
        idx += 1
    
    # =============================================================================
    # TAB 4: MIGRATION ROADMAP - Enhanced with 7 layers
    # =============================================================================
    diagram4 = ET.SubElement(mxfile, 'diagram', id="migration-roadmap", name="Migration Roadmap")
    mxGraphModel4 = ET.SubElement(diagram4, 'mxGraphModel', dx="1422", dy="794", grid="1", 
                                   gridSize="10", guides="1", tooltips="1", connect="1", 
                                   arrows="1", fold="1", page="1", pageScale="1", pageWidth="1169", 
                                   pageHeight="827")
    root4 = ET.SubElement(mxGraphModel4, 'root')
    ET.SubElement(root4, 'mxCell', id="0")
    ET.SubElement(root4, 'mxCell', id="1", parent="0")
    
    
    # 7 Layers for Migration Roadmap - Using UserObject
    r1 = ET.SubElement(root4, 'UserObject', label="Timeline", id="layer-roadmap-timeline")
    ET.SubElement(r1, 'mxCell', parent="0")
    
    r2 = ET.SubElement(root4, 'UserObject', label="Foundation Initiatives", id="layer-roadmap-foundation")
    ET.SubElement(r2, 'mxCell', parent="0")
    
    r3 = ET.SubElement(root4, 'UserObject', label="Quick Wins", id="layer-roadmap-quick-wins")
    ET.SubElement(r3, 'mxCell', parent="0")
    
    r4 = ET.SubElement(root4, 'UserObject', label="Strategic Initiatives", id="layer-roadmap-strategic")
    ET.SubElement(r4, 'mxCell', parent="0")
    
    r5 = ET.SubElement(root4, 'UserObject', label="Dependencies", id="layer-roadmap-dependencies")
    ET.SubElement(r5, 'mxCell', parent="0")
    
    r6 = ET.SubElement(root4, 'UserObject', label="Resources and Budget", id="layer-roadmap-resources")
    ET.SubElement(r6, 'mxCell', parent="0")
    
    r7 = ET.SubElement(root4, 'UserObject', label="Risks and Mitigation", id="layer-roadmap-risks")
    ET.SubElement(r7, 'mxCell', parent="0")
    
    # Title
    title4_id = "roadmap-title"
    ET.SubElement(root4, 'mxCell', id=title4_id, value="Architecture Migration Roadmap - Multi-Layer View", 
                  style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;whiteSpace=wrap;rounded=0;fontSize=22;fontStyle=1", 
                  vertex="1", parent="layer-roadmap-timeline")
    ET.SubElement(root4, 'mxGeometry', **{"as": "geometry", "x": "250", "y": "20", "width": "669", "height": "40"}, parent=title4_id)
    
    # Timeline quarters
    quarters = ["Q1 2025", "Q2 2025", "Q3 2025", "Q4 2025"]
    for idx, quarter in enumerate(quarters):
        q_id = f"quarter-{idx}"
        x_pos = 80 + (idx * 260)
        ET.SubElement(root4, 'mxCell', id=q_id, value=quarter, 
                      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#e3f2fd;strokeColor=#1976D2;fontStyle=1;fontSize=14", 
                      vertex="1", parent="layer-roadmap-timeline")
        ET.SubElement(root4, 'mxGeometry', **{"as": "geometry", "x": str(x_pos), "y": "80", "width": "240", "height": "35"}, parent=q_id)
    
    # Foundation initiatives
    foundation_inits = [
        ("EA Framework Setup", 0, "#C8E6C9", 130),
        ("Architecture Repository", 0, "#C8E6C9", 230),
        ("Governance Setup", 1, "#C8E6C9", 130)
    ]
    
    init_cells = {}
    init_id_counter = 0
    for init_name, quarter_idx, color, y_offset in foundation_inits:
        init_id = f"init-foundation-{init_id_counter}"
        init_cells[init_id] = init_id
        x_pos = 80 + (quarter_idx * 260)
        y_pos = y_offset
        
        ET.SubElement(root4, 'mxCell', id=init_id, value=init_name, 
                      style=f"rounded=1;whiteSpace=wrap;html=1;fillColor={color};strokeColor=#666666;fontSize=11;fontStyle=1", 
                      vertex="1", parent="layer-roadmap-foundation")
        ET.SubElement(root4, 'mxGeometry', **{"as": "geometry", "x": str(x_pos), "y": str(y_pos), "width": "240", "height": "70"}, parent=init_id)
        init_id_counter += 1
    
    # Quick wins
    quick_wins = [
        ("Process Documentation", 0, "#FFF9C4", 330),
        ("Tool Evaluation", 1, "#FFF9C4", 230),
        ("Training Program", 1, "#FFF9C4", 330)
    ]
    
    for init_name, quarter_idx, color, y_offset in quick_wins:
        init_id = f"init-quickwin-{init_id_counter}"
        init_cells[init_id] = init_id
        x_pos = 80 + (quarter_idx * 260)
        y_pos = y_offset
        
        ET.SubElement(root4, 'mxCell', id=init_id, value=init_name, 
                      style=f"rounded=1;whiteSpace=wrap;html=1;fillColor={color};strokeColor=#666666;fontSize=11;fontStyle=1", 
                      vertex="1", parent="layer-roadmap-quick-wins")
        ET.SubElement(root4, 'mxGeometry', **{"as": "geometry", "x": str(x_pos), "y": str(y_pos), "width": "240", "height": "70"}, parent=init_id)
        init_id_counter += 1
    
    # Strategic initiatives
    strategic_inits = [
        ("Target Architecture\\nDefinition", 1, "#BBDEFB", 430),
        ("Gap Analysis", 2, "#BBDEFB", 130),
        ("Migration Planning", 2, "#BBDEFB", 230),
        ("Phase 1\\nImplementation", 2, "#B2DFDB", 330),
        ("Phase 2\\nImplementation", 3, "#B2DFDB", 130),
        ("Optimization", 3, "#CFD8DC", 230)
    ]
    
    for init_name, quarter_idx, color, y_offset in strategic_inits:
        init_id = f"init-strategic-{init_id_counter}"
        init_cells[init_id] = init_id
        x_pos = 80 + (quarter_idx * 260)
        y_pos = y_offset
        
        ET.SubElement(root4, 'mxCell', id=init_id, value=init_name, 
                      style=f"rounded=1;whiteSpace=wrap;html=1;fillColor={color};strokeColor=#666666;fontSize=11;fontStyle=1", 
                      vertex="1", parent="layer-roadmap-strategic")
        ET.SubElement(root4, 'mxGeometry', **{"as": "geometry", "x": str(x_pos), "y": str(y_pos), "width": "240", "height": "70"}, parent=init_id)
        init_id_counter += 1
    
    # Resources layer - budget indicators
    budget_boxes = [
        ("Budget: $200K\\nTeam: 3 FTE", 0, 550),
        ("Budget: $300K\\nTeam: 5 FTE", 1, 550),
        ("Budget: $500K\\nTeam: 8 FTE", 2, 550),
        ("Budget: $400K\\nTeam: 6 FTE", 3, 550)
    ]
    
    for label, quarter_idx, y_pos in budget_boxes:
        budget_id = f"budget-{quarter_idx}"
        x_pos = 80 + (quarter_idx * 260)
        ET.SubElement(root4, 'mxCell', id=budget_id, value=label, 
                      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#E8EAF6;strokeColor=#5C6BC0;fontSize=10;fontStyle=1", 
                      vertex="1", parent="layer-roadmap-resources")
        ET.SubElement(root4, 'mxGeometry', **{"as": "geometry", "x": str(x_pos), "y": str(y_pos), "width": "240", "height": "50"}, parent=budget_id)
    
    # Risks layer
    risk_boxes = [
        ("Risk: Stakeholder\\nbuy-in needed", 0, 630),
        ("Risk: Resource\\navailability", 1, 630),
        ("Risk: Technical\\ncomplexity", 2, 630),
        ("Risk: Change\\nresistance", 3, 630)
    ]
    
    for label, quarter_idx, y_pos in risk_boxes:
        risk_id = f"risk-{quarter_idx}"
        x_pos = 80 + (quarter_idx * 260)
        ET.SubElement(root4, 'mxCell', id=risk_id, value=label, 
                      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFEBEE;strokeColor=#E57373;fontSize=9", 
                      vertex="1", parent="layer-roadmap-risks")
        ET.SubElement(root4, 'mxGeometry', **{"as": "geometry", "x": str(x_pos), "y": str(y_pos), "width": "240", "height": "50"}, parent=risk_id)
    
    # =============================================================================
    # TAB 5: STAKEHOLDER ENGAGEMENT - New enhanced tab with 6 layers
    # =============================================================================
    diagram5 = ET.SubElement(mxfile, 'diagram', id="stakeholder-engagement", name="Stakeholder Engagement")
    mxGraphModel5 = ET.SubElement(diagram5, 'mxGraphModel', dx="1422", dy="794", grid="1", 
                                   gridSize="10", guides="1", tooltips="1", connect="1", 
                                   arrows="1", fold="1", page="1", pageScale="1", pageWidth="1169", 
                                   pageHeight="827")
    root5 = ET.SubElement(mxGraphModel5, 'root')
    ET.SubElement(root5, 'mxCell', id="0")
    ET.SubElement(root5, 'mxCell', id="1", parent="0")
    
    
    # 6 Layers for Stakeholder Engagement - Using UserObject
    s1 = ET.SubElement(root5, 'UserObject', label="Executive Stakeholders", id="layer-stake-executive")
    ET.SubElement(s1, 'mxCell', parent="0")
    
    s2 = ET.SubElement(root5, 'UserObject', label="Business Stakeholders", id="layer-stake-business")
    ET.SubElement(s2, 'mxCell', parent="0")
    
    s3 = ET.SubElement(root5, 'UserObject', label="Technical Stakeholders", id="layer-stake-technical")
    ET.SubElement(s3, 'mxCell', parent="0")
    
    s4 = ET.SubElement(root5, 'UserObject', label="Stakeholder Concerns", id="layer-stake-concerns")
    ET.SubElement(s4, 'mxCell', parent="0")
    
    s5 = ET.SubElement(root5, 'UserObject', label="Communication Plan", id="layer-stake-communication")
    ET.SubElement(s5, 'mxCell', parent="0")
    
    s6 = ET.SubElement(root5, 'UserObject', label="Influence and Power", id="layer-stake-influence")
    ET.SubElement(s6, 'mxCell', parent="0")
    
    # Title
    title5_id = "stake-title"
    ET.SubElement(root5, 'mxCell', id=title5_id, value="Stakeholder Engagement and Communication", 
                  style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;whiteSpace=wrap;rounded=0;fontSize=22;fontStyle=1", 
                  vertex="1", parent="layer-stake-executive")
    ET.SubElement(root5, 'mxGeometry', **{"as": "geometry", "x": "250", "y": "20", "width": "669", "height": "40"}, parent=title5_id)
    
    # Executive stakeholders
    exec_stakes = [
        ("CEO / CIO", "Strategic direction\\nFunding decisions", "High", 100, 100),
        ("CFO", "Budget approval\\nROI expectations", "High", 400, 100),
        ("Board", "Governance oversight\\nRisk management", "High", 700, 100)
    ]
    
    for name, concerns, power, x_pos, y_pos in exec_stakes:
        stake_id = f"stake-exec-{name.replace(' ', '-').replace('/', '-')}"
        ET.SubElement(root5, 'mxCell', id=stake_id, value=f"{name}\\n\\nConcerns:\\n{concerns}\\n\\nPower: {power}", 
                      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFCCBC;strokeColor=#BF360C;fontSize=10;align=left;verticalAlign=top;fontStyle=1", 
                      vertex="1", parent="layer-stake-executive")
        ET.SubElement(root5, 'mxGeometry', **{"as": "geometry", "x": str(x_pos), "y": str(y_pos), "width": "250", "height": "120"}, parent=stake_id)
    
    # Business stakeholders
    biz_stakes = [
        ("Business Unit Leaders", "Process efficiency\\nBusiness capabilities", "Medium", 100, 250),
        ("Product Managers", "Product roadmap\\nFeature priorities", "Medium", 400, 250),
        ("Operations", "Service quality\\nOperational stability", "Medium", 700, 250)
    ]
    
    for name, concerns, power, x_pos, y_pos in biz_stakes:
        stake_id = f"stake-biz-{name.replace(' ', '-')}"
        ET.SubElement(root5, 'mxCell', id=stake_id, value=f"{name}\\n\\nConcerns:\\n{concerns}\\n\\nPower: {power}", 
                      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFE0B2;strokeColor=#E65100;fontSize=10;align=left;verticalAlign=top", 
                      vertex="1", parent="layer-stake-business")
        ET.SubElement(root5, 'mxGeometry', **{"as": "geometry", "x": str(x_pos), "y": str(y_pos), "width": "250", "height": "120"}, parent=stake_id)
    
    # Technical stakeholders
    tech_stakes = [
        ("Enterprise Architects", "Framework alignment\\nStandards", "High", 100, 400),
        ("Solution Architects", "Implementation feasibility\\nTechnical design", "Medium", 400, 400),
        ("Developers", "Development effort\\nTool availability", "Low", 700, 400),
        ("Infrastructure Team", "Platform stability\\nScalability", "Medium", 100, 550),
        ("Security Team", "Security compliance\\nRisk mitigation", "High", 400, 550)
    ]
    
    for name, concerns, power, x_pos, y_pos in tech_stakes:
        stake_id = f"stake-tech-{name.replace(' ', '-')}"
        ET.SubElement(root5, 'mxCell', id=stake_id, value=f"{name}\\n\\nConcerns:\\n{concerns}\\n\\nPower: {power}", 
                      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#BBDEFB;strokeColor=#1565C0;fontSize=10;align=left;verticalAlign=top", 
                      vertex="1", parent="layer-stake-technical")
        ET.SubElement(root5, 'mxGeometry', **{"as": "geometry", "x": str(x_pos), "y": str(y_pos), "width": "250", "height": "120"}, parent=stake_id)
    
    # Communication plan
    comm_plan_id = "comm-plan"
    ET.SubElement(root5, 'mxCell', id=comm_plan_id, 
                  value="Communication Plan:\\n\\nExecutive: Monthly steering committee\\nBusiness: Bi-weekly workshops\\nTechnical: Weekly architecture forums\\n\\nChannels:\\n• Email updates\\n• SharePoint repository\\n• Town halls (quarterly)", 
                  style="rounded=1;whiteSpace=wrap;html=1;fillColor=#E8F5E9;strokeColor=#4CAF50;fontSize=10;align=left;verticalAlign=top;fontStyle=1", 
                  vertex="1", parent="layer-stake-communication")
    ET.SubElement(root5, 'mxGeometry', **{"as": "geometry", "x": "700", "y": "550", "width": "250", "height": "220"}, parent=comm_plan_id)
    
    # Convert to string
    tree = ET.ElementTree(mxfile)
    ET.indent(tree, space="  ")
    
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(mxfile, encoding='unicode')


def main():
    if len(sys.argv) != 2:
        print("Usage: create_opengroup_drawio_template_v2.py <output_path>")
        sys.exit(1)
    
    output_path = Path(sys.argv[1])
    
    # Generate DrawIO content
    drawio_content = create_togaf_drawio_template_v2()
    
    # Write to file
    output_path.write_text(drawio_content, encoding='utf-8')
    
    file_size = output_path.stat().st_size
    print(f"✓ TOGAF/Open Group DrawIO Enhanced V2 template created: {output_path}")
    print(f"  File size: {file_size:,} bytes")
    print(f"  Tabs: 5 with MAXIMIZED layers")
    print(f"  - Tab 1 (ADM Cycle): 7 layers")
    print(f"  - Tab 2 (Architecture Domains): 8 layers")
    print(f"  - Tab 3 (Capability Assessment): 6 layers")
    print(f"  - Tab 4 (Migration Roadmap): 7 layers")
    print(f"  - Tab 5 (Stakeholder Engagement): 6 layers")
    print(f"  Total: 34 layers across 5 tabs")


if __name__ == "__main__":
    main()
