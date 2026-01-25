#!/usr/bin/env python3
# /// script
# dependencies = [
#   "openpyxl>=3.1.0",
# ]
# ///
"""
Create Excel template for ArchiMate customer information capture
"""
import sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

def create_archimate_excel_template(output_path: str = "archimate-customer-template.xlsx"):
    """Create comprehensive Excel template for ArchiMate data collection"""
    
    wb = Workbook()
    
    # Remove default sheet
    if 'Sheet' in wb.sheetnames:
        wb.remove(wb['Sheet'])
    
    # Define color schemes for different layers
    colors = {
        'strategy': 'FFF4C3',
        'business': 'FFE6CC',
        'application': 'B3E5FC',
        'technology': 'C8E6C9',
        'header': '4A4A4A',
        'motivation': 'FFE599'
    }
    
    # Define styles
    header_font = Font(name='Arial', size=12, bold=True, color='FFFFFF')
    header_fill = PatternFill(start_color=colors['header'], end_color=colors['header'], fill_type='solid')
    bold_font = Font(name='Arial', size=10, bold=True)
    normal_font = Font(name='Arial', size=10)
    border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    center_align = Alignment(horizontal='center', vertical='center', wrap_text=True)
    left_align = Alignment(horizontal='left', vertical='top', wrap_text=True)
    
    # 1. Overview Sheet
    ws_overview = wb.create_sheet("Overview")
    ws_overview.merge_cells('A1:G1')
    ws_overview['A1'] = "ArchiMate Customer Information Capture Template"
    ws_overview['A1'].font = Font(name='Arial', size=16, bold=True)
    ws_overview['A1'].alignment = center_align
    
    overview_content = [
        ['', ''],
        ['Purpose:', 'This workbook is designed to capture customer architecture information using ArchiMate framework'],
        ['', ''],
        ['Instructions:', '1. Fill each sheet according to the ArchiMate layer'],
        ['', '2. Use the provided columns to document elements, relationships, and properties'],
        ['', '3. Reference IDs should be unique for each element'],
        ['', '4. Use the Relationships sheet to document connections between elements'],
        ['', ''],
        ['Sheets Overview:', ''],
        ['Strategy Layer', 'Capture resources, capabilities, and strategic goals'],
        ['Business Layer', 'Document business actors, processes, services, and objects'],
        ['Application Layer', 'Record applications, services, interfaces, and data'],
        ['Technology Layer', 'Describe infrastructure, devices, networks, and artifacts'],
        ['Relationships', 'Define connections between all elements across layers'],
        ['Metadata', 'Record project information and stakeholder details'],
    ]
    
    for i, row in enumerate(overview_content, start=2):
        for j, value in enumerate(row, start=1):
            cell = ws_overview.cell(row=i, column=j, value=value)
            if j == 1 and value:
                cell.font = bold_font
    
    ws_overview.column_dimensions['A'].width = 20
    ws_overview.column_dimensions['B'].width = 80
    
    # 2. Strategy Layer Sheet
    ws_strategy = wb.create_sheet("Strategy Layer")
    strategy_headers = ['ID', 'Element Type', 'Name', 'Description', 'Owner', 'Properties', 'Notes']
    strategy_fill = PatternFill(start_color=colors['strategy'], end_color=colors['strategy'], fill_type='solid')
    
    for col, header in enumerate(strategy_headers, start=1):
        cell = ws_strategy.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = center_align
        cell.border = border
    
    # Add example rows
    strategy_examples = [
        ['STR-001', 'Resource', 'Human Resources', 'Skilled development team', 'CTO', '', ''],
        ['STR-002', 'Capability', 'Digital Transformation', 'Ability to modernize systems', 'CEO', 'Maturity: Level 3', ''],
        ['STR-003', 'Course of Action', 'Cloud Migration', 'Move infrastructure to cloud', 'CIO', 'Priority: High', ''],
        ['STR-004', 'Stakeholder', 'IT Director', 'Key decision maker', '', '', ''],
        ['STR-005', 'Driver', 'Cost Reduction', 'Reduce operational costs', '', '', ''],
        ['STR-006', 'Goal', 'Increase Efficiency', 'Improve process efficiency by 30%', '', 'Target: Q4 2026', ''],
    ]
    
    for i, row in enumerate(strategy_examples, start=2):
        for j, value in enumerate(row, start=1):
            cell = ws_strategy.cell(row=i, column=j, value=value)
            cell.border = border
            cell.alignment = left_align
    
    # Set column widths
    ws_strategy.column_dimensions['A'].width = 12
    ws_strategy.column_dimensions['B'].width = 18
    ws_strategy.column_dimensions['C'].width = 25
    ws_strategy.column_dimensions['D'].width = 40
    ws_strategy.column_dimensions['E'].width = 15
    ws_strategy.column_dimensions['F'].width = 25
    ws_strategy.column_dimensions['G'].width = 30
    
    # 3. Business Layer Sheet
    ws_business = wb.create_sheet("Business Layer")
    business_headers = ['ID', 'Element Type', 'Name', 'Description', 'Owner/Responsible', 'Properties', 'Notes']
    business_fill = PatternFill(start_color=colors['business'], end_color=colors['business'], fill_type='solid')
    
    for col, header in enumerate(business_headers, start=1):
        cell = ws_business.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = business_fill
        cell.alignment = center_align
        cell.border = border
    
    business_examples = [
        ['BUS-001', 'Business Actor', 'Sales Department', 'Sales organization unit', 'VP Sales', '', ''],
        ['BUS-002', 'Business Role', 'Account Manager', 'Manages customer accounts', 'Sales Manager', '', ''],
        ['BUS-003', 'Business Process', 'Order Processing', 'Process customer orders', 'Operations Manager', 'Cycle Time: 2 days', ''],
        ['BUS-004', 'Business Function', 'Customer Management', 'Manage customer relationships', 'CRM Manager', '', ''],
        ['BUS-005', 'Business Service', 'Order Fulfillment', 'Complete customer orders', '', 'SLA: 99.5%', ''],
        ['BUS-006', 'Business Object', 'Customer Order', 'Order document/data', '', '', ''],
    ]
    
    for i, row in enumerate(business_examples, start=2):
        for j, value in enumerate(row, start=1):
            cell = ws_business.cell(row=i, column=j, value=value)
            cell.border = border
            cell.alignment = left_align
    
    ws_business.column_dimensions['A'].width = 12
    ws_business.column_dimensions['B'].width = 20
    ws_business.column_dimensions['C'].width = 25
    ws_business.column_dimensions['D'].width = 40
    ws_business.column_dimensions['E'].width = 20
    ws_business.column_dimensions['F'].width = 25
    ws_business.column_dimensions['G'].width = 30
    
    # 4. Application Layer Sheet
    ws_application = wb.create_sheet("Application Layer")
    app_headers = ['ID', 'Element Type', 'Name', 'Description', 'Vendor/Owner', 'Version', 'Properties', 'Notes']
    app_fill = PatternFill(start_color=colors['application'], end_color=colors['application'], fill_type='solid')
    
    for col, header in enumerate(app_headers, start=1):
        cell = ws_application.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = app_fill
        cell.alignment = center_align
        cell.border = border
    
    app_examples = [
        ['APP-001', 'Application Component', 'CRM System', 'Customer relationship management', 'Salesforce', 'v2023.1', 'Users: 150', ''],
        ['APP-002', 'Application Service', 'Customer Data Service', 'Provides customer information', 'Internal', '', 'REST API', ''],
        ['APP-003', 'Application Interface', 'CRM API', 'RESTful API for CRM access', '', '', 'Protocol: HTTPS', ''],
        ['APP-004', 'Application Function', 'Customer Lookup', 'Search customer records', '', '', '', ''],
        ['APP-005', 'Data Object', 'Customer Database', 'Customer master data', 'PostgreSQL', 'v14', 'Size: 500GB', ''],
    ]
    
    for i, row in enumerate(app_examples, start=2):
        for j, value in enumerate(row, start=1):
            cell = ws_application.cell(row=i, column=j, value=value)
            cell.border = border
            cell.alignment = left_align
    
    ws_application.column_dimensions['A'].width = 12
    ws_application.column_dimensions['B'].width = 22
    ws_application.column_dimensions['C'].width = 25
    ws_application.column_dimensions['D'].width = 35
    ws_application.column_dimensions['E'].width = 18
    ws_application.column_dimensions['F'].width = 12
    ws_application.column_dimensions['G'].width = 25
    ws_application.column_dimensions['H'].width = 30
    
    # 5. Technology Layer Sheet
    ws_technology = wb.create_sheet("Technology Layer")
    tech_headers = ['ID', 'Element Type', 'Name', 'Description', 'Vendor', 'Location', 'Properties', 'Notes']
    tech_fill = PatternFill(start_color=colors['technology'], end_color=colors['technology'], fill_type='solid')
    
    for col, header in enumerate(tech_headers, start=1):
        cell = ws_technology.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = tech_fill
        cell.alignment = center_align
        cell.border = border
    
    tech_examples = [
        ['TEC-001', 'Node', 'Web Server 01', 'Production web server', 'Dell', 'DC-Primary', 'CPU: 16 cores', ''],
        ['TEC-002', 'Device', 'Load Balancer', 'F5 load balancer', 'F5 Networks', 'DC-Primary', 'Model: BIG-IP', ''],
        ['TEC-003', 'System Software', 'Linux Ubuntu', 'Operating system', 'Canonical', '', 'Version: 22.04 LTS', ''],
        ['TEC-004', 'Technology Service', 'Database Service', 'Managed database service', 'AWS', 'us-east-1', 'Type: RDS', ''],
        ['TEC-005', 'Communication Network', 'Corporate LAN', 'Internal network', 'Cisco', 'DC-Primary', 'Speed: 10Gbps', ''],
        ['TEC-006', 'Artifact', 'Application Package', 'Deployment artifact', '', '', 'Format: Docker', ''],
    ]
    
    for i, row in enumerate(tech_examples, start=2):
        for j, value in enumerate(row, start=1):
            cell = ws_technology.cell(row=i, column=j, value=value)
            cell.border = border
            cell.alignment = left_align
    
    ws_technology.column_dimensions['A'].width = 12
    ws_technology.column_dimensions['B'].width = 22
    ws_technology.column_dimensions['C'].width = 25
    ws_technology.column_dimensions['D'].width = 35
    ws_technology.column_dimensions['E'].width = 18
    ws_technology.column_dimensions['F'].width = 15
    ws_technology.column_dimensions['G'].width = 25
    ws_technology.column_dimensions['H'].width = 30
    
    # 6. Relationships Sheet
    ws_relationships = wb.create_sheet("Relationships")
    rel_headers = ['Source ID', 'Source Name', 'Relationship Type', 'Target ID', 'Target Name', 'Description', 'Properties']
    rel_fill = PatternFill(start_color='E0E0E0', end_color='E0E0E0', fill_type='solid')
    
    for col, header in enumerate(rel_headers, start=1):
        cell = ws_relationships.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = rel_fill
        cell.alignment = center_align
        cell.border = border
    
    # Add relationship type reference
    rel_note_row = 2
    ws_relationships.merge_cells(f'A{rel_note_row}:G{rel_note_row}')
    ws_relationships[f'A{rel_note_row}'] = "Common Relationship Types: Composition, Aggregation, Assignment, Realization, Serving, Access, Flow, Triggering, Specialization, Association, Influence"
    ws_relationships[f'A{rel_note_row}'].font = Font(name='Arial', size=9, italic=True)
    ws_relationships[f'A{rel_note_row}'].fill = PatternFill(start_color='FFFFCC', end_color='FFFFCC', fill_type='solid')
    
    rel_examples = [
        ['BUS-002', 'Account Manager', 'Assignment', 'BUS-003', 'Order Processing', 'Role performs process', ''],
        ['BUS-003', 'Order Processing', 'Realization', 'BUS-005', 'Order Fulfillment', 'Process realizes service', ''],
        ['APP-001', 'CRM System', 'Serving', 'BUS-003', 'Order Processing', 'Application supports process', ''],
        ['TEC-001', 'Web Server 01', 'Assignment', 'APP-001', 'CRM System', 'Infrastructure hosts application', ''],
        ['STR-006', 'Increase Efficiency', 'Influence', 'BUS-003', 'Order Processing', 'Goal influences process', ''],
    ]
    
    for i, row in enumerate(rel_examples, start=3):
        for j, value in enumerate(row, start=1):
            cell = ws_relationships.cell(row=i, column=j, value=value)
            cell.border = border
            cell.alignment = left_align
    
    ws_relationships.column_dimensions['A'].width = 12
    ws_relationships.column_dimensions['B'].width = 25
    ws_relationships.column_dimensions['C'].width = 20
    ws_relationships.column_dimensions['D'].width = 12
    ws_relationships.column_dimensions['E'].width = 25
    ws_relationships.column_dimensions['F'].width = 35
    ws_relationships.column_dimensions['G'].width = 25
    
    # 7. Metadata Sheet
    ws_metadata = wb.create_sheet("Metadata")
    ws_metadata['A1'] = "Project Information"
    ws_metadata['A1'].font = Font(name='Arial', size=14, bold=True)
    
    metadata_content = [
        ['', ''],
        ['Project Name:', ''],
        ['Customer:', ''],
        ['Date Created:', ''],
        ['Last Updated:', ''],
        ['Version:', '1.0'],
        ['', ''],
        ['Stakeholders', ''],
        ['Name', 'Role', 'Email', 'Phone', 'Department'],
    ]
    
    for i, row in enumerate(metadata_content, start=2):
        for j, value in enumerate(row, start=1):
            cell = ws_metadata.cell(row=i, column=j, value=value)
            if i == 10:  # Header row for stakeholders
                cell.font = bold_font
                cell.fill = PatternFill(start_color='D0D0D0', end_color='D0D0D0', fill_type='solid')
                cell.border = border
            elif row and row[0]:
                cell.font = bold_font
    
    # Add some blank rows for stakeholder data
    for i in range(11, 16):
        for j in range(1, 6):
            ws_metadata.cell(row=i, column=j).border = border
    
    ws_metadata.column_dimensions['A'].width = 20
    ws_metadata.column_dimensions['B'].width = 25
    ws_metadata.column_dimensions['C'].width = 30
    ws_metadata.column_dimensions['D'].width = 18
    ws_metadata.column_dimensions['E'].width = 20
    
    # Save workbook
    output_file = Path(output_path)
    wb.save(output_file)
    print(f"✓ Excel template created: {output_file}")
    print(f"  File size: {output_file.stat().st_size:,} bytes")
    print(f"  Sheets: {len(wb.sheetnames)}")

if __name__ == "__main__":
    output_path = sys.argv[1] if len(sys.argv) > 1 else "archimate-customer-template.xlsx"
    create_archimate_excel_template(output_path)
