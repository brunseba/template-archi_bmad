# How to Use the BMEA Module

**Complete Guide to Using BMAD Enterprise Architecture (BMEA) Module**

**Date**: 2026-01-24  
**Version**: 1.0  
**Module Version**: BMEA 1.0

---

## Table of Contents

1. [Introduction](#introduction)
2. [Getting Started](#getting-started)
3. [Understanding the Module Structure](#understanding-the-module-structure)
4. [Using EA Agents](#using-ea-agents)
5. [Following EA Workflows](#following-ea-workflows)
6. [Using EA Templates](#using-ea-templates)
7. [Creating Architecture Models](#creating-architecture-models)
8. [EA to BMAD Handoff](#ea-to-bmad-handoff)
9. [Complete EA Journey Example](#complete-ea-journey-example)
10. [Best Practices](#best-practices)
11. [Troubleshooting](#troubleshooting)

---

## Introduction

### What is BMEA?

The BMAD Enterprise Architecture (BMEA) module extends the BMAD Method with enterprise architecture capabilities, integrating:
- **TOGAF Architecture Development Method (ADM)**: Complete implementation of all 9 TOGAF phases
- **ArchiMate Visual Modeling**: Visual architecture notation across all layers
- **BMAD Integration**: Seamless handoff from EA planning to agile development

### When to Use BMEA

Use BMEA when:
- ✅ Undertaking enterprise-wide transformation
- ✅ Planning major system modernization or cloud migration
- ✅ Need strategic alignment from business goals to implementation
- ✅ Require architecture governance and compliance
- ✅ Managing complex multi-year programs with multiple projects

Don't use BMEA for:
- ❌ Small feature development (use standard BMAD)
- ❌ Single application projects (unless part of larger EA)
- ❌ Quick prototypes or experiments

### Key Benefits

- **Strategic Alignment**: Link business goals → capabilities → architecture → code
- **Structured Approach**: TOGAF ADM provides proven methodology
- **Visual Communication**: ArchiMate models communicate architecture clearly
- **Seamless Integration**: EA work packages become BMAD PRDs automatically
- **Full Traceability**: Track from business goal to deployed code
- **Governance**: Architecture Review Board (ARB) embedded throughout

---

## Getting Started

### Prerequisites

Before using BMEA, ensure you have:
- [ ] Executive sponsorship for EA program
- [ ] Business strategy documented (or access to strategy team)
- [ ] Budget allocated for EA and transformation
- [ ] Stakeholder commitment (business and IT leaders)
- [ ] Basic understanding of TOGAF and ArchiMate (helpful but not required)

### Module Location

The BMEA module is located at:
```
_bmad/modules/bmea/
```

All paths in this guide are relative to this directory unless otherwise specified.

### Quick Start (5 Minutes)

1. **Read the README**:
   ```bash
   # View module overview
   cat _bmad/modules/bmea/README.md
   ```

2. **Review Available Agents**:
   ```bash
   # List EA specialist agents
   ls _bmad/modules/bmea/agents/
   # enterprise-architect.md
   # business-architect.md
   # stakeholder-manager.md
   ```

3. **Check Workflows**:
   ```bash
   # List available workflows
   find _bmad/modules/bmea/workflows/ -name "*.md"
   ```

4. **Browse Templates**:
   ```bash
   # View EA templates
   ls _bmad/modules/bmea/templates/ea-templates/
   ```

5. **Start Your First EA Initiative**:
   ```bash
   # Load Enterprise Architect agent
   @enterprise-architect
   
   # Run EA initialization workflow
   *ea-init
   ```

---

## Understanding the Module Structure

### Directory Structure

```
_bmad/modules/bmea/
├── agents/                           # EA specialist agents
│   ├── enterprise-architect.md       # TOGAF ADM & ArchiMate expert
│   ├── business-architect.md         # Capability modeling specialist
│   └── stakeholder-manager.md        # Stakeholder engagement specialist
│
├── workflows/                        # EA workflow definitions
│   ├── 1-ea-initialization/          # EA program setup (2 workflows)
│   ├── 2-strategic-analysis/         # Capability assessment (1 workflow)
│   ├── 3-target-architecture/        # Future state design (2 workflows)
│   └── 4-transformation/             # Gap analysis & roadmap (2 workflows)
│
├── templates/                        # EA templates and artifacts
│   ├── archimate/                    # ArchiMate templates (DrawIO)
│   ├── ea-templates/                 # EA document templates (10 templates)
│   ├── togaf/                        # TOGAF templates (Excel, PowerPoint)
│   └── guides/                       # How-to guides
│
├── data/                             # Reference documentation
│   ├── document-discovery.md         # Document discovery configuration
│   └── integration-guide.md          # EA-BMAD integration guide
│
├── bmea-module.yaml                  # Module configuration
├── README.md                         # Module overview
└── [PHASE completion docs]           # Implementation documentation
```

### Key Components

**Agents (3 specialists)**:
- **Enterprise Architect**: TOGAF ADM execution, technical architecture, governance
- **Business Architect**: Business capabilities, value streams, processes
- **Stakeholder Manager**: Stakeholder engagement, communication planning

**Workflows (7 core workflows)**:
- ea-init, ea-vision (Initialization)
- capability-assessment (Analysis)
- business-architecture, target-architecture (Design)
- gap-analysis, ea-roadmap (Transformation)

**Templates (10 EA templates + ArchiMate + TOGAF)**:
- EA Vision, Architecture Principles, Governance Framework
- Business Architecture, Capability Map, Architecture Roadmap
- Stakeholder Register, RAID Log, ADR, Requirements

---

## Using EA Agents

### Loading Agents

Load an EA agent by mentioning them:

```bash
# Load Enterprise Architect
@enterprise-architect

# Load Business Architect
@business-architect

# Load Stakeholder Manager
@stakeholder-manager
```

### Enterprise Architect Agent

**Use for**:
- EA program initialization
- Target architecture design (data, application, technology)
- Gap analysis and roadmap planning
- Architecture governance and ARB reviews
- Technical decisions and ADRs

**Key Workflows**:
- `*ea-init` - Initialize EA program
- `*ea-vision` - Create architecture vision
- `*target-architecture` - Design target architecture
- `*gap-analysis` - Analyze current vs target gaps
- `*ea-roadmap` - Create transformation roadmap

**Example Session**:
```bash
# Start EA program
@enterprise-architect

# Initialize EA program
*ea-init

# Follow prompts to define:
# - EA scope
# - Stakeholders
# - Architecture principles
# - Governance framework
# - EA team structure
```

### Business Architect Agent

**Use for**:
- Business capability modeling
- Value stream design
- Business process modeling
- Operating model definition
- Capability maturity assessment

**Key Workflows**:
- `*capability-assessment` - Assess current capabilities and maturity
- `*business-architecture` - Design target business architecture
- `*model-capabilities` - Create capability map
- `*design-value-streams` - Design value streams

**Example Session**:
```bash
# Assess current capabilities
@business-architect

# Run capability assessment
*capability-assessment

# Creates:
# - Capability map (hierarchical)
# - Maturity assessment (L1-5)
# - Heat map (maturity vs importance)
# - Gap analysis
# - Improvement priorities
```

### Stakeholder Manager Agent

**Use for**:
- Stakeholder identification and analysis
- Communication planning
- RACI matrix creation
- Change management support
- Engagement strategy

**Key Workflows**:
- `*identify-stakeholders` - Create stakeholder register
- `*analyze-concerns` - Document stakeholder concerns
- `*plan-communication` - Create communication strategy
- `*create-raci` - Develop RACI matrix

**Example Session**:
```bash
# Manage stakeholders
@stakeholder-manager

# Identify and analyze stakeholders
*identify-stakeholders

# Creates:
# - Stakeholder register
# - Influence/interest matrix
# - Engagement strategy
# - Communication plan
```

### Agent Context Auto-Loading

Agents automatically load relevant EA context:

**Enterprise Architect loads**:
- EA-Vision.md
- Architecture-Principles.md
- Governance-Framework.md
- All ADRs
- Capability-Map.md
- Architecture-Roadmap.md

**Business Architect loads**:
- Business-Architecture.md
- Capability-Map.md
- EA-Vision.md
- Architecture-Principles.md

**When working on work packages**:
PM Agent auto-loads:
- WP-XX.md (work package definition)
- Architecture-Roadmap.md
- Capability-Map.md (relevant capabilities)
- Architecture-Principles.md
- Related ADRs

---

## Following EA Workflows

### Workflow Execution Model

Each workflow is triggered by mentioning the workflow ID:

```bash
@enterprise-architect
*ea-init          # Execute EA initialization workflow
```

The agent will guide you through the workflow steps interactively.

### Complete EA Journey (Sequential Workflows)

**Phase 1: Initialize EA Program (2-3 weeks)**
```bash
# Step 1: Initialize EA program
@enterprise-architect
*ea-init

# Outputs:
# - EA-Scope.md
# - Stakeholder-Register.md
# - Architecture-Principles.md
# - Governance-Framework.md
# - EA-Team-Structure.md
# - EA-Method.md
```

**Phase 2: Create Architecture Vision (2-4 weeks)**
```bash
# Step 2: Create EA vision
@enterprise-architect
*ea-vision

# Outputs:
# - Business-Drivers.md
# - Architecture-Vision-Statement.md
# - Stakeholder-Concerns.md
# - Solution-Concept.md
# - Architecture-Constraints.md
# - Architecture-Work-Plan.md
```

**Phase 3: Assess Current Capabilities (2-4 weeks)**
```bash
# Step 3: Assess capabilities
@business-architect
*capability-assessment

# Outputs:
# - Capability-Map.md
# - Capability-Maturity-Assessment.md
# - Capability-Heat-Map.drawio
# - Capability-Gap-Analysis.md
# - Capability-Improvement-Priorities.md
```

**Phase 4: Design Target Business Architecture (3-6 weeks)**
```bash
# Step 4: Design business architecture
@business-architect
*business-architecture

# Outputs:
# - Target-Operating-Model.md
# - Value-Stream-Maps.drawio
# - Business-Process-Models.drawio
# - Organization-Model.md
# - Business-Services-Catalog.md
# - Business-Objects-Model.md
# - Business-Architecture.md
```

**Phase 5: Design Target Technical Architecture (5-8 weeks)**
```bash
# Step 5: Design target architecture
@enterprise-architect
*target-architecture

# Outputs:
# - Data-Architecture.md
# - Application-Architecture.md
# - Technology-Architecture.md
# - Integration-Architecture.md
# - Security-Architecture.md
# - Technology-Standards.md
# - Target-Architecture-Models.drawio
# - ADR-XXX.md (multiple ADRs)
```

**Phase 6: Perform Gap Analysis (3-5 weeks)**
```bash
# Step 6: Analyze gaps
@enterprise-architect
*gap-analysis

# Outputs:
# - Current-State-Architecture.md
# - Gap-Analysis-Matrix.md
# - Gap-Register.md
# - Gap-Categorization-Matrix.md
# - Gap-Impact-Assessment.md
# - Solution-Building-Blocks.md
# - Gap-Prioritization.md
# - Transformation-Backlog.md
```

**Phase 7: Create Transformation Roadmap (5-7 weeks)**
```bash
# Step 7: Create roadmap
@enterprise-architect
*ea-roadmap

# Outputs:
# - Transition-Architecture-Definitions.md
# - Work-Package-Definitions/ (WP-01.md, WP-02.md, ...)
# - Work-Package-Sequence.md
# - Migration-Timeline.drawio
# - Resource-Plan.md
# - Budget-Plan.md
# - RAID-Log.md
# - Success-Metrics.md
# - Governance-Framework.md
# - Architecture-Roadmap.md
```

**Total EA Planning Duration**: 20-35 weeks (5-9 months)

### Workflow Deep Dive Examples

#### Example 1: Running ea-init Workflow

```bash
# Load agent
@enterprise-architect

# Execute workflow
*ea-init

# Agent guides you through:

## Step 1: Define EA Scope
# Questions:
# - What parts of the organization will this EA program cover?
# - Which architecture domains are priorities?
# - What is the time horizon (3-5 years)?

# You provide:
# - Organization boundaries (e.g., "All of Digital Banking division")
# - Domains in scope (e.g., "Business, Data, Application, Technology")
# - Geographic scope (e.g., "North America and Europe")
# - Systems in scope (e.g., "Core banking, CRM, analytics platforms")

# Output: EA-Scope.md

## Step 2: Identify Stakeholders
# Agent asks:
# - Who are the executive sponsors?
# - Who are the business leaders affected?
# - Who are the IT stakeholders?

# You provide stakeholder list

# Output: Stakeholder-Register.md

## Step 3: Establish Architecture Principles
# Agent helps define principles like:
# - Business-Driven: Architecture supports business goals
# - Technology Independence: Avoid vendor lock-in
# - Data as an Asset: Data managed as enterprise resource
# - Security by Design: Security integrated from start

# Output: Architecture-Principles.md

## ... continues through all 7 steps
```

#### Example 2: Running capability-assessment Workflow

```bash
@business-architect
*capability-assessment

# Step 1: Identify Business Capabilities
# Agent: "Let's identify your top-level capability domains"
# You: "Customer Management, Product Management, Operations, Finance"

# Agent: "Let's decompose Customer Management"
# You provide hierarchy:
# 1. Customer Management
#    1.1 Customer Information Management
#        1.1.1 Customer Data Capture
#        1.1.2 Customer Profile Management
#    1.2 Customer Engagement
#        1.2.1 Customer Communications
#        1.2.2 Customer Support

# Step 2: Model Capability Map
# Agent creates visual map (in DrawIO format)

# Step 3: Assess Current Maturity
# Agent: "What's the current maturity of capability 1.1.1 (Customer Data Capture)?"
# You: "Level 2 - Developing. We have basic processes but they're inconsistent"

# Agent scores all capabilities (L1-5)

# Step 4: Create Heat Map
# Agent: "What's the strategic importance of Customer Data Capture?"
# You: "Critical - it's essential to our customer-first strategy"

# Agent creates heat map showing:
# - High Importance + Low Maturity = INVEST (red quadrant)
# - High Importance + High Maturity = MAINTAIN (green quadrant)

# ... continues through assessment
```

---

## Using EA Templates

### Locating Templates

Templates are organized by type:

```bash
# EA document templates
_bmad/modules/bmea/templates/ea-templates/

# ArchiMate visual templates
_bmad/modules/bmea/templates/archimate/

# TOGAF templates (Excel, PowerPoint)
_bmad/modules/bmea/templates/togaf/
```

### Using Document Templates

**Step 1: Identify the right template**

| Use Case | Template |
|----------|----------|
| EA program vision | EA-Vision-template.md |
| Architecture principles | Architecture-Principles-template.md |
| Business architecture | Business-Architecture-template.md |
| Capability modeling | Capability-Map-template.md |
| Transformation roadmap | Architecture-Roadmap-template.md |
| Stakeholder management | Stakeholder-Register-template.md |
| Risk management | RAID-Log-template.md |
| Architecture decisions | ADR-EA-template.md |
| Requirements | Requirements-EA-template.md |
| Governance | Governance-Framework-template.md |

**Step 2: Use template in workflow**

Agents automatically use templates when executing workflows:

```bash
# When you run ea-vision workflow
@enterprise-architect
*ea-vision

# Agent automatically uses EA-Vision-template.md
# and creates EA-Vision.md in your project
```

**Step 3: Customize for your organization**

Templates include:
- **Metadata**: Document type, version, status, owner
- **Standard sections**: Pre-defined structure
- **Guidance**: What to include in each section
- **Examples**: Sample content
- **Traceability**: Links to related documents

**Example: Using ADR Template**

```bash
# When documenting architecture decision
@enterprise-architect

# User: "Document decision to use microservices architecture"

# Agent uses ADR-EA-template.md and creates:
# docs/decisions/ADR-042-microservices-architecture.md

# Template includes:
# - Title
# - Status (Proposed/Accepted/Deprecated)
# - Context (business and technical)
# - Decision (what was decided)
# - Options Considered (alternatives)
# - Consequences (tradeoffs)
# - Compliance (principles validation)
# - Related ADRs
# - Implementation Notes
```

### Using ArchiMate Templates

**ArchiMate Templates Available**:
- `archimate-customer-template-v2.drawio` - 13-layer template for complete architecture
- `opengroup-strategy-template-v2.drawio` - 34-layer TOGAF template

**How to Use ArchiMate Templates**:

```bash
# 1. Open template in DrawIO
open _bmad/modules/bmea/templates/archimate/archimate-customer-template-v2.drawio

# 2. Save as your project architecture model
# File → Save As → models/enterprise-architecture.drawio

# 3. Use layers for different views:
# - Strategy Layer: Goals, outcomes, capabilities
# - Business Layer: Processes, roles, services, objects
# - Application Layer: Components, services, interfaces, data
# - Technology Layer: Nodes, devices, system software, networks
# - Implementation & Migration: Work packages, plateaus, deliverables
```

**ArchiMate Layer Guide**:

| Layer | When to Use | Elements to Use |
|-------|-------------|-----------------|
| Strategy | Business goals, capabilities | Goal, Outcome, Capability, Resource |
| Business | Business architecture | Business Process, Business Role, Business Service, Business Object |
| Application | Application architecture | Application Component, Application Service, Application Interface, Data Object |
| Technology | Technology architecture | Node, Device, System Software, Technology Service, Network |
| Implementation & Migration | Roadmapping | Plateau, Work Package, Deliverable, Gap |

---

## Creating Architecture Models

### ArchiMate Modeling Guide

**Step 1: Choose the right layer**

```
Question: What are you modeling?
- Business strategy and goals? → Strategy Layer
- Business processes and services? → Business Layer
- Applications and data? → Application Layer
- Infrastructure and platforms? → Technology Layer
- Transformation roadmap? → Implementation & Migration Layer
```

**Step 2: Select appropriate elements**

```bash
# Strategy Layer Elements
- Capability (yellow rectangle): Business capability
- Goal (yellow oval): Business objective
- Outcome (yellow rounded rectangle): Result
- Resource (yellow rounded square): Strategic resource

# Business Layer Elements
- Business Process (yellow rectangle): Business process
- Business Role (yellow actor icon): Role/actor
- Business Service (yellow rounded rectangle): Service provided
- Business Object (yellow document icon): Business entity

# Application Layer Elements
- Application Component (light blue rectangle): Application/system
- Application Service (light blue rounded rectangle): Service exposed
- Application Interface (light blue circle): API/interface
- Data Object (light blue document icon): Data entity

# Technology Layer Elements
- Node (light green rectangle): Server/device
- Device (light green box icon): Hardware component
- System Software (light green square): OS/middleware/database
- Technology Service (light green rounded rectangle): Infra service
- Network (light green cloud): Network infrastructure
```

**Step 3: Create your model**

```bash
# Example: Creating a Capability Map

# 1. Open ArchiMate template
open _bmad/modules/bmea/templates/archimate/archimate-customer-template-v2.drawio

# 2. Switch to Strategy Layer (Tab 1)

# 3. Add Capability elements:
# - Level 1 capabilities (top level): "Customer Management", "Product Management"
# - Level 2 capabilities (sub-level): "Customer Information Mgmt", "Customer Engagement"
# - Level 3 capabilities (detailed): "Customer Data Capture", "Customer Profile Mgmt"

# 4. Use Composition relationships (solid lines):
# - Customer Management → Customer Information Management (composed of)
# - Customer Information Management → Customer Data Capture (composed of)

# 5. Link to Goals:
# - Goal: "Improve Customer Satisfaction 15%"
# - Association relationship (dashed line) to "Customer Engagement" capability

# 6. Color-code by maturity (optional):
# - Red: L1-2 (Immature)
# - Yellow: L3 (Defined)
# - Green: L4-5 (Mature)

# 7. Save model
# File → Save As → models/capability-map.drawio
```

**Step 4: Reference from EA documents**

In your EA documents, reference the model:

```markdown
# Capability Map

See visual model: [Capability Map](../models/capability-map.drawio)

## Capability Overview
[Text description of capabilities]

## Maturity Assessment
[Reference to heat map in model]
```

### Creating Different Model Types

#### 1. Capability Map (Strategy Layer)

```
Elements: Capability, Goal, Outcome
Relationships: Composition (capability hierarchy), Association (capability to goal)

Example:
Goal: "Improve CX 15%" → associated to → Capability: "Customer Engagement"
Capability: "Customer Management" → composed of → Capability: "Customer Info Mgmt"
```

#### 2. Value Stream Map (Strategy + Business Layers)

```
Elements: Value Stream, Business Process, Business Actor, Capability
Relationships: Flow (sequence), Triggers, Realizes (process realizes capability)

Example:
Value Stream: "Order-to-Cash"
  → Stages: Order Entry → Fulfillment → Billing → Payment → Closure
  → Each stage realized by Business Processes
  → Business Actors perform processes
```

#### 3. Business Process Model (Business Layer)

```
Elements: Business Process, Business Role, Business Service, Business Object
Relationships: Flow, Access (process accesses object), Assignment (role to process)

Example:
Business Process: "Customer Onboarding"
  → Sub-processes: "Verify Identity" → "Create Account" → "Setup Preferences"
  → Performed by: Business Role "Customer Service Rep"
  → Produces: Business Service "Customer Onboarding Service"
  → Uses: Business Object "Customer Profile"
```

#### 4. Application Architecture (Application Layer)

```
Elements: Application Component, Application Service, Application Interface, Data Object
Relationships: Composition, Serves, Accesses, Flows

Example:
Application Component: "CRM System"
  → Exposes: Application Service "Customer Management Service"
  → Via: Application Interface "Customer API"
  → Manages: Data Object "Customer Data"
  → Integrates with: Application Component "Billing System"
```

#### 5. Technology Architecture (Technology Layer)

```
Elements: Node, System Software, Technology Service, Network
Relationships: Assignment (software assigned to node), Realizes (node realizes service)

Example:
Node: "Web Server Cluster"
  → Assigned: System Software "NGINX"
  → Realizes: Technology Service "HTTP Service"
  → Connected via: Network "DMZ Network"
  → Serves: Application Component (from Application Layer)
```

---

## EA to BMAD Handoff

### Understanding the Handoff

The EA roadmap workflow creates **work packages** (WP-XX) that become the handoff point to BMAD implementation.

**Traceability Chain**:
```
Business Goal → Capability Gap → Work Package (WP-XX)
  ↓
PM Agent → PRD-XX
  ↓
Architect Agent → Architecture Doc
  ↓
Analyst Agent → Epics & Stories
  ↓
SM Agent → Sprint Planning
  ↓
Developer & QA Agents → Implementation & Testing
  ↓
Deployment → Gap Closed → Capability Improved
```

### Creating Work Packages

**Step 1: Complete EA roadmap workflow**

```bash
@enterprise-architect
*ea-roadmap

# Creates work packages in:
# Work-Package-Definitions/
#   ├── WP-01.md (Customer Data Platform)
#   ├── WP-02.md (Cloud Migration)
#   ├── WP-03.md (Legacy CRM Replacement)
#   └── ...
```

**Step 2: Work package structure**

Each WP-XX.md contains:
```markdown
# WP-01: Customer Data Platform

## Business Objective
Implement customer master data management to create single source of truth.

## Gaps Addressed
- GAP-15: Customer data silos (data in 5 systems)
- GAP-23: Customer data quality (40% duplicate records)
- GAP-31: No customer golden record

## Capabilities Improved
- Capability 2.1.1 (Customer Data Capture): L2 → L4
- Capability 2.1.2 (Customer Profile Management): L1 → L3

## Success Criteria
- Single customer database (all sources consolidated)
- < 2% duplicate customer records
- 360° customer view available to all systems

## Dependencies
- WP-02 (Cloud Migration) must complete first

## BMAD Handoff
**PM Agent Context**: This work package becomes PRD-01
**Technical Constraints**: See Architecture-Principles.md + ADR-042
**Requirements**: See Requirements-WP01.md
```

### Handing Off to BMAD PM Agent

**Step 3: Hand off work package**

```bash
# User initiates handoff
@pm create PRD for WP-01
```

**Step 4: PM Agent auto-loads EA context**

PM Agent automatically loads:
1. WP-01.md (work package definition)
2. Architecture-Roadmap.md (roadmap context)
3. Capability-Map.md (capabilities 2.1.1, 2.1.2)
4. Business-Architecture.md (business context)
5. Architecture-Principles.md (constraints)
6. ADR-042.md (relevant architecture decisions)
7. Requirements-WP01.md (functional/non-functional requirements)
8. RAID-Log.md (risks related to WP-01)

**Step 5: PM creates PRD with EA context**

PM Agent creates PRD-01.md:
```markdown
# PRD-01: Customer Master Data Management Platform

## Business Context
From WP-01 (Customer Data Platform):
- Strategic objective: Create single source of truth for customer data
- Capability improvement: Customer Data Capture L2→L4, Profile Management L1→L3
- Business value: Reduce duplicate records, enable 360° view

## Architecture Constraints
Per Architecture-Principles.md:
- Data is an Asset: Must implement data governance
- Cloud-First: Deploy on AWS
- API-First: Expose via RESTful APIs

Per ADR-042 (Data Governance):
- Use AWS DynamoDB for golden record
- Implement CDC (Change Data Capture) for sync
- Master data quality rules in AWS Glue

## Requirements
[References Requirements-WP01.md]
- FR-001: Consolidate customer data from 5 sources
- FR-002: De-duplication algorithm (< 2% duplicates)
- NFR-001: 99.9% availability
- NFR-002: Sub-100ms read latency

## Success Criteria
[From WP-01]
- Single customer database operational
- < 2% duplicate customer records
- 360° customer view API available

[... rest of PRD]
```

### Continuing with Standard BMAD Workflow

**Step 6: Design solution**

```bash
@architect design solution for PRD-01
```

Architect Agent auto-loads:
- Technology-Standards.md (approved tech stack)
- Architecture-Principles.md (technical principles)
- ADR-042.md (data governance decisions)
- Integration-Architecture.md (integration patterns)
- Security-Architecture.md (security requirements)

**Step 7: Create stories**

```bash
@analyst create stories for PRD-01
```

Analyst Agent auto-loads:
- Business-Architecture.md (business processes)
- Capability-Map.md (capabilities 2.1.1, 2.1.2)
- Requirements-WP01.md (detailed requirements)

**Step 8: Plan sprint**

```bash
@sm plan sprint for PRD-01
```

**Step 9: Implement**

```bash
@developer implement Story-123
```

Developer Agent auto-loads:
- Technology-Standards.md (approved languages/frameworks)
- Security-Architecture.md (security requirements)
- ADR-042.md (implementation guidance)

**Step 10: Test**

```bash
@qa test Story-123
```

**Step 11: Track progress**

```bash
# Check work package status
# WP-01 Status: In Progress (25% complete)
# - PRD-01: Complete
# - Stories: 12/15 complete
# - Sprints: 3/5 complete
# - Capability 2.1.1 maturity: L2 → L3 (in progress to L4)
```

---

## Complete EA Journey Example

### Scenario: Enterprise Digital Transformation

**Company**: Regional Bank (5,000 employees)  
**Strategic Goal**: Become digital-first bank within 3 years  
**Budget**: $50M  
**Key Initiative**: Modernize core banking, CRM, and analytics platforms

### Month 1-2: EA Initialization

```bash
# Week 1: Initialize EA program
@enterprise-architect
*ea-init

# Outputs created:
# - EA-Scope.md (Digital Banking division, all domains, 3-year horizon)
# - Stakeholder-Register.md (CEO, CFO, CIO, 5 Business VPs, 3 IT Directors)
# - Architecture-Principles.md (10 principles including Cloud-First, API-First, Data-Driven)
# - Governance-Framework.md (ARB with monthly meetings, stage gates)
# - EA-Team-Structure.md (Chief EA, 2 Domain Architects, 3 Solution Architects)

# Week 2-4: Create EA vision
@enterprise-architect
*ea-vision

# Outputs:
# - EA-Vision.md ("Transform to cloud-native, API-first digital bank")
# - Business-Drivers.md (Customer experience, operational efficiency, time-to-market)
# - Solution-Concept.md (Cloud platform + modern core + integrated CRM + real-time analytics)
# - Stakeholder-Concerns.md (Risk, cost, timeline, business continuity)
```

### Month 3-4: Capability Assessment

```bash
@business-architect
*capability-assessment

# Identified 50 capabilities across 8 domains:
# 1. Customer Management (12 capabilities)
# 2. Product Management (8 capabilities)
# 3. Channel Management (6 capabilities)
# 4. Core Banking (10 capabilities)
# 5. Risk Management (5 capabilities)
# 6. Analytics & Reporting (4 capabilities)
# 7. Operations (3 capabilities)
# 8. Support Functions (2 capabilities)

# Maturity assessment:
# - 30 capabilities at L1-2 (Immature)
# - 15 capabilities at L3 (Defined)
# - 5 capabilities at L4-5 (Mature)

# Heat map analysis identified 12 critical gaps:
# - High importance, low maturity (INVEST quadrant)
# - These become focus of transformation

# Outputs:
# - Capability-Map.md
# - Capability-Maturity-Assessment.md
# - Capability-Heat-Map.drawio
# - Capability-Gap-Analysis.md
# - 12 critical gaps prioritized
```

### Month 5-8: Target Architecture Design

```bash
# Month 5-6: Business architecture
@business-architect
*business-architecture

# Designed:
# - Target operating model (Unification: high standardization + high integration)
# - 4 key value streams (Customer Onboarding, Loan Origination, Payment Processing, Service Delivery)
# - 20 redesigned business processes
# - Target organization structure (centralized digital platform team)
# - Business services catalog (15 core services)

# Month 7-8: Target technical architecture
@enterprise-architect
*target-architecture

# Designed:
# - Cloud strategy: AWS (multi-account, multi-region)
# - Application architecture: Microservices with API gateway
# - Data architecture: Event-driven with data lake + operational data stores
# - Integration: API-first with event streaming (Kafka)
# - Security: Zero-trust with AWS IAM, encryption at rest/transit
# - Technology standards: Python/Java, React, PostgreSQL/DynamoDB, Kubernetes

# Documented 15 ADRs:
# - ADR-001: Cloud provider selection (AWS)
# - ADR-002: Microservices architecture
# - ADR-003: Event-driven integration
# - ... etc.

# Outputs:
# - Data-Architecture.md
# - Application-Architecture.md
# - Technology-Architecture.md
# - Integration-Architecture.md
# - Security-Architecture.md
# - Technology-Standards.md
# - 15 ADRs
```

### Month 9-10: Gap Analysis

```bash
@enterprise-architect
*gap-analysis

# Documented current state:
# - 120 legacy applications
# - On-premise data centers (2 locations)
# - Monolithic core banking system (15 years old)
# - Point-to-point integrations (200+ integration points)
# - Limited analytics capabilities

# Identified 45 gaps across all domains:
# - 15 missing capabilities
# - 20 maturity gaps
# - 5 performance gaps
# - 3 compliance gaps
# - 2 integration gaps

# Impact assessment:
# - 12 critical gaps (high business impact, high complexity)
# - 18 high priority gaps
# - 15 medium priority gaps

# Defined 8 solution building blocks:
# - Cloud platform (AWS)
# - API gateway + service mesh
# - Event streaming platform (Kafka)
# - Customer data platform (CDP)
# - Modern core banking (buy vs build decision)
# - CRM platform (Salesforce)
# - Analytics platform (data lake + BI)
# - DevOps platform

# Outputs:
# - Gap-Register.md (45 gaps documented)
# - Gap-Prioritization.md (prioritized and grouped)
# - Solution-Building-Blocks.md
# - Build vs buy analysis completed
```

### Month 11-13: Transformation Roadmap

```bash
@enterprise-architect
*ea-roadmap

# Defined 3 transition architectures:
# - T1 (Year 1): Foundation (cloud platform, DevOps, API gateway, CDP)
# - T2 (Year 2): Core transformation (new core banking, CRM, migrate apps)
# - T3 (Year 3): Optimization (analytics, AI/ML, legacy decommission)

# Created 15 work packages:
# Year 1 (Foundation):
# - WP-01: AWS Cloud Platform Setup
# - WP-02: DevOps & CI/CD Platform
# - WP-03: API Gateway & Service Mesh
# - WP-04: Customer Data Platform (CDP)
# - WP-05: Event Streaming Platform

# Year 2 (Core Transformation):
# - WP-06: Core Banking Replacement (Phase 1)
# - WP-07: CRM Implementation (Salesforce)
# - WP-08: Mobile Banking App (new)
# - WP-09: Application Migration (20 apps to cloud)
# - WP-10: Core Banking Replacement (Phase 2)

# Year 3 (Optimization):
# - WP-11: Data Lake & Analytics Platform
# - WP-12: AI/ML Platform
# - WP-13: Legacy Decommission (50 apps)
# - WP-14: Process Automation (RPA)
# - WP-15: Continuous Optimization

# Resource and cost estimates:
# - Year 1: $12M (infrastructure, platforms, 30 FTE)
# - Year 2: $22M (core banking license, implementation, 50 FTE)
# - Year 3: $16M (analytics, AI/ML, optimization, 40 FTE)
# - Total: $50M over 3 years

# RAID log documented:
# - 25 risks identified and mitigated
# - 15 assumptions documented
# - 5 current issues being resolved
# - 30 dependencies tracked

# Success metrics defined:
# - Customer onboarding time: 10 days → 1 day (90% reduction)
# - Loan approval time: 5 days → 2 hours (95% reduction)
# - System availability: 95% → 99.9%
# - Time to market for new products: 6 months → 4 weeks
# - IT cost as % of revenue: 8% → 5%

# Governance established:
# - Steering Committee (quarterly)
# - ARB (monthly)
# - PMO (weekly)
# - Stage gates at key milestones

# Outputs:
# - Architecture-Roadmap.md
# - 15 Work Package definitions (WP-01.md through WP-15.md)
# - Migration-Timeline.drawio (3-year Gantt chart)
# - Resource-Plan.md
# - Budget-Plan.md ($50M over 3 years)
# - RAID-Log.md
# - Success-Metrics.md
# - Governance-Framework.md
```

### Month 14+: Implementation (BMAD Handoff)

```bash
# Q1 Year 1: Start Wave 1 work packages

# WP-01: AWS Cloud Platform Setup
@pm create PRD for WP-01
# PRD-01 created with AWS account setup, networking, security baseline

@architect design solution for PRD-01
# Architecture doc created with AWS multi-account setup, VPC design, IAM roles

@analyst create stories for PRD-01
# 15 stories created

@sm plan sprint for PRD-01
# Sprint 1-3 planned

@developer implement stories
@qa test stories

# After 3 months: WP-01 COMPLETE
# - AWS platform operational
# - Capability "Cloud Platform Management" improved L1 → L3

# WP-02: DevOps & CI/CD Platform
@pm create PRD for WP-02
# ... continues with standard BMAD workflow

# After 12 months: Wave 1 COMPLETE (WP-01 through WP-05)
# - Transition Architecture T1 achieved
# - Foundation in place
# - Ready for core transformation (Year 2)

# After 24 months: Wave 2 COMPLETE (WP-06 through WP-10)
# - Core banking replaced
# - CRM implemented
# - Mobile app launched
# - Major applications migrated

# After 36 months: Wave 3 COMPLETE (WP-11 through WP-15)
# - Analytics and AI/ML operational
# - Legacy systems decommissioned
# - Target state achieved
# - All success metrics met or exceeded
```

### Results After 3 Years

**Business Outcomes**:
- ✅ Customer onboarding: 10 days → 12 hours (95% reduction, exceeded target)
- ✅ Loan approval: 5 days → 90 minutes (97% reduction, exceeded target)
- ✅ System availability: 95% → 99.95% (exceeded target)
- ✅ Time to market: 6 months → 3 weeks (exceeded target)
- ✅ IT cost: 8% → 4.8% of revenue (exceeded target)
- ✅ Customer satisfaction: +22% (exceeded 15% target)

**Capability Maturity**:
- 12 critical capabilities: L1-2 → L4-5 (mature)
- 18 high priority capabilities: L2-3 → L4 (managed)
- Overall maturity: L2.3 → L4.1 (significant improvement)

**Technical Achievements**:
- 120 legacy apps → 45 modern microservices
- On-premise data centers → Cloud (AWS)
- Monolithic core → Event-driven microservices
- 200+ integrations → 1 API gateway + event streaming
- Limited analytics → Real-time data lake + AI/ML

**ROI**:
- Investment: $50M
- Annual savings: $12M (operational efficiency)
- Revenue growth: $25M (new digital products)
- Payback period: 1.4 years
- 3-year ROI: 220%

---

## Best Practices

### EA Program Best Practices

1. **Start with Vision**: Always begin with clear EA vision and stakeholder alignment
2. **Right-size EA**: Use EA for enterprise-scale initiatives, not every small project
3. **Capability-First**: Lead with business capabilities, not technology
4. **Stakeholder Engagement**: Continuous engagement is critical for success
5. **Pragmatic Governance**: Balance control with agility, avoid bureaucracy
6. **Traceability**: Maintain clear links from strategy to implementation
7. **Visual Models**: Use ArchiMate for complex relationships and communication
8. **Iterative Approach**: EA is continuous, not one-time
9. **Value Focus**: Always link architecture to business outcomes
10. **Integration**: Ensure seamless handoff to BMAD delivery workflows

### Workflow Execution Best Practices

1. **Follow sequence**: Execute workflows in order (don't skip ahead)
2. **Complete each step**: Don't rush through workflow steps
3. **Document thoroughly**: EA artifacts are reference materials for years
4. **Validate with stakeholders**: Get feedback early and often
5. **Use templates**: Start with templates, customize as needed
6. **Create visual models**: ArchiMate models clarify complex concepts
7. **Link documents**: Cross-reference between EA artifacts for traceability
8. **Update regularly**: EA documents are living artifacts, not static

### ArchiMate Modeling Best Practices

1. **Keep models simple**: One model per view, 15-20 elements max
2. **Use standard notation**: Follow ArchiMate 3.2 specification
3. **Name consistently**: Use business language, avoid acronyms
4. **Layer properly**: Use correct layer for each element type
5. **Show relationships**: Connections are as important as elements
6. **Create viewpoints**: Tailor views for different stakeholders
7. **Version models**: Save versions as architecture evolves
8. **Link to documents**: Reference models from EA documents

### BMAD Handoff Best Practices

1. **Complete EA first**: Finish roadmap before starting implementation
2. **Well-defined work packages**: Clear scope, success criteria, constraints
3. **Explicit dependencies**: Document WP dependencies clearly
4. **EA context embedded**: Ensure PRDs reference EA artifacts
5. **Continuous governance**: ARB reviews during implementation
6. **Track capability maturity**: Measure improvement as you implement
7. **Update roadmap**: Adjust roadmap based on implementation learnings
8. **Close the loop**: Report progress back to EA governance

---

## Troubleshooting

### Common Issues and Solutions

#### Issue: "I don't know which workflow to start with"

**Solution**: Always start with `*ea-init` workflow. The complete sequence is:
1. ea-init → 2. ea-vision → 3. capability-assessment → 4. business-architecture → 5. target-architecture → 6. gap-analysis → 7. ea-roadmap

#### Issue: "The workflow is asking for information I don't have"

**Solution**: 
- Document assumptions clearly
- Use "TBD" or "To Be Determined" placeholders
- Make best estimates based on available information
- Plan to refine during next iteration
- Engage stakeholders who have the information

#### Issue: "I'm not sure how to use ArchiMate templates"

**Solution**:
1. Start with DRAWIO-LAYERS-GUIDE.md in templates/guides/
2. Use simple models first (capability map is easiest)
3. Follow examples in integration-guide.md
4. Don't worry about perfection - models evolve over time
5. Focus on communicating architecture clearly

#### Issue: "Work package handoff to PM isn't working"

**Solution**:
1. Ensure work package file exists (WP-XX.md)
2. Use correct syntax: `@pm create PRD for WP-01`
3. Check that Architecture-Roadmap.md exists
4. Verify document discovery is configured
5. Ensure related artifacts exist (Capability-Map, Architecture-Principles, etc.)

#### Issue: "EA is taking too long, we need to start implementation"

**Solution**:
- Use Agile EA pattern (see integration-guide.md):
  - Minimal EA upfront (vision + principles)
  - Detail first 1-2 work packages
  - Start implementation
  - Continue EA in parallel
- Focus on foundation work packages first
- Use iterative approach (refine EA as you learn)

#### Issue: "Stakeholders don't understand ArchiMate models"

**Solution**:
- Simplify models (fewer elements, clear layout)
- Use color coding (business-friendly)
- Add annotations and explanations
- Create executive summary views
- Walk through models in workshops
- Supplement with text explanations

#### Issue: "Too many architecture documents to maintain"

**Solution**:
- Focus on high-value documents (vision, principles, roadmap)
- Use living documents (update as you go)
- Consolidate similar documents
- Archive obsolete documents
- Use version control (Git)
- Assign document owners

---

## Additional Resources

### Within BMEA Module

- **README.md**: Module overview
- **bmea-module.yaml**: Module configuration
- **PHASE completion docs**: Implementation history
- **data/document-discovery.md**: Document discovery configuration
- **data/integration-guide.md**: Complete EA-BMAD integration guide
- **templates/guides/**: ArchiMate and template usage guides

### External References

- **TOGAF 10**: [www.opengroup.org/togaf](https://www.opengroup.org/togaf)
- **ArchiMate 3.2**: [www.opengroup.org/archimate](https://www.opengroup.org/archimate)
- **BMAD Method**: [docs.bmad-method.org](https://docs.bmad-method.org)

---

## Getting Help

### Questions or Issues?

1. **Check this guide first**: Most common questions answered here
2. **Review workflow files**: Each workflow has tips and common challenges sections
3. **Check integration guide**: data/integration-guide.md has detailed examples
4. **Review templates**: Templates include guidance and examples

### Contributing

If you find issues or have suggestions for improving BMEA:
1. Document the issue clearly
2. Provide examples and context
3. Suggest improvements
4. Submit feedback to module maintainers

---

**Module Version**: BMEA 1.0  
**Last Updated**: 2026-01-24  
**Status**: Production Ready  
**Support**: Enterprise Architecture Team
