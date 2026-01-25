#!/usr/bin/env python3
# /// script
# dependencies = [
#   "openpyxl>=3.1.0",
# ]
# ///
"""
Create Excel template for TOGAF/Open Group Strategy framework
"""
import sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

def create_opengroup_excel_template(output_path: str = "opengroup-strategy-template.xlsx"):
    """Create comprehensive Excel template for TOGAF/Open Group Strategy"""
    
    wb = Workbook()
    
    # Remove default sheet
    if 'Sheet' in wb.sheetnames:
        wb.remove(wb['Sheet'])
    
    # Define color schemes for TOGAF phases
    colors = {
        'preliminary': 'E8F5E9',
        'vision': 'FFF9C4',
        'business': 'FFE0B2',
        'information': 'BBDEFB',
        'technology': 'D1C4E9',
        'opportunities': 'F8BBD0',
        'migration': 'B2DFDB',
        'governance': 'CFD8DC',
        'header': '4A4A4A'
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
    ws_overview['A1'] = "TOGAF / Open Group Strategy Template"
    ws_overview['A1'].font = Font(name='Arial', size=16, bold=True)
    ws_overview['A1'].alignment = center_align
    
    overview_content = [
        ['', ''],
        ['Purpose:', 'Strategic planning and enterprise architecture using TOGAF ADM and Open Group frameworks'],
        ['', ''],
        ['TOGAF ADM Phases:', ''],
        ['Preliminary', 'Framework and principles'],
        ['A - Architecture Vision', 'High-level aspiration'],
        ['B - Business Architecture', 'Business strategy and governance'],
        ['C - Information Systems Architecture', 'Data and applications'],
        ['D - Technology Architecture', 'Technology infrastructure'],
        ['E - Opportunities and Solutions', 'Implementation planning'],
        ['F - Migration Planning', 'Transition architecture'],
        ['G - Implementation Governance', 'Architecture governance'],
        ['H - Architecture Change Management', 'Change management'],
        ['Requirements Management', 'Continuous throughout ADM'],
        ['', ''],
        ['Frameworks Covered:', ''],
        ['• TOGAF ADM', ''],
        ['• Open Group IT4IT', ''],
        ['• Business Architecture', ''],
        ['• Enterprise Architecture Capability Model', ''],
    ]
    
    for i, row in enumerate(overview_content, start=2):
        for j, value in enumerate(row, start=1):
            cell = ws_overview.cell(row=i, column=j, value=value)
            if j == 1 and value and ':' in value:
                cell.font = bold_font
    
    ws_overview.column_dimensions['A'].width = 30
    ws_overview.column_dimensions['B'].width = 60
    
    # 2. Architecture Vision (Phase A)
    ws_vision = wb.create_sheet("Phase A - Vision")
    vision_headers = ['ID', 'Category', 'Item', 'Description', 'Owner', 'Priority', 'Status', 'Notes']
    vision_fill = PatternFill(start_color=colors['vision'], end_color=colors['vision'], fill_type='solid')
    
    for col, header in enumerate(vision_headers, start=1):
        cell = ws_vision.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = center_align
        cell.border = border
    
    vision_examples = [
        ['VIS-001', 'Business Driver', 'Digital Transformation', 'Modernize IT landscape', 'CIO', 'High', 'In Progress', ''],
        ['VIS-002', 'Stakeholder', 'Board of Directors', 'Strategic oversight', 'CEO', 'Critical', 'Identified', ''],
        ['VIS-003', 'Business Goal', 'Revenue Growth', 'Increase revenue by 25%', 'CFO', 'High', 'Defined', 'Target: FY2027'],
        ['VIS-004', 'Architecture Principle', 'Cloud First', 'Prioritize cloud solutions', 'CTO', 'High', 'Approved', ''],
        ['VIS-005', 'Constraint', 'Budget Limitation', 'Capital budget: $5M', 'CFO', 'Critical', 'Confirmed', ''],
        ['VIS-006', 'Assumption', 'Market Stability', 'Stable market conditions', 'CEO', 'Medium', 'Documented', ''],
    ]
    
    for i, row in enumerate(vision_examples, start=2):
        for j, value in enumerate(row, start=1):
            cell = ws_vision.cell(row=i, column=j, value=value)
            cell.border = border
            cell.alignment = left_align
    
    for col in ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']:
        ws_vision.column_dimensions[col].width = 18 if col in ['A', 'F', 'G'] else 25
    
    # 3. Business Architecture (Phase B)
    ws_business = wb.create_sheet("Phase B - Business")
    business_headers = ['ID', 'Component Type', 'Name', 'Description', 'Business Value', 'Capability', 'Owner', 'Notes']
    business_fill = PatternFill(start_color=colors['business'], end_color=colors['business'], fill_type='solid')
    
    for col, header in enumerate(business_headers, start=1):
        cell = ws_business.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = business_fill
        cell.alignment = center_align
        cell.border = border
    
    business_examples = [
        ['BUS-001', 'Business Capability', 'Customer Management', 'Manage customer lifecycle', 'High', 'Core', 'VP Sales', ''],
        ['BUS-002', 'Business Process', 'Order to Cash', 'Complete order cycle', 'Critical', 'Core', 'COO', 'Key revenue process'],
        ['BUS-003', 'Business Service', 'Order Processing', 'Process customer orders', 'High', 'Core', 'Operations', 'SLA: 99.5%'],
        ['BUS-004', 'Value Stream', 'Customer Acquisition', 'Acquire new customers', 'Critical', 'Strategic', 'Marketing', ''],
        ['BUS-005', 'Organization Unit', 'Sales Division', 'Sales organization', 'High', 'Core', 'VP Sales', '150 employees'],
    ]
    
    for i, row in enumerate(business_examples, start=2):
        for j, value in enumerate(row, start=1):
            cell = ws_business.cell(row=i, column=j, value=value)
            cell.border = border
            cell.alignment = left_align
    
    for col in range(1, 9):
        ws_business.column_dimensions[get_column_letter(col)].width = 20
    
    # 4. Information Systems (Phase C)
    ws_information = wb.create_sheet("Phase C - Information Systems")
    info_headers = ['ID', 'Type', 'Name', 'Description', 'Category', 'Lifecycle', 'Integration', 'Notes']
    info_fill = PatternFill(start_color=colors['information'], end_color=colors['information'], fill_type='solid')
    
    for col, header in enumerate(info_headers, start=1):
        cell = ws_information.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = info_fill
        cell.alignment = center_align
        cell.border = border
    
    info_examples = [
        ['APP-001', 'Application', 'CRM System', 'Customer management platform', 'Business App', 'Strategic', 'High', 'Salesforce'],
        ['APP-002', 'Application', 'ERP System', 'Enterprise resource planning', 'Core System', 'Strategic', 'Critical', 'SAP S/4HANA'],
        ['DATA-001', 'Data Entity', 'Customer Master', 'Customer master data', 'Master Data', 'Active', 'N/A', 'Golden source'],
        ['DATA-002', 'Database', 'Customer DB', 'Customer data store', 'Operational', 'Active', 'High', 'PostgreSQL'],
        ['INT-001', 'Integration', 'CRM-ERP Sync', 'Real-time data sync', 'Integration', 'Active', 'Critical', 'MuleSoft'],
    ]
    
    for i, row in enumerate(info_examples, start=2):
        for j, value in enumerate(row, start=1):
            cell = ws_information.cell(row=i, column=j, value=value)
            cell.border = border
            cell.alignment = left_align
    
    for col in range(1, 9):
        ws_information.column_dimensions[get_column_letter(col)].width = 20
    
    # 5. Technology Architecture (Phase D)
    ws_technology = wb.create_sheet("Phase D - Technology")
    tech_headers = ['ID', 'Component', 'Name', 'Description', 'Vendor', 'Location', 'Status', 'Notes']
    tech_fill = PatternFill(start_color=colors['technology'], end_color=colors['technology'], fill_type='solid')
    
    for col, header in enumerate(tech_headers, start=1):
        cell = ws_technology.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = tech_fill
        cell.alignment = center_align
        cell.border = border
    
    tech_examples = [
        ['TECH-001', 'Platform', 'AWS Cloud', 'Cloud platform', 'Amazon', 'us-east-1', 'Production', ''],
        ['TECH-002', 'Compute', 'EC2 Instances', 'Virtual machines', 'AWS', 'Cloud', 'Active', 't3.large'],
        ['TECH-003', 'Storage', 'S3 Buckets', 'Object storage', 'AWS', 'Cloud', 'Active', 'Multi-region'],
        ['TECH-004', 'Network', 'VPC', 'Virtual private cloud', 'AWS', 'Cloud', 'Active', '10.0.0.0/16'],
        ['TECH-005', 'Database', 'RDS PostgreSQL', 'Managed database', 'AWS', 'Cloud', 'Production', 'Multi-AZ'],
    ]
    
    for i, row in enumerate(tech_examples, start=2):
        for j, value in enumerate(row, start=1):
            cell = ws_technology.cell(row=i, column=j, value=value)
            cell.border = border
            cell.alignment = left_align
    
    for col in range(1, 9):
        ws_technology.column_dimensions[get_column_letter(col)].width = 20
    
    # 6. Migration Planning (Phase F)
    ws_migration = wb.create_sheet("Phase F - Migration Planning")
    mig_headers = ['Work Package', 'Description', 'Dependencies', 'Duration', 'Resources', 'Budget', 'Risk', 'Status']
    mig_fill = PatternFill(start_color=colors['migration'], end_color=colors['migration'], fill_type='solid')
    
    for col, header in enumerate(mig_headers, start=1):
        cell = ws_migration.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = mig_fill
        cell.alignment = center_align
        cell.border = border
    
    mig_examples = [
        ['WP-001', 'Cloud Infrastructure Setup', 'None', '3 months', '2 FTE', '$200K', 'Low', 'Not Started'],
        ['WP-002', 'CRM Migration', 'WP-001', '4 months', '3 FTE', '$500K', 'Medium', 'Planned'],
        ['WP-003', 'ERP Upgrade', 'WP-001', '6 months', '5 FTE', '$1.2M', 'High', 'Planned'],
        ['WP-004', 'Data Migration', 'WP-002, WP-003', '2 months', '2 FTE', '$300K', 'High', 'Planned'],
        ['WP-005', 'Integration Layer', 'WP-002, WP-003', '3 months', '2 FTE', '$400K', 'Medium', 'Planned'],
    ]
    
    for i, row in enumerate(mig_examples, start=2):
        for j, value in enumerate(row, start=1):
            cell = ws_migration.cell(row=i, column=j, value=value)
            cell.border = border
            cell.alignment = left_align
    
    for col in range(1, 9):
        ws_migration.column_dimensions[get_column_letter(col)].width = 22
    
    # 7. Capability Assessment
    ws_capability = wb.create_sheet("Capability Assessment")
    cap_headers = ['Capability', 'Current Maturity', 'Target Maturity', 'Gap', 'Priority', 'Investment', 'Timeline']
    cap_fill = PatternFill(start_color='B2DFDB', end_color='B2DFDB', fill_type='solid')
    
    for col, header in enumerate(cap_headers, start=1):
        cell = ws_capability.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = cap_fill
        cell.alignment = center_align
        cell.border = border
    
    cap_examples = [
        ['Customer Management', 'Level 2 - Managed', 'Level 4 - Optimized', 'Large', 'High', '$800K', '18 months'],
        ['Data Analytics', 'Level 1 - Initial', 'Level 3 - Defined', 'Large', 'Critical', '$1.5M', '24 months'],
        ['Cloud Operations', 'Level 2 - Managed', 'Level 4 - Optimized', 'Medium', 'High', '$600K', '12 months'],
        ['API Management', 'Level 1 - Initial', 'Level 3 - Defined', 'Large', 'High', '$400K', '15 months'],
        ['Security Management', 'Level 3 - Defined', 'Level 4 - Optimized', 'Small', 'Critical', '$500K', '12 months'],
    ]
    
    for i, row in enumerate(cap_examples, start=2):
        for j, value in enumerate(row, start=1):
            cell = ws_capability.cell(row=i, column=j, value=value)
            cell.border = border
            cell.alignment = left_align
    
    for col in range(1, 8):
        ws_capability.column_dimensions[get_column_letter(col)].width = 22
    
    # 8. Architecture Roadmap
    ws_roadmap = wb.create_sheet("Architecture Roadmap")
    roadmap_headers = ['Initiative', 'Q1 2026', 'Q2 2026', 'Q3 2026', 'Q4 2026', 'Q1 2027', 'Outcome']
    roadmap_fill = PatternFill(start_color='CFD8DC', end_color='CFD8DC', fill_type='solid')
    
    for col, header in enumerate(roadmap_headers, start=1):
        cell = ws_roadmap.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = roadmap_fill
        cell.alignment = center_align
        cell.border = border
    
    roadmap_examples = [
        ['Cloud Migration', 'Plan', 'Execute', 'Execute', 'Complete', '-', 'Full cloud adoption'],
        ['CRM Modernization', '-', 'Design', 'Build', 'Deploy', 'Optimize', 'Modern CRM platform'],
        ['Data Platform', 'Design', 'Build', 'Deploy', 'Integrate', 'Optimize', 'Enterprise data platform'],
        ['API Strategy', 'Plan', 'Design', 'Build', 'Deploy', '-', 'API-first architecture'],
        ['Security Enhancement', 'Assess', 'Plan', 'Execute', 'Execute', 'Monitor', 'Enhanced security posture'],
    ]
    
    for i, row in enumerate(roadmap_examples, start=2):
        for j, value in enumerate(row, start=1):
            cell = ws_roadmap.cell(row=i, column=j, value=value)
            cell.border = border
            cell.alignment = center_align
    
    for col in range(1, 8):
        ws_roadmap.column_dimensions[get_column_letter(col)].width = 20
    
    # 9. Governance
    ws_governance = wb.create_sheet("Governance")
    gov_headers = ['Governance Item', 'Description', 'Owner', 'Frequency', 'Participants', 'Deliverable']
    gov_fill = PatternFill(start_color=colors['governance'], end_color=colors['governance'], fill_type='solid')
    
    for col, header in enumerate(gov_headers, start=1):
        cell = ws_governance.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = gov_fill
        cell.alignment = center_align
        cell.border = border
    
    gov_examples = [
        ['Architecture Review Board', 'Review architecture decisions', 'Chief Architect', 'Bi-weekly', 'EA Team, IT Leads', 'Approval decisions'],
        ['Portfolio Review', 'Review project portfolio', 'PMO Director', 'Monthly', 'Leadership Team', 'Portfolio status'],
        ['Standards Compliance', 'Ensure standards adherence', 'EA Lead', 'Quarterly', 'Architecture Team', 'Compliance report'],
        ['Risk Assessment', 'Assess architecture risks', 'Risk Manager', 'Monthly', 'Risk Committee', 'Risk register'],
        ['Performance Metrics', 'Track architecture KPIs', 'EA Manager', 'Monthly', 'EA Team', 'KPI dashboard'],
    ]
    
    for i, row in enumerate(gov_examples, start=2):
        for j, value in enumerate(row, start=1):
            cell = ws_governance.cell(row=i, column=j, value=value)
            cell.border = border
            cell.alignment = left_align
    
    for col in range(1, 7):
        ws_governance.column_dimensions[get_column_letter(col)].width = 25
    
    # Save workbook
    output_file = Path(output_path)
    wb.save(output_file)
    print(f"✓ TOGAF/Open Group Excel template created: {output_file}")
    print(f"  File size: {output_file.stat().st_size:,} bytes")
    print(f"  Sheets: {len(wb.sheetnames)}")

if __name__ == "__main__":
    output_path = sys.argv[1] if len(sys.argv) > 1 else "opengroup-strategy-template.xlsx"
    create_opengroup_excel_template(output_path)
