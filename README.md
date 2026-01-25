# Enterprise Architecture Templates
## ArchiMate & TOGAF/Open Group

This repository contains comprehensive templates for capturing customer architecture information using both ArchiMate modeling language and TOGAF methodology. These templates are designed to facilitate workshops, data collection, and documentation of enterprise architectures.

## Overview

This repository provides two complementary sets of templates:

1. **ArchiMate Templates**: Modeling language for visual representation of enterprise architectures across all layers
2. **TOGAF/Open Group Templates**: Methodology and process framework for architecture development (ADM)

Together, these templates provide a complete toolkit for enterprise architecture practice.

## Repository Structure

```
template-archi/
├── README.md                 # This file - main documentation
├── CHANGELOG.md              # Version history
├── BMAD-INTEGRATION-PLAN.md  # BMAD Method integration plan
├── docs/                     # Documentation files
│   ├── index.md             # Documentation index
│   ├── DRAWIO-LAYERS-GUIDE.md    # ArchiMate DrawIO layers guide
│   ├── OPENGROUP-TEMPLATES.md    # TOGAF/Open Group usage guide
│   └── OPENGROUP-DRAWIO-LAYERS-GUIDE.md  # TOGAF DrawIO layers guide (34 layers)
├── templates/                # All template files
│   ├── archimate-customer-template-v2.drawio  # ArchiMate DrawIO (enhanced)
│   ├── archimate-customer-template.drawio     # ArchiMate DrawIO (basic)
│   ├── archimate-customer-template.xlsx       # ArchiMate Excel
│   ├── archimate-customer-template.pptx       # ArchiMate PowerPoint
│   ├── archimate-customer-template.md         # ArchiMate Marp
│   ├── opengroup-strategy-template.drawio     # TOGAF DrawIO (v1 - 15 layers)
│   ├── opengroup-strategy-template-v2.drawio  # TOGAF DrawIO (v2 - 34 layers)
│   ├── opengroup-strategy-template.xlsx       # TOGAF Excel (with FR/NFR/UC/RAID)
│   ├── opengroup-strategy-presentation.pptx   # TOGAF PowerPoint
│   └── opengroup-strategy-presentation.md     # TOGAF Marp
├── scripts/                  # Template generation scripts
│   ├── create_excel_template.py
│   ├── create_ppt_template.py
│   ├── create_opengroup_drawio_template.py        # v1 basic
│   ├── create_opengroup_drawio_template_v2.py     # v2 enhanced
│   ├── create_opengroup_ppt_template.py
│   └── pdf_to_html.py
├── inputs/                   # Source materials
│   ├── ArchiUserGuide.pdf
│   └── ArchiUserGuide.html
└── _bmad/                    # BMAD Method integration
    └── modules/
        └── bmea/             # BMAD Enterprise Architecture module
            ├── agents/       # EA specialist agents
            ├── workflows/    # EA workflow definitions
            ├── templates/    # Linked templates
            ├── data/         # Reference documentation
            ├── bmea-module.yaml
            └── README.md     # BMEA module documentation
```

## Templates Included

### ArchiMate Templates

ArchiMate templates focus on **modeling and notation** - visualizing the architecture.

### 1. DrawIO Template

**Files:** 
- `templates/archimate-customer-template-v2.drawio` (Enhanced)
- `templates/archimate-customer-template.drawio` (Basic)

**Purpose:** Visual diagramming and modeling

**Two versions available:**
- **v1 (Basic)**: Simple template with element shapes per tab
- **v2 (Enhanced)**: Advanced template with **multiple layers per diagram** for better organization

**v2 Enhanced Features:**
- **Multiple layers within each diagram** - organize elements by category
- **Toggle layer visibility** - show/hide specific element types
- **Lock layers** - prevent accidental edits
- **Separate current vs target states** - Application layer has distinct layers for as-is and to-be
- **Organize by location** - Technology layer separates on-premise vs cloud
- **Cross-layer view** - dedicated diagram showing relationships across all layers

**Contains (v2):**
- **Strategy Layer** diagram with layers:
  - Motivation Elements (stakeholders, drivers, goals, outcomes, principles)
  - Strategy Elements (resources, capabilities, value streams)
  - Relationships
  - Notes & Annotations
  
- **Business Layer** diagram with layers:
  - Actors & Roles (active structure)
  - Processes & Functions (behavior)
  - Objects & Data (passive structure)
  - Relationships
  - Notes
  
- **Application Layer** diagram with layers:
  - Current State (legacy systems)
  - Target State (future applications)
  - Services & Interfaces
  - Integration
  - Documentation
  
- **Technology Layer** diagram with layers:
  - On-Premise Infrastructure
  - Cloud Infrastructure
  - Network & Communication
  - System Software
  - Notes
  
- **Cross-Layer View** diagram with layers:
  - Strategy Layer elements
  - Business Layer elements
  - Application Layer elements
  - Technology Layer elements
  - Cross-Layer Relationships
  - Instructions

**How to use:**
1. Open with [draw.io](https://app.diagrams.net/) (desktop or web)
2. Navigate between diagram tabs for different ArchiMate layers
3. **Use View → Layers panel** to toggle layer visibility
4. **Lock layers** you don't want to edit (click lock icon)
5. **Rename layers** to match your use case
6. Duplicate and customize element shapes
7. Fill in customer-specific information
8. Create relationships by connecting elements
9. **Hide layers** to create filtered views for different stakeholders
10. **Export with specific layers** - choose which layers to include in export

**Layer Usage Tips:**
- Toggle "Current State" and "Target State" layers to visualize migration
- Hide "Notes" layer when presenting to executives
- Lock "Background" layer to prevent accidental edits
- Duplicate layers to create scenario variations
- Export only relevant layers for specific stakeholder views

**Color Coding:**
- 🟨 Strategy Layer: Yellow tones
- 🟧 Business Layer: Orange tones
- 🟦 Application Layer: Blue tones
- 🟩 Technology Layer: Green tones

### 2. Excel Template

**File:** `templates/archimate-customer-template.xlsx`

**Purpose:** Structured data collection and inventory

**Contains 7 worksheets:**
1. **Overview**: Instructions and template guide
2. **Strategy Layer**: Strategic elements with ID, type, name, description, owner, properties
3. **Business Layer**: Business elements with detailed attributes
4. **Application Layer**: Application inventory with version and vendor information
5. **Technology Layer**: Infrastructure components with location and properties
6. **Relationships**: Cross-layer relationships with source, target, and type
7. **Metadata**: Project information and stakeholder contact details

**How to use:**
1. Open with Microsoft Excel, LibreOffice Calc, or Google Sheets
2. Start with the Overview sheet for guidance
3. Fill in each layer sheet with customer data
4. Use consistent ID prefixes (STR-, BUS-, APP-, TEC-)
5. Document relationships in the Relationships sheet
6. Update Metadata sheet with project details
7. Example rows provided as reference (can be deleted)

**Features:**
- Pre-formatted headers with color coding
- Example data rows for guidance
- Data validation ready
- Print-friendly layouts

### 3. PowerPoint Template

**File:** `templates/archimate-customer-template.pptx`

**Purpose:** Customer presentations and workshop facilitation

**Contains 9 slides:**
1. **Title Slide**: Project introduction
2. **Agenda**: Workshop structure
3. **ArchiMate Overview**: Framework introduction with layer visualization
4. **Strategy Layer**: Goals, capabilities, and strategic elements
5. **Business Layer**: Processes, services, and business objects
6. **Application Layer**: Systems, data, and interfaces
7. **Technology Layer**: Infrastructure and networks
8. **Relationships**: Dependencies and connections
9. **Next Steps**: Action items and follow-up

**How to use:**
1. Open with Microsoft PowerPoint, Keynote, or Google Slides
2. Customize [Customer Name] and [Date] placeholders
3. Fill in bracketed placeholders with actual data
4. Add diagrams from DrawIO template as images
5. Adjust slides based on workshop focus
6. Use for customer presentations and workshops

**Design Features:**
- Color-coded slides matching ArchiMate layers
- Professional, clean layout
- Easy-to-edit text boxes and tables
- Consistent typography

### 4. Marp Template

**File:** `templates/archimate-customer-template.md`

**Purpose:** Technical presentations and documentation

**Contains:**
- 30+ slides covering all ArchiMate aspects
- Detailed questionnaires for each layer
- Relationship mapping guidance
- Best practices and tips
- Appendix with element references
- Markdown-based for version control

**How to use:**
1. Install [Marp CLI](https://github.com/marp-team/marp-cli) or use [Marp for VS Code](https://marketplace.visualstudio.com/items?itemName=marp-team.marp-vscode)
2. Edit the markdown file with any text editor
3. Preview: `marp --preview archimate-customer-template.md`
4. Export to PDF: `marp archimate-customer-template.md --pdf`
5. Export to PPTX: `marp archimate-customer-template.md --pptx`
6. Export to HTML: `marp archimate-customer-template.md --html`

**Commands:**
```bash
# Install Marp CLI
npm install -g @marp-team/marp-cli

# Preview presentation
marp --preview archimate-customer-template.md

# Generate PDF
marp archimate-customer-template.md -o presentation.pdf

# Generate PowerPoint
marp archimate-customer-template.md -o presentation.pptx
```

**Features:**
- Version-controllable (Git-friendly)
- Easy to update and maintain
- Professional styling with custom CSS
- Color-coded sections
- Comprehensive content including appendices

---

### TOGAF/Open Group Templates

TOGAF templates focus on **process and methodology** - the Architecture Development Method (ADM).

See [docs/OPENGROUP-TEMPLATES.md](docs/OPENGROUP-TEMPLATES.md) for detailed usage guide.

#### 1. DrawIO Template (TOGAF)

**Two versions available:**
- **v1 (Basic)**: `templates/opengroup-strategy-template.drawio` - 15 layers across 5 tabs
- **v2 (Enhanced)**: `templates/opengroup-strategy-template-v2.drawio` - **34 layers across 5 tabs**

**File (Enhanced v2):** `templates/opengroup-strategy-template-v2.drawio`

**Purpose:** Visual representation of TOGAF ADM with MAXIMIZED layer organization

**Contains 5 tabs with enhanced layers:**

1. **TOGAF ADM Cycle** (7 layers)
   - Preliminary Phase
   - Phases A-B (Vision and Business)
   - Phases C-D (Systems and Technology)
   - Phases E-F (Implementation)
   - Phases G-H (Governance and Change)
   - Requirements Management
   - Notes and Documentation

2. **Architecture Domains** (8 layers)
   - Business - Structure
   - Business - Processes
   - Data - Entities and Models
   - Data - Flows and Governance
   - Application - Portfolio
   - Application - Integration
   - Technology - Infrastructure
   - Cross-Domain Relationships

3. **Capability Assessment** (6 layers)
   - Enterprise Architecture Capabilities
   - Domain Architecture Capabilities
   - Governance Capabilities
   - Delivery Capabilities
   - Gap Analysis
   - Action Plans

4. **Migration Roadmap** (7 layers)
   - Timeline
   - Foundation Initiatives
   - Quick Wins
   - Strategic Initiatives
   - Dependencies
   - Resources and Budget
   - Risks and Mitigation

5. **Stakeholder Engagement** (6 layers) - NEW!
   - Executive Stakeholders
   - Business Stakeholders
   - Technical Stakeholders
   - Stakeholder Concerns
   - Communication Plan
   - Influence and Power

**How to use:**
1. Open with draw.io (desktop or web)
2. Navigate between tabs for different TOGAF views
3. **Use View → Layers panel** to toggle layer visibility
4. **Lock layers** you're not editing (click lock icon)
5. **Hide layers** to create filtered views for different stakeholders
6. Customize for your organization's ADM implementation
7. Fill in customer-specific architecture data
8. **Export with specific layers** - choose which layers to include

**Enhanced v2 Features:**
- 34 total layers (vs 15 in v1) for superior organization
- Phase-based layers in ADM Cycle (organize by A-B, C-D, E-F, G-H)
- Domain-split layers (Business Structure vs Processes)
- Capability layers by category (EA, Domain, Governance, Delivery)
- Initiative layers by type (Foundation, Quick Wins, Strategic)
- NEW Stakeholder Engagement tab with 6 layers
- Detailed labeled connections between elements
- Budget, resource, and risk tracking layers

See [OPENGROUP-DRAWIO-LAYERS-GUIDE.md](docs/OPENGROUP-DRAWIO-LAYERS-GUIDE.md) for complete layer usage guide

#### 2. Excel Template (TOGAF)

**File:** `templates/opengroup-strategy-template.xlsx`

**Purpose:** Structured TOGAF ADM data capture and planning

**Contains 9 worksheets:**
1. **Overview**: TOGAF ADM introduction and instructions
2. **Phase A - Vision**: Architecture vision, stakeholders, business drivers, principles
3. **Phase B - Business**: Business capabilities, processes, value streams
4. **Phase C - Information Systems**: Applications, data architecture, integrations
5. **Phase D - Technology**: Technology platforms, infrastructure, cloud services
6. **Phase F - Migration Planning**: Work packages, dependencies, resources, budget
7. **Capability Assessment**: Current vs target maturity (5 levels), gaps, investments
8. **Architecture Roadmap**: Quarterly timeline with initiatives and milestones
9. **Governance**: ARB structure, compliance, metrics

**How to use:**
1. Start with Overview for TOGAF guidance
2. Work through ADM phases sequentially (A → B → C → D → F)
3. Complete Capability Assessment for maturity analysis
4. Build Architecture Roadmap with planned initiatives
5. Define Governance framework

**Features:**
- Color-coded worksheets per TOGAF phase
- Pre-formatted tables and headers
- Example data for guidance
- Maturity level definitions (1-5)
- Ready for stakeholder presentation

#### 3. PowerPoint Template (TOGAF)

**File:** `templates/opengroup-strategy-presentation.pptx`

**Purpose:** TOGAF ADM presentations and stakeholder communication

**Contains 10 slides:**
1. **Title Slide**: TOGAF/Open Group Strategy
2. **TOGAF ADM Overview**: Circular ADM diagram with 9 phases
3. **Phase A - Vision**: Architecture vision objectives and deliverables
4. **Phase B - Business**: Business architecture with capability grid
5. **Phase C - Information Systems**: Application and data layers
6. **Phase D - Technology**: Technology stack visualization
7. **Phase F - Migration Planning**: Roadmap table with work packages
8. **Capability Assessment**: Maturity matrix (current vs target)
9. **Phase G - Governance**: ARB and compliance framework
10. **Next Steps**: Action items and follow-up

**How to use:**
1. Customize with your organization's branding
2. Update placeholder content with actual data
3. Use for ARB presentations
4. Present ADM cycle to stakeholders
5. Export to PDF for distribution

**Design Features:**
- Color-coded slides by TOGAF phase
- Visual diagrams (ADM cycle, capability grids)
- Professional layout
- Consistent with TOGAF color scheme

#### 4. Marp Template (TOGAF)

**File:** `templates/opengroup-strategy-presentation.md`

**Purpose:** Comprehensive TOGAF workshop and training

**Contains:**
- 35+ slides covering complete TOGAF ADM
- Detailed explanation of each ADM phase
- Architecture domains overview
- Capability maturity assessment framework
- Governance and stakeholder management
- Integration with ArchiMate
- Hands-on workshop activities
- Best practices and common pitfalls
- Quick start guide

**How to use:**
1. Install Marp CLI or use Marp for VS Code
2. Edit markdown file as needed
3. Export to PDF, PPTX, or HTML
4. Use for TOGAF training workshops
5. Customize activities for your audience

**Commands:**
```bash
# Preview presentation
marp --preview opengroup-strategy-presentation.md

# Generate PDF
marp opengroup-strategy-presentation.md -o togaf-workshop.pdf

# Generate PowerPoint
marp opengroup-strategy-presentation.md -o togaf-workshop.pptx
```

**Features:**
- Workshop format with activities
- Comprehensive TOGAF coverage
- Integration guidance with ArchiMate
- Markdown-based for version control
- Easy to customize and extend

## ArchiMate Layers Overview

### Strategy Layer
**Purpose:** Capture high-level direction and motivation
- **Elements:** Resources, Capabilities, Course of Action, Stakeholders, Drivers, Goals, Outcomes, Principles, Requirements, Constraints

### Business Layer
**Purpose:** Document business structure and processes
- **Active Elements:** Business Actor, Business Role, Business Collaboration
- **Behavior Elements:** Business Process, Business Function, Business Interaction, Business Event, Business Service
- **Passive Elements:** Business Object, Contract, Representation, Product

### Application Layer
**Purpose:** Inventory application systems and data
- **Active Elements:** Application Component, Application Collaboration
- **Behavior Elements:** Application Function, Application Interaction, Application Process, Application Event, Application Service
- **Passive Elements:** Data Object

### Technology Layer
**Purpose:** Map infrastructure and technology
- **Active Elements:** Node, Device, System Software, Technology Collaboration, Path, Communication Network
- **Behavior Elements:** Technology Function, Technology Process, Technology Interaction, Technology Event, Technology Service
- **Passive Elements:** Artifact

## Common ArchiMate Relationships

| Relationship | Symbol | Description | Example |
|--------------|--------|-------------|---------|
| Composition | ⬤—◆ | Part of | Sub-process is part of Process |
| Aggregation | ⬤—◇ | Grouped with | Services grouped in Portfolio |
| Assignment | ⬤—▶ | Assigned to | Role assigned to Process |
| Realization | ⬤--▶ | Realizes | Process realizes Service |
| Serving | ⬤→ | Serves | Application serves Process |
| Access | ⬤-→ | Accesses | Process accesses Data |
| Flow | ⬤⟶ | Flows to | Data flows between Processes |
| Triggering | ⬤⇢ | Triggers | Event triggers Process |
| Influence | ⬤⤏ | Influences | Goal influences Process |
| Association | ⬤--- | Associated | Generic relationship |
| Specialization | ⬤◁ | Specializes | Specialization of concept |

## Workshop Best Practices

### Preparation
1. **Schedule appropriately**: 2-4 hours for initial capture
2. **Invite key stakeholders**: Ensure representation from all areas
3. **Send templates in advance**: Allow pre-population where possible
4. **Set clear objectives**: Define what information is needed

### During the Workshop
1. **Start with Strategy Layer**: Establish context and goals
2. **Work top-down**: Strategy → Business → Application → Technology
3. **Document as you go**: Capture information in real-time
4. **Validate relationships**: Confirm connections between elements
5. **Note assumptions**: Document anything unclear or assumed
6. **Identify gaps**: Mark areas needing follow-up

### After the Workshop
1. **Review and consolidate**: Clean up notes and diagrams
2. **Validate with stakeholders**: Share draft for confirmation
3. **Complete missing information**: Follow up on gaps
4. **Create detailed views**: Develop specific viewpoints
5. **Maintain documentation**: Keep architecture current

## Usage Workflow

### Step 1: Preparation
- Select appropriate template(s) based on workshop format
- Customize with customer branding if needed
- Review and familiarize with ArchiMate concepts

### Step 2: Information Gathering
- Use DrawIO for visual modeling during workshops
- Use Excel for structured data collection
- Use PowerPoint/Marp for presenting to stakeholders

### Step 3: Documentation
- Populate Excel template with captured information
- Create visual diagrams in DrawIO
- Generate presentation from captured data

### Step 4: Validation
- Review with stakeholders using PowerPoint/Marp
- Update templates based on feedback
- Ensure relationships are accurately documented

### Step 5: Delivery
- Export diagrams from DrawIO
- Share Excel workbook for detailed reference
- Deliver presentation summarizing findings

## Customization Tips

### For Specific Industries
- Add industry-specific element types in Excel
- Create custom DrawIO shapes
- Include industry regulations in Strategy Layer

### For Different Organization Sizes
- **Small organizations**: Focus on Business and Application layers
- **Medium organizations**: Include all layers with less detail
- **Large organizations**: Use full templates with detailed attributes

### For Different Purposes
- **Current State**: Focus on "as-is" documentation
- **Target State**: Emphasize future capabilities
- **Gap Analysis**: Compare current vs target
- **Migration Planning**: Add implementation elements

## ArchiMate vs TOGAF: When to Use Which?

| Aspect | ArchiMate | TOGAF |
|--------|-----------|-------|
| **Focus** | Modeling language (WHAT) | Methodology and process (HOW) |
| **Purpose** | Visual representation and notation | Architecture development process |
| **Use Cases** | Diagrams, models, viewpoints | Project planning, governance, ADM phases |
| **Deliverables** | Architecture models and views | Architecture artifacts, plans, roadmaps |
| **Best For** | Communicating architecture visually | Managing architecture development lifecycle |
| **Integration** | Use ArchiMate diagrams within TOGAF ADM phases | Use TOGAF process to create ArchiMate models |

**Together:** ArchiMate provides the notation, TOGAF provides the methodology - they complement each other perfectly.

## File Information

### Generated Files

#### ArchiMate Templates
| File | Size | Format | Tool |
|------|------|--------|------|
| `archimate-customer-template-v2.drawio` | ~37 KB | XML | draw.io |
| `archimate-customer-template.drawio` | ~13 KB | XML | draw.io |
| `archimate-customer-template.xlsx` | ~12 KB | XLSX | Excel/Calc |
| `archimate-customer-template.pptx` | ~38 KB | PPTX | PowerPoint |
| `archimate-customer-template.md` | ~17 KB | Markdown | Marp |

#### TOGAF/Open Group Templates
| File | Size | Format | Tool |
|------|------|--------|------|
| `opengroup-strategy-template.drawio` | ~36 KB | XML | draw.io (v1 - 15 layers) |
| `opengroup-strategy-template-v2.drawio` | ~51 KB | XML | draw.io (v2 - 34 layers) |
| `opengroup-strategy-template.xlsx` | ~13 KB | XLSX | Excel/Calc |
| `opengroup-strategy-presentation.pptx` | ~41 KB | PPTX | PowerPoint |
| `opengroup-strategy-presentation.md` | ~12 KB | Markdown | Marp |

### Source Files

The templates were generated using Python scripts:

**ArchiMate:**
- `pdf_to_html.py` - Converts ArchiMate User Guide PDF to HTML
- `create_excel_template.py` - Generates ArchiMate Excel workbook
- `create_ppt_template.py` - Generates ArchiMate PowerPoint presentation

**TOGAF/Open Group:**
- `create_opengroup_drawio_template.py` - Generates TOGAF DrawIO template (v1 - basic)
- `create_opengroup_drawio_template_v2.py` - Generates TOGAF DrawIO template (v2 - enhanced)
- `create_opengroup_ppt_template.py` - Generates TOGAF PowerPoint presentation
- Excel and Marp templates created with embedded Python scripts (uv)

### Dependencies

Python scripts use:
- `openpyxl` for Excel generation
- `python-pptx` for PowerPoint generation
- `pdfplumber` for PDF processing

## Documentation

Detailed documentation is available in the `docs/` folder:

- **[docs/index.md](docs/index.md)** - Documentation index and quick links
- **[docs/DRAWIO-LAYERS-GUIDE.md](docs/DRAWIO-LAYERS-GUIDE.md)** - Complete guide to using DrawIO layers in ArchiMate templates
- **[docs/OPENGROUP-TEMPLATES.md](docs/OPENGROUP-TEMPLATES.md)** - Complete guide to TOGAF/Open Group templates
- **[docs/OPENGROUP-DRAWIO-LAYERS-GUIDE.md](docs/OPENGROUP-DRAWIO-LAYERS-GUIDE.md)** - Complete guide to TOGAF DrawIO v2 enhanced layers (34 layers)

**ArchiMate DrawIO Layers Guide covers:**
- Layer panel controls and shortcuts
- Layer structure for each diagram
- Common workflows (stakeholder views, migration planning)
- Advanced techniques (layer duplication, selective export)
- Best practices and troubleshooting

**TOGAF/Open Group Templates Guide covers:**
- TOGAF ADM overview and phases
- Template usage instructions
- Capability maturity assessment
- Migration planning
- Integration with ArchiMate templates

**TOGAF DrawIO Layers Guide covers:**
- 34 layers across 5 tabs organization
- Layer-by-layer usage instructions
- Common workflows (executive presentations, technical workshops, gap analysis)
- Advanced techniques (scenario comparison, selective export, collaboration)
- Best practices and troubleshooting

## Additional Resources

### ArchiMate Resources
- [The Open Group ArchiMate](https://www.opengroup.org/archimate-forum) - Official ArchiMate Forum
- [ArchiMate 3.2 Specification](https://pubs.opengroup.org/architecture/archimate3-doc/) - Complete specification
- [Archi Tool](https://www.archimatetool.com/) - Free ArchiMate modeling tool
- [ArchiMate Cookbook](https://www.hosiaisluoma.fi/ArchiMate-Cookbook.pdf) - Practical patterns

### TOGAF Resources
- [The Open Group TOGAF](https://www.opengroup.org/togaf) - Official TOGAF website
- [TOGAF 10 Standard](https://pubs.opengroup.org/togaf-standard/) - Complete TOGAF 10 documentation
- [TOGAF Library](https://publications.opengroup.org/togaf-library) - Reference materials and guides
- [Architecture Forum](https://www.opengroup.org/forum/architecture-forum) - Community discussions

### Tools
- [draw.io](https://app.diagrams.net/) - Free diagramming tool (both ArchiMate and TOGAF)
- [Archi](https://www.archimatetool.com/) - Dedicated ArchiMate tool
- [Marp](https://marp.app/) - Markdown presentation ecosystem
- [Sparx Enterprise Architect](https://sparxsystems.com/products/ea/) - Professional EA tool (ArchiMate + TOGAF)
- [Visual Paradigm](https://www.visual-paradigm.com/) - Professional modeling tool
- [MEGA HOPEX](https://www.mega.com/) - Enterprise architecture suite

### Training & Certification
- **ArchiMate**: The Open Group ArchiMate Certification (Foundation, Practitioner)
- **TOGAF**: TOGAF 10 Certification (Foundation, Certified)
- Online courses: Udemy, Coursera, LinkedIn Learning
- Workshops and webinars from The Open Group

## BMAD Method Integration

### BMEA Module (BMAD Enterprise Architecture)

This repository now includes the **BMEA module** - a complete integration of ArchiMate and TOGAF frameworks with the BMAD Method (Breakthrough Method for Agile AI-Driven Development).

#### What is BMEA?

BMEA extends the BMAD Method with enterprise architecture capabilities, enabling organizations to:
- Perform strategic EA planning using TOGAF ADM
- Create visual architecture models with ArchiMate
- Seamlessly transition from EA strategy to agile implementation
- Maintain full traceability from business goals to code

#### Key Features

- **3 Specialized EA Agents**:
  - Enterprise Architect (TOGAF ADM & ArchiMate expert)
  - Business Architect (Capability modeling & value streams)
  - Stakeholder Manager (Engagement & communication)

- **7 Core EA Workflows** covering:
  - EA initialization (`ea-init`)
  - Architecture vision (`ea-vision`)
  - Capability assessment (`capability-assessment`)
  - Business architecture design (`business-architecture`)
  - Target architecture design (`target-architecture`)
  - Gap analysis (`gap-analysis`)
  - EA roadmap and migration planning (`ea-roadmap`)

- **10 EA Document Templates**:
  - EA Vision, Architecture Principles, Governance Framework
  - Business Architecture, Capability Map, Architecture Roadmap
  - Stakeholder Register, RAID Log, ADR, Requirements

- **ArchiMate & TOGAF Template Integration**:
  - All templates from this repository linked into BMEA module
  - Ready for use in EA workflows
  - Complete visual modeling support

#### Quick Start with BMEA

1. **Read the How-To Guide**:
   ```bash
   # Complete guide to using BMEA
   cat _bmad/modules/bmea/HOWTO-USE-BMEA.md
   ```

2. **Initialize EA Program**:
   ```bash
   # Load Enterprise Architect agent
   @enterprise-architect
   
   # Run EA initialization workflow
   *ea-init
   ```

3. **Follow Sequential Workflows**:
   - Phase 1: `ea-init` → `ea-vision` (2-7 weeks)
   - Phase 2: `capability-assessment` (2-4 weeks)
   - Phase 3: `business-architecture` → `target-architecture` (8-14 weeks)
   - Phase 4: `gap-analysis` → `ea-roadmap` (8-12 weeks)

4. **Hand Off to BMAD**: Work packages (WP-XX) become PRDs for agile implementation

#### Use Cases

- Enterprise digital transformation
- Cloud migration planning
- Application portfolio rationalization
- Operating model redesign
- M&A integration
- Regulatory compliance programs
- Technology modernization
- Business capability assessment

#### Documentation

- **[How to Use BMEA](_bmad/modules/bmea/HOWTO-USE-BMEA.md)** - Complete 1,459-line how-to guide
- **[BMEA Module README](_bmad/modules/bmea/README.md)** - Module overview and structure
- **[BMAD Integration Plan](BMAD-INTEGRATION-PLAN.md)** - Integration strategy and roadmap
- **[Integration Guide](_bmad/modules/bmea/data/integration-guide.md)** - EA-BMAD handoff details
- **[Document Discovery](_bmad/modules/bmea/data/document-discovery.md)** - Auto-loading configuration

#### Module Statistics

- **Total Lines**: 11,884+ (production-ready)
- **3 Agents**: 978 lines
- **7 Workflows**: 4,397 lines
- **10 EA Templates**: 5,056 lines
- **Integration Framework**: 1,453 lines

#### Integration Architecture

```
Business Goal → Capability Gap → Work Package (WP-XX)
      ↓              ↓                    ↓
   BMEA EA       BMEA EA            BMEA → BMAD Handoff
   Agent         Agent                    ↓
                                    PRD-XX (PM Agent)
                                          ↓
                                    Architecture Doc (Architect)
                                          ↓
                                    Epics & Stories (Analyst)
                                          ↓
                                    Sprint Planning (SM)
                                          ↓
                                    Implementation (Dev/QA)
                                          ↓
                                    Deployment → Gap Closed
```

The BMEA module provides the strategic EA layer while seamlessly handing off to standard BMAD agile workflows for implementation. Full traceability is maintained from business goals to deployed code.

---

## License

These templates are provided as-is for use in capturing customer architecture information. Modify and adapt as needed for your specific requirements.

## Contributing

Suggestions for improvements are welcome! Consider:
- Additional viewpoints or perspectives
- Industry-specific templates
- Enhanced questionnaires
- Improved visual designs

## Support

For questions or issues with these templates:
1. Review the ArchiMate User Guide (`ArchiUserGuide.html`)
2. Consult The Open Group ArchiMate documentation
3. Engage with the ArchiMate community

---

**Version:** 1.0  
**Last Updated:** January 2026  
**Based on:** ArchiMate 3.1 Specification
