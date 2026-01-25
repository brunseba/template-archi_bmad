# BMEA-BMAD Integration Guide

**Purpose**: Complete integration framework for EA → BMAD workflow  
**Version**: 1.0  
**Date**: 2026-01-24

---

## 1. Complete Traceability Chain

### 1.1 End-to-End Traceability

**Strategic Goal → Implemented Code**

```
[Business Goal]
  ↓ (defined in EA Vision)
[Business Capability]
  ↓ (identified in Capability Map - with maturity gap)
[Business Process / Value Stream]
  ↓ (modeled in Business Architecture)
[Work Package]
  ↓ (defined in Architecture Roadmap)
[Requirements (FR/NFR/UC)]
  ↓ (documented in Requirements doc)
[PRD]  ← **EA → BMAD HANDOFF**
  ↓ (created by BMAD PM Agent)
[Epic]
  ↓ (created by BMAD SM Agent)
[User Story]
  ↓ (created by BMAD Analyst Agent)
[Architecture Doc]
  ↓ (created by BMAD Architect Agent, constrained by EA)
[Implementation]
  ↓ (created by BMAD Developer Agent, guided by ADRs)
[Test]
  ↓ (created by BMAD QA Agent, validated against requirements)
[Production Code]
  ↓ (deployed and monitored)
[Business Value Realized]
  ↑ (traced back to original business goal)
```

### 1.2 Bi-Directional Traceability

**Forward Traceability** (Strategy → Implementation):
```
Business Goal: "Improve customer satisfaction 15%"
  → Capability: 2.1 Customer Information Management (L2 → L4)
    → Process: P1.2 Customer Profile Review (reduce from 10 min to 30 sec)
      → Work Package: WP-01 Customer Data Platform
        → Requirements: FR-002 (Customer Data Integration), NFR-001 (< 2 sec response)
          → PRD-001: Customer Data Platform
            → Epic-001: Unified Customer View
              → Story-001: As sales rep, view 360° customer profile
                → Architecture-Doc: CDP Solution Architecture
                  → ADR-042: Selected Kafka for integration
                    → Code: CustomerProfileService.java
                      → Test: CustomerProfileServiceTest.java
                        → Production: CDP v1.0 deployed
                          → Metric: Customer satisfaction increased 18%
```

**Backward Traceability** (Implementation → Strategy):
```
Developer working on: CustomerProfileService.java
  ← Story-001: User story with acceptance criteria
    ← Epic-001: Unified Customer View (business context)
      ← PRD-001: Customer Data Platform (complete requirements)
        ← Requirements: FR-002, NFR-001 (specific requirements)
          ← Work Package: WP-01 (strategic initiative)
            ← Process: P1.2 Customer Profile Review (business process)
              ← Capability: 2.1 Customer Info Mgmt (capability being improved)
                ← Business Goal: Improve customer satisfaction (why we're doing this)
```

### 1.3 Traceability Matrix

**Example: Customer Data Platform Initiative**

| Business Goal | Capability | Process | Work Package | Requirements | PRD | Epic | Story | Code | Status |
|---------------|------------|---------|--------------|--------------|-----|------|-------|------|--------|
| Improve CX 15% | 2.1 Customer Info Mgmt | P1.2 Profile Review | WP-01 CDP | FR-002, NFR-001, UC-002 | PRD-001 | Epic-001 | Story-001-010 | CustomerProfileService | Complete |
| Improve CX 15% | 2.1 Customer Info Mgmt | P1.3 Customer Update | WP-01 CDP | FR-003, NFR-002 | PRD-001 | Epic-002 | Story-011-015 | CustomerUpdateService | In Progress |
| Reduce Sales Cycle 20% | 2.2 Sales Automation | P2.1 Opportunity Mgmt | WP-05 CRM | FR-010-015 | PRD-005 | Epic-020 | Story-100-120 | OpportunityEngine | Planned |

### 1.4 Architecture Decision Traceability

**ADR → Implementation Chain**:

```
Business Goal: Increase security posture
  → Architecture Principle: Security by Design
    → Requirement: NFR-002 (Data encryption AES-256)
      → ADR-042: Selected Azure AD for SSO
        → Implementation Constraint in Architecture Doc
          → Code: AuthenticationService uses Azure AD SDK
            → Test: Security tests validate encryption
              → Governance: ARB compliance verified
```

### 1.5 Traceability Tools and Artifacts

**EA Artifacts with Traceability**:
- EA Vision: Business goals (source of truth)
- Capability Map: Capabilities with IDs (e.g., 2.1, 2.2)
- Business Architecture: Processes with IDs (e.g., P1.2, P2.1)
- Architecture Roadmap: Work packages with IDs (e.g., WP-01)
- Requirements: Requirements with IDs (e.g., FR-002, NFR-001)
- ADR: Decisions with IDs (e.g., ADR-042)

**BMAD Artifacts with Traceability**:
- PRD: References work package (WP-01)
- Epic: References PRD and requirements
- User Story: References epic and capability
- Architecture Doc: References ADRs and principles
- Code: Comments reference stories and ADRs
- Tests: Reference requirements and acceptance criteria

**Traceability in Action**:

```markdown
# In Architecture-Roadmap.md
## Work Package WP-01: Customer Data Platform
**Business Goal**: Improve customer satisfaction 15%
**Capabilities**: 2.1 Customer Information Management
**Requirements**: See Requirements-WP01.md

# In Requirements-WP01.md
## FR-002: Customer Data Integration
**Capability**: 2.1 Customer Information Management
**Process**: P1.2 Customer Profile Review
**Work Package**: WP-01

# In PRD-001-CDP.md  (BMAD PM Agent)
**Work Package**: WP-01
**Requirements**: FR-002, FR-003, NFR-001, NFR-002, UC-002
**Business Capability**: 2.1 Customer Information Management

# In Epic-001-Unified-Customer-View.md (BMAD SM Agent)
**PRD**: PRD-001
**Requirements**: FR-002, UC-002
**Capability**: 2.1 (L2 → L4)

# In Story-001-View-Customer-Profile.ts (Developer)
/**
 * User Story: As sales rep, I want to view 360° customer profile
 * Epic: Epic-001
 * Capability: 2.1 Customer Information Management
 * Requirements: FR-002, NFR-001 (< 2 sec response)
 * ADR: ADR-042 (use Azure AD for auth)
 */
```

---

## 2. Visual Modeling with ArchiMate

### 2.1 ArchiMate Overview

**ArchiMate Layers**:
- **Strategy Layer**: Goals, capabilities, value streams
- **Business Layer**: Processes, actors, services, business objects
- **Application Layer**: Applications, services, interfaces
- **Technology Layer**: Infrastructure, platforms, networks
- **Implementation & Migration Layer**: Work packages, deliverables

### 2.2 Using DrawIO for ArchiMate

**Setup DrawIO with ArchiMate**:

1. **Use BMEA Templates**:
   - `templates/archimate/archimate-customer-template-v2.drawio`
   - Pre-configured with ArchiMate 3.2 stencils
   - Color-coded by layer

2. **ArchiMate Stencils Available**:
   - Strategy elements (yellow): Goal, Capability, Course of Action, Resource
   - Business elements (light yellow): Business Actor, Business Role, Business Process, Business Service, Business Object
   - Application elements (light blue): Application Component, Application Service, Application Interface, Data Object
   - Technology elements (light green): Node, Device, System Software, Technology Service, Network
   - Physical elements (green): Equipment, Facility, Material
   - Motivation elements (light purple): Stakeholder, Driver, Assessment, Goal, Outcome
   - Implementation elements (light pink): Work Package, Deliverable, Implementation Event, Plateau

3. **ArchiMate Relationships**:
   - **Structural**: Composition, Aggregation, Assignment, Realization
   - **Dependency**: Serving, Access, Influence, Association
   - **Dynamic**: Triggering, Flow
   - **Other**: Specialization, Junction

### 2.3 Creating ArchiMate Diagrams

#### Capability Map (Strategy Layer)

**Elements to Use**:
- Capability (strategy layer)
- Aggregation relationships (capability hierarchy)

**Example**:
```
[Customer Management Capability]
  ├─ [Customer Acquisition Capability]
  ├─ [Customer Service Capability]
  └─ [Customer Retention Capability]
```

**DrawIO Steps**:
1. Open `archimate-customer-template-v2.drawio`
2. Create new page: "Capability Map"
3. Drag "Capability" shapes from Strategy stencil
4. Use "Aggregation" connectors for hierarchy
5. Color-code by maturity: Red (L1-2), Yellow (L3), Green (L4-5)

#### Value Stream Map (Strategy/Business Layer)

**Elements to Use**:
- Value Stream (motivation extension)
- Business Process (business layer)
- Business Actor (business layer)
- Value (motivation)

**Example**:
```
[Customer] --triggers--> [Order Processing Value Stream]
  Stage 1: [Receive Order] (Business Process) --performed by--> [Order Clerk]
  Stage 2: [Validate Order] (Business Process) --performed by--> [Order System]
  Stage 3: [Fulfill Order] (Business Process) --performed by--> [Warehouse]
  Stage 4: [Deliver Order] (Business Process) --performed by--> [Logistics]
  --realizes--> [Customer Satisfaction] (Value)
```

#### Business Process Model (Business Layer)

**Elements to Use**:
- Business Process
- Business Actor/Role
- Business Object
- Business Service
- Application Service (supporting)

**Relationships**:
- Assignment (actor performs process)
- Access (process reads/writes business object)
- Realization (process realizes business service)
- Serving (application serves business process)

#### Application Landscape (Application Layer)

**Elements to Use**:
- Application Component
- Application Service
- Application Interface
- Data Object
- Application Collaboration

**Example**:
```
[CRM Application] --serves--> [Customer Management Service]
  --accesses--> [Customer Data Object]
  --uses interface--> [Customer API]
  --realizes--> [Customer Profile View] (Business Service)

[CDP Application] --serves--> [Data Integration Service]
  --accesses--> [Customer Master Data]
  --provides interface--> [Data API]
```

#### Technology Architecture (Technology Layer)

**Elements to Use**:
- Node (server, container)
- Device
- System Software
- Technology Service
- Network
- Communication Network

**Example**:
```
[Azure Cloud] (Node)
  ├─ [Kubernetes Cluster] (Node)
  │   ├─ [CDP Container] (Node) --runs--> [CDP Application]
  │   └─ [CRM Container] (Node) --runs--> [CRM Application]
  ├─ [Azure SQL] (Node) --stores--> [Customer Data]
  └─ [API Gateway] (System Software) --provides--> [API Service]
  
[On-Premise Data Center] (Node)
  └─ [Legacy System] (Node) --connects via--> [VPN] (Network)
```

### 2.4 ArchiMate Model Conventions

**Naming Conventions**:
- Capabilities: Noun phrases (e.g., "Customer Information Management")
- Processes: Verb-noun phrases (e.g., "Process Customer Order")
- Applications: Proper nouns (e.g., "Salesforce CRM")
- Services: Action + object (e.g., "Provide Customer Data")

**Color Coding** (per ArchiMate standard):
- Strategy: Yellow (#FFFF00)
- Business: Light yellow (#FFFFCC)
- Application: Light blue (#CCDDFF)
- Technology: Light green (#CCFFCC)
- Motivation: Light purple (#DDCCFF)
- Implementation: Light pink (#FFCCDD)

**Maturity Overlay** (for capability maps):
- Level 1 (Initial): Dark red
- Level 2 (Managed): Red
- Level 3 (Defined): Yellow
- Level 4 (Quantitatively Managed): Light green
- Level 5 (Optimizing): Dark green

### 2.5 Exporting ArchiMate Models

**DrawIO → ArchiMate XML**:

DrawIO doesn't natively export to ArchiMate XML, but you can:

1. **Use as Visual Documentation**: Keep DrawIO files as primary visual models
2. **Reference in EA Docs**: Link to `.drawio` files from EA documents
3. **Use Archi Tool** (optional): For formal ArchiMate XML export

**Using Archi Tool** (Optional):

If formal ArchiMate XML is required:

1. Download Archi: https://www.archimatetool.com/
2. Import DrawIO concepts manually or use jArchi scripts
3. Export to ArchiMate XML format
4. Share XML with EA repositories or other tools

**Recommended Approach**:
- Use DrawIO for visual modeling (easier, integrated with BMEA templates)
- Keep `.drawio` files in `models/` directory
- Reference from EA documents
- Only export to XML if required by tooling or governance

### 2.6 ArchiMate Best Practices

**Model Organization**:
- One model file per major view (capability-map.drawio, value-streams.drawio, etc.)
- Use pages within DrawIO for different views or scenarios
- Keep models focused (don't try to show everything in one diagram)

**Viewpoints**:
- **Goal Realization**: Business goals → capabilities → processes
- **Capability Map**: Hierarchical capability structure
- **Business Process Cooperation**: Processes and actors
- **Application Usage**: Applications supporting business
- **Technology Usage**: Infrastructure supporting applications
- **Implementation & Migration**: Work packages and plateaus

**Modeling Tips**:
- Start simple, add detail incrementally
- Focus on stakeholder concerns (use viewpoints)
- Keep diagrams readable (max 15-20 elements per view)
- Use nesting and grouping for complexity
- Maintain consistency in naming and style

---

## 3. Integration Examples

### 3.1 Example: Enterprise Digital Transformation

**Scenario**: Large organization (5,000 employees) transforming to cloud-native architecture

**Phase 1: EA Initialization**

```bash
@enterprise-architect initialize EA program for cloud transformation

Creates:
- EA-Vision.md
  - Business Goal: Reduce IT costs 30%, increase agility 50%
  - Strategic approach: Cloud-first, API-first, data-driven
  - Scope: All customer-facing systems, 3-year timeline
  
- Architecture-Principles.md
  - Cloud Native principle
  - API-First principle
  - Security by Design principle
  - (15 total principles)

- Stakeholder-Register.md
  - Executive stakeholders (CEO, CFO, CIO)
  - Business stakeholders (VP Sales, VP Operations)
  - Technical stakeholders (Architects, Engineers)
```

**Phase 2: Current State Assessment**

```bash
@business-architect assess current capabilities

Discovers: EA-Vision.md, Architecture-Principles.md
Creates:
- Capability-Map.md
  - 45 capabilities identified
  - Average maturity: L2.3
  - 12 high-priority gaps (high value, low maturity)
  
- Business-Architecture.md
  - 8 value streams documented
  - 25 core processes identified
  - Operating model: Moving from Siloed to Coordinated
```

**Phase 3: Target Architecture**

```bash
@enterprise-architect design target architecture

Discovers: All previous EA docs
Creates:
- Target-Business-Architecture.md (Phase B)
- Target-Data-Architecture.md (Phase C)
- Target-Application-Architecture.md (Phase C)
- Target-Technology-Architecture.md (Phase D)
- Gap-Analysis.md (Phase E)

ArchiMate Models:
- models/target-capability-map.drawio
- models/target-application-landscape.drawio
- models/target-technology-architecture.drawio
```

**Phase 4: Transformation Roadmap**

```bash
@enterprise-architect create migration roadmap

Discovers: Complete EA context
Creates:
- Architecture-Roadmap.md
  - 3 phases over 36 months
  - 13 work packages
  - $9.3M investment, $15M+ value
  - 3 transition architectures
```

**Phase 5: Work Package Execution**

```bash
# Work Package 1: Customer Data Platform

@pm create PRD for WP-01

Discovers:
- Architecture-Roadmap.md (WP-01 section auto-loaded)
- Capability-Map.md (capabilities 2.1, 8.3)
- Requirements-WP01.md
- RAID-Log.md (dependencies, risks)
- ADR-042, ADR-045 (architecture decisions)

Creates:
- PRD-001-Customer-Data-Platform.md
  - Epic 1: Data Integration Layer
  - Epic 2: Customer Master Data Management
  - Epic 3: Real-time Data Sync
  - Epic 4: Data Quality Management
```

```bash
@architect design CDP solution architecture

Discovers:
- PRD-001
- Architecture-Principles.md (data, integration, security principles)
- ADR-042 (SSO decision), ADR-045 (OAuth)
- Governance-Framework.md (ARB requirements)
- NFRs from Requirements-WP01.md

Creates:
- Architecture-Doc-CDP.md
  - Technology stack (Kafka, PostgreSQL, Redis, Kubernetes)
  - Integration patterns (Event-driven, API gateway)
  - Security architecture (OAuth 2.0, AES-256 encryption)
  - Deployment architecture (Multi-region, HA)
  
- ADR-050: Selected PostgreSQL for CDP database
- ADR-051: Selected Kafka for event streaming
```

```bash
@sm create sprint plan for Epic 1

Discovers:
- PRD-001 (Epic 1)
- Architecture-Doc-CDP.md
- Requirements (FR-002, FR-003)

Creates:
- Epic-001-Data-Integration-Layer
  - 12 user stories
  - 3 sprints (6 weeks)
  - Story estimates: 89 story points
```

```bash
@analyst create user stories for data integration

Discovers:
- Epic-001
- Capability-Map.md (capability 2.1 details)
- Business-Architecture.md (process P1.2)
- Use cases from Requirements

Creates:
- Story-001: As sales rep, I want to view unified customer profile
  - Acceptance Criteria (from FR-002, UC-002)
  - Links to: Capability 2.1, Process P1.2, NFR-001
  
- Story-002: As system, I want to sync customer data in real-time
  - Acceptance Criteria (from NFR-001 <2 sec)
  - Links to: ADR-051 (Kafka), NFR-003 (99.9% availability)
```

**Phase 6: Implementation**

```bash
@developer implement Story-001

Discovers:
- Story-001 with acceptance criteria
- Architecture-Doc-CDP.md (implementation guidance)
- ADR-042 (SSO), ADR-051 (Kafka integration)
- NFR-001, NFR-002 (performance, security requirements)

Generates:
- CustomerProfileService.java
  - Uses Azure AD SDK (per ADR-042)
  - Implements caching for <2 sec response (NFR-001)
  - Encrypts PII (NFR-002)
  - Traces to Story-001, FR-002, Capability 2.1
```

**Phase 7: Testing and Validation**

```bash
@qa create test suite for Story-001

Discovers:
- Story-001 with acceptance criteria
- Requirements FR-002, NFR-001, NFR-002
- Use Case UC-002

Creates:
- CustomerProfileServiceTest.java
  - Functional tests (FR-002 criteria)
  - Performance tests (NFR-001: <2 sec)
  - Security tests (NFR-002: encryption)
  - Integration tests (UC-002 scenarios)
```

**Result**: 
- Code traced back to Business Goal: "Improve customer satisfaction 15%"
- All requirements validated
- EA principles compliance verified
- Capability 2.1 maturity advanced: L2 → L4
- Business goal achieved: Customer satisfaction increased 18%

---

### 3.2 Example: New Product with EA Context

**Scenario**: SaaS company adding AI-powered feature, must align with EA

**Existing EA Context**:
- EA Vision: AI-first product strategy
- Architecture Principles: Data as an Asset, API-First, Cloud Native
- Capability Map: "AI/ML Capabilities" identified as L1 (gap)
- Architecture Roadmap: WP-10 "AI Capabilities Platform" planned

**Product Development**:

```bash
@pm create PRD for new AI recommendation feature

# PM checks for EA context
# Discovers: Architecture-Roadmap.md mentions AI in WP-10
# Auto-loads: WP-10 section, relevant ADRs, architecture principles

Creates:
- PRD-010-AI-Recommendations.md
  - References: WP-10 (AI Capabilities Platform)
  - Aligned with: Architecture Principle "Data as an Asset"
  - Dependencies: WP-10 (AI platform must be built first)
  - Constraints: Must use centralized ML platform (per ADR-100)
```

```bash
@architect design recommendation engine

Discovers:
- PRD-010
- ADR-100: Selected AWS SageMaker for ML platform
- Architecture-Principles.md (data principles)
- Governance-Framework.md (model governance requirements)

Creates:
- Architecture-Doc-Recommendations.md
  - Uses AWS SageMaker (per ADR-100)
  - Implements model versioning (per governance)
  - Complies with data principles (data quality, privacy)
  
- ADR-105: Selected collaborative filtering algorithm
```

**Result**:
- New feature complies with EA standards
- Leverages existing AI platform (no duplicate investment)
- Aligns with EA vision (AI-first strategy)
- Advances capability maturity: AI/ML Capabilities L1 → L3

---

### 3.3 Example: Legacy System Modernization

**Scenario**: Replace 15-year-old monolithic CRM with modern architecture

**EA Assessment**:

```bash
@enterprise-architect assess CRM modernization

Creates:
- Current-State-Architecture.md
  - Monolithic ASP.NET application
  - SQL Server 2008 (unsupported)
  - Tightly coupled, 500K LOC
  - Zero automated tests
  
- Gap-Analysis.md
  - Technical debt: $2M estimated
  - Business impact: 30% slower than competitors
  - Risk: Security vulnerabilities, no mobile support
```

**Roadmap Creation**:

```bash
@enterprise-architect create modernization roadmap

Creates:
- Architecture-Roadmap.md (CRM Track)
  - Strategy: Strangler Fig pattern (incremental replacement)
  - Phase 1: API layer (WP-15)
  - Phase 2: Extract services (WP-16, WP-17, WP-18)
  - Phase 3: Data migration (WP-19)
  - Phase 4: Decommission legacy (WP-20)
  - Timeline: 18 months
```

**Implementation**:

```bash
# Work Package 15: API Facade

@pm create PRD for WP-15

Creates:
- PRD-015-CRM-API-Facade.md
  - Create REST API in front of legacy system
  - No changes to legacy code (minimize risk)
  - Enable mobile and new integrations
```

```bash
@architect design API facade

Creates:
- Architecture-Doc-CRM-API.md
  - API Gateway pattern
  - Adapter layer to legacy
  - OAuth 2.0 authentication (per ADR-042)
  - Rate limiting, caching
  
- ADR-120: Selected Kong API Gateway
```

```bash
# Incremental modernization continues...

# Work Package 16: Extract Customer Service
@pm create PRD for WP-16
# Extract first microservice from monolith

# Work Package 17: Extract Opportunity Service
# Work Package 18: Extract Analytics Service
# Work Package 19: Migrate Data to New Schema
# Work Package 20: Decommission Legacy CRM
```

**Result**:
- Gradual, risk-managed modernization
- EA roadmap provides clear sequencing
- Each work package → PRD → Implementation
- Business continuity maintained throughout
- Legacy system decommissioned after 18 months

---

## 4. Integration Patterns

### 4.1 EA-First Pattern

**When to Use**: Starting new EA program or major transformation

**Flow**:
1. EA agents create all EA artifacts first
2. Complete EA roadmap before development starts
3. Hand off work packages to BMAD
4. Development follows EA plan

**Pros**: Complete strategic alignment, clear roadmap
**Cons**: Longer planning phase, less flexibility

### 4.2 Agile EA Pattern

**When to Use**: Fast-moving organizations, need quick feedback

**Flow**:
1. EA agents create minimal viable EA (vision, principles)
2. Identify first work package
3. Hand off to BMAD for rapid development
4. EA evolves based on learning
5. Iterate

**Pros**: Faster time-to-value, adaptive
**Cons**: Less complete upfront planning

### 4.3 Hybrid Pattern

**When to Use**: Most organizations

**Flow**:
1. EA agents create foundation (vision, principles, capability map)
2. Create high-level roadmap (work packages only)
3. Detail first 1-2 work packages completely
4. Hand off to BMAD
5. Detail next work packages while development proceeds
6. EA and development in parallel

**Pros**: Balanced, practical
**Cons**: Requires coordination

---

## 5. Integration Checklist

### 5.1 For EA Teams

**Before Handing Off to BMAD**:
- [ ] EA Vision approved by stakeholders
- [ ] Architecture Principles documented and approved
- [ ] Capability gaps identified and prioritized
- [ ] Architecture Roadmap created with work packages
- [ ] Requirements documented for work package
- [ ] RAID log created (risks, dependencies identified)
- [ ] Relevant ADRs documented
- [ ] Governance framework established

**During Development**:
- [ ] Monitor ARB reviews of solution architectures
- [ ] Update EA artifacts based on learnings
- [ ] Track capability maturity improvements
- [ ] Maintain traceability (goals → code)

### 5.2 For Development Teams

**When Starting Work Package**:
- [ ] Review work package definition in roadmap
- [ ] Understand capability being improved
- [ ] Read relevant architecture principles
- [ ] Review ADRs for technical constraints
- [ ] Understand NFRs from requirements
- [ ] Check RAID log for dependencies and risks

**During Development**:
- [ ] Reference ADRs in code and decisions
- [ ] Trace stories back to capabilities
- [ ] Validate against architecture principles
- [ ] Submit architecture for ARB review
- [ ] Update ADRs for new decisions

---

**Version**: 1.0  
**Last Updated**: 2026-01-24  
**Maintained By**: BMEA Module Team
