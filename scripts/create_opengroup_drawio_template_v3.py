#!/usr/bin/env -S uv run --quiet --script
# /// script
# dependencies = []
# ///

"""
TOGAF/Open Group Strategy DrawIO Template Generator - V3 with Fixed Layers
Creates proper DrawIO layers that are visible in the layers panel
"""

import sys
from pathlib import Path


def create_togaf_drawio_v3() -> str:
    """Create DrawIO template with properly formatted layers."""
    
    # Start with XML declaration and mxfile root
    xml_parts = ['<?xml version="1.0" encoding="UTF-8"?>']
    xml_parts.append('<mxfile host="app.diagrams.net" modified="2026-01-24T14:30:00.000Z" agent="Template Generator" version="22.0.0" type="device">')
    
    # =============================================================================
    # TAB 1: TOGAF ADM CYCLE with 7 layers
    # =============================================================================
    xml_parts.append('  <diagram id="adm-cycle" name="TOGAF ADM Cycle">')
    xml_parts.append('    <mxGraphModel dx="1422" dy="794" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1169" pageHeight="827">')
    xml_parts.append('      <root>')
    xml_parts.append('        <mxCell id="0"/>')
    xml_parts.append('        <mxCell id="1" parent="0"/>')
    
    # Define 7 layers for ADM Cycle
    layers_tab1 = [
        ('layer-adm-preliminary', 'Preliminary Phase'),
        ('layer-adm-vision-business', 'Phases A-B (Vision and Business)'),
        ('layer-adm-systems-tech', 'Phases C-D (Systems and Technology)'),
        ('layer-adm-implementation', 'Phases E-F (Implementation)'),
        ('layer-adm-governance', 'Phases G-H (Governance and Change)'),
        ('layer-adm-requirements', 'Requirements Management'),
        ('layer-adm-annotations', 'Notes and Documentation'),
    ]
    
    for layer_id, layer_name in layers_tab1:
        xml_parts.append(f'        <UserObject label="{layer_name}" id="{layer_id}">')
        xml_parts.append('          <mxCell parent="0"/>')
        xml_parts.append('        </UserObject>')
    
    # Add title on vision-business layer
    xml_parts.append('        <mxCell id="adm-title" value="TOGAF ADM Cycle - Enhanced with Layers" style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;whiteSpace=wrap;rounded=0;fontSize=24;fontStyle=1" vertex="1" parent="layer-adm-vision-business">')
    xml_parts.append('          <mxGeometry x="300" y="20" width="569" height="40" as="geometry"/>')
    xml_parts.append('        </mxCell>')
    
    # Central Requirements Management
    xml_parts.append('        <mxCell id="adm-req" value="Requirements&lt;br&gt;Management&lt;br&gt;(Central)" style="ellipse;whiteSpace=wrap;html=1;aspect=fixed;fillColor=#f5f5f5;strokeColor=#666666;fontStyle=1;fontSize=13" vertex="1" parent="layer-adm-requirements">')
    xml_parts.append('          <mxGeometry x="484" y="313" width="200" height="200" as="geometry"/>')
    xml_parts.append('        </mxCell>')
    
    # ADM Phases
    phases = [
        ('adm-phase-A0', 'Preliminary', 584, 133, '#E1F5FF', 'layer-adm-preliminary'),
        ('adm-phase-A', 'A: Vision', 734, 213, '#FFF9C4', 'layer-adm-vision-business'),
        ('adm-phase-B', 'B: Business', 784, 363, '#FFE0B2', 'layer-adm-vision-business'),
        ('adm-phase-C', 'C: Info Systems', 734, 513, '#BBDEFB', 'layer-adm-systems-tech'),
        ('adm-phase-D', 'D: Technology', 584, 593, '#D1C4E9', 'layer-adm-systems-tech'),
        ('adm-phase-E', 'E: Opportunities', 434, 593, '#C8E6C9', 'layer-adm-implementation'),
        ('adm-phase-F', 'F: Migration', 284, 513, '#B2DFDB', 'layer-adm-implementation'),
        ('adm-phase-G', 'G: Governance', 234, 363, '#CFD8DC', 'layer-adm-governance'),
        ('adm-phase-H', 'H: Change Mgmt', 284, 213, '#FFCCBC', 'layer-adm-governance'),
    ]
    
    for cell_id, name, x, y, color, parent in phases:
        xml_parts.append(f'        <mxCell id="{cell_id}" value="{name}" style="rounded=1;whiteSpace=wrap;html=1;fillColor={color};strokeColor=#666666;fontStyle=1;fontSize=11" vertex="1" parent="{parent}">')
        xml_parts.append(f'          <mxGeometry x="{x}" y="{y}" width="120" height="60" as="geometry"/>')
        xml_parts.append('        </mxCell>')
    
    # Notes
    xml_parts.append('        <mxCell id="adm-notes" value="Use View → Layers to toggle visibility&lt;br&gt;&lt;br&gt;7 Layers:&lt;br&gt;• Preliminary Phase&lt;br&gt;• Phases A-B&lt;br&gt;• Phases C-D&lt;br&gt;• Phases E-F&lt;br&gt;• Phases G-H&lt;br&gt;• Requirements&lt;br&gt;• Notes" style="shape=note;whiteSpace=wrap;html=1;backgroundOutline=1;darkOpacity=0.05;fillColor=#ffffcc;strokeColor=#B8B800;align=left;verticalAlign=top;fontSize=10" vertex="1" parent="layer-adm-annotations">')
    xml_parts.append('          <mxGeometry x="50" y="50" width="250" height="180" as="geometry"/>')
    xml_parts.append('        </mxCell>')
    
    xml_parts.append('      </root>')
    xml_parts.append('    </mxGraphModel>')
    xml_parts.append('  </diagram>')
    
    # =============================================================================
    # TAB 2: ARCHITECTURE DOMAINS with 8 layers
    # =============================================================================
    xml_parts.append('  <diagram id="arch-domains" name="Architecture Domains">')
    xml_parts.append('    <mxGraphModel dx="1422" dy="794" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1169" pageHeight="827">')
    xml_parts.append('      <root>')
    xml_parts.append('        <mxCell id="0"/>')
    xml_parts.append('        <mxCell id="1" parent="0"/>')
    
    # Define 8 layers for Architecture Domains
    layers_tab2 = [
        ('layer-business-structure', 'Business - Structure'),
        ('layer-business-processes', 'Business - Processes'),
        ('layer-data-entities', 'Data - Entities'),
        ('layer-data-flows', 'Data - Flows'),
        ('layer-application-portfolio', 'Application - Portfolio'),
        ('layer-application-integration', 'Application - Integration'),
        ('layer-technology-infrastructure', 'Technology - Infrastructure'),
        ('layer-cross-domain', 'Cross-Domain Relationships'),
    ]
    
    for layer_id, layer_name in layers_tab2:
        xml_parts.append(f'        <UserObject label="{layer_name}" id="{layer_id}">')
        xml_parts.append('          <mxCell parent="0"/>')
        xml_parts.append('        </UserObject>')
    
    # Add title
    xml_parts.append('        <mxCell id="domains-title" value="Architecture Domains - Layer View" style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;whiteSpace=wrap;rounded=0;fontSize=24;fontStyle=1" vertex="1" parent="layer-business-structure">')
    xml_parts.append('          <mxGeometry x="250" y="20" width="669" height="40" as="geometry"/>')
    xml_parts.append('        </mxCell>')
    
    # Domain boxes
    domains = [
        ('biz-struct', 'Business Architecture&lt;br&gt;&lt;br&gt;Structure:&lt;br&gt;• Org units&lt;br&gt;• Roles&lt;br&gt;• Locations', 100, 100, '#FFE0B2', 'layer-business-structure'),
        ('biz-proc', 'Business Processes:&lt;br&gt;• Processes&lt;br&gt;• Functions&lt;br&gt;• Capabilities', 100, 270, '#FFCC80', 'layer-business-processes'),
        ('data-ent', 'Data Architecture&lt;br&gt;&lt;br&gt;Entities:&lt;br&gt;• Data objects&lt;br&gt;• Models', 620, 100, '#BBDEFB', 'layer-data-entities'),
        ('data-flow', 'Data Flows:&lt;br&gt;• Lifecycle&lt;br&gt;• Governance', 620, 270, '#90CAF9', 'layer-data-flows'),
        ('app-port', 'Application&lt;br&gt;&lt;br&gt;Portfolio:&lt;br&gt;• Components&lt;br&gt;• Services', 100, 480, '#D1C4E9', 'layer-application-portfolio'),
        ('app-int', 'Integration:&lt;br&gt;• APIs&lt;br&gt;• Middleware', 100, 650, '#B39DDB', 'layer-application-integration'),
        ('tech-infra', 'Technology&lt;br&gt;&lt;br&gt;Infrastructure:&lt;br&gt;• Servers&lt;br&gt;• Cloud&lt;br&gt;• Networks', 620, 480, '#B2DFDB', 'layer-technology-infrastructure'),
    ]
    
    for cell_id, value, x, y, color, parent in domains:
        xml_parts.append(f'        <mxCell id="{cell_id}" value="{value}" style="rounded=1;whiteSpace=wrap;html=1;fillColor={color};strokeColor=#666666;fontStyle=1;fontSize=11;align=left;verticalAlign=top" vertex="1" parent="{parent}">')
        xml_parts.append(f'          <mxGeometry x="{x}" y="{y}" width="400" height="150" as="geometry"/>')
        xml_parts.append('        </mxCell>')
    
    xml_parts.append('      </root>')
    xml_parts.append('    </mxGraphModel>')
    xml_parts.append('  </diagram>')
    
    # =============================================================================
    # TAB 3: CAPABILITY ASSESSMENT with 6 layers
    # =============================================================================
    xml_parts.append('  <diagram id="capability" name="Capability Assessment">')
    xml_parts.append('    <mxGraphModel dx="1422" dy="794" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1169" pageHeight="827">')
    xml_parts.append('      <root>')
    xml_parts.append('        <mxCell id="0"/>')
    xml_parts.append('        <mxCell id="1" parent="0"/>')
    
    # Define 6 layers
    layers_tab3 = [
        ('layer-cap-ea', 'EA Capabilities'),
        ('layer-cap-domain', 'Domain Capabilities'),
        ('layer-cap-governance', 'Governance Capabilities'),
        ('layer-cap-delivery', 'Delivery Capabilities'),
        ('layer-cap-gaps', 'Gap Analysis'),
        ('layer-cap-actions', 'Action Plans'),
    ]
    
    for layer_id, layer_name in layers_tab3:
        xml_parts.append(f'        <UserObject label="{layer_name}" id="{layer_id}">')
        xml_parts.append('          <mxCell parent="0"/>')
        xml_parts.append('        </UserObject>')
    
    # Add title and legend
    xml_parts.append('        <mxCell id="cap-title" value="Capability Maturity Assessment" style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;whiteSpace=wrap;rounded=0;fontSize=22;fontStyle=1" vertex="1" parent="layer-cap-ea">')
    xml_parts.append('          <mxGeometry x="250" y="20" width="669" height="40" as="geometry"/>')
    xml_parts.append('        </mxCell>')
    
    xml_parts.append('        <mxCell id="cap-legend" value="Maturity Levels:&lt;br&gt;L1: Initial&lt;br&gt;L2: Managed&lt;br&gt;L3: Defined&lt;br&gt;L4: Quantitative&lt;br&gt;L5: Optimizing" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#f5f5f5;strokeColor=#666666;align=left;verticalAlign=top;fontSize=10;fontStyle=1" vertex="1" parent="layer-cap-ea">')
    xml_parts.append('          <mxGeometry x="50" y="80" width="200" height="130" as="geometry"/>')
    xml_parts.append('        </mxCell>')
    
    # Sample capability
    xml_parts.append('        <mxCell id="cap-ea-1" value="Enterprise Architecture" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#e1f5fe;strokeColor=#666666;fontStyle=1;fontSize=11" vertex="1" parent="layer-cap-ea">')
    xml_parts.append('          <mxGeometry x="300" y="100" width="200" height="50" as="geometry"/>')
    xml_parts.append('        </mxCell>')
    
    xml_parts.append('        <mxCell id="cap-current" value="Current&lt;br&gt;L2" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#ffccbc;strokeColor=#666666;fontSize=10" vertex="1" parent="layer-cap-ea">')
    xml_parts.append('          <mxGeometry x="520" y="100" width="70" height="50" as="geometry"/>')
    xml_parts.append('        </mxCell>')
    
    xml_parts.append('        <mxCell id="cap-target" value="Target&lt;br&gt;L4" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#c8e6c9;strokeColor=#666666;fontSize=10" vertex="1" parent="layer-cap-ea">')
    xml_parts.append('          <mxGeometry x="610" y="100" width="70" height="50" as="geometry"/>')
    xml_parts.append('        </mxCell>')
    
    xml_parts.append('        <mxCell id="cap-gap" value="Gap: +2" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffebee;strokeColor=#c62828;fontSize=9;fontStyle=1" vertex="1" parent="layer-cap-gaps">')
    xml_parts.append('          <mxGeometry x="700" y="105" width="80" height="40" as="geometry"/>')
    xml_parts.append('        </mxCell>')
    
    xml_parts.append('      </root>')
    xml_parts.append('    </mxGraphModel>')
    xml_parts.append('  </diagram>')
    
    # =============================================================================
    # TAB 4: MIGRATION ROADMAP with 7 layers
    # =============================================================================
    xml_parts.append('  <diagram id="roadmap" name="Migration Roadmap">')
    xml_parts.append('    <mxGraphModel dx="1422" dy="794" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1169" pageHeight="827">')
    xml_parts.append('      <root>')
    xml_parts.append('        <mxCell id="0"/>')
    xml_parts.append('        <mxCell id="1" parent="0"/>')
    
    # Define 7 layers
    layers_tab4 = [
        ('layer-roadmap-timeline', 'Timeline'),
        ('layer-roadmap-foundation', 'Foundation Initiatives'),
        ('layer-roadmap-quick-wins', 'Quick Wins'),
        ('layer-roadmap-strategic', 'Strategic Initiatives'),
        ('layer-roadmap-dependencies', 'Dependencies'),
        ('layer-roadmap-resources', 'Resources'),
        ('layer-roadmap-risks', 'Risks'),
    ]
    
    for layer_id, layer_name in layers_tab4:
        xml_parts.append(f'        <UserObject label="{layer_name}" id="{layer_id}">')
        xml_parts.append('          <mxCell parent="0"/>')
        xml_parts.append('        </UserObject>')
    
    # Add title
    xml_parts.append('        <mxCell id="roadmap-title" value="Architecture Migration Roadmap" style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;whiteSpace=wrap;rounded=0;fontSize=22;fontStyle=1" vertex="1" parent="layer-roadmap-timeline">')
    xml_parts.append('          <mxGeometry x="250" y="20" width="669" height="40" as="geometry"/>')
    xml_parts.append('        </mxCell>')
    
    # Timeline quarters
    for i, quarter in enumerate(['Q1 2025', 'Q2 2025', 'Q3 2025', 'Q4 2025']):
        x_pos = 80 + (i * 260)
        xml_parts.append(f'        <mxCell id="q{i+1}" value="{quarter}" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#e3f2fd;strokeColor=#1976D2;fontStyle=1;fontSize=14" vertex="1" parent="layer-roadmap-timeline">')
        xml_parts.append(f'          <mxGeometry x="{x_pos}" y="80" width="240" height="35" as="geometry"/>')
        xml_parts.append('        </mxCell>')
    
    # Sample initiatives
    xml_parts.append('        <mxCell id="init1" value="EA Framework Setup" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#C8E6C9;strokeColor=#666666;fontSize=11;fontStyle=1" vertex="1" parent="layer-roadmap-foundation">')
    xml_parts.append('          <mxGeometry x="80" y="150" width="240" height="70" as="geometry"/>')
    xml_parts.append('        </mxCell>')
    
    xml_parts.append('        <mxCell id="init2" value="Quick Win: Tool Evaluation" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFF9C4;strokeColor=#666666;fontSize=11;fontStyle=1" vertex="1" parent="layer-roadmap-quick-wins">')
    xml_parts.append('          <mxGeometry x="340" y="150" width="240" height="70" as="geometry"/>')
    xml_parts.append('        </mxCell>')
    
    xml_parts.append('      </root>')
    xml_parts.append('    </mxGraphModel>')
    xml_parts.append('  </diagram>')
    
    # =============================================================================
    # TAB 5: STAKEHOLDER ENGAGEMENT with 6 layers
    # =============================================================================
    xml_parts.append('  <diagram id="stakeholders" name="Stakeholder Engagement">')
    xml_parts.append('    <mxGraphModel dx="1422" dy="794" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1169" pageHeight="827">')
    xml_parts.append('      <root>')
    xml_parts.append('        <mxCell id="0"/>')
    xml_parts.append('        <mxCell id="1" parent="0"/>')
    
    # Define 6 layers
    layers_tab5 = [
        ('layer-stake-executive', 'Executive Stakeholders'),
        ('layer-stake-business', 'Business Stakeholders'),
        ('layer-stake-technical', 'Technical Stakeholders'),
        ('layer-stake-concerns', 'Concerns'),
        ('layer-stake-communication', 'Communication Plan'),
        ('layer-stake-influence', 'Influence Map'),
    ]
    
    for layer_id, layer_name in layers_tab5:
        xml_parts.append(f'        <UserObject label="{layer_name}" id="{layer_id}">')
        xml_parts.append('          <mxCell parent="0"/>')
        xml_parts.append('        </UserObject>')
    
    # Add title
    xml_parts.append('        <mxCell id="stake-title" value="Stakeholder Engagement and Communication" style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;whiteSpace=wrap;rounded=0;fontSize=22;fontStyle=1" vertex="1" parent="layer-stake-executive">')
    xml_parts.append('          <mxGeometry x="200" y="20" width="769" height="40" as="geometry"/>')
    xml_parts.append('        </mxCell>')
    
    # Sample stakeholders
    stakeholders = [
        ('stake-ceo', 'CEO / CIO&lt;br&gt;&lt;br&gt;Concerns:&lt;br&gt;• Strategic direction&lt;br&gt;• Funding', 100, 100, '#FFCCBC', 'layer-stake-executive'),
        ('stake-biz', 'Business Leaders&lt;br&gt;&lt;br&gt;Concerns:&lt;br&gt;• Process efficiency&lt;br&gt;• Capabilities', 100, 300, '#FFE0B2', 'layer-stake-business'),
        ('stake-arch', 'Architects&lt;br&gt;&lt;br&gt;Concerns:&lt;br&gt;• Standards&lt;br&gt;• Framework', 100, 500, '#BBDEFB', 'layer-stake-technical'),
    ]
    
    for cell_id, value, x, y, color, parent in stakeholders:
        xml_parts.append(f'        <mxCell id="{cell_id}" value="{value}" style="rounded=1;whiteSpace=wrap;html=1;fillColor={color};strokeColor=#666666;fontSize=10;align=left;verticalAlign=top;fontStyle=1" vertex="1" parent="{parent}">')
        xml_parts.append(f'          <mxGeometry x="{x}" y="{y}" width="250" height="150" as="geometry"/>')
        xml_parts.append('        </mxCell>')
    
    xml_parts.append('      </root>')
    xml_parts.append('    </mxGraphModel>')
    xml_parts.append('  </diagram>')
    
    # Close mxfile
    xml_parts.append('</mxfile>')
    
    return '\n'.join(xml_parts)


def main():
    if len(sys.argv) != 2:
        print("Usage: create_opengroup_drawio_template_v3.py <output_path>")
        sys.exit(1)
    
    output_path = Path(sys.argv[1])
    
    # Generate DrawIO content
    drawio_content = create_togaf_drawio_v3()
    
    # Write to file
    output_path.write_text(drawio_content, encoding='utf-8')
    
    file_size = output_path.stat().st_size
    print(f"✓ TOGAF/Open Group DrawIO V3 template created: {output_path}")
    print(f"  File size: {file_size:,} bytes")
    print(f"  Tabs: 5 with proper layer support")
    print(f"  - Tab 1 (ADM Cycle): 7 layers")
    print(f"  - Tab 2 (Architecture Domains): 8 layers")
    print(f"  - Tab 3 (Capability Assessment): 6 layers")
    print(f"  - Tab 4 (Migration Roadmap): 7 layers")
    print(f"  - Tab 5 (Stakeholder Engagement): 6 layers")
    print(f"  Total: 34 layers")
    print()
    print("To view layers:")
    print("  1. Open file in DrawIO (https://app.diagrams.net/)")
    print("  2. Go to View → Layers (or Cmd+Shift+L / Ctrl+Shift+L)")
    print("  3. Toggle layer visibility using eye icons")


if __name__ == "__main__":
    main()
