# Changelog

All notable changes to this project will be documented in this file.

## [1.0.0] - 2026-01-24

### Added
- Initial release of ArchiMate Customer Information Capture Templates
- DrawIO templates (basic v1 and enhanced v2 with layers feature)
- Excel workbook template with 7 worksheets
- PowerPoint presentation template with 9 slides
- Marp markdown presentation template
- Comprehensive README documentation
- DrawIO Layers Feature guide
- Python generation scripts for Excel and PowerPoint templates
- PDF to HTML conversion script

### Template Files
- `templates/archimate-customer-template-v2.drawio` - Enhanced DrawIO with multiple layers per diagram
- `templates/archimate-customer-template.drawio` - Basic DrawIO template
- `templates/archimate-customer-template.xlsx` - Excel data collection workbook
- `templates/archimate-customer-template.pptx` - PowerPoint presentation
- `templates/archimate-customer-template.md` - Marp markdown presentation

### Documentation
- `README.md` - Main documentation
- `docs/index.md` - Documentation index
- `docs/DRAWIO-LAYERS-GUIDE.md` - Complete guide to DrawIO layers feature

### Scripts
- `scripts/create_excel_template.py` - Generate Excel template
- `scripts/create_ppt_template.py` - Generate PowerPoint template
- `scripts/pdf_to_html.py` - Convert PDF to HTML

### Source Materials
- `inputs/ArchiUserGuide.pdf` - Original ArchiMate User Guide
- `inputs/ArchiUserGuide.html` - Converted HTML version

### Enhanced Features (v2 DrawIO)
- **Multiple layers per diagram** for better organization
- **Strategy Layer**: 5 layers (Motivation Elements, Strategy Elements, Relationships, Notes, Background)
- **Business Layer**: 6 layers (Actors & Roles, Processes & Functions, Objects & Data, Relationships, Notes, Background)
- **Application Layer**: 6 layers (Current State, Target State, Services & Interfaces, Integration, Documentation, Background)
- **Technology Layer**: 6 layers (On-Premise, Cloud, Network, System Software, Notes, Background)
- **Cross-Layer View**: 7 layers showing relationships across all ArchiMate layers
- Toggle visibility, lock layers, create filtered views
- Support for current vs target state visualization
- Organize by location (on-premise vs cloud)

### Fixed
- XML parsing errors in DrawIO v2 template (unescaped ampersands)

### Organized
- Moved all templates to `templates/` folder
- Moved documentation to `docs/` folder
- Moved generation scripts to `scripts/` folder
- Moved source materials to `inputs/` folder

## Repository Structure

```
template-archi/
├── README.md                 # Main documentation
├── CHANGELOG.md             # This file
├── docs/                    # Documentation
│   ├── index.md
│   └── DRAWIO-LAYERS-GUIDE.md
├── templates/               # All template files
│   ├── archimate-customer-template-v2.drawio
│   ├── archimate-customer-template.drawio
│   ├── archimate-customer-template.xlsx
│   ├── archimate-customer-template.pptx
│   └── archimate-customer-template.md
├── scripts/                 # Generation scripts
│   ├── create_excel_template.py
│   ├── create_ppt_template.py
│   └── pdf_to_html.py
└── inputs/                  # Source materials
    ├── ArchiUserGuide.pdf
    └── ArchiUserGuide.html
```

## Usage

1. **Read** the main `README.md`
2. **Choose** your template format from `templates/` folder
3. **Learn** about DrawIO layers in `docs/DRAWIO-LAYERS-GUIDE.md`
4. **Customize** templates for your customer engagement

## License

These templates are provided as-is for use in capturing customer architecture information.

---

**Version:** 1.0.0  
**Release Date:** January 24, 2026  
**Based on:** ArchiMate 3.1 Specification
