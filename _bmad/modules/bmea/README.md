# BMAD Enterprise Architecture (BMEA) Module

## Overview
The BMEA module extends the BMAD Method with enterprise architecture capabilities, integrating TOGAF Architecture Development Method (ADM) and ArchiMate visual modeling language. This module enables organizations to perform strategic EA planning while maintaining seamless integration with agile AI-driven development workflows.

## Key Features
- **TOGAF ADM Support**: Complete implementation of all 9 TOGAF phases
- **ArchiMate Modeling**: Visual architecture notation across Strategy, Business, Application, and Technology layers
- **Business Capability Mapping**: Identify, model, and assess organizational capabilities
- **Value Stream Design**: Map end-to-end value delivery flows
- **Capability Maturity Assessment**: Evaluate and improve capability maturity
- **Gap Analysis & Roadmapping**: Define phased transformation approaches
- **Architecture Governance**: Establish compliance frameworks and processes
- **Stakeholder Management**: Comprehensive stakeholder engagement and communication
- **BMAD Integration**: Seamless handoff between EA planning and agile delivery

## Module Structure

```
_bmad/modules/bmea/
├── agents/                         # EA specialist agents
│   ├── enterprise-architect.md     # TOGAF ADM & ArchiMate expert
│   ├── business-architect.md       # Capability modeling & value streams
│   └── stakeholder-manager.md      # Stakeholder engagement specialist
│
├── workflows/                      # EA workflow definitions
│   ├── 1-ea-initialization/        # EA program setup
│   ├── 2-strategic-analysis/       # Current state & capability assessment
│   ├── 3-target-architecture/      # Future state design
│   └── 4-transformation/           # Gap analysis & roadmap
│
├── templates/                      # EA templates and artifacts
│   ├── archimate/                  # ArchiMate templates
│   │   ├── archimate-customer-template-v2.drawio
│   │   └── archimate-layers-guide.md
│   ├── togaf/                      # TOGAF templates
│   │   ├── opengroup-strategy-template-v2.drawio
│   │   ├── opengroup-strategy-template.xlsx
│   │   ├── opengroup-presentation.pptx
│   │   └── opengroup-presentation.md
│   ├── ea-templates/               # EA document templates
│   └── guides/                     # How-to guides
│
├── data/                           # Reference documentation
│   ├── togaf-reference.md          # TOGAF methodology guide
│   ├── archimate-guide.md          # ArchiMate notation reference
│   ├── ea-best-practices.md        # EA best practices
│   └── bmad-ea-integration.md      # Integration patterns
│
├── bmea-module.yaml                # Module configuration
└── README.md                       # This file
```

## Agents

### Enterprise Architect
**Role**: TOGAF ADM and ArchiMate specialist for enterprise-wide architecture

**Key Workflows**:
- `*ea-init` - Initialize EA program
- `*ea-vision` - Create architecture vision (TOGAF Phase A)
- `*assess-current-state` - Document current architecture (TOGAF Phase B-D baseline)
- `*target-architecture` - Design target state (TOGAF Phase B-D target)
- `*gap-analysis` - Identify gaps between current and target
- `*ea-roadmap` - Create transformation roadmap (TOGAF Phase E-F)
- `*architecture-governance` - Establish governance (TOGAF Phase G)
- `*compliance-review` - Review project compliance
- `*change-management` - Manage architecture changes (TOGAF Phase H)

**Outputs**: EA Vision, Architecture docs, Roadmaps, Governance frameworks

### Business Architect
**Role**: Business capability modeling and value stream mapping specialist

**Key Workflows**:
- `*model-capabilities` - Create business capability map
- `*capability-assessment` - Assess capability maturity
- `*design-value-streams` - Model end-to-end value delivery
- `*map-processes` - Document business processes
- `*operating-model` - Design target operating model
- `*align-strategy` - Link capabilities to strategic goals
- `*business-architecture` - Complete business architecture (TOGAF Phase B)

**Outputs**: Capability maps, Value streams, Process models, Maturity assessments

### Stakeholder Manager
**Role**: Stakeholder engagement and communication planning specialist

**Key Workflows**:
- `*identify-stakeholders` - Create stakeholder register
- `*analyze-concerns` - Document stakeholder concerns
- `*plan-communication` - Create communication strategy
- `*create-raci` - Develop RACI matrix
- `*engagement-strategy` - Design engagement approach
- `*manage-change` - Support change management

**Outputs**: Stakeholder register, Communication plans, RACI matrices, Engagement strategies

## TOGAF ADM Integration

The BMEA module implements all 9 phases of TOGAF ADM:

| TOGAF Phase | BMEA Workflows | BMAD Phase Mapping |
|-------------|----------------|-------------------|
| Preliminary | `*ea-init` | Analysis (expanded) |
| Phase A: Vision | `*ea-vision`, `*identify-stakeholders` | Planning (strategic) |
| Phase B: Business | `*business-architecture`, `*model-capabilities` | Planning |
| Phase C: Information Systems | `*target-architecture` (data/app) | Solutioning |
| Phase D: Technology | `*target-architecture` (tech) | Solutioning |
| Phase E: Opportunities | `*gap-analysis`, `*ea-roadmap` | Implementation planning |
| Phase F: Migration | `*ea-roadmap` (detailed) | Implementation planning |
| Phase G: Governance | `*architecture-governance`, `*compliance-review` | Continuous |
| Phase H: Change | `*change-management` | Continuous |
| Requirements Mgmt | Throughout all workflows | Continuous |

## ArchiMate Support

The module includes comprehensive ArchiMate support:

**Layers**:
- **Strategy Layer**: Goals, outcomes, capabilities, resources
- **Business Layer**: Actors, roles, processes, services
- **Application Layer**: Applications, components, interfaces
- **Technology Layer**: Devices, networks, infrastructure

**Templates**:
- ArchiMate Customer Template (v2) with 13 organized layers
- OpenGroup Strategy Template (v2) with 34 layers across 5 tabs
- Layer organization guides and best practices

**Modeling Guidance**:
- Layer-specific best practices
- Relationship types and usage
- Viewpoint creation for different stakeholders
- Integration patterns between layers

## Integration with BMAD Method

### Planning Track: Enterprise Architecture (Level 4)

When you initialize a BMAD project at enterprise scale, BMEA provides:

1. **EA Initialization** (BMEA workflows)
   - Define scope and stakeholders
   - Establish principles and governance
   - Create EA vision

2. **Strategic Analysis** (BMEA + BMAD)
   - Current state assessment
   - Capability maturity evaluation
   - Stakeholder concern analysis

3. **Target Architecture** (BMEA workflows)
   - Design future state across all domains
   - Model target capabilities and processes
   - Define technology standards

4. **Transformation Planning** (BMEA → BMAD handoff)
   - Gap analysis
   - Create migration roadmap
   - Define work packages → PMAgent converts to PRDs

5. **Implementation** (Standard BMAD with EA context)
   - PM creates PRDs within EA constraints
   - Architect designs solutions compliant with EA standards
   - SM manages sprints with EA governance
   - Dev implements with EA context loaded

### Context Loading

BMAD agents automatically load EA context:
- **All Agents**: EA-Vision.md, Architecture-Principles.md
- **Architect/Dev**: Technology-Standards.md, Target-Technology-Architecture.md
- **PM/Analyst**: Capability-Map, Business-Architecture.md
- **All Agents**: NFRs from Maturity-Assessment.md

### Traceability

Full traceability from strategy to code:
```
Business Goal → Capability → Work Package → PRD → Epic → Story → Code
```

## Templates

### ArchiMate Templates
- **archimate-customer-template-v2.drawio**: 13-layer template for customer architecture capture
  - Strategy: 2 layers (Goals/Outcomes, Capabilities/Resources)
  - Business: 3 layers (Actors, Processes, Services/Objects)
  - Application: 4 layers (Services, Components, Interfaces, Data)
  - Technology: 3 layers (Infrastructure, Platforms, Networks)
  - Cross-Layer: 1 layer

### TOGAF Templates
- **opengroup-strategy-template-v2.drawio**: 34-layer template across 5 tabs
  - Tab 1: TOGAF ADM Cycle (7 layers)
  - Tab 2: Architecture Domains (8 layers)
  - Tab 3: Capability Assessment (6 layers)
  - Tab 4: Migration Roadmap (7 layers)
  - Tab 5: Stakeholder Engagement (6 layers)

- **opengroup-strategy-template.xlsx**: Structured data capture
  - Overview, Phase A-H worksheets
  - Capability Assessment, Roadmap
  - Governance, FR/NFR/UC, RAID Log

- **Presentation Templates**: PowerPoint and Marp for stakeholder communication

### EA Document Templates
- EA-Vision-template.md
- Business-Architecture-template.md
- Capability-Map-template.md
- Architecture-Roadmap-template.md
- RAID-Log-template.md
- Stakeholder-Register-template.md
- Communication-Plan-template.md

## Getting Started

### 1. Installation
```bash
# Install BMAD Method with BMEA module
npx bmad-method install

# Select modules during installation:
# [x] BMad Method (BMM)
# [x] Enterprise Architecture (BMEA) ← Select this
```

### 2. Initialize EA Program
```bash
# Load Enterprise Architect agent
/enterprise-architect

# Initialize EA program
*ea-init
```

### 3. Follow EA Track
The EA track guides you through:
1. EA Initialization
2. Strategic Analysis (current state + capabilities)
3. Target Architecture Design
4. Gap Analysis & Roadmapping
5. Handoff to BMAD Implementation

### 4. Common Workflows

**Enterprise Digital Transformation**:
```
*ea-vision → *assess-current-state → *capability-assessment → 
*target-architecture → *gap-analysis → *ea-roadmap →
[Hand off to PM agent for PRD creation]
```

**New Product in Existing EA**:
```
[Load EA context automatically] →
Standard BMAD workflows with EA compliance →
*compliance-review (periodic governance checks)
```

## Use Cases

- **Enterprise Digital Transformation**: Complete transformation planning and execution
- **Cloud Migration**: Strategic cloud adoption planning
- **Application Portfolio Rationalization**: Optimize application landscape
- **Operating Model Redesign**: Transform how organization operates
- **M&A Integration**: Integrate acquired companies
- **Regulatory Compliance**: Meet compliance requirements at scale
- **Technology Modernization**: Systematic modernization programs
- **Capability Assessment**: Evaluate organizational maturity

## Best Practices

1. **Start with Vision**: Always begin with EA vision and stakeholder alignment
2. **Right-size EA**: Use EA for enterprise-scale initiatives, not every project
3. **Capability-First**: Lead with business capabilities, not technology
4. **Stakeholder Engagement**: Continuous engagement is critical for success
5. **Pragmatic Governance**: Balance control with agility
6. **Traceability**: Maintain clear links from strategy to implementation
7. **Visual Models**: Use ArchiMate for complex relationships
8. **Iterative Approach**: EA is continuous, not one-time
9. **Value Focus**: Always link architecture to business outcomes
10. **Integration**: Ensure seamless handoff to BMAD delivery workflows

## Documentation

### In This Module
- `agents/*.md` - Detailed agent capabilities and workflows
- `data/togaf-reference.md` - TOGAF methodology guide
- `data/archimate-guide.md` - ArchiMate notation reference
- `data/ea-best-practices.md` - EA implementation best practices
- `templates/guides/` - Template usage guides

### Online Documentation
- [BMAD EA Explanation](https://docs.bmad-method.org/explanation/enterprise-architecture/)
- [EA Workflows How-To](https://docs.bmad-method.org/how-to/ea-workflows/)
- [EA Track Tutorials](https://docs.bmad-method.org/tutorials/enterprise-track/)
- [BMEA Reference](https://docs.bmad-method.org/reference/bmea-module/)

## References

- [TOGAF Standard, Version 10](https://www.opengroup.org/togaf)
- [ArchiMate 3.2 Specification](https://www.opengroup.org/archimate-forum/archimate-overview)
- [BMAD Method Documentation](https://docs.bmad-method.org/)

## Support

For issues, questions, or contributions related to the BMEA module:
- GitHub Issues: [template-archi repository](https://github.com/your-org/template-archi)
- BMAD Community: [docs.bmad-method.org](https://docs.bmad-method.org/)

## License

MIT License - See LICENSE file for details

## Version

**BMEA Module Version**: 1.0.0
**Compatible with**: BMAD Method v6.0.0+
**TOGAF Version**: 10
**ArchiMate Version**: 3.2

---

*BMEA Module - Bridging Enterprise Architecture with Agile AI-Driven Development*
