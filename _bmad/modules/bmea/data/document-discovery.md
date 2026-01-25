# BMEA Document Discovery Configuration

**Purpose**: Extend BMAD's Document Discovery Protocol to include EA artifacts  
**Version**: 1.0  
**Date**: 2026-01-24

---

## Overview

This configuration enables BMAD agents to automatically discover and load Enterprise Architecture documents, ensuring that development activities are informed by strategic EA context.

---

## Document Discovery Patterns

### EA Document Patterns

```yaml
input_file_patterns:
  # Enterprise Architecture Documents
  ea_vision:
    - docs/ea/EA-Vision.md
    - docs/enterprise/EA-Vision.md
    - EA-Vision.md
  
  ea_principles:
    - docs/ea/Architecture-Principles.md
    - docs/enterprise/Architecture-Principles.md
    - Architecture-Principles.md
  
  business_architecture:
    - docs/ea/Business-Architecture.md
    - docs/enterprise/Business-Architecture.md
    - Business-Architecture.md
  
  capability_map:
    - docs/ea/Capability-Map.md
    - docs/enterprise/Capability-Map.md
    - Capability-Map.md
  
  architecture_roadmap:
    - docs/ea/Architecture-Roadmap.md
    - docs/enterprise/Architecture-Roadmap.md
    - docs/roadmap/Architecture-Roadmap.md
    - Architecture-Roadmap.md
  
  governance_framework:
    - docs/ea/Governance-Framework.md
    - docs/enterprise/Governance-Framework.md
    - Governance-Framework.md
  
  stakeholder_register:
    - docs/ea/Stakeholder-Register.md
    - docs/enterprise/Stakeholder-Register.md
    - Stakeholder-Register.md
  
  raid_log:
    - docs/ea/RAID-Log.md
    - docs/enterprise/RAID-Log.md
    - docs/risks/RAID-Log.md
    - RAID-Log.md
  
  # Architecture Decision Records
  adr_ea:
    - docs/decisions/ADR-*.md
    - docs/adr/ADR-*.md
    - decisions/ADR-*.md
    - adr/ADR-*.md
  
  # Requirements Documents
  requirements:
    - docs/requirements/Requirements-*.md
    - docs/ea/Requirements-*.md
    - requirements/Requirements-*.md
    - Requirements-*.md
```

### ArchiMate Model Patterns

```yaml
  # ArchiMate Models (DrawIO format)
  archimate_models:
    - models/*.drawio
    - docs/models/*.drawio
    - archimate/*.drawio
    - docs/archimate/*.drawio
  
  # ArchiMate Models (XML format)
  archimate_xml:
    - models/*.archimate
    - docs/models/*.archimate
    - archimate/*.archimate
    - docs/archimate/*.archimate
  
  # Specific ArchiMate Views
  capability_models:
    - models/*capability*.drawio
    - models/*capabilities*.drawio
  
  value_stream_models:
    - models/*value-stream*.drawio
    - models/*valuestream*.drawio
  
  process_models:
    - models/*process*.drawio
    - models/*processes*.drawio
  
  application_models:
    - models/*application*.drawio
    - models/*app-landscape*.drawio
  
  technology_models:
    - models/*technology*.drawio
    - models/*infrastructure*.drawio
```

### TOGAF Templates and References

```yaml
  # TOGAF Templates
  togaf_templates:
    - templates/opengroup-*.drawio
    - templates/opengroup-*.xlsx
    - templates/opengroup-*.pptx
    - templates/opengroup-*.md
  
  # Reference Documentation
  ea_guides:
    - docs/ARCHIMATE-*.md
    - docs/OPENGROUP-*.md
    - docs/TOGAF-*.md
    - docs/*-GUIDE.md
```

---

## Agent-Specific Discovery Rules

### Enterprise Architect Agent

**Auto-Load Documents**:
- EA Vision (if exists)
- Architecture Principles (if exists)
- Governance Framework (if exists)
- All ADRs in scope
- Capability Map (if exists)
- Architecture Roadmap (if exists)

**Purpose**: Provide full EA context for architectural decisions

### Business Architect Agent

**Auto-Load Documents**:
- Business Architecture (if exists)
- Capability Map (required)
- EA Vision (for strategic alignment)
- Architecture Principles (relevant subset)

**Purpose**: Ensure business architecture aligns with EA

### Stakeholder Manager Agent

**Auto-Load Documents**:
- Stakeholder Register (if exists)
- EA Vision (for stakeholder concerns)
- RAID Log (for stakeholder-related risks)

**Purpose**: Maintain stakeholder engagement context

### BMAD PM Agent (with EA Context)

**Auto-Load Documents**:
- Architecture Roadmap (for work packages)
- Capability Map (for capability context)
- RAID Log (for risks and dependencies)
- Relevant ADRs (for technical context)

**Purpose**: Ensure PRDs align with EA roadmap and constraints

**Handoff Trigger**: When work package ID (WP-XX) is referenced

### BMAD Architect Agent (with EA Context)

**Auto-Load Documents**:
- Architecture Principles (required if exists)
- Relevant ADRs (in technical domain)
- Target Architecture (relevant domains: Data/Application/Technology)
- Governance Framework (for compliance requirements)

**Purpose**: Ensure solution architecture complies with EA

**Context Loading**:
```yaml
when:
  - Creating new Architecture Document
  - Making architectural decisions
  - Reviewing technical designs
load:
  - Architecture Principles (filter: relevant to domain)
  - ADRs (filter: relevant to technology stack)
  - NFRs from Requirements (filter: relevant to component)
```

### BMAD Analyst Agent (with EA Context)

**Auto-Load Documents**:
- Business Architecture (if exists)
- Capability Map (for capability understanding)
- Requirements document (if exists)
- Relevant Use Cases

**Purpose**: Ensure user stories trace to business capabilities

**Context Loading**:
```yaml
when:
  - Writing user stories
  - Defining acceptance criteria
load:
  - Capability definitions (filter: related to feature)
  - Business processes (filter: affected by story)
  - Use cases (filter: relevant to epic)
```

### BMAD Developer Agent (with EA Context)

**Auto-Load Documents**:
- Architecture Principles (filtered: technology standards)
- ADRs (filtered: relevant to component being developed)
- NFRs (filtered: relevant to feature)

**Purpose**: Ensure code complies with EA standards

**Context Loading**:
```yaml
when:
  - Starting new feature development
  - Making technical choices
load:
  - Technology standards (from Architecture Principles)
  - Relevant ADRs (filter: tech stack, patterns)
  - NFRs (filter: performance, security for feature)
```

---

## Discovery Priority and Fallbacks

### Search Order

1. **Project Root**: Check `<project-root>/docs/ea/`
2. **Docs Folder**: Check `<project-root>/docs/`
3. **Root Level**: Check `<project-root>/`
4. **Module Templates**: Fall back to BMEA module templates

### File Precedence

If multiple files match a pattern:
1. Use most recently modified
2. If tie, use file in `docs/ea/` over `docs/`
3. If tie, use file closest to project root

---

## Context Loading Rules

### Mandatory Context

**Always Load** (if files exist):
- Architecture Principles
- Governance Framework (compliance section)

### Conditional Context

**Load if Referenced**:
- Specific ADR when ADR-XXX mentioned
- Specific capability when capability ID mentioned
- Specific work package when WP-XX mentioned

### Filtered Context

**Load Relevant Sections Only**:

**Example: Developer Agent loading Architecture Principles**
- Load: Technology Principles, Security Principles
- Skip: Business Principles, Data Principles (unless data-focused work)

**Example: Analyst Agent loading Capability Map**
- Load: Capability definitions for related domain
- Skip: Maturity assessments, technical details

---

## Discovery Metadata

### Document Metadata Extraction

When EA documents are discovered, extract:

```yaml
document_metadata:
  type: [EA-Vision | Architecture-Principles | Business-Architecture | etc.]
  version: [from document control section]
  status: [Draft | In Review | Approved]
  last_updated: [date]
  owner: [document owner]
  phase: [TOGAF phase if applicable]
  
  # EA-specific metadata
  business_goals: [list of goals from document]
  capabilities: [list of capability IDs]
  architecture_domains: [Business | Data | Application | Technology]
  work_packages: [list of WP IDs if roadmap]
  
  # Relationships
  supersedes: [previous version or document]
  references: [list of related documents]
  adrs: [list of ADR IDs]
```

### Using Metadata for Smart Loading

**Example**: When PM Agent creates PRD for "Customer Data Platform"
1. Search for work packages containing "customer data"
2. Load Architecture Roadmap
3. Find WP-01: Customer Data Platform
4. Auto-load related ADRs (ADR-042, ADR-045 mentioned in WP-01)
5. Auto-load Capability Map (capabilities 2.1, 8.3 mentioned)
6. Load Requirements document (if exists for WP-01)

---

## Integration with BMAD Workflow

### Discovery Trigger Points

**1. Agent Initialization**
```
User: @enterprise-architect help me create EA vision
↓
Agent loads:
  - EA Vision template (from BMEA module)
  - Existing EA documents (if any)
  - Architecture Principles (if exists)
  - Stakeholder Register (if exists)
```

**2. Document References**
```
User: Follow ADR-042 for authentication
↓
Agent loads:
  - ADR-042 (specific decision)
  - Related ADRs (if ADR-042 references others)
  - Architecture Principles (security principles)
```

**3. Capability Mentions**
```
User: Improve capability 2.1 (Customer Information Management)
↓
Agent loads:
  - Capability Map (filtered to capability 2.1)
  - Business Architecture (customer domain)
  - Related requirements (FR/NFR for capability 2.1)
```

**4. Work Package Handoff**
```
EA Agent creates: Architecture Roadmap with WP-01
User: @pm create PRD for WP-01
↓
PM Agent loads:
  - Architecture Roadmap (WP-01 section)
  - Capability Map (capabilities for WP-01)
  - RAID Log (risks/dependencies for WP-01)
  - Related ADRs
```

### Discovery in Multi-Agent Sessions

**Scenario**: Enterprise Digital Transformation

```markdown
Session Start
↓
@enterprise-architect initialize EA program
  Discovers: None (new program)
  Loads: BMEA templates
  Creates: EA-Vision.md, Architecture-Principles.md
↓
@business-architect assess current capabilities  
  Discovers: EA-Vision.md, Architecture-Principles.md
  Loads: Both documents for context
  Creates: Capability-Map.md, Business-Architecture.md
↓
@enterprise-architect create target architecture
  Discovers: All previous EA docs
  Loads: EA-Vision, Principles, Capability-Map, Business-Arch
  Creates: Target-Architecture.md (Data/App/Tech)
↓
@enterprise-architect build roadmap
  Discovers: All EA docs including target
  Loads: Complete EA context
  Creates: Architecture-Roadmap.md
↓
@pm create PRD for WP-01
  Discovers: Architecture-Roadmap.md (auto-loads WP-01)
  Discovers: Capability-Map.md (auto-loads capabilities 2.1, 8.3)
  Discovers: RAID-Log.md (auto-loads dependencies D-001, D-002)
  Loads: EA context for WP-01
  Creates: PRD-001-Customer-Data-Platform.md
↓
@architect design CDP solution
  Discovers: PRD-001, Architecture-Principles, ADRs
  Loads: EA constraints and standards
  Creates: Architecture-Doc-CDP.md (compliant with EA)
```

---

## File Structure Recommendations

### Recommended Project Structure

```
project-root/
├── docs/
│   ├── ea/                          # EA documents (primary location)
│   │   ├── EA-Vision.md
│   │   ├── Architecture-Principles.md
│   │   ├── Business-Architecture.md
│   │   ├── Capability-Map.md
│   │   ├── Architecture-Roadmap.md
│   │   ├── Governance-Framework.md
│   │   ├── Stakeholder-Register.md
│   │   └── RAID-Log.md
│   │
│   ├── decisions/                   # Architecture Decision Records
│   │   ├── ADR-001-*.md
│   │   ├── ADR-002-*.md
│   │   └── ...
│   │
│   ├── requirements/                # Requirements documents
│   │   ├── Requirements-WP01.md
│   │   ├── Requirements-WP02.md
│   │   └── ...
│   │
│   ├── architecture/                # BMAD architecture docs
│   │   ├── Architecture-CDP.md     # Solution architecture
│   │   └── ...
│   │
│   └── guides/                      # Reference documentation
│       ├── ARCHIMATE-DRAWIO-LAYERS-GUIDE.md
│       └── TOGAF-ADM-GUIDE.md
│
├── models/                          # ArchiMate models
│   ├── capability-map.drawio
│   ├── value-streams.drawio
│   ├── business-processes.drawio
│   ├── application-landscape.drawio
│   ├── technology-architecture.drawio
│   └── current-state.drawio
│
├── templates/                       # Template files
│   └── [TOGAF and ArchiMate templates]
│
└── _bmad/                          # BMAD configuration
    └── modules/
        └── bmea/                   # BMEA module
            └── [agents, workflows, templates]
```

---

## Configuration File

### `.bmad/discovery.yaml`

```yaml
# BMAD Document Discovery Configuration
# Extended for BMEA Module

version: "1.0"

# Document patterns
patterns:
  # EA Documents
  ea_vision:
    paths:
      - "docs/ea/EA-Vision.md"
      - "EA-Vision.md"
    priority: high
    agents: [enterprise-architect, business-architect, pm]
  
  architecture_principles:
    paths:
      - "docs/ea/Architecture-Principles.md"
      - "Architecture-Principles.md"
    priority: critical  # Always load if exists
    agents: [enterprise-architect, architect, developer]
  
  capability_map:
    paths:
      - "docs/ea/Capability-Map.md"
      - "Capability-Map.md"
    priority: high
    agents: [business-architect, enterprise-architect, analyst, pm]
  
  # ArchiMate Models
  archimate_models:
    paths:
      - "models/*.drawio"
      - "docs/models/*.drawio"
    priority: medium
    agents: [enterprise-architect, business-architect, architect]

# Agent-specific rules
agents:
  enterprise-architect:
    auto_load:
      - ea_vision
      - architecture_principles
      - capability_map
      - governance_framework
      - architecture_roadmap
      - all_adrs
    
  business-architect:
    auto_load:
      - business_architecture
      - capability_map
      - ea_vision
      - architecture_principles
    
  pm:
    auto_load_when:
      - pattern: "WP-\\d+"  # Work package reference
        load: [architecture_roadmap, capability_map, raid_log]
  
  architect:
    auto_load:
      - architecture_principles
      - governance_framework
    auto_load_when:
      - pattern: "ADR-\\d+"  # ADR reference
        load: [specific_adr, related_adrs]
  
  analyst:
    auto_load_when:
      - pattern: "capability [\\d.]+"  # Capability reference
        load: [capability_map, business_architecture]

# Discovery behavior
discovery:
  search_depth: 3  # Max subdirectories to search
  cache_ttl: 300   # Cache discovery results for 5 min
  watch_changes: true  # Re-discover if files change
  
# Metadata extraction
metadata:
  extract_from_documents: true
  index_content: true  # Enable content search
  track_relationships: true  # Build document graph
```

---

## Usage Examples

### Example 1: PM Agent Creating PRD

```bash
# User mentions work package
@pm create PRD for WP-01 Customer Data Platform

# Discovery process:
1. Search for "WP-01" → finds Architecture-Roadmap.md
2. Load WP-01 section from roadmap
3. Extract capabilities: 2.1, 8.3
4. Load Capability-Map.md (sections 2.1, 8.3)
5. Extract dependencies: D-001, D-002  
6. Load RAID-Log.md (dependencies D-001, D-002)
7. Extract ADR references: ADR-042, ADR-045
8. Load ADR-042.md and ADR-045.md

# PM Agent now has:
- Work package definition and scope
- Capability context and maturity targets
- Dependencies and risks
- Architecture decisions as constraints
```

### Example 2: Architect Agent Reviewing Design

```bash
# User asks for design review
@architect review my CDP architecture against EA standards

# Discovery process:
1. Load Architecture-Principles.md (required)
2. Search for ADRs mentioning "CDP" or "data platform"
3. Load ADR-042 (SSO decision), ADR-045 (OAuth)
4. Load Governance-Framework.md (compliance requirements)
5. Load Requirements-WP01.md (NFRs for CDP)

# Architect Agent reviews against:
- Architecture principles (data, security, integration)
- Existing ADRs (consistency check)
- Governance requirements (ARB compliance)
- NFRs (performance, security targets)
```

### Example 3: Developer Starting New Feature

```bash
# Developer begins work on authentication
@developer implement SSO authentication per ADR-042

# Discovery process:
1. Load ADR-042.md (SSO decision)
2. Extract principle references → load Architecture-Principles.md (security section)
3. Load Requirements-WP01.md (FR-001, NFR-002 for auth)
4. Load related ADRs (ADR-045 OAuth implementation)

# Developer Agent provides:
- Implementation guidance from ADR-042
- Security standards from principles
- Acceptance criteria from requirements
- Technical patterns from related ADRs
```

---

## Benefits of Document Discovery

### For Users
- **Automatic Context**: No manual document loading
- **Consistency**: All agents work from same EA baseline
- **Traceability**: Clear links from code back to business goals
- **Compliance**: EA standards automatically enforced

### For EA Program
- **Governance**: EA context embedded in development
- **Alignment**: Development decisions reference EA artifacts
- **Visibility**: EA documents actively used, not shelves
- **Maintenance**: Document usage tracked, identifies stale docs

### For Development Team
- **Clarity**: Understand business context of work
- **Constraints Known**: Technical standards clear upfront
- **Reduced Rework**: Compliance issues caught early
- **Faster Onboarding**: New team members get context automatically

---

**Version**: 1.0  
**Last Updated**: 2026-01-24  
**Maintained By**: BMEA Module Team
