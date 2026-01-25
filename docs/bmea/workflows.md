# BMEA Workflows

The BMEA module provides 7 core EA workflows that guide you through the complete TOGAF ADM cycle. Each workflow is a step-by-step process with clear inputs, activities, outputs, and success criteria.

---

## Workflow Overview

| # | Workflow ID | TOGAF Phase | Duration | Lines |
|---|-------------|-------------|----------|-------|
| 1 | ea-init | Preliminary | 2-3 weeks | 299 |
| 2 | ea-vision | Phase A | 2-4 weeks | 370 |
| 3 | capability-assessment | Current State | 2-4 weeks | 489 |
| 4 | business-architecture | Phase B | 3-6 weeks | 571 |
| 5 | target-architecture | Phases C-D | 5-8 weeks | 826 |
| 6 | gap-analysis | Gap Analysis | 3-5 weeks | 730 |
| 7 | ea-roadmap | Phase F | 5-7 weeks | 1,112 |

**Total**: 4,397 lines | **Duration**: 20-35 weeks

---

## Sequential Execution

Workflows must be executed in order:

```
ea-init → ea-vision → capability-assessment → business-architecture
  → target-architecture → gap-analysis → ea-roadmap
```

Each workflow builds on outputs from previous workflows.

---

## Workflow 1: EA Initialization (`*ea-init`)

**File**: `_bmad/modules/bmea/workflows/1-ea-initialization/ea-init.md`

### Purpose
Initialize the EA program with foundational documents and governance.

### Agent
`@enterprise-architect`

### Duration
2-3 weeks

### Steps
1. Define EA Scope
2. Identify Stakeholders
3. Establish Architecture Principles
4. Setup Governance Framework
5. Define EA Team Structure
6. Document EA Method
7. Create Architecture Repository Structure

### Key Outputs
- EA-Scope.md
- Stakeholder-Register.md
- Architecture-Principles.md (10+ principles)
- Governance-Framework.md (ARB structure)
- EA-Team-Structure.md
- EA-Method.md

### Success Criteria
- [ ] EA scope clearly defined
- [ ] All key stakeholders identified
- [ ] 10+ architecture principles documented
- [ ] Governance framework established
- [ ] EA team roles assigned

---

## Workflow 2: EA Vision (`*ea-vision`)

**File**: `_bmad/modules/bmea/workflows/1-ea-initialization/ea-vision.md`

### Purpose
Create compelling architecture vision aligned with business strategy.

### Agent
`@enterprise-architect`

### Duration
2-4 weeks

### Steps
1. Capture Business Drivers
2. Identify Stakeholder Concerns
3. Create Architecture Vision Statement
4. Define Solution Concept
5. Identify Architecture Constraints
6. Develop Architecture Work Plan

### Key Outputs
- Business-Drivers.md
- Stakeholder-Concerns.md
- Architecture-Vision-Statement.md
- Solution-Concept.md
- Architecture-Constraints.md
- Architecture-Work-Plan.md

### Success Criteria
- [ ] Business drivers documented
- [ ] Vision statement approved by stakeholders
- [ ] Solution concept clear
- [ ] Constraints identified
- [ ] Work plan baselined

---

## Workflow 3: Capability Assessment (`*capability-assessment`)

**File**: `_bmad/modules/bmea/workflows/2-strategic-analysis/capability-assessment.md`

### Purpose
Assess current business capability maturity and identify gaps.

### Agent
`@business-architect`

### Duration
2-4 weeks

### Steps
1. Identify Business Capabilities
2. Model Capability Map
3. Assess Current Maturity (L1-5)
4. Rate Strategic Importance
5. Create Capability Heat Map
6. Identify Capability Gaps
7. Prioritize Improvements

### Key Outputs
- Capability-Map.md (30-50 capabilities)
- Capability-Maturity-Assessment.md
- Capability-Heat-Map.drawio
- Capability-Gap-Analysis.md
- Capability-Improvement-Priorities.md

### Success Criteria
- [ ] Capability map complete (3 levels)
- [ ] Maturity assessed for all capabilities
- [ ] Heat map created
- [ ] Top 10-15 gaps identified
- [ ] Priorities validated by business

---

## Workflow 4: Business Architecture (`*business-architecture`)

**File**: `_bmad/modules/bmea/workflows/3-target-architecture/business-architecture.md`

### Purpose
Design target business architecture (operating model, value streams, processes).

### Agent
`@business-architect`

### Duration
3-6 weeks

### Steps
1. Define Target Operating Model
2. Design Value Streams
3. Model Business Processes
4. Define Organization Structure
5. Create Business Services Catalog
6. Model Business Objects
7. Document Business Architecture
8. Validate with Stakeholders

### Key Outputs
- Target-Operating-Model.md
- Value-Stream-Maps.drawio
- Business-Process-Models.drawio
- Organization-Model.md
- Business-Services-Catalog.md
- Business-Objects-Model.md
- Business-Architecture.md

### Success Criteria
- [ ] Target operating model defined
- [ ] 3-5 value streams mapped
- [ ] Key processes modeled
- [ ] Business services cataloged
- [ ] Architecture validated

---

## Workflow 5: Target Architecture (`*target-architecture`)

**File**: `_bmad/modules/bmea/workflows/3-target-architecture/target-architecture.md`

### Purpose
Design target technical architecture (data, application, technology).

### Agent
`@enterprise-architect`

### Duration
5-8 weeks

### Steps
1. Design Data Architecture
2. Design Application Architecture
3. Design Technology Architecture
4. Define Integration Architecture
5. Document Security Architecture
6. Establish Technology Standards
7. Create Architecture Models
8. Document Architecture Decisions (ADRs)
9. Validate Architecture

### Key Outputs
- Data-Architecture.md
- Application-Architecture.md
- Technology-Architecture.md
- Integration-Architecture.md
- Security-Architecture.md
- Technology-Standards.md
- Target-Architecture-Models.drawio
- ADR-XXX.md (10-15 ADRs)

### Success Criteria
- [ ] All architecture domains designed
- [ ] Technology standards defined
- [ ] 10+ ADRs documented
- [ ] Architecture compliant with principles
- [ ] ARB approval obtained

---

## Workflow 6: Gap Analysis (`*gap-analysis`)

**File**: `_bmad/modules/bmea/workflows/4-transformation/gap-analysis.md`

### Purpose
Identify and prioritize gaps between current and target state.

### Agent
`@enterprise-architect`

### Duration
3-5 weeks

### Steps
1. Document Current State Architecture
2. Compare Current vs Target
3. Identify Gaps
4. Categorize Gaps
5. Assess Gap Impact
6. Define Solution Building Blocks
7. Prioritize Gaps
8. Create Transformation Backlog

### Key Outputs
- Current-State-Architecture.md
- Gap-Analysis-Matrix.md
- Gap-Register.md (30-50 gaps)
- Gap-Categorization-Matrix.md
- Gap-Impact-Assessment.md
- Solution-Building-Blocks.md
- Gap-Prioritization.md
- Transformation-Backlog.md

### Success Criteria
- [ ] Current state documented
- [ ] All gaps identified
- [ ] Gaps categorized and prioritized
- [ ] Solution building blocks defined
- [ ] Transformation backlog created

---

## Workflow 7: EA Roadmap (`*ea-roadmap`)

**File**: `_bmad/modules/bmea/workflows/4-transformation/ea-roadmap.md`

### Purpose
Create transformation roadmap with work packages for BMAD implementation.

### Agent
`@enterprise-architect`

### Duration
5-7 weeks

### Steps
1. Define Transition Architectures
2. Create Work Packages
3. Sequence Work Packages
4. Estimate Resources and Budget
5. Plan Migration Timeline
6. Document Risks and Dependencies
7. Define Success Metrics
8. Establish Governance Checkpoints
9. Create Architecture Roadmap
10. Hand Off to BMAD

### Key Outputs
- Transition-Architecture-Definitions.md
- Work-Package-Definitions/ (WP-01.md, WP-02.md, ...)
- Work-Package-Sequence.md
- Migration-Timeline.drawio
- Resource-Plan.md
- Budget-Plan.md ($XX million)
- RAID-Log.md
- Success-Metrics.md
- Governance-Framework.md
- Architecture-Roadmap.md

### Success Criteria
- [ ] 3 transition architectures defined
- [ ] 10-20 work packages created
- [ ] Dependencies mapped
- [ ] Budget estimated
- [ ] Success metrics defined
- [ ] Roadmap approved

**Critical**: This workflow creates WP-XX files that become BMAD PRDs

---

## Workflow Execution Guide

### Prerequisites

Before starting any workflow:
1. Read workflow documentation
2. Load appropriate agent
3. Ensure previous workflows complete
4. Gather required inputs

### During Execution

1. **Follow steps sequentially** - Don't skip
2. **Document as you go** - Don't defer
3. **Validate outputs** - Check completeness
4. **Engage stakeholders** - Get feedback
5. **Note assumptions** - Document unknowns

### After Completion

1. **Review outputs** - Quality check
2. **Get approvals** - Stakeholder sign-off
3. **Archive artifacts** - Version control
4. **Proceed to next** - Continue journey

---

## Workflow Templates

Each workflow uses specific templates from `_bmad/modules/bmea/templates/ea-templates/`:

- **ea-init**: Architecture-Principles-template, Governance-Framework-template, Stakeholder-Register-template
- **ea-vision**: EA-Vision-template
- **capability-assessment**: Capability-Map-template
- **business-architecture**: Business-Architecture-template
- **target-architecture**: ADR-EA-template, Requirements-EA-template
- **gap-analysis**: (custom gap documents)
- **ea-roadmap**: Architecture-Roadmap-template, RAID-Log-template

---

## Next Steps

1. **Start with ea-init**: Initialize EA program
2. **Follow sequence**: Complete workflows in order
3. **Use agents**: Load appropriate agent for each workflow
4. **Leverage templates**: Templates auto-used by agents
5. **Hand off to BMAD**: Work packages become PRDs

[Back to BMEA Introduction](introduction.md) | [View Agents](agents.md) | [View Templates](templates.md)

---

**Last Updated**: January 25, 2026  
**Workflow Version**: BMEA 1.0
