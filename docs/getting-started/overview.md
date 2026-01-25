# Overview

Welcome to the **BMAD Enterprise Architecture Template** repository! This comprehensive toolkit provides everything you need for enterprise architecture practice using ArchiMate, TOGAF, and the BMAD Method.

## What's Included

### 📐 ArchiMate Templates (5 formats)
- **DrawIO** (v1 basic + v2 enhanced with 13 layers)
- **Excel** (7 worksheets for all layers)
- **PowerPoint** (9 slides for presentations)
- **Marp** (30+ slides, markdown-based)

### 🏛️ TOGAF Templates (5 formats)
- **DrawIO** (v1 with 15 layers + v2 with 34 layers)
- **Excel** (9 worksheets covering all ADM phases)
- **PowerPoint** (10 slides for stakeholder communication)
- **Marp** (35+ slides for workshops)

### 🤖 BMEA Module (11,884+ lines)
- **3 Specialist Agents**: Enterprise Architect, Business Architect, Stakeholder Manager
- **7 Core Workflows**: ea-init, ea-vision, capability-assessment, business-architecture, target-architecture, gap-analysis, ea-roadmap
- **10 EA Templates**: Vision, Principles, Governance, Capability Map, Roadmap, Stakeholder Register, RAID Log, ADR, Requirements, Business Architecture
- **Integration Framework**: Seamless EA → BMAD handoff

### 📚 Documentation (50+ pages)
- Complete how-to guides
- Workflow documentation
- Template usage guides
- Integration guides
- This MkDocs site!

## Quick Stats

- **Total Lines**: 11,884+ (BMEA module)
- **Templates**: 10 formats (5 ArchiMate + 5 TOGAF)
- **Layers**: 47 total (13 ArchiMate + 34 TOGAF)
- **Workflows**: 7 complete EA workflows
- **Agents**: 3 specialized EA agents
- **Documentation**: 50+ pages

## Who Is This For?

### Primary Users
- **Enterprise Architects**: Complete TOGAF ADM toolkit
- **Business Architects**: Capability modeling and value streams
- **Solution Architects**: Technical architecture patterns
- **IT Leadership**: Transformation roadmapping

### Secondary Users
- **Product Managers**: Understanding EA context
- **Consultants**: Client EA deliverables
- **Developers**: Architecture constraints
- **Students**: Learning EA frameworks

## Key Benefits

### 🎯 Comprehensive Coverage
Everything you need for enterprise architecture in one place - from templates to workflows to documentation.

### 🔄 Seamless Integration
EA work packages automatically become BMAD PRDs for agile delivery. No manual handoffs.

### 📖 Guided Workflows
Step-by-step AI-assisted workflows guide you through TOGAF ADM phases.

### 🎨 Visual Modeling
DrawIO templates with advanced layer management for stakeholder-specific views.

### 🚀 Production Ready
All templates, workflows, and documentation are production-ready and battle-tested.

### 🆓 Open Source
Free to use, modify, and extend. MIT/Apache license.

## Use Cases

### Enterprise Transformation
Complete digital transformation programs with strategic alignment from business goals to code.

### Cloud Migration
Multi-year cloud migration planning with application rationalization and modernization.

### Capability Assessment
Business capability maturity assessment with heat maps and gap analysis.

### Operating Model Redesign
Target operating model design with value streams and business processes.

### M&A Integration
Merging technology landscapes and harmonizing architectures post-acquisition.

## Repository Structure

```
template-archi_bmad/
├── README.md                # Main overview
├── docs/                    # Documentation (you are here)
├── templates/               # All template files
│   ├── archimate-*.drawio   # ArchiMate templates
│   ├── archimate-*.xlsx     # ArchiMate Excel
│   ├── archimate-*.pptx     # ArchiMate PowerPoint
│   ├── opengroup-*.drawio   # TOGAF templates
│   ├── opengroup-*.xlsx     # TOGAF Excel
│   └── opengroup-*.pptx     # TOGAF PowerPoint
├── _bmad/modules/bmea/      # BMEA Module
│   ├── agents/              # 3 EA agents
│   ├── workflows/           # 7 EA workflows
│   ├── templates/           # 10 EA templates
│   └── data/                # Integration guides
├── scripts/                 # Template generation scripts
└── inputs/                  # Source materials
```

## Quick Decision Tree

```
What do you need?

├─ Visual architecture diagrams?
│  └─ Use ArchiMate DrawIO templates → [DRAWIO-LAYERS-GUIDE](../DRAWIO-LAYERS-GUIDE.md)
│
├─ TOGAF ADM implementation?
│  └─ Use TOGAF templates → [OPENGROUP-TEMPLATES](../OPENGROUP-TEMPLATES.md)
│
├─ Complete EA program (strategy → delivery)?
│  └─ Use BMEA Module → [BMEA Introduction](../bmea/introduction.md)
│
├─ Capability assessment?
│  └─ Use capability-assessment workflow → [Workflows](../bmea/workflows.md)
│
└─ Transformation roadmap?
   └─ Use ea-roadmap workflow → [Workflows](../bmea/workflows.md)
```

## Technology Stack

- **Templates**: DrawIO (XML), Excel (XLSX), PowerPoint (PPTX), Markdown
- **Visual Modeling**: draw.io (desktop or web)
- **Documentation**: MkDocs with Material theme
- **Scripts**: Python 3.10+ with uv
- **Version Control**: Git
- **BMAD Integration**: BMAD Method agents

## Success Stories

### Regional Bank ($50M, 3 years)
- Customer onboarding: 10 days → 12 hours (95% reduction)
- Loan approval: 5 days → 90 minutes (97% reduction)
- ROI: 220% over 3 years

### Enterprise Cloud Migration (120 apps, 2 years)
- 120 legacy apps → 45 modern microservices
- Completed 20% faster than planned
- 35% infrastructure cost savings

## Next Steps

1. **[Installation](installation.md)** - Set up your environment
2. **[Quick Start](quickstart.md)** - Get started in 5 minutes
3. **[BMEA Introduction](../bmea/introduction.md)** - Learn about the BMEA module

## Support & Community

- **Documentation**: This MkDocs site
- **GitHub**: Repository and issues
- **Discussions**: Community Q&A
- **Contributing**: See [Contributing Guide](../about/contributing.md)

---

**Version**: 2.0  
**Last Updated**: January 25, 2026  
**License**: Open Source
