# Enterprise Architecture Templates - Documentation

Welcome to the complete documentation for the **BMAD Enterprise Architecture Template** repository. This repository provides comprehensive templates and tools for enterprise architecture practice using ArchiMate, TOGAF, and the BMAD Method.

## 📚 Documentation Structure

### Core Template Guides

#### [DRAWIO-LAYERS-GUIDE.md](DRAWIO-LAYERS-GUIDE.md)
Comprehensive guide to using DrawIO layers in ArchiMate templates (v2 enhanced).

**Topics:**
- Layer panel controls and navigation
- ArchiMate layer structure (Strategy, Business, Application, Technology)
- Common workflows (stakeholder views, migration planning)
- Advanced techniques (layer duplication, selective export)
- Best practices and troubleshooting

#### [OPENGROUP-TEMPLATES.md](OPENGROUP-TEMPLATES.md)
Complete guide to TOGAF/Open Group templates and methodology.

**Topics:**
- TOGAF ADM overview and phases
- Template usage (Excel, PowerPoint, DrawIO)
- Capability maturity assessment
- Migration planning and roadmapping
- Integration with ArchiMate

#### [OPENGROUP-DRAWIO-LAYERS-GUIDE.md](OPENGROUP-DRAWIO-LAYERS-GUIDE.md)
Detailed guide to TOGAF DrawIO v2 template with 34 layers.

**Topics:**
- 34-layer organization across 5 tabs
- TOGAF ADM Cycle, Architecture Domains, Capability Assessment
- Migration Roadmap and Stakeholder Engagement
- Layer-by-layer usage instructions
- Workflow examples and best practices

### BMEA Module Documentation

The **BMEA (BMAD Enterprise Architecture)** module integrates ArchiMate and TOGAF with the BMAD Method:

#### Main BMEA Documentation
- **[BMEA How-To Guide](../_bmad/modules/bmea/HOWTO-USE-BMEA.md)** - Complete 1,459-line guide to using BMEA
- **[BMEA Module README](../_bmad/modules/bmea/README.md)** - Module overview and structure
- **[Integration Guide](../_bmad/modules/bmea/data/integration-guide.md)** - EA-BMAD handoff details
- **[Document Discovery](../_bmad/modules/bmea/data/document-discovery.md)** - Auto-loading configuration

#### BMEA Components
- **3 Specialist Agents**: Enterprise Architect, Business Architect, Stakeholder Manager
- **7 Core Workflows**: ea-init, ea-vision, capability-assessment, business-architecture, target-architecture, gap-analysis, ea-roadmap
- **10 EA Templates**: Vision, Principles, Governance, Capability Map, Roadmap, Stakeholder Register, RAID Log, ADR, Requirements, Business Architecture
- **Integration Framework**: WP-XX → PRD-XX handoff mechanism

## 🚀 Quick Start

### For ArchiMate Modeling
1. Read [Main README](../README.md) for overview
2. Review [DRAWIO-LAYERS-GUIDE.md](DRAWIO-LAYERS-GUIDE.md)
3. Open `../templates/archimate-customer-template-v2.drawio`
4. Start modeling your enterprise architecture

### For TOGAF ADM
1. Read [OPENGROUP-TEMPLATES.md](OPENGROUP-TEMPLATES.md)
2. Review [OPENGROUP-DRAWIO-LAYERS-GUIDE.md](OPENGROUP-DRAWIO-LAYERS-GUIDE.md)
3. Choose your template format (DrawIO, Excel, PowerPoint)
4. Follow TOGAF ADM phases

### For BMEA Module
1. Read [BMEA How-To Guide](../_bmad/modules/bmea/HOWTO-USE-BMEA.md)
2. Load Enterprise Architect agent: `@enterprise-architect`
3. Run initialization workflow: `*ea-init`
4. Follow sequential EA workflows
5. Hand off work packages to BMAD for implementation

## 📂 Repository Structure

```
template-archi_bmad/
├── README.md                    # Main repository overview
├── CHANGELOG.md                 # Version history
├── BMAD-INTEGRATION-PLAN.md     # BMAD integration strategy
├── .gitignore                   # Git ignore rules
├── mkdocs.yml                   # MkDocs configuration
│
├── docs/                        # Documentation (you are here)
│   ├── index.md                # This file
│   ├── DRAWIO-LAYERS-GUIDE.md  # ArchiMate DrawIO guide
│   ├── OPENGROUP-TEMPLATES.md  # TOGAF templates guide
│   └── OPENGROUP-DRAWIO-LAYERS-GUIDE.md  # TOGAF DrawIO guide
│
├── templates/                   # All template files
│   ├── archimate-customer-template-v2.drawio  # ArchiMate (13 layers)
│   ├── archimate-customer-template.xlsx       # ArchiMate Excel
│   ├── archimate-customer-template.pptx       # ArchiMate PowerPoint
│   ├── opengroup-strategy-template-v2.drawio  # TOGAF (34 layers)
│   ├── opengroup-strategy-template.xlsx       # TOGAF Excel
│   └── opengroup-strategy-presentation.pptx   # TOGAF PowerPoint
│
├── _bmad/modules/bmea/          # BMEA Module (11,884+ lines)
│   ├── HOWTO-USE-BMEA.md       # Complete how-to guide
│   ├── README.md               # Module overview
│   ├── agents/                 # 3 EA specialist agents
│   ├── workflows/              # 7 EA workflows
│   ├── templates/              # 10 EA templates + linked templates
│   └── data/                   # Integration guides
│
├── scripts/                     # Template generation scripts
└── inputs/                      # Source materials
```

## 📖 Documentation by Use Case

### Visual Architecture Modeling
- Start: [DRAWIO-LAYERS-GUIDE.md](DRAWIO-LAYERS-GUIDE.md)
- Templates: `../templates/archimate-customer-template-v2.drawio`
- Use for: Creating visual architecture diagrams

### TOGAF ADM Implementation
- Start: [OPENGROUP-TEMPLATES.md](OPENGROUP-TEMPLATES.md)
- Templates: `../templates/opengroup-strategy-template*.xlsx|pptx|drawio`
- Use for: Following TOGAF ADM methodology

### Enterprise Transformation Programs
- Start: [BMEA How-To Guide](../_bmad/modules/bmea/HOWTO-USE-BMEA.md)
- Module: `../_bmad/modules/bmea/`
- Use for: Strategic EA planning → agile implementation

### Capability Assessment
- Guide: [BMEA How-To Guide](../_bmad/modules/bmea/HOWTO-USE-BMEA.md) - Section 5
- Workflow: `../_bmad/modules/bmea/workflows/2-strategic-analysis/capability-assessment.md`
- Template: `../_bmad/modules/bmea/templates/ea-templates/Capability-Map-template.md`
- Use for: Business capability maturity assessment

### Migration Planning
- Guide: [OPENGROUP-DRAWIO-LAYERS-GUIDE.md](OPENGROUP-DRAWIO-LAYERS-GUIDE.md) - Migration Roadmap tab
- Workflow: `../_bmad/modules/bmea/workflows/4-transformation/ea-roadmap.md`
- Template: `../_bmad/modules/bmea/templates/ea-templates/Architecture-Roadmap-template.md`
- Use for: Transformation roadmap and work package planning

## 🔗 External Resources

### ArchiMate
- [The Open Group ArchiMate](https://www.opengroup.org/archimate-forum)
- [ArchiMate 3.2 Specification](https://pubs.opengroup.org/architecture/archimate3-doc/)
- [Archi Tool](https://www.archimatetool.com/)

### TOGAF
- [The Open Group TOGAF](https://www.opengroup.org/togaf)
- [TOGAF 10 Standard](https://pubs.opengroup.org/togaf-standard/)
- [TOGAF Library](https://publications.opengroup.org/togaf-library)

### BMAD Method
- [BMAD Method Documentation](https://docs.bmad-method.org/)
- [BMAD GitHub](https://github.com/bmad-method)

## 🛠️ Tools

- **[draw.io](https://app.diagrams.net/)** - Free diagramming (ArchiMate + TOGAF)
- **[Archi](https://www.archimatetool.com/)** - Dedicated ArchiMate tool
- **[MkDocs](https://www.mkdocs.org/)** - Documentation site generator
- **[Marp](https://marp.app/)** - Markdown presentations

## 📝 Contributing

To add new documentation:
1. Create a new `.md` file in this folder
2. Update this index with a link and description
3. Add navigation entry in `../mkdocs.yml`
4. Update main `../README.md` if appropriate

## 📊 Statistics

### Templates
- **ArchiMate Templates**: 5 formats (DrawIO v1, DrawIO v2, Excel, PowerPoint, Marp)
- **TOGAF Templates**: 5 formats (DrawIO v1, DrawIO v2, Excel, PowerPoint, Marp)
- **Total Layers**: 47 (13 ArchiMate + 34 TOGAF)

### BMEA Module
- **Total Lines**: 11,884+
- **3 Agents**: 978 lines
- **7 Workflows**: 4,397 lines  
- **10 Templates**: 5,056 lines
- **Integration Framework**: 1,453 lines

### Documentation
- **Core Guides**: 4 guides (~40,000 words)
- **BMEA Guide**: 1,459 lines (comprehensive)
- **Total Documentation**: 50+ pages

---

**Version:** 2.0  
**Last Updated:** January 25, 2026  
**Repository**: template-archi_bmad  
**License**: Open Source
