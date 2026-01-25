#!/usr/bin/env python3
# /// script
# dependencies = [
#   "openpyxl>=3.1.0",
# ]
# ///
"""
Create ENHANCED Excel template for TOGAF with FR, NFR, RAID, Use Cases
"""
import sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

def create_enhanced_template(output_path: str):
    """Create comprehensive Excel template with Requirements Management"""
    
    wb = Workbook()
    if 'Sheet' in wb.sheetnames:
        wb.remove(wb['Sheet'])
    
    # Color schemes
    colors = {
        'vision': 'FFF9C4',
        'business': 'FFE0B2',
        'requirements': 'E1BEE7',
        'functional': 'C8E6C9',
        'nonfunctional': 'FFCCBC',
        'raid': 'CFD8DC',
        'usecases': 'B2EBF2',
        'header': '4A4A4A'
    }
    
    # Styles
    header_font = Font(name='Arial', size=11, bold=True, color='FFFFFF')
    header_fill = PatternFill(start_color=colors['header'], end_color=colors['header'], fill_type='solid')
    bold_font = Font(name='Arial', size=10, bold=True)
    border = Border(left=Side(style='thin'), right=Side(style='thin'), top=Side(style='thin'), bottom=Side(style='thin'))
    center_align = Alignment(horizontal='center', vertical='center', wrap_text=True)
    left_align = Alignment(horizontal='left', vertical='top', wrap_text=True)
    
    # 1. Overview
    ws = wb.create_sheet("Overview")
    ws.merge_cells('A1:G1')
    ws['A1'] = "TOGAF Strategy Template - Enhanced with Requirements"
    ws['A1'].font = Font(name='Arial', size=16, bold=True)
    ws['A1'].alignment = center_align
    
    overview = [
        ['Purpose:', 'Enterprise Architecture with complete Requirements Management'],
        ['Worksheets:', ''],
        ['1. Overview', 'This sheet'],
        ['2. Functional Requirements (FR)', 'What the system must do'],
        ['3. Non-Functional Requirements (NFR)', 'Quality attributes and constraints'],
        ['4. Use Cases', 'User scenarios and interactions'],
        ['5. RAID Log', 'Risks, Assumptions, Issues, Dependencies'],
        ['6. Phase A - Vision', 'Architecture vision and goals'],
        ['7. Phase B - Business', 'Business architecture'],
        ['8. Phase C - Info Systems', 'Applications and data'],
        ['9. Phase D - Technology', 'Technology infrastructure'],
        ['10. Roadmap', 'Migration and implementation plan'],
    ]
    
    for i, row in enumerate(overview, start=2):
        for j, value in enumerate(row, start=1):
            cell = ws.cell(row=i, column=j, value=value)
            if j == 1 and value and ':' in value:
                cell.font = bold_font
    
    ws.column_dimensions['A'].width = 30
    ws.column_dimensions['B'].width = 60
    
    # 2. Functional Requirements
    ws_fr = wb.create_sheet("Functional Requirements")
    fr_headers = ['FR-ID', 'Category', 'Requirement', 'Description', 'Priority', 'Source', 'Status', 'Notes']
    fr_fill = PatternFill(start_color=colors['functional'], end_color=colors['functional'], fill_type='solid')
    
    for col, header in enumerate(fr_headers, start=1):
        cell = ws_fr.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = fr_fill
        cell.alignment = center_align
        cell.border = border
    
    fr_examples = [
        ['FR-001', 'Authentication', 'User Login', 'System shall allow users to login with username/password', 'Critical', 'Security Team', 'Draft', 'OAuth 2.0'],
        ['FR-002', 'Data Management', 'CRUD Operations', 'System shall support Create, Read, Update, Delete for all entities', 'High', 'Business', 'Approved', ''],
        ['FR-003', 'Reporting', 'Generate Reports', 'System shall generate PDF reports', 'Medium', 'Users', 'In Progress', 'Weekly reports'],
        ['FR-004', 'Integration', 'API Interface', 'System shall expose REST API for integration', 'High', 'IT Architecture', 'Draft', 'JSON format'],
        ['FR-005', 'Search', 'Full-Text Search', 'System shall provide full-text search capability', 'Medium', 'Users', 'Draft', 'Elasticsearch'],
    ]
    
    for i, row in enumerate(fr_examples, start=2):
        for j, value in enumerate(row, start=1):
            cell = ws_fr.cell(row=i, column=j, value=value)
            cell.border = border
            cell.alignment = left_align
    
    for col in range(1, 9):
        ws_fr.column_dimensions[get_column_letter(col)].width = 18 if col == 1 else 22
    
    # 3. Non-Functional Requirements
    ws_nfr = wb.create_sheet("Non-Functional Requirements")
    nfr_headers = ['NFR-ID', 'Category', 'Requirement', 'Metric', 'Target Value', 'Priority', 'Status', 'Notes']
    nfr_fill = PatternFill(start_color=colors['nonfunctional'], end_color=colors['nonfunctional'], fill_type='solid')
    
    for col, header in enumerate(nfr_headers, start=1):
        cell = ws_nfr.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = nfr_fill
        cell.alignment = center_align
        cell.border = border
    
    nfr_examples = [
        ['NFR-001', 'Performance', 'Response Time', 'Page load time', '< 2 seconds', 'Critical', 'Approved', '95th percentile'],
        ['NFR-002', 'Availability', 'System Uptime', 'Availability %', '99.9%', 'Critical', 'Approved', '8.76h downtime/year'],
        ['NFR-003', 'Scalability', 'Concurrent Users', 'Active users', '10,000 users', 'High', 'Draft', 'Peak load'],
        ['NFR-004', 'Security', 'Data Encryption', 'Encryption strength', 'AES-256', 'Critical', 'Approved', 'At rest and in transit'],
        ['NFR-005', 'Usability', 'User Satisfaction', 'SUS Score', '> 75', 'Medium', 'Draft', 'System Usability Scale'],
        ['NFR-006', 'Maintainability', 'Code Coverage', 'Test coverage', '> 80%', 'High', 'Approved', 'Unit + Integration tests'],
        ['NFR-007', 'Reliability', 'MTBF', 'Mean time between failures', '> 720 hours', 'High', 'Draft', '30 days'],
        ['NFR-008', 'Compliance', 'GDPR', 'Data privacy', '100% compliant', 'Critical', 'In Progress', 'EU regulation'],
    ]
    
    for i, row in enumerate(nfr_examples, start=2):
        for j, value in enumerate(row, start=1):
            cell = ws_nfr.cell(row=i, column=j, value=value)
            cell.border = border
            cell.alignment = left_align
    
    for col in range(1, 9):
        ws_nfr.column_dimensions[get_column_letter(col)].width = 18 if col == 1 else 20
    
    # 4. Use Cases
    ws_uc = wb.create_sheet("Use Cases")
    uc_headers = ['UC-ID', 'Use Case Name', 'Actor', 'Precondition', 'Main Flow', 'Alternative Flow', 'Priority', 'Status']
    uc_fill = PatternFill(start_color=colors['usecases'], end_color=colors['usecases'], fill_type='solid')
    
    for col, header in enumerate(uc_headers, start=1):
        cell = ws_uc.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = uc_fill
        cell.alignment = center_align
        cell.border = border
    
    uc_examples = [
        ['UC-001', 'User Registration', 'New User', 'User has valid email', '1. Enter details\n2. Verify email\n3. Create account', 'Email exists: Show error', 'High', 'Approved'],
        ['UC-002', 'Process Order', 'Customer', 'User logged in', '1. Select items\n2. Enter shipping\n3. Payment\n4. Confirm', 'Payment fails: Retry', 'Critical', 'Approved'],
        ['UC-003', 'Generate Report', 'Manager', 'Has permissions', '1. Select criteria\n2. Run report\n3. Download PDF', 'No data: Show message', 'Medium', 'Draft'],
        ['UC-004', 'Data Export', 'Admin', 'Admin role', '1. Select format\n2. Export data\n3. Download file', 'Large dataset: Queue job', 'Medium', 'Draft'],
    ]
    
    for i, row in enumerate(uc_examples, start=2):
        for j, value in enumerate(row, start=1):
            cell = ws_uc.cell(row=i, column=j, value=value)
            cell.border = border
            cell.alignment = left_align
            if j in [5, 6]:  # Main/Alternative flows
                ws_uc.row_dimensions[i].height = 60
    
    for col in range(1, 9):
        ws_uc.column_dimensions[get_column_letter(col)].width = 15 if col in [1, 7, 8] else 25
    
    # 5. RAID Log
    ws_raid = wb.create_sheet("RAID Log")
    raid_headers = ['ID', 'Type', 'Title', 'Description', 'Impact', 'Probability', 'Mitigation', 'Owner', 'Status']
    raid_fill = PatternFill(start_color=colors['raid'], end_color=colors['raid'], fill_type='solid')
    
    for col, header in enumerate(raid_headers, start=1):
        cell = ws_raid.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = raid_fill
        cell.alignment = center_align
        cell.border = border
    
    raid_examples = [
        ['RISK-001', 'Risk', 'Vendor Dependency', 'Single vendor lock-in', 'High', 'Medium', 'Multi-vendor strategy', 'CTO', 'Open'],
        ['RISK-002', 'Risk', 'Skills Gap', 'Lack of cloud expertise', 'High', 'High', 'Training program', 'HR', 'Mitigated'],
        ['ASM-001', 'Assumption', 'Budget Availability', 'Budget approved for Q1', 'N/A', 'N/A', 'Regular review', 'CFO', 'Valid'],
        ['ASM-002', 'Assumption', 'Resource Availability', 'Team available full-time', 'N/A', 'N/A', 'Resource planning', 'PM', 'Valid'],
        ['ISS-001', 'Issue', 'Integration Delay', 'API integration blocked', 'Medium', 'N/A', 'Escalate to vendor', 'Tech Lead', 'Open'],
        ['DEP-001', 'Dependency', 'Third-Party API', 'Depends on vendor API', 'High', 'N/A', 'SLA with vendor', 'Integration', 'Tracking'],
    ]
    
    for i, row in enumerate(raid_examples, start=2):
        for j, value in enumerate(row, start=1):
            cell = ws_raid.cell(row=i, column=j, value=value)
            cell.border = border
            cell.alignment = left_align
    
    for col in range(1, 10):
        ws_raid.column_dimensions[get_column_letter(col)].width = 15 if col in [1, 2, 8, 9] else 22
    
    print(f"✓ Enhanced TOGAF Excel template created: {output_path}")
    print(f"  Worksheets: {len(wb.sheetnames)}")
    print("  New worksheets:")
    print("    • Functional Requirements (FR)")
    print("    • Non-Functional Requirements (NFR)")
    print("    • Use Cases (UC)")
    print("    • RAID Log (Risks, Assumptions, Issues, Dependencies)")
    
    wb.save(output_path)

if __name__ == "__main__":
    output = sys.argv[1] if len(sys.argv) > 1 else "opengroup-strategy-enhanced.xlsx"
    create_enhanced_template(output)
