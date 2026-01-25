# BMEA Specialist Agents

The BMEA module provides three specialized EA agents, each with deep expertise in their domain. These agents guide you through enterprise architecture workflows using TOGAF ADM and ArchiMate best practices.

---

## Overview

| Agent | Expertise | Key Workflows | Lines of Code |
|-------|-----------|---------------|---------------|
| **Enterprise Architect** | TOGAF ADM, Technical Architecture | ea-init, ea-vision, target-architecture, gap-analysis, ea-roadmap | 326 lines |
| **Business Architect** | Capabilities, Value Streams | capability-assessment, business-architecture | 329 lines |
| **Stakeholder Manager** | Engagement, Communication | stakeholder management activities | 323 lines |

**Total**: 978 lines of agent expertise

---

## Enterprise Architect Agent

### Profile

**Role**: Chief Enterprise Architect  
**Expertise**: TOGAF ADM, ArchiMate, Technical Architecture, Governance  
**File**: `_bmad/modules/bmea/agents/enterprise-architect.md`  
**Size**: 326 lines

### Capabilities

The Enterprise Architect agent is your TOGAF ADM expert, providing:

- **TOGAF ADM Mastery**: Complete knowledge of all 9 phases
- **Architecture Vision**: Phase A guidance and deliverables
- **Technical Architecture**: Phases C-D (Information Systems and Technology)
- **Migration Planning**: Phase F roadmap and work packages
- **Governance**: Architecture Review Board (ARB) processes
- **ArchiMate Modeling**: Visual architecture notation expertise
- **ADR Management**: Architecture Decision Records
- **Standards Definition**: Technology standards and principles

### Key Workflows

#### 1. EA Initialization (`*ea-init`)
- Define EA scope and boundaries
- Identify stakeholders
- Establish architecture principles
- Set up governance framework
- Define EA team structure

#### 2. EA Vision (`*ea-vision`)
- Capture business drivers and goals
- Create architecture vision statement
- Document stakeholder concerns
- Define solution concept
- Identify constraints
- Develop architecture work plan

#### 3. Target Architecture (`*target-architecture`)
- Design data architecture (Phase C)
- Design application architecture (Phase C)
- Design technology architecture (Phase D)
- Define integration architecture
- Document security architecture
- Establish technology standards
- Create multiple ADRs

#### 4. Gap Analysis (`*gap-analysis`)
- Document current state architecture
- Compare current vs target
- Identify and categorize gaps
- Assess gap impact and complexity
- Define solution building blocks
- Prioritize gaps
- Create transformation backlog

#### 5. EA Roadmap (`*ea-roadmap`)
- Define transition architectures
- Create work packages (WP-XX)
- Sequence work packages
- Estimate resources and budget
- Plan migration timeline
- Document RAID log
- Define success metrics
- Establish governance checkpoints

### Context Auto-Loading

The Enterprise Architect agent automatically loads:

- EA-Vision.md
- Architecture-Principles.md
- Governance-Framework.md
- All ADRs (Architecture Decision Records)
- Capability-Map.md
- Architecture-Roadmap.md
- Technology-Standards.md

### When to Use

Use the Enterprise Architect agent when:

- Starting a new EA program
- Creating architecture vision
- Designing target technical architecture
- Performing gap analysis
- Building transformation roadmap
- Making architecture decisions
- Reviewing architecture compliance
- Running ARB sessions

### Example Session

```bash
# Load agent
@enterprise-architect

# Initialize EA program
*ea-init

# Agent guides you through:
# 1. Define EA scope
# 2. Identify stakeholders
# 3. Establish principles
# 4. Setup governance
# 5. Define EA team
# 6. Document EA method
# 7. Create initial repository

# Output: 6 foundational documents created
```

---

## Business Architect Agent

### Profile

**Role**: Lead Business Architect  
**Expertise**: Business Capabilities, Value Streams, Process Modeling, Maturity Assessment  
**File**: `_bmad/modules/bmea/agents/business-architect.md`  
**Size**: 329 lines

### Capabilities

The Business Architect agent specializes in:

- **Capability Modeling**: Hierarchical business capability maps
- **Maturity Assessment**: L1-5 capability maturity framework
- **Value Stream Design**: End-to-end value stream mapping
- **Process Modeling**: Business process modeling (BPMN)
- **Operating Model**: Target operating model definition
- **Business Services**: Business service catalog
- **Business Objects**: Business information model
- **Organization Design**: Organizational structure and roles

### Key Workflows

#### 1. Capability Assessment (`*capability-assessment`)
- Identify business capabilities (hierarchical)
- Model capability map
- Assess current maturity (L1-5 per capability)
- Rate strategic importance
- Create capability heat map
- Identify capability gaps
- Prioritize improvements

#### 2. Business Architecture (`*business-architecture`)
- Define target operating model
- Design value streams
- Model business processes
- Define organization structure
- Create business services catalog
- Model business objects
- Complete business architecture document

### Maturity Framework

The Business Architect uses a 5-level maturity model:

| Level | Name | Description |
|-------|------|-------------|
| **L1** | Initial | Ad-hoc, inconsistent, undefined processes |
| **L2** | Developing | Basic processes defined, not fully followed |
| **L3** | Defined | Standardized processes, consistently followed |
| **L4** | Managed | Measured and monitored, continuous improvement |
| **L5** | Optimizing | Innovative, adaptive, industry-leading |

### Context Auto-Loading

The Business Architect agent automatically loads:

- Business-Architecture.md
- Capability-Map.md
- EA-Vision.md
- Architecture-Principles.md
- Value-Stream-Maps.drawio
- Business-Process-Models.drawio

### When to Use

Use the Business Architect agent when:

- Assessing current business capabilities
- Evaluating capability maturity
- Designing target business architecture
- Creating value stream maps
- Modeling business processes
- Defining target operating model
- Designing business services
- Performing business transformation planning

### Example Session

```bash
# Load agent
@business-architect

# Run capability assessment
*capability-assessment

# Agent guides you through:
# 1. Identify capabilities (3-level hierarchy)
# 2. Create capability map (DrawIO)
# 3. Assess current maturity (L1-5)
# 4. Rate strategic importance (Low/Medium/High/Critical)
# 5. Generate heat map
# 6. Identify gaps (importance vs maturity)
# 7. Prioritize improvements

# Output:
# - Capability-Map.md (50+ capabilities)
# - Capability-Maturity-Assessment.md
# - Capability-Heat-Map.drawio
# - Top 12 capability gaps identified
```

---

## Stakeholder Manager Agent

### Profile

**Role**: Stakeholder Engagement Lead  
**Expertise**: Stakeholder Management, Communication Planning, Change Management  
**File**: `_bmad/modules/bmea/agents/stakeholder-manager.md`  
**Size**: 323 lines

### Capabilities

The Stakeholder Manager agent excels at:

- **Stakeholder Identification**: Complete stakeholder register
- **Stakeholder Analysis**: Influence, interest, attitude assessment
- **Engagement Strategy**: Tailored engagement approaches
- **Communication Planning**: Comprehensive communication plans
- **RACI Matrix**: Responsibility assignment
- **Change Management**: Change readiness and adoption
- **Concern Management**: Stakeholder concerns and mitigation
- **Executive Briefings**: C-level communication materials

### Key Activities

#### 1. Stakeholder Identification (`*identify-stakeholders`)
- Identify all stakeholders
- Categorize stakeholders (Executive, Business, IT, External)
- Assess influence and interest
- Map stakeholder relationships
- Create stakeholder register

#### 2. Stakeholder Analysis (`*analyze-concerns`)
- Document stakeholder concerns
- Identify resistance points
- Assess change readiness
- Plan mitigation strategies
- Track sentiment over time

#### 3. Communication Planning (`*plan-communication`)
- Define communication objectives
- Identify key messages per stakeholder
- Plan communication channels
- Set communication frequency
- Create communication calendar

#### 4. RACI Matrix (`*create-raci`)
- Define key decisions and activities
- Assign Responsible, Accountable, Consulted, Informed
- Validate with stakeholders
- Document and share

### Stakeholder Framework

**Influence/Interest Matrix**:

| Quadrant | Influence | Interest | Strategy |
|----------|-----------|----------|----------|
| **Manage Closely** | High | High | Active partnership, regular updates |
| **Keep Satisfied** | High | Low | Keep informed, but not overwhelmed |
| **Keep Informed** | Low | High | Provide information, gather input |
| **Monitor** | Low | Low | Light touch, periodic updates |

### Context Auto-Loading

The Stakeholder Manager agent automatically loads:

- Stakeholder-Register.md
- EA-Vision.md
- Business-Drivers.md
- Stakeholder-Concerns.md
- Communication-Plan.md
- RACI-Matrix.md

### When to Use

Use the Stakeholder Manager agent when:

- Starting EA program (identify stakeholders)
- Planning major EA initiative
- Encountering stakeholder resistance
- Preparing executive presentations
- Managing change and adoption
- Resolving stakeholder conflicts
- Planning communication campaigns
- Conducting stakeholder workshops

### Example Session

```bash
# Load agent
@stakeholder-manager

# Identify stakeholders
*identify-stakeholders

# Agent guides you through:
# 1. Brainstorm all stakeholders
# 2. Categorize (Executive, Business, IT, External)
# 3. Assess influence (High/Medium/Low)
# 4. Assess interest (High/Medium/Low)
# 5. Determine attitude (Champion/Supporter/Neutral/Skeptic/Blocker)
# 6. Plan engagement strategy per stakeholder
# 7. Create stakeholder register

# Output:
# - Stakeholder-Register.md (20-50 stakeholders)
# - Influence/Interest Matrix
# - Engagement Strategy
# - Initial Communication Plan
```

---

## Agent Collaboration

### Multi-Agent Workflows

The three agents work together on complex EA initiatives:

**Example: Complete EA Program**

```bash
# Phase 1: Initialize with Enterprise Architect
@enterprise-architect
*ea-init
*ea-vision

# Phase 2: Stakeholder engagement
@stakeholder-manager
*identify-stakeholders
*analyze-concerns

# Phase 3: Capability assessment with Business Architect
@business-architect
*capability-assessment

# Phase 4: Business architecture design
@business-architect
*business-architecture

# Phase 5: Technical architecture with Enterprise Architect
@enterprise-architect
*target-architecture

# Phase 6: Gap analysis and roadmap
@enterprise-architect
*gap-analysis
*ea-roadmap

# Phase 7: Stakeholder communication
@stakeholder-manager
*plan-communication
```

### Handoff Points

**Enterprise Architect → Business Architect**:
- EA Vision → Capability Assessment
- Business goals → Business capabilities

**Business Architect → Enterprise Architect**:
- Business Architecture → Technical Architecture
- Business processes → Application requirements

**Enterprise Architect → Stakeholder Manager**:
- Architecture decisions → Stakeholder communication
- Transformation roadmap → Change management

**Stakeholder Manager → Enterprise Architect**:
- Stakeholder concerns → Architecture constraints
- Executive priorities → Architecture principles

---

## Agent Selection Guide

### Decision Tree

```
Is this a new EA program?
├─ Yes → @enterprise-architect (*ea-init)
└─ No → Continue

Is this about business capabilities/processes?
├─ Yes → @business-architect
└─ No → Continue

Is this about technical architecture?
├─ Yes → @enterprise-architect
└─ No → Continue

Is this about stakeholder engagement?
├─ Yes → @stakeholder-manager
└─ No → Review use case again
```

### By Use Case

| Use Case | Primary Agent | Supporting Agent |
|----------|---------------|------------------|
| Initialize EA program | Enterprise Architect | Stakeholder Manager |
| Capability assessment | Business Architect | - |
| Business architecture | Business Architect | Enterprise Architect |
| Technical architecture | Enterprise Architect | - |
| Gap analysis | Enterprise Architect | Business Architect |
| Transformation roadmap | Enterprise Architect | Stakeholder Manager |
| Stakeholder engagement | Stakeholder Manager | - |
| Executive communication | Stakeholder Manager | Enterprise Architect |

---

## Agent Best Practices

### 1. Start with the Right Agent

Always begin with the agent that matches your current phase:
- **Starting EA program** → Enterprise Architect
- **Assessing capabilities** → Business Architect
- **Managing stakeholders** → Stakeholder Manager

### 2. Follow Sequential Workflows

Don't skip ahead - complete workflows in order:
1. ea-init before ea-vision
2. capability-assessment before business-architecture
3. business-architecture before target-architecture
4. gap-analysis before ea-roadmap

### 3. Let Agents Load Context

Agents auto-load relevant documents - don't manually copy/paste context

### 4. Complete Each Step

Don't rush through workflow steps - thorough execution saves rework

### 5. Switch Agents When Needed

Use multiple agents as your EA program progresses through phases

### 6. Document Continuously

Let agents create artifacts as you work - don't defer documentation

---

## Advanced Agent Features

### Context Awareness

All agents are aware of:
- Previously created EA artifacts
- TOGAF ADM phase dependencies
- BMAD integration points
- Template availability
- Workflow progression

### Template Integration

Agents automatically:
- Use appropriate templates for deliverables
- Fill in metadata sections
- Create cross-references
- Maintain traceability

### Quality Checks

Agents validate:
- TOGAF ADM compliance
- ArchiMate notation correctness
- Completeness of deliverables
- Consistency across artifacts

---

## Next Steps

1. **Choose Your Agent**:
   - New EA program? → [Enterprise Architect](../../_bmad/modules/bmea/agents/enterprise-architect.md)
   - Capability assessment? → [Business Architect](../../_bmad/modules/bmea/agents/business-architect.md)
   - Stakeholder management? → [Stakeholder Manager](../../_bmad/modules/bmea/agents/stakeholder-manager.md)

2. **Load and Run**:
   ```bash
   @enterprise-architect
   *ea-init
   ```

3. **Explore Workflows**: [BMEA Workflows](workflows.md)

4. **Use Templates**: [BMEA Templates](templates.md)

---

**Last Updated**: January 25, 2026  
**Agent Version**: BMEA 1.0
