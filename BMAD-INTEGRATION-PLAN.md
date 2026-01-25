# Integration Plan: BMAD Method + OpenGroup/ArchiMate

## Executive Summary
Integrate enterprise architecture frameworks (TOGAF ADM and ArchiMate) into the BMAD Method documentation (https://docs.bmad-method.org) to enable structured enterprise architecture alongside agile AI-driven development.

## Current State Analysis

### BMAD Method Framework
**Core Components:**
- 21+ specialized agents (Analyst, PM, Architect, Developer, UX, SM, QA, etc.)
- 50+ guided workflows organized in 4 phases: Analysis, Planning, Solutioning, Implementation
- Scale-adaptive intelligence (Level 0-4 complexity)
- Document-driven development with PRDs, Architecture docs, Stories
- Modular expansion packs (BMGD for games, BMB for builders)

**Current Architecture Approach:**
- Architect agent creates technical architecture documents
- Focus on solution architecture (API design, data flows, tech stack)
- Architecture Decision Records (ADRs)
- Primarily application-level architecture

**Gaps for Enterprise Architecture:**
- No business architecture modeling
- No enterprise-wide strategic planning
- No visual architecture notation (ArchiMate)
- No TOGAF ADM methodology integration
- No capability maturity assessment
- No stakeholder management framework

### OpenGroup/ArchiMate Framework
**TOGAF Components:**
- Architecture Development Method (ADM) - 9 phases
- Architecture Content Framework - 4 domains
- Enterprise Continuum and Architecture Repository
- Architecture Governance Framework

**ArchiMate Components:**
- Visual modeling language for EA
- 3 layers: Business, Application, Technology
- Strategy layer for motivation and outcomes
- Relationship types for traceability

## Integration Strategy

### Phase 1: Foundation and Documentation
**Objective:** Establish EA concepts and align with BMAD methodology

**1.1 Documentation Structure**
Add new section to docs.bmad-method.org:
```
/explanation/enterprise-architecture/
  - overview.md
  - togaf-adm-bmad-mapping.md
  - archimate-notation.md
  - when-to-use-ea.md

/how-to/ea-workflows/
  - create-ea-vision.md
  - model-business-architecture.md
  - assess-capabilities.md
  - create-architecture-roadmap.md
  
/tutorials/enterprise-track/
  - getting-started-ea.md
  - enterprise-greenfield.md
  - ea-transformation.md
```

**1.2 Concept Mapping**
Map TOGAF ADM to BMAD phases:
- TOGAF Preliminary → BMAD Analysis (expanded)
- TOGAF Phase A (Vision) → BMAD Planning (strategic layer)
- TOGAF Phase B (Business) → New: Business Architecture workflow
- TOGAF Phases C-D (IS/Tech) → BMAD Solutioning (enhanced)
- TOGAF Phases E-F (Implementation) → BMAD Implementation
- TOGAF Phases G-H (Governance) → New: Governance workflows
- Requirements Management → BMAD continuous (enhanced)

**1.3 Glossary and Alignment**
Create EA glossary aligning:
- BMAD PRD ↔ TOGAF Architecture Vision
- BMAD Architecture Doc ↔ TOGAF Architecture Definition
- BMAD Stories ↔ TOGAF Work Packages
- BMAD Epics ↔ TOGAF Building Blocks

### Phase 2: New Agents and Roles
**Objective:** Extend agent ecosystem with EA specialists

**2.1 Create Enterprise Architect Agent**
```yaml
Agent: enterprise-architect
Persona: Enterprise Architecture specialist
Capabilities:
  - TOGAF ADM methodology
  - ArchiMate modeling
  - Business capability mapping
  - Technology portfolio management
  - EA governance
Workflows:
  - create-ea-vision
  - assess-current-state
  - model-target-state
  - gap-analysis
  - create-roadmap
  - govern-architecture
```

**2.2 Create Business Architect Agent**
```yaml
Agent: business-architect
Persona: Business architecture specialist
Capabilities:
  - Business capability modeling
  - Value stream mapping
  - Operating model design
  - Process architecture
Workflows:
  - model-business-capabilities
  - design-value-streams
  - map-processes
  - align-strategy
```

**2.3 Enhance Existing Architect Agent**
Add EA context to current Architect agent:
- Enterprise context awareness
- Alignment with EA principles
- ADR integration with EA repository
- ArchiMate diagram generation guidance

**2.4 Create Stakeholder Management Agent**
```yaml
Agent: stakeholder-manager
Persona: Stakeholder engagement specialist  
Capabilities:
  - Stakeholder identification
  - Concern analysis
  - Communication planning
  - RACI matrix creation
Workflows:
  - identify-stakeholders
  - analyze-concerns
  - plan-communication
```

### Phase 3: Enterprise Workflows
**Objective:** Add EA-specific workflows to BMAD

**3.1 EA Planning Track**
New planning track: "Enterprise Architecture"
```
ScaleLevel: 4 (Enterprise)
Phases:
  1. EA Initialization
    - Define EA scope
    - Identify stakeholders
    - Establish principles
    - Set up governance
  
  2. Strategic Analysis
    - Business drivers analysis
    - Current state assessment
    - Capability maturity
    - SWOT analysis
  
  3. Target Architecture
    - Business architecture
    - Data architecture  
    - Application architecture
    - Technology architecture
  
  4. Transformation Planning
    - Gap analysis
    - Migration roadmap
    - Work packages
    - Resource planning
```

**3.2 Core EA Workflows**

**Workflow: ea-vision**
```markdown
Agent: enterprise-architect
Input: Business strategy, Stakeholders
Outputs:
  - EA-Vision.md
  - Stakeholder-Map.archimate
  - Architecture-Principles.md
  - EA-Scope.md
Templates:
  - TOGAF Vision template
  - ArchiMate Strategy layer
```

**Workflow: capability-assessment**
```markdown
Agent: business-architect + enterprise-architect
Input: Current processes, Systems
Outputs:
  - Capability-Map.archimate
  - Maturity-Assessment.md
  - Gap-Analysis.md
Templates:
  - Capability matrix
  - Maturity model (Level 1-5)
```

**Workflow: business-architecture**
```markdown
Agent: business-architect
Input: EA Vision, Capability Assessment
Outputs:
  - Business-Architecture.md
  - Value-Streams.archimate
  - Process-Models.archimate
  - Operating-Model.md
ArchiMate Layers: Business Layer
```

**Workflow: ea-roadmap**
```markdown
Agent: enterprise-architect
Input: Gap Analysis, Priorities
Outputs:
  - Migration-Roadmap.md
  - Work-Packages.md
  - RAID-Log.md (Risks, Assumptions, Issues, Dependencies)
  - Resource-Plan.md
TOGAF: Phase F outputs
```

**Workflow: architecture-governance**
```markdown
Agent: enterprise-architect
Input: EA Standards, Projects
Outputs:
  - Governance-Framework.md
  - Compliance-Checklist.md
  - Architecture-Review.md
  - Exception-Process.md
TOGAF: Phase G
```

### Phase 4: Templates and Artifacts
**Objective:** Provide EA document templates

**4.1 EA Document Templates**
Add to `_bmad/templates/`:
```
ea-vision-template.md
business-architecture-template.md
capability-map-template.md
architecture-roadmap-template.md
stakeholder-register-template.md
raid-log-template.md
adr-ea-template.md (EA-aware ADR)
```

**4.2 ArchiMate Integration**
Provide ArchiMate templates:
- DrawIO templates (from our project!)
- Excel templates (FR, NFR, UC, RAID)
- Marp presentation templates
- Reference to ArchiMate tools

**4.3 Requirements Management Enhancement**
Enhance existing requirements with EA:
- Functional Requirements (FR) ← link to capabilities
- Non-Functional Requirements (NFR) ← link to architecture principles
- Use Cases ← link to business processes
- RAID Log ← enterprise level

### Phase 5: Integration and Tooling
**Objective:** Seamless workflow between EA and development

**5.1 Document Discovery Protocol**
Extend BMAD's Document Discovery to include:
```yaml
input_file_patterns:
  ea_docs:
    - docs/ea/EA-Vision.md
    - docs/ea/Business-Architecture.md
    - docs/ea/Capability-Map.md
  archimate_models:
    - models/*.archimate
    - models/*.drawio
```

**5.2 Context Loading for Dev Agents**
When Dev agent loads, auto-include:
- Relevant business capabilities
- Architecture principles
- Technology standards from EA
- NFRs from EA (performance, security)

**5.3 Traceability**
Link BMAD artifacts to EA:
```
Story → Epic → Capability → Business Goal
Architecture Doc → Technology Architecture → EA Principles
PRD → Business Architecture → EA Vision
```

**5.4 Visual Modeling Support**
Provide guidance for:
- Generating ArchiMate diagrams
- Using DrawIO with ArchiMate stencils
- Exporting to ArchiMate XML
- Integration with Archi tool

### Phase 6: Expansion Pack
**Objective:** Package as optional BMAD module

**6.1 Create BMEA Module**
```
BMAD Enterprise Architecture (BMEA)

Structure:
_bmad/
  modules/
    bmea/
      agents/
        - enterprise-architect.md
        - business-architect.md
        - stakeholder-manager.md
      workflows/
        - 1-ea-initialization/
        - 2-strategic-analysis/
        - 3-target-architecture/
        - 4-transformation/
      templates/
        - ea-templates/
      data/
        - togaf-reference.md
        - archimate-guide.md
        - ea-best-practices.md
```

**6.2 Installation**
```bash
npx bmad-method install
# Select modules:
# [x] BMad Method (BMM)
# [x] Enterprise Architecture (BMEA) ← NEW
# [ ] Game Development (BMGD)
# [ ] Builder (BMB)
```

**6.3 Module Configuration**
```yaml
module: bmea
version: 1.0.0
dependencies:
  - bmad-core
  - bmm (optional integration)
agents: 3
workflows: 12+
templates: 15+
compatibility:
  - TOGAF 10
  - ArchiMate 3.2
  - BMAD v6+
```

## Documentation Updates

### New Content Structure
```
docs.bmad-method.org/
  /explanation/
    /enterprise-architecture/     ← NEW SECTION
      - What is EA?
      - TOGAF ADM Overview
      - ArchiMate Modeling
      - EA vs Solution Architecture
      - When to use EA track
      - BMAD-EA Integration
  
  /how-to/
    /ea-workflows/                ← NEW SECTION
      - Create EA Vision
      - Model Business Capabilities
      - Design Target Architecture
      - Perform Gap Analysis
      - Build Migration Roadmap
      - Govern Architecture
      - Use ArchiMate Templates
  
  /tutorials/
    /enterprise-architecture/     ← NEW SECTION
      - EA Track Quickstart
      - Enterprise Greenfield
      - EA Digital Transformation
      - Brownfield EA Assessment
  
  /reference/
    /bmea-module/                 ← NEW SECTION
      - EA Agents Reference
      - EA Workflows Reference
      - EA Templates Reference
      - TOGAF Mapping
      - ArchiMate Elements
```

### Enhanced Existing Sections
**Update: Scale-Adaptive Routing**
Add Level 4: Enterprise
```markdown
Level 4: Enterprise Architecture
- Multi-system transformation
- Organization-wide impact
- Strategic alignment required
- Use: EA track with TOGAF ADM
```

**Update: Architect Agent**
Note EA extension:
```markdown
For enterprise-wide architecture, use:
- enterprise-architect agent (BMEA module)
- EA workflows
- ArchiMate modeling
```

## Integration Examples

### Example 1: Enterprise Digital Transformation
```markdown
Scenario: Large org transforming to cloud

Phase 1: EA Initialization (EA Agent)
- Load: enterprise-architect
- Run: ea-init
- Output: EA-Vision.md, Stakeholders.md

Phase 2: Current State (Business Architect + EA Agent)
- Load: business-architect  
- Run: assess-current-state
- Output: Current-Capabilities.archimate, Maturity.md

Phase 3: Target Architecture (EA Agent)
- Load: enterprise-architect
- Run: target-architecture
- Output: Target-Business.archimate, Target-App.archimate, Target-Tech.archimate

Phase 4: Gap Analysis (EA Agent)
- Run: gap-analysis
- Output: Gap-Analysis.md, Roadmap.md

Phase 5: Work Package Definition (EA Agent → PM Agent)
- EA creates work packages
- PM creates PRDs for each package
- Link: Work Package → PRD → Stories

Phase 6: Implementation (Standard BMAD)
- Architect creates solution architecture (within EA constraints)
- SM manages sprints
- Dev implements with EA context
```

### Example 2: New Product with EA Context
```markdown
Scenario: New product in enterprise with existing EA

Phase 1: Load EA Context
- Auto-load: EA-Vision.md, Architecture-Principles.md, Tech-Standards.md

Phase 2: Standard BMAD (with EA awareness)
- Analyst: product-brief (considers business capabilities)
- PM: PRD (aligns with EA vision)
- Architect: architecture (complies with EA standards)
- Maps to: Business Capability in EA

Phase 3: EA Governance Check
- Load: enterprise-architect
- Run: compliance-review
- Output: Compliance-Report.md, Exceptions.md

Phase 4: Continue BMAD Implementation
- Standard BMAD workflows
- EA context always available
```

## Templates and Assets

### Leverage Existing Work
From template-archi project:
- ArchiMate DrawIO templates (v2 with layers)
- TOGAF Excel templates (with FR, NFR, UC, RAID)
- TOGAF PowerPoint presentations
- Marp workshop templates
- Documentation guides

### Integration into BMAD
```
_bmad/modules/bmea/templates/
  archimate/
    - archimate-customer-template-v2.drawio
    - archimate-layers-guide.md
  
  togaf/
    - opengroup-strategy-template-v2.drawio
    - opengroup-strategy-template.xlsx
    - opengroup-presentation.pptx
    - opengroup-presentation.md
  
  guides/
    - archimate-notation-guide.md
    - togaf-adm-guide.md
    - ea-tooling-guide.md
```

## Implementation Roadmap

### Milestone 1: Foundation (4 weeks)
- [ ] Research and validate integration approach
- [ ] Create BMEA module structure
- [ ] Write core EA documentation
- [ ] Develop EA agent personas
- [ ] Create TOGAF-BMAD mapping guide

### Milestone 2: Core Workflows (6 weeks)
- [ ] Implement enterprise-architect agent
- [ ] Implement business-architect agent
- [ ] Create EA initialization workflow
- [ ] Create capability assessment workflow
- [ ] Create business architecture workflow
- [ ] Create target architecture workflows
- [ ] Create roadmap workflow

### Milestone 3: Templates and Tools (4 weeks)
- [ ] Port ArchiMate templates to BMEA
- [ ] Port TOGAF templates to BMEA
- [ ] Create EA document templates
- [ ] Enhance document discovery for EA
- [ ] Create ArchiMate modeling guide
- [ ] Build template generation workflows

### Milestone 4: Integration (4 weeks)
- [ ] Enhance existing Architect agent with EA awareness
- [ ] Update PM agent for EA context
- [ ] Add EA context to Dev agent
- [ ] Implement traceability links
- [ ] Create EA compliance workflow
- [ ] Build EA-to-BMAD handoff workflows

### Milestone 5: Documentation (3 weeks)
- [ ] Write EA explanation docs
- [ ] Write EA how-to guides
- [ ] Create EA tutorials
- [ ] Update existing docs with EA references
- [ ] Create example projects
- [ ] Build demo videos

### Milestone 6: Testing and Launch (3 weeks)
- [ ] Internal testing with pilot project
- [ ] Community beta testing
- [ ] Documentation review
- [ ] Create migration guide from v6
- [ ] Publish BMEA module
- [ ] Announce on docs site

## Success Criteria

### User Capabilities
Users can:
1. Install BMEA module alongside BMM
2. Choose "Enterprise Architecture" track during init
3. Use EA agents to create TOGAF-compliant artifacts
4. Generate ArchiMate models using templates
5. Link EA artifacts to BMAD development artifacts
6. Perform EA governance on BMAD projects
7. Generate EA reports and presentations

### Technical Integration
1. EA documents auto-discovered by BMAD agents
2. EA context loaded in solution architecture
3. Traceability from Strategy → Capability → Story
4. Templates generate valid ArchiMate/TOGAF outputs
5. Web bundles support EA workflows
6. IDE integration works with EA agents

### Documentation Quality
1. Clear explanation of when to use EA
2. Step-by-step tutorials for EA track
3. Complete agent and workflow reference
4. Examples covering common EA scenarios
5. Integration guide for existing BMAD users

## Risks and Mitigations

### Risk 1: Complexity Overhead
**Risk:** EA adds complexity that slows down agile development
**Mitigation:**
- Make BMEA optional module
- Provide lightweight "EA Lite" option
- Clear guidance on when EA is needed
- Allow EA artifacts to be gradually adopted

### Risk 2: Tool Fragmentation
**Risk:** ArchiMate tools not integrated with BMAD workflow
**Mitigation:**
- Provide DrawIO templates (web-based, free)
- Generate Markdown-based architecture docs
- Export guidance for specialized tools (Archi, Sparx)
- Focus on documentation over complex modeling

### Risk 3: Learning Curve
**Risk:** Users unfamiliar with TOGAF/ArchiMate
**Mitigation:**
- Comprehensive tutorials and examples
- Glossary and concept mapping
- Start with familiar concepts, introduce EA gradually
- Provide "EA for developers" onboarding

### Risk 4: Governance Friction
**Risk:** EA governance slows sprint velocity
**Mitigation:**
- Automate compliance checks
- Embed EA context in dev workflows
- Async governance reviews
- Exception process for urgent work

### Risk 5: Artifact Proliferation
**Risk:** Too many documents, context overload
**Mitigation:**
- Smart document discovery (only load relevant EA docs)
- Layered approach (summary → detail)
- Clear document hierarchy
- Automated artifact management

## Next Steps

1. **Validate Approach:** Present plan to BMAD community
2. **Prototype:** Build MVP of enterprise-architect agent
3. **Pilot:** Test with enterprise transformation scenario
4. **Iterate:** Refine based on feedback
5. **Document:** Create comprehensive EA guides
6. **Launch:** Release BMEA module as v1.0

## Resources Required

### Team
- BMAD core developer (agent/workflow implementation)
- EA specialist (TOGAF/ArchiMate expertise)
- Technical writer (documentation)
- UX designer (templates and diagrams)

### Assets
- Existing template-archi project (ArchiMate/TOGAF templates)
- TOGAF 10 specification (reference)
- ArchiMate 3.2 specification (reference)
- BMAD v6 source code (extension)

### Tools
- Node.js/TypeScript (BMAD modules)
- DrawIO (template creation)
- MkDocs (documentation)
- GitHub (collaboration)

## Conclusion

This integration brings enterprise architecture rigor to BMAD's agile AI-driven development, enabling organizations to:
- Align development with business strategy
- Manage complexity at enterprise scale
- Maintain architectural coherence across teams
- Bridge the gap between EA and agile delivery

The BMEA module extends BMAD without disrupting existing workflows, providing a natural evolution path from solution architecture to enterprise architecture.
