# BMEA Templates

The BMEA module provides 10 comprehensive EA document templates plus integration with ArchiMate and TOGAF visual templates. All templates follow consistent structure and are production-ready.

---

## Template Overview

| # | Template | Purpose | Lines | Used By |
|---|----------|---------|-------|---------|
| 1 | EA-Vision | Architecture vision and strategy | 507 | ea-vision |
| 2 | Architecture-Principles | Guiding principles | 501 | ea-init |
| 3 | Governance-Framework | ARB and governance | 507 | ea-init, ea-roadmap |
| 4 | Business-Architecture | Target business architecture | 571 | business-architecture |
| 5 | Capability-Map | Capability inventory | 536 | capability-assessment |
| 6 | Architecture-Roadmap | Transformation roadmap | 676 | ea-roadmap |
| 7 | Stakeholder-Register | Stakeholder management | 478 | ea-init |
| 8 | RAID-Log | Risks, assumptions, issues, dependencies | 458 | ea-roadmap |
| 9 | ADR-EA | Architecture Decision Records | 394 | target-architecture |
| 10 | Requirements-EA | Requirements specification | 428 | target-architecture |

**Total**: 5,056 lines of templates

---

## Template Structure

All EA templates follow consistent structure:

### Metadata Section
- **Document Type**: Template category
- **Version**: Version number
- **Status**: Draft/Review/Approved/Obsolete
- **Owner**: Responsible person/team
- **Created Date**: Creation timestamp
- **Last Updated**: Last modification date
- **Related Documents**: Cross-references

### Content Sections
- **Purpose**: What the document achieves
- **Scope**: What's included/excluded
- **Audience**: Who should read it
- **Main Content**: Template-specific sections
- **Appendices**: Supporting information
- **References**: Related documents and resources

###  Traceability
- Links to related EA artifacts
- TOGAF ADM phase mapping
- BMAD integration points

---

## Template 1: EA Vision

**File**: `_bmad/modules/bmea/templates/ea-templates/EA-Vision-template.md`  
**Size**: 507 lines  
**Used By**: `*ea-vision` workflow

### Purpose
Document the architecture vision, business drivers, and high-level solution concept.

### Key Sections
1. **Executive Summary**: Vision at a glance
2. **Business Context**: Strategic drivers and goals
3. **Architecture Vision Statement**: Compelling vision (50-100 words)
4. **Stakeholder Analysis**: Key stakeholders and concerns
5. **Solution Concept**: High-level approach
6. **Architecture Constraints**: Limitations and boundaries
7. **Success Criteria**: How success is measured
8. **Architecture Work Plan**: Next steps

### When to Use
- TOGAF Phase A (Architecture Vision)
- Starting new EA initiative
- Communicating EA to executives

### Example Usage
```bash
@enterprise-architect
*ea-vision
# Agent uses EA-Vision-template.md to create EA-Vision.md
```

---

## Template 2: Architecture Principles

**File**: `_bmad/modules/bmea/templates/ea-templates/Architecture-Principles-template.md`  
**Size**: 501 lines  
**Used By**: `*ea-init` workflow

### Purpose
Document architectural principles that guide decision-making.

### Key Sections
1. **Principles Overview**: Purpose and usage
2. **Business Principles** (5-7 principles)
3. **Data Principles** (3-5 principles)
4. **Application Principles** (3-5 principles)
5. **Technology Principles** (3-5 principles)
6. **Security Principles** (3-5 principles)
7. **Principle Template**: Name, statement, rationale, implications

### Example Principles
- **Business-Driven**: IT architecture supports business goals
- **Data as an Asset**: Data managed as enterprise resource
- **Technology Independence**: Avoid vendor lock-in
- **Security by Design**: Security integrated from start

### When to Use
- TOGAF Preliminary Phase
- EA program initialization
- Making architecture decisions

---

## Template 3: Governance Framework

**File**: `_bmad/modules/bmea/templates/ea-templates/Governance-Framework-template.md`  
**Size**: 507 lines  
**Used By**: `*ea-init`, `*ea-roadmap` workflows

### Purpose
Define architecture governance structure, processes, and compliance.

### Key Sections
1. **Governance Overview**: Purpose and scope
2. **Architecture Review Board (ARB)**:
   - Composition (members and roles)
   - Responsibilities
   - Meeting cadence
   - Decision-making process
3. **Compliance Framework**:
   - Architecture compliance checks
   - Exception process
   - Enforcement mechanisms
4. **Architecture Change Management**:
   - Change request process
   - Impact assessment
   - Approval workflow
5. **Metrics and KPIs**:
   - Governance effectiveness metrics
   - Architecture maturity tracking

### When to Use
- EA program setup
- Establishing ARB
- Defining compliance processes

---

## Template 4: Business Architecture

**File**: `_bmad/modules/bmea/templates/ea-templates/Business-Architecture-template.md`  
**Size**: 571 lines  
**Used By**: `*business-architecture` workflow

### Purpose
Document target business architecture including operating model, value streams, and processes.

### Key Sections
1. **Target Operating Model**: High-level operating model definition
2. **Business Capabilities**: Capability hierarchy (linked to Capability-Map)
3. **Value Streams**: End-to-end value streams (4-6 streams)
4. **Business Processes**: Key business processes (BPMN models)
5. **Organization Structure**: Target organizational design
6. **Business Services**: Business service catalog
7. **Business Objects**: Information model
8. **Integration with Technical Architecture**: Handoff points

### When to Use
- TOGAF Phase B (Business Architecture)
- Designing target operating model
- Business transformation planning

---

## Template 5: Capability Map

**File**: `_bmad/modules/bmea/templates/ea-templates/Capability-Map-template.md`  
**Size**: 536 lines  
**Used By**: `*capability-assessment` workflow

### Purpose
Document business capabilities with maturity assessment and gap analysis.

### Key Sections
1. **Capability Overview**: What are business capabilities
2. **Capability Hierarchy**:
   - Level 1: Capability domains (6-10)
   - Level 2: Capabilities (20-40)
   - Level 3: Sub-capabilities (40-80)
3. **Maturity Assessment**:
   - Current maturity (L1-5 per capability)
   - Target maturity
   - Maturity gap
4. **Strategic Importance**: Low/Medium/High/Critical
5. **Heat Map**: Importance vs Maturity visualization
6. **Gap Analysis**: Top 10-15 gaps
7. **Improvement Priorities**: Prioritized roadmap

### Maturity Levels
- **L1 - Initial**: Ad-hoc, undefined
- **L2 - Developing**: Basic processes
- **L3 - Defined**: Standardized processes
- **L4 - Managed**: Measured and monitored
- **L5 - Optimizing**: Continuous improvement

### When to Use
- Capability assessment
- Gap analysis
- Transformation prioritization

---

## Template 6: Architecture Roadmap

**File**: `_bmad/modules/bmea/templates/ea-templates/Architecture-Roadmap-template.md`  
**Size**: 676 lines  
**Used By**: `*ea-roadmap` workflow

### Purpose
Document transformation roadmap with work packages, timeline, and resources.

### Key Sections
1. **Roadmap Overview**: Multi-year transformation plan
2. **Transition Architectures**:
   - T1, T2, T3 (intermediate states)
   - Plateaus and milestones
3. **Work Packages**:
   - WP-01, WP-02, ... WP-XX
   - Each with scope, dependencies, resources
4. **Migration Timeline**: Gantt chart (DrawIO)
5. **Resource Plan**: FTE estimates and allocation
6. **Budget Plan**: Multi-year budget ($XX million)
7. **Dependencies**: Work package dependencies
8. **Success Metrics**: KPIs and targets

### Critical Feature
This template creates **WP-XX files** that become BMAD PRDs

### When to Use
- TOGAF Phase F (Migration Planning)
- Creating transformation roadmap
- Handing off to BMAD delivery

---

## Template 7: Stakeholder Register

**File**: `_bmad/modules/bmea/templates/ea-templates/Stakeholder-Register-template.md`  
**Size**: 478 lines  
**Used By**: `*ea-init`, stakeholder management

### Purpose
Document all stakeholders with influence, interest, and engagement strategy.

### Key Sections
1. **Stakeholder Overview**: Categories and count
2. **Stakeholder List**:
   - Name, role, organization
   - Category (Executive/Business/IT/External)
   - Influence (High/Medium/Low)
   - Interest (High/Medium/Low)
   - Attitude (Champion/Supporter/Neutral/Skeptic/Blocker)
3. **Influence/Interest Matrix**: 2x2 visualization
4. **Engagement Strategy**: Per stakeholder or segment
5. **Communication Plan**: Channels, frequency, messages

### When to Use
- EA program initialization
- Stakeholder management
- Change management

---

## Template 8: RAID Log

**File**: `_bmad/modules/bmea/templates/ea-templates/RAID-Log-template.md`  
**Size**: 458 lines  
**Used By**: `*ea-roadmap` workflow

### Purpose
Track Risks, Assumptions, Issues, and Dependencies for EA program.

### Key Sections
1. **Risks**:
   - ID, description, probability, impact
   - Mitigation strategy, owner, status
2. **Assumptions**:
   - ID, description, validation status
   - Impact if invalid
3. **Issues**:
   - ID, description, priority, severity
   - Resolution plan, owner, status
4. **Dependencies**:
   - ID, description, type (internal/external)
   - Dependency on, status

### When to Use
- Throughout EA program
- Risk management
- Roadmap planning

---

## Template 9: ADR (Architecture Decision Record)

**File**: `_bmad/modules/bmea/templates/ea-templates/ADR-EA-template.md`  
**Size**: 394 lines  
**Used By**: `*target-architecture` workflow

### Purpose
Document significant architecture decisions with context and rationale.

### Key Sections
1. **Title**: Clear, concise decision name
2. **Status**: Proposed/Accepted/Deprecated/Superseded
3. **Context**: Business and technical context
4. **Decision**: What was decided
5. **Options Considered**: Alternatives evaluated
6. **Consequences**: Positive and negative impacts
7. **Compliance**: Alignment with Architecture Principles
8. **Related ADRs**: Dependencies and relationships
9. **Implementation Notes**: How to implement

### Example ADRs
- ADR-001: Cloud Provider Selection (AWS)
- ADR-002: Microservices Architecture
- ADR-003: Event-Driven Integration
- ADR-042: Data Governance Framework

### When to Use
- Making significant architecture decisions
- TOGAF Phases C-D (Information Systems/Technology)
- Documenting technology choices

---

## Template 10: Requirements

**File**: `_bmad/modules/bmea/templates/ea-templates/Requirements-EA-template.md`  
**Size**: 428 lines  
**Used By**: `*target-architecture` workflow

### Purpose
Document functional and non-functional requirements for EA initiatives.

### Key Sections
1. **Requirements Overview**: Scope and categories
2. **Functional Requirements**:
   - ID, description, priority, source
   - Acceptance criteria
3. **Non-Functional Requirements**:
   - Performance, scalability, security
   - Availability, maintainability, usability
4. **Constraints**: Technical and business limitations
5. **Requirements Traceability**:
   - Requirement → Capability
   - Requirement → Work Package
   - Requirement → ADR

### When to Use
- Defining architecture requirements
- Target architecture design
- Work package planning

---

## Visual Templates Integration

The BMEA module also integrates with visual templates:

### ArchiMate Templates
Location: `_bmad/modules/bmea/templates/archimate/`

- **archimate-customer-template-v2.drawio**: 13-layer ArchiMate template
  - Strategy Layer
  - Business Layer
  - Application Layer
  - Technology Layer
  - Cross-Layer Views

### TOGAF Templates
Location: `_bmad/modules/bmea/templates/togaf/`

- **opengroup-strategy-template-v2.drawio**: 34-layer TOGAF template
  - TOGAF ADM Cycle (7 layers)
  - Architecture Domains (8 layers)
  - Capability Assessment (6 layers)
  - Migration Roadmap (7 layers)
  - Stakeholder Engagement (6 layers)

- **opengroup-strategy-template.xlsx**: TOGAF Excel template
  - 9 worksheets covering all ADM phases
  - Capability maturity assessment
  - Migration planning

- **opengroup-strategy-presentation.pptx**: TOGAF PowerPoint
  - 10 slides for stakeholder presentations

See [main documentation](../../README.md) for complete visual template details.

---

## Template Usage Guide

### How Agents Use Templates

When you execute a workflow, agents automatically:

1. **Select appropriate template**
2. **Copy template structure**
3. **Fill metadata sections**
4. **Guide you through content**
5. **Create final document**
6. **Cross-reference related docs**

### Customizing Templates

You can customize templates for your organization:

1. **Copy template file**
2. **Modify sections** as needed
3. **Update metadata**
4. **Save as new template**
5. **Reference in agent prompts**

### Best Practices

1. **Use templates consistently**: Don't skip template structure
2. **Fill all sections**: Complete information for future reference
3. **Update metadata**: Keep version and status current
4. **Cross-reference**: Link related documents
5. **Version control**: Track changes in Git

---

## Next Steps

1. **Browse Templates**: Review `_bmad/modules/bmea/templates/ea-templates/`
2. **Use in Workflows**: Templates auto-used by agents
3. **Customize**: Adapt templates to your needs
4. **Explore Visual Templates**: Check ArchiMate and TOGAF templates

[Back to BMEA Introduction](introduction.md) | [View Agents](agents.md) | [View Workflows](workflows.md)

---

**Last Updated**: January 25, 2026  
**Template Version**: BMEA 1.0
