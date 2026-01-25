# Business Architecture

**TOGAF Phase**: Phase B - Business Architecture  
**Version**: 1.0  
**Date**: YYYY-MM-DD  
**Status**: [Draft | In Review | Approved]  
**Author**: [Name/Team]

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | YYYY-MM-DD | [Author] | Initial creation |

**Reviewers**: [List key stakeholders]  
**Approvers**: [List approval authorities]

---

## 1. Executive Summary

**Purpose**: Brief overview of the business architecture and its strategic value.

[Provide 2-3 paragraph summary covering:
- What business capabilities are being architected
- Key business outcomes and value drivers
- High-level scope and boundaries
- Strategic alignment]

**Key Insights**:
- [Insight 1]
- [Insight 2]
- [Insight 3]

---

## 2. Business Context

### 2.1 Strategic Alignment
Reference to EA Vision and business strategy:

**Business Goals Supported**:
- [Goal 1]: [How this architecture supports it]
- [Goal 2]: [How this architecture supports it]
- [Goal 3]: [How this architecture supports it]

**Architecture Principles Applied**:
- [Principle 1]: [How it's implemented]
- [Principle 2]: [How it's implemented]

### 2.2 Scope and Boundaries

**In Scope**:
- Business units/departments covered
- Business processes included
- Geographic regions
- Time horizon

**Out of Scope**:
- [What is explicitly excluded]

**Assumptions**:
- [Key assumption 1]
- [Key assumption 2]

**Constraints**:
- [Constraint 1]
- [Constraint 2]

---

## 3. Business Capability Model

### 3.1 Capability Map

**Capability Hierarchy**:
```
Level 1: Strategic Capabilities
├── [Capability Domain 1]
│   ├── [Sub-capability 1.1]
│   ├── [Sub-capability 1.2]
│   └── [Sub-capability 1.3]
├── [Capability Domain 2]
│   ├── [Sub-capability 2.1]
│   └── [Sub-capability 2.2]
└── [Capability Domain 3]
```

**ArchiMate Reference**: [Link to capability map diagram: capabilities.drawio]

### 3.2 Capability Definitions

**[Capability Domain 1]**: [Strategic Business Capability]

| Capability | Definition | Business Value | Maturity |
|------------|------------|----------------|----------|
| [Cap 1.1] | [What it does] | [Why it matters] | [Level 1-5] |
| [Cap 1.2] | [What it does] | [Why it matters] | [Level 1-5] |
| [Cap 1.3] | [What it does] | [Why it matters] | [Level 1-5] |

**[Capability Domain 2]**: [Core Business Capability]

| Capability | Definition | Business Value | Maturity |
|------------|------------|----------------|----------|
| [Cap 2.1] | [What it does] | [Why it matters] | [Level 1-5] |
| [Cap 2.2] | [What it does] | [Why it matters] | [Level 1-5] |

### 3.3 Capability Maturity Assessment

**Maturity Levels**:
1. **Initial**: Ad-hoc, reactive, inconsistent
2. **Managed**: Basic processes, documented
3. **Defined**: Standardized across organization
4. **Quantitatively Managed**: Measured and controlled
5. **Optimizing**: Continuous improvement

**Heat Map**:
```
High Business Value / Low Maturity (Invest)
- [Capability 1]: Current L2 → Target L4
- [Capability 2]: Current L1 → Target L3

High Business Value / High Maturity (Maintain)
- [Capability 3]: Current L4 → Target L5

Low Business Value / High Maturity (Divest/Optimize)
- [Capability 4]: Current L3 → Target L2
```

---

## 4. Value Streams

### 4.1 Primary Value Streams

**Value Stream 1**: [Customer-Facing Value Stream Name]

**Purpose**: [What customer value is delivered]

**Stages**:
1. **[Stage 1]**: [Activity] → [Stakeholder] → [Output]
2. **[Stage 2]**: [Activity] → [Stakeholder] → [Output]
3. **[Stage 3]**: [Activity] → [Stakeholder] → [Output]
4. **[Stage 4]**: [Activity] → [Stakeholder] → [Output]

**Capabilities Involved**: [Cap 1.1], [Cap 2.1], [Cap 3.2]

**Performance Metrics**:
- Cycle time: [X days/hours]
- Customer satisfaction: [X%]
- First-time right: [X%]

**Value Stream 2**: [Internal Value Stream Name]

**Purpose**: [What internal value is delivered]

**Stages**:
[Repeat structure as above]

**ArchiMate Reference**: [Link to value stream diagrams: value-streams.drawio]

### 4.2 Value Stream Analysis

| Value Stream | Current State Issues | Target State Improvements | Priority |
|--------------|---------------------|---------------------------|----------|
| [VS1] | [Issue 1, Issue 2] | [Improvement 1, 2] | High |
| [VS2] | [Issue 1] | [Improvement 1] | Medium |

---

## 5. Business Process Architecture

### 5.1 Process Hierarchy

**Level 1: Core Processes**
```
├── [Process Group 1]: Customer Management
│   ├── P1.1: Acquire Customer
│   ├── P1.2: Onboard Customer
│   ├── P1.3: Serve Customer
│   └── P1.4: Retain Customer
├── [Process Group 2]: Product Management
│   ├── P2.1: Design Product
│   ├── P2.2: Develop Product
│   └── P2.3: Launch Product
└── [Process Group 3]: Operations
    ├── P3.1: Plan Operations
    ├── P3.2: Execute Operations
    └── P3.3: Monitor Operations
```

### 5.2 Key Process Definitions

**Process P1.1: Acquire Customer**

| Attribute | Value |
|-----------|-------|
| **Purpose** | [What the process achieves] |
| **Trigger** | [What starts the process] |
| **Owner** | [Process owner role] |
| **Inputs** | [Information/resources needed] |
| **Outputs** | [What is produced] |
| **Steps** | 1. [Step 1]<br>2. [Step 2]<br>3. [Step 3] |
| **Systems** | [Applications used] |
| **Capabilities** | [Cap 1.1], [Cap 2.2] |
| **Metrics** | - Conversion rate: [X%]<br>- Cycle time: [X days] |

[Repeat for other key processes]

**ArchiMate Reference**: [Link to process models: processes.drawio]

---

## 6. Operating Model

### 6.1 Operating Model Definition

**Type**: [Coordination | Diversification | Replication | Unification]

**Characteristics**:
- **Business Process Standardization**: [High/Low]
- **Business Process Integration**: [High/Low]
- **Autonomy Level**: [Centralized | Federated | Decentralized]

### 6.2 Organization Structure

**Functional Structure**:
```
[Organization Name]
├── [Business Unit 1]
│   ├── [Department 1.1]
│   └── [Department 1.2]
├── [Business Unit 2]
│   ├── [Department 2.1]
│   └── [Department 2.2]
└── [Shared Services]
    ├── [Shared Service 1]
    └── [Shared Service 2]
```

### 6.3 Decision Rights

| Decision Type | Authority | Input Required | Escalation Path |
|--------------|-----------|----------------|-----------------|
| Strategic | [Role/Board] | [Stakeholders] | [Chain] |
| Tactical | [Role/Committee] | [Stakeholders] | [Chain] |
| Operational | [Role/Team] | [Stakeholders] | [Chain] |

### 6.4 Key Business Roles

**Role 1**: [Business Role Name]

| Attribute | Details |
|-----------|---------|
| **Responsibilities** | [What they do] |
| **Authority** | [Decisions they make] |
| **Capabilities Used** | [Cap 1.1], [Cap 2.3] |
| **Processes Owned** | [P1.1], [P2.2] |
| **Key Metrics** | [Performance measures] |

[Repeat for other roles]

---

## 7. Information Architecture

### 7.1 Business Information Model

**Core Business Objects**:

| Object | Definition | Attributes | Lifecycle | Owner |
|--------|------------|------------|-----------|-------|
| [Object 1] | [What it represents] | [Key attributes] | [States] | [Capability] |
| [Object 2] | [What it represents] | [Key attributes] | [States] | [Capability] |
| [Object 3] | [What it represents] | [Key attributes] | [States] | [Capability] |

### 7.2 Information Flows

**Flow 1**: [Information Flow Name]
- **From**: [Source capability/process]
- **To**: [Target capability/process]
- **Information**: [What data flows]
- **Frequency**: [How often]
- **Volume**: [Approximate volume]

[Repeat for other flows]

---

## 8. Business Locations and Channels

### 8.1 Business Locations

| Location | Type | Capabilities Hosted | Significance |
|----------|------|---------------------|--------------|
| [Location 1] | [HQ/Branch/DC] | [Cap list] | [Strategic role] |
| [Location 2] | [HQ/Branch/DC] | [Cap list] | [Strategic role] |

### 8.2 Business Channels

| Channel | Type | Capabilities Used | Customer Segments |
|---------|------|-------------------|-------------------|
| [Channel 1] | [Digital/Physical/Partner] | [Cap list] | [Segments served] |
| [Channel 2] | [Digital/Physical/Partner] | [Cap list] | [Segments served] |

---

## 9. Business Services

### 9.1 Service Catalog

**Service 1**: [Business Service Name]

| Attribute | Details |
|-----------|---------|
| **Description** | [What the service provides] |
| **Consumers** | [Who uses it] |
| **Provider** | [Who delivers it] |
| **Capabilities Required** | [Cap 1.1], [Cap 2.2] |
| **Processes Involved** | [P1.1], [P3.2] |
| **SLA** | [Service level expectations] |
| **Business Value** | [Why it matters] |

[Repeat for other services]

**ArchiMate Reference**: [Link to service models: business-services.drawio]

---

## 10. Gap Analysis

### 10.1 Current vs Target State

| Element | Current State | Target State | Gap | Impact |
|---------|---------------|--------------|-----|--------|
| Capability [X] | Maturity L2, Manual | Maturity L4, Automated | 2 levels | High |
| Process [Y] | Fragmented, 10 days | Integrated, 2 days | 8 days | Medium |
| Value Stream [Z] | 15% satisfaction | 85% satisfaction | 70% | High |

### 10.2 Prioritization

**High Priority Gaps** (Address in next 12 months):
1. [Gap 1]: [Description] - **Business Impact**: [High/Critical]
2. [Gap 2]: [Description] - **Business Impact**: [High/Critical]

**Medium Priority Gaps** (Address in 12-24 months):
1. [Gap 3]: [Description] - **Business Impact**: [Medium]

**Low Priority Gaps** (Monitor/Future):
1. [Gap 4]: [Description] - **Business Impact**: [Low]

---

## 11. Dependencies and Interfaces

### 11.1 Internal Dependencies

| This Architecture | Depends On | For |
|-------------------|------------|-----|
| [Business Process 1] | [Data Architecture] | [Customer master data] |
| [Capability 2] | [Application Architecture] | [CRM system] |

### 11.2 External Interfaces

| External Entity | Interface Type | Purpose |
|-----------------|----------------|---------|
| [Partner 1] | [API/Manual/B2B] | [Data exchange] |
| [Regulator 1] | [Reporting] | [Compliance] |

---

## 12. Risks and Assumptions

### 12.1 Risks

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|------------|
| [Risk 1] | High | Medium | [Mitigation strategy] |
| [Risk 2] | Medium | High | [Mitigation strategy] |

### 12.2 Assumptions

| Assumption | Validation | Owner |
|------------|------------|-------|
| [Assumption 1] | [How to validate] | [Role] |
| [Assumption 2] | [How to validate] | [Role] |

---

## 13. Implementation Considerations

### 13.1 Organizational Change

**Change Impact**:
- [Impact on roles and responsibilities]
- [Training requirements]
- [Cultural considerations]

**Change Readiness**: [Assessment]

### 13.2 Work Packages Preview

High-level work packages for Phase E-F:
1. **WP1**: [Name] - [Deliver capability X improvements]
2. **WP2**: [Name] - [Implement process Y transformation]
3. **WP3**: [Name] - [Deploy value stream Z enhancements]

---

## 14. Metrics and Measures

### 14.1 Business KPIs

| KPI | Current | Target | Timeframe |
|-----|---------|--------|-----------|
| [KPI 1] | [Baseline] | [Goal] | [When] |
| [KPI 2] | [Baseline] | [Goal] | [When] |
| [KPI 3] | [Baseline] | [Goal] | [When] |

### 14.2 Architecture Compliance Metrics

| Metric | Definition | Target |
|--------|------------|--------|
| Process standardization | % processes using standard | 80% |
| Capability maturity | Avg maturity level | 3.5 |
| Value stream efficiency | Cycle time reduction | 40% |

---

## 15. References and Appendices

### 15.1 Related Documents
- EA Vision: [Link]
- Architecture Principles: [Link]
- Capability Assessment: [Link]
- Data Architecture: [To be created in Phase C]
- Application Architecture: [To be created in Phase C]

### 15.2 ArchiMate Models
- Capability Map: `models/business-capabilities.drawio`
- Value Streams: `models/value-streams.drawio`
- Process Models: `models/business-processes.drawio`
- Business Services: `models/business-services.drawio`

### 15.3 TOGAF ADM Mapping
- **TOGAF Phase**: B - Business Architecture
- **Inputs**: Architecture Vision, Stakeholder Concerns, Business Principles
- **Steps**: Baseline description, Target description, Gap analysis
- **Outputs**: Business Architecture document, Capability assessment

### 15.4 BMAD Integration
**Handoff to BMAD Method**:
- **Work Packages** → **BMAD PM Agent** → PRDs
- **Capabilities** → **Context for BMAD Architect** → Technical constraints
- **Processes** → **BMAD Analyst** → User stories and epics
- **Business Services** → **BMAD Architect** → API specifications

---

## Approval

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Business Sponsor | [Name] | | |
| Enterprise Architect | [Name] | | |
| Business Architect | [Name] | | |
| Architecture Review Board | [Name] | | |

---

**Next Steps**:
1. Review and approve this business architecture
2. Proceed to Phase C: Data Architecture
3. Proceed to Phase D: Application Architecture
4. Create detailed work packages in Phase E
