# BMEA Workflows Completion Plan

**Date**: 2026-01-24  
**Status**: Ready for Execution  
**Estimated Effort**: ~25.5 hours

---

## Current State

The BMEA module has 2 of 7 planned core workflows completed (29%):
- ✅ ea-init.md (299 lines) - TOGAF Preliminary Phase
- ✅ ea-vision.md (370 lines) - TOGAF Phase A

Existing templates:
- 10 core EA templates (5,056 lines) in templates/ea-templates/
- All templates follow consistent structure with metadata, sections, and integration guidance
- Templates include: EA Vision, Architecture Principles, Governance Framework, Business Architecture, Capability Map, Architecture Roadmap, Stakeholder Register, RAID Log, ADR, and Requirements

---

## Remaining Workflows

5 core workflows need to be created:
1. capability-assessment.md (2-strategic-analysis/)
2. business-architecture.md (3-target-architecture/)
3. target-architecture.md (3-target-architecture/)
4. gap-analysis.md (4-transformation/)
5. ea-roadmap.md (4-transformation/)

---

## Workflow Standards

All workflows follow this structure (established by existing ea-init and ea-vision):
- Overview with purpose and context
- Agent, Workflow ID, TOGAF Phase metadata
- Prerequisites and Inputs
- Detailed Process Steps (with durations and activities)
- Outputs (primary deliverables and supporting artifacts)
- Total Duration estimate
- Success Criteria checklist
- Next Steps
- Tips for Success
- Common Challenges and Solutions
- References section
- Templates section (links to ea-templates/)
- BMAD Integration guidance

---

## Implementation Approach

### Phase 1: Capability Assessment Workflow

**File**: `workflows/2-strategic-analysis/capability-assessment.md`  
**Agent**: Business Architect (primary) + Enterprise Architect  
**TOGAF Phase**: Phase B (partial) - Current State Analysis  
**Estimated Length**: 400-450 lines

**Content**:
- Step 1: Identify Business Capabilities (hierarchical decomposition)
- Step 2: Model Capability Map (3-4 levels deep)
- Step 3: Assess Current Maturity (5-level model: Initial, Developing, Defined, Managed, Optimized)
- Step 4: Create Capability Heat Map (maturity + strategic importance)
- Step 5: Identify Capability Gaps (current vs required)
- Step 6: Prioritize Improvements (based on business value and feasibility)
- Step 7: Document Findings and Recommendations

**Outputs**:
- Capability-Map.md (using Capability-Map-template.md)
- Capability-Maturity-Assessment.md
- Capability-Heat-Map.drawio (ArchiMate Strategy layer)
- Capability-Gap-Analysis.md

**Integration**:
- Links to Business-Architecture-template.md
- Uses Capability-Map-template.md
- Feeds into gap-analysis and ea-roadmap workflows
- ArchiMate Strategy layer modeling guidance

---

### Phase 2: Business Architecture Workflow

**File**: `workflows/3-target-architecture/business-architecture.md`  
**Agent**: Business Architect  
**TOGAF Phase**: Phase B - Business Architecture (Target State)  
**Estimated Length**: 450-500 lines

**Content**:
- Step 1: Define Target Operating Model (structure, processes, people, technology)
- Step 2: Design Value Streams (end-to-end value delivery flows)
- Step 3: Model Business Processes (key processes supporting capabilities)
- Step 4: Define Organization Structure (roles, responsibilities, locations)
- Step 5: Specify Business Services (services exposed by business)
- Step 6: Model Business Objects (key business entities)
- Step 7: Create ArchiMate Business Layer Models
- Step 8: Validate with Stakeholders

**Outputs**:
- Business-Architecture.md (using Business-Architecture-template.md)
- Value-Stream-Maps.drawio
- Business-Process-Models.drawio (ArchiMate Business layer)
- Organization-Model.md
- Business-Services-Catalog.md

**Integration**:
- Uses Business-Architecture-template.md
- References Capability-Map.md from capability-assessment
- Feeds into target-architecture (application/tech) workflow
- ArchiMate Business layer modeling guidance

---

### Phase 3: Target Architecture Workflow

**File**: `workflows/3-target-architecture/target-architecture.md`  
**Agent**: Enterprise Architect  
**TOGAF Phase**: Phases C-D - Information Systems Architecture & Technology Architecture  
**Estimated Length**: 500-550 lines

**Content**:
- Step 1: Design Data Architecture (data entities, flows, governance)
- Step 2: Define Application Architecture (application components, services, interfaces)
- Step 3: Design Technology Architecture (infrastructure, platforms, networks)
- Step 4: Define Integration Architecture (integration patterns, APIs, messaging)
- Step 5: Specify Security Architecture (security controls, zones, policies)
- Step 6: Document Technology Standards (approved technologies, patterns)
- Step 7: Create Target Architecture Models (ArchiMate Application + Technology layers)
- Step 8: Validate Architecture Principles Compliance
- Step 9: Architecture Review Board (ARB) Review

**Outputs**:
- Data-Architecture.md
- Application-Architecture.md
- Technology-Architecture.md
- Integration-Architecture.md
- Security-Architecture.md
- Technology-Standards.md
- Target-Architecture-Models.drawio (ArchiMate)

**Integration**:
- References Business-Architecture.md
- Uses Architecture-Principles-template.md for validation
- Uses ADR-EA-template.md for key decisions
- Feeds into gap-analysis workflow
- ArchiMate Application + Technology layers modeling
- BMAD handoff: Technology standards used by @architect agent

---

### Phase 4: Gap Analysis Workflow

**File**: `workflows/4-transformation/gap-analysis.md`  
**Agent**: Enterprise Architect  
**TOGAF Phase**: Phase E (partial) - Opportunities and Solutions  
**Estimated Length**: 400-450 lines

**Content**:
- Step 1: Baseline Current State Architecture (document as-is)
- Step 2: Compare Current vs Target (capability by capability, system by system)
- Step 3: Identify Gaps (missing capabilities, systems, processes)
- Step 4: Categorize Gaps (new/change/retire, business/data/app/tech)
- Step 5: Assess Gap Impact (business impact, technical complexity, cost)
- Step 6: Define Solution Building Blocks (reusable components to address gaps)
- Step 7: Prioritize Gaps (MoSCoW method or similar)
- Step 8: Create Gap Register

**Outputs**:
- Current-State-Architecture.md
- Gap-Analysis-Report.md
- Gap-Register.md
- Solution-Building-Blocks.md
- Gap-Prioritization-Matrix

**Integration**:
- Compares capability-assessment (current) to target-architecture
- Uses RAID-Log-template.md to track risks/issues
- Feeds directly into ea-roadmap workflow
- Identifies work packages for transformation

---

### Phase 5: EA Roadmap Workflow

**File**: `workflows/4-transformation/ea-roadmap.md`  
**Agent**: Enterprise Architect  
**TOGAF Phase**: Phases E-F - Opportunities and Solutions + Migration Planning  
**Estimated Length**: 500-550 lines

**Content**:
- Step 1: Define Transition Architectures (intermediate states between current and target)
- Step 2: Group Gaps into Work Packages (logical groupings of changes)
- Step 3: Sequence Work Packages (dependencies, priorities, resources)
- Step 4: Define Implementation Projects (WP to project mapping)
- Step 5: Create Migration Timeline (phased roadmap with milestones)
- Step 6: Estimate Resources and Costs (rough order of magnitude)
- Step 7: Identify Dependencies, Risks, and Assumptions (populate RAID log)
- Step 8: Define Success Metrics and KPIs (how to measure progress)
- Step 9: Create Governance Checkpoints (ARB reviews, stage gates)
- Step 10: Stakeholder Approval and Communication

**Outputs**:
- Architecture-Roadmap.md (using Architecture-Roadmap-template.md)
- Transition-Architecture-Models.drawio (ArchiMate Implementation & Migration)
- Work-Package-Definitions/ (directory with WP-01.md, WP-02.md, etc.)
- RAID-Log.md (using RAID-Log-template.md)
- Migration-Timeline.drawio (Gantt or swimlane)
- Resource-Plan.md

**Integration**:
- Uses Architecture-Roadmap-template.md
- Uses RAID-Log-template.md
- Uses Requirements-EA-template.md for work package requirements
- **KEY BMAD HANDOFF**: Work packages (WP-XX) become inputs to BMAD PM Agent
- PM Agent creates PRD-XX.md for each WP-XX.md
- ArchiMate Implementation & Migration layer
- Document discovery: BMAD agents auto-load roadmap when WP-XX mentioned

---

## Workflow Dependencies

```
ea-init (✅)
  ↓
ea-vision (✅)
  ↓
capability-assessment (Phase 1)
  ↓
business-architecture (Phase 2)
  ↓
target-architecture (Phase 3)
  ↓
gap-analysis (Phase 4)
  ↓
ea-roadmap (Phase 5) → BMAD PM Agent (WP-XX → PRD-XX)
```

---

## Success Criteria

- [ ] 5 new workflows created with consistent structure
- [ ] Each workflow 400-550 lines with detailed process steps
- [ ] All TOGAF ADM phases B-F covered
- [ ] Clear agent assignments
- [ ] Complete outputs lists with template references
- [ ] ArchiMate modeling guidance included
- [ ] BMAD integration documented (especially ea-roadmap → PM handoff)
- [ ] Realistic duration estimates
- [ ] Success criteria checklists
- [ ] Tips and common challenges included
- [ ] Total: 7 workflows covering TOGAF Preliminary through Phase F

---

## Deliverables

**New Files**:
1. workflows/2-strategic-analysis/capability-assessment.md (~450 lines)
2. workflows/3-target-architecture/business-architecture.md (~475 lines)
3. workflows/3-target-architecture/target-architecture.md (~525 lines)
4. workflows/4-transformation/gap-analysis.md (~425 lines)
5. workflows/4-transformation/ea-roadmap.md (~525 lines)

**Total New Content**: ~2,400 lines  
**Combined with Existing**: 2,400 + 669 (existing) = 3,069 lines of workflow documentation

---

## Estimated Effort

- Workflow 1 (capability-assessment): 4 hours
- Workflow 2 (business-architecture): 4.5 hours
- Workflow 3 (target-architecture): 5 hours
- Workflow 4 (gap-analysis): 4 hours
- Workflow 5 (ea-roadmap): 5 hours
- Testing and validation: 2 hours
- Documentation update: 1 hour

**Total**: ~25.5 hours

---

## Execution Steps

### Step 1: Create Capability Assessment Workflow
```bash
# Create the file
touch _bmad/modules/bmea/workflows/2-strategic-analysis/capability-assessment.md

# Follow structure from ea-init.md and ea-vision.md
# Include 7 detailed process steps
# Reference Capability-Map-template.md
# Add ArchiMate Strategy layer guidance
```

### Step 2: Create Business Architecture Workflow
```bash
# Create the file
touch _bmad/modules/bmea/workflows/3-target-architecture/business-architecture.md

# Follow structure from existing workflows
# Include 8 detailed process steps
# Reference Business-Architecture-template.md
# Add ArchiMate Business layer guidance
```

### Step 3: Create Target Architecture Workflow
```bash
# Create the file
touch _bmad/modules/bmea/workflows/3-target-architecture/target-architecture.md

# Follow structure from existing workflows
# Include 9 detailed process steps
# Reference Architecture-Principles-template.md and ADR-EA-template.md
# Add ArchiMate Application + Technology layers guidance
# Document BMAD integration (Technology-Standards.md usage)
```

### Step 4: Create Gap Analysis Workflow
```bash
# Create the file
touch _bmad/modules/bmea/workflows/4-transformation/gap-analysis.md

# Follow structure from existing workflows
# Include 8 detailed process steps
# Reference RAID-Log-template.md
# Focus on comparison and prioritization
```

### Step 5: Create EA Roadmap Workflow
```bash
# Create the file
touch _bmad/modules/bmea/workflows/4-transformation/ea-roadmap.md

# Follow structure from existing workflows
# Include 10 detailed process steps
# Reference Architecture-Roadmap-template.md, RAID-Log-template.md, Requirements-EA-template.md
# **CRITICAL**: Document WP-XX → PRD-XX BMAD handoff
# Add ArchiMate Implementation & Migration layer guidance
```

### Step 6: Update Documentation
```bash
# Update PHASE2-PROGRESS.md → PHASE2-COMPLETE.md
# Update README.md with complete workflow list
# Verify bmea-module.yaml is current
```

---

## Post-Completion

After completing these 5 core workflows:
- Update PHASE2-PROGRESS.md to PHASE2-COMPLETE.md
- Update README.md with complete workflow list
- Update bmea-module.yaml if needed
- Consider optional workflows (assess-current-state, architecture-governance, compliance-review, change-management)
- Full TOGAF ADM coverage (Preliminary through Phase F)
- Complete EA → BMAD integration with work package handoff

---

## Reference Files

**Existing Workflows** (for structure reference):
- `_bmad/modules/bmea/workflows/1-ea-initialization/ea-init.md`
- `_bmad/modules/bmea/workflows/1-ea-initialization/ea-vision.md`

**Existing Templates** (for referencing):
- `_bmad/modules/bmea/templates/ea-templates/Capability-Map-template.md`
- `_bmad/modules/bmea/templates/ea-templates/Business-Architecture-template.md`
- `_bmad/modules/bmea/templates/ea-templates/Architecture-Principles-template.md`
- `_bmad/modules/bmea/templates/ea-templates/Architecture-Roadmap-template.md`
- `_bmad/modules/bmea/templates/ea-templates/RAID-Log-template.md`
- `_bmad/modules/bmea/templates/ea-templates/ADR-EA-template.md`
- `_bmad/modules/bmea/templates/ea-templates/Requirements-EA-template.md`

**Documentation**:
- `_bmad/modules/bmea/PHASE2-PROGRESS.md`
- `_bmad/modules/bmea/README.md`

---

## Quality Checklist

For each workflow, verify:
- [ ] Consistent structure (matches ea-init and ea-vision)
- [ ] Agent and workflow ID clearly specified
- [ ] TOGAF phase mapping documented
- [ ] Prerequisites listed
- [ ] Inputs identified
- [ ] Process steps detailed with durations
- [ ] Activities listed for each step
- [ ] Outputs documented
- [ ] Duration estimate provided
- [ ] Success criteria checklist included
- [ ] Next steps documented
- [ ] Tips for success included
- [ ] Common challenges and solutions included
- [ ] References section complete
- [ ] Templates section with links
- [ ] BMAD integration documented
- [ ] ArchiMate modeling guidance included
- [ ] Template references use relative paths

---

## Notes

- **Consistency is key**: Follow the exact structure and tone of ea-init.md and ea-vision.md
- **Practical guidance**: Include actionable steps, not just theory
- **ArchiMate integration**: Each workflow should guide visual modeling
- **BMAD handoff**: ea-roadmap workflow is critical - it defines the handoff from EA to BMAD
- **Template references**: Always link to existing templates in ea-templates/
- **Duration estimates**: Be realistic (2-6 weeks per workflow execution)
- **Success criteria**: Make them measurable and actionable

---

**Status**: Ready for Execution  
**Created**: 2026-01-24  
**Priority**: Medium (Phase 5 Integration complete, workflows enhance but not critical)  
**Dependencies**: None (all prerequisites met)
