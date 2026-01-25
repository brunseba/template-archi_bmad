# TOGAF / Open Group Strategy Templates

This document describes the templates based on The Open Group's frameworks, primarily TOGAF (The Open Group Architecture Framework).

## Overview

These templates support enterprise architecture and strategic planning using The Open Group's methodologies, including:

- **TOGAF ADM** (Architecture Development Method)
- **TOGAF Enterprise Architecture**
- **Business Architecture**
- **IT4IT Reference Architecture**
- **Open Group Standards**

## Templates Available

### 1. Excel Template - **COMPLETE** ✅

**File:** `templates/opengroup-strategy-template.xlsx`

**Purpose:** Comprehensive workbook for executing TOGAF ADM and capturing enterprise architecture

**Contains 9 Worksheets:**

1. **Overview** - TOGAF ADM phases and framework introduction
2. **Phase A - Vision** - Architecture vision, stakeholders, business drivers, principles
3. **Phase B - Business** - Business architecture, capabilities, processes, value streams
4. **Phase C - Information Systems** - Applications, data architecture, integrations
5. **Phase D - Technology** - Technology platforms, infrastructure, cloud services
6. **Phase F - Migration Planning** - Work packages, dependencies, resources, budget
7. **Capability Assessment** - Current vs target maturity, gaps, investment planning
8. **Architecture Roadmap** - Quarterly timeline, initiatives, outcomes
9. **Governance** - Architecture review board, compliance, metrics

**Key Features:**
- Color-coded by TOGAF phase
- Example data for each phase
- Capability maturity assessment (Level 1-4)
- Migration planning with dependencies
- Governance framework
- Roadmap visualization

### 2. DrawIO Template - **PLANNED**

**File:** `templates/opengroup-strategy-template.drawio` (To be created)

**Will Include:**
- TOGAF ADM cycle diagram with all phases
- Architecture layers (Business, Data, Application, Technology)
- Capability maps
- Value stream diagrams
- Roadmap visualizations
- Multiple layers for current/target state
- Governance structures

### 3. PowerPoint Template - **PLANNED**

**File:** `templates/opengroup-strategy-presentation.pptx` (To be created)

**Will Include:**
- TOGAF ADM introduction
- Phase-by-phase slide layouts
- Architecture vision presentation
- Stakeholder communication slides
- Roadmap and timeline views
- Governance framework slides

### 4. Marp Template - **PLANNED**

**File:** `templates/opengroup-strategy-presentation.md` (To be created)

**Will Include:**
- Technical workshop format
- TOGAF ADM deep-dive
- Best practices and patterns
- Implementation guidance
- Capability assessment workshop
- Interactive exercises

## TOGAF ADM Overview

The TOGAF Architecture Development Method (ADM) is an iterative approach to enterprise architecture:

```
        ┌─────────────┐
        │ Preliminary │
        │   Phase     │
        └──────┬──────┘
               │
        ┌──────▼──────┐
        │Requirements │ (Continuous)
        │ Management  │
        └──────┬──────┘
               │
    ┌──────────▼──────────┐
    │  A: Vision          │
    │  Define scope       │
    └──────────┬──────────┘
               │
    ┌──────────▼──────────┐
    │  B: Business Arch   │
    │  Business strategy  │
    └──────────┬──────────┘
               │
    ┌──────────▼──────────┐
    │  C: Information     │
    │  Data & Apps        │
    └──────────┬──────────┘
               │
    ┌──────────▼──────────┐
    │  D: Technology      │
    │  Infrastructure     │
    └──────────┬──────────┘
               │
    ┌──────────▼──────────┐
    │  E: Opportunities   │
    │  Solution options   │
    └──────────┬──────────┘
               │
    ┌──────────▼──────────┐
    │  F: Migration       │
    │  Transition plan    │
    └──────────┬──────────┘
               │
    ┌──────────▼──────────┐
    │  G: Governance      │
    │  Implementation     │
    └──────────┬──────────┘
               │
    ┌──────────▼──────────┐
    │  H: Change Mgmt     │
    │  Continuous improve │
    └─────────────────────┘
```

## Usage Guide

### Getting Started with Excel Template

1. **Open** `templates/opengroup-strategy-template.xlsx`
2. **Start with Overview** sheet to understand TOGAF ADM phases
3. **Phase A - Vision**: Document business drivers, stakeholders, goals
4. **Phase B - Business**: Capture business capabilities and processes
5. **Phase C - Information**: Inventory applications and data
6. **Phase D - Technology**: Document infrastructure
7. **Migration Planning**: Define work packages and dependencies
8. **Capability Assessment**: Assess current vs target maturity
9. **Roadmap**: Plan quarterly initiatives
10. **Governance**: Establish architecture governance

### TOGAF ADM Execution Tips

1. **Preliminary Phase**
   - Define architecture principles
   - Establish governance framework
   - Tailor TOGAF to your organization

2. **Phase A - Architecture Vision**
   - Engage stakeholders early
   - Define scope and constraints
   - Get executive sponsorship

3. **Phase B - Business Architecture**
   - Map capabilities to business goals
   - Document value streams
   - Identify quick wins

4. **Phase C - Information Systems**
   - Current application portfolio
   - Target application architecture
   - Data architecture and governance

5. **Phase D - Technology Architecture**
   - Current infrastructure
   - Technology standards
   - Cloud strategy

6. **Phase E - Opportunities and Solutions**
   - Identify solution options
   - Assess feasibility
   - Cost-benefit analysis

7. **Phase F - Migration Planning**
   - Define work packages
   - Sequence initiatives
   - Resource planning

8. **Phase G - Implementation Governance**
   - Architecture compliance
   - Change control
   - Risk management

9. **Phase H - Architecture Change Management**
   - Monitor KPIs
   - Continuous improvement
   - Lessons learned

## Key Concepts

### Architecture Domains

1. **Business Architecture**
   - Business capabilities
   - Value streams
   - Organization structure
   - Business processes

2. **Data Architecture**
   - Data entities
   - Data flows
   - Data governance
   - Master data

3. **Application Architecture**
   - Application portfolio
   - Application services
   - Integration architecture
   - APIs

4. **Technology Architecture**
   - Infrastructure platforms
   - Networks
   - Cloud services
   - Security architecture

### Capability Maturity Levels

- **Level 1 - Initial:** Ad hoc, chaotic
- **Level 2 - Managed:** Planned and tracked
- **Level 3 - Defined:** Standardized and documented
- **Level 4 - Quantitatively Managed:** Measured and controlled
- **Level 5 - Optimizing:** Continuous improvement

## Integration with ArchiMate

TOGAF and ArchiMate are complementary:

- **TOGAF** provides the *process* (ADM)
- **ArchiMate** provides the *modeling language*

Use both templates together:
1. Use **TOGAF templates** for methodology and project planning
2. Use **ArchiMate templates** for detailed architecture modeling
3. Map TOGAF phases to ArchiMate layers

## Additional Resources

### The Open Group Resources
- [TOGAF Standard](https://www.opengroup.org/togaf)
- [TOGAF Library](https://pubs.opengroup.org/togaf-standard/)
- [ArchiMate](https://www.opengroup.org/archimate-forum)
- [IT4IT Reference Architecture](https://www.opengroup.org/it4it)

### Training and Certification
- TOGAF 10 Foundation
- TOGAF 10 Practitioner
- The Open Group Certified Architect (Open CA)

### Books
- "TOGAF Version 10 - A Pocket Guide"
- "The TOGAF Standard, Version 10 Enterprise Edition"
- "TOGAF Series Guides"

## Comparison: TOGAF vs ArchiMate Templates

| Aspect | TOGAF Templates | ArchiMate Templates |
|--------|----------------|---------------------|
| **Focus** | Process & Methodology | Modeling & Notation |
| **Use Case** | Project planning, governance | Architecture documentation |
| **Phases** | ADM lifecycle (A-H) | N/A - modeling layers |
| **Deliverables** | Roadmap, work packages | Architecture diagrams |
| **Audience** | Executives, project managers | Architects, technical teams |
| **Best For** | Strategic planning | Detailed design |

**Recommendation:** Use both! TOGAF for governance and planning, ArchiMate for detailed modeling.

## Contributing

To extend these templates:
1. Add new worksheets for additional TOGAF phases
2. Create industry-specific variants
3. Add integration with tools (e.g., Enterprise Architect, Sparx)
4. Develop automated reporting

## Status

- ✅ **Excel Template**: Complete with 9 worksheets
- ⏳ **DrawIO Template**: Planned
- ⏳ **PowerPoint Template**: Planned
- ⏳ **Marp Template**: Planned

---

**Version:** 1.0  
**Last Updated:** January 2026  
**Based on:** TOGAF 10, The Open Group Architecture Framework
