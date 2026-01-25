# EA Roadmap Workflow

## Overview
Create comprehensive architecture transformation roadmap defining transition architectures, work packages, migration timeline, and implementation approach. This is the critical handoff point from Enterprise Architecture to BMAD development, where strategic EA work packages become tactical implementation projects.

## Agent
**Enterprise Architect**

## Workflow ID
`*ea-roadmap`

## Purpose
Transform gap analysis results into actionable transformation roadmap with defined work packages, sequenced timeline, resource estimates, and governance approach. This workflow creates the bridge between EA planning (Phases A-D) and implementation (via BMAD Method).

## TOGAF Phase
**Phase E** - Opportunities and Solutions  
**Phase F** - Migration Planning

## Prerequisites
- Gap analysis completed (`*gap-analysis`)
- Target architecture defined (`*target-architecture`)
- Business architecture defined (`*business-architecture`)
- Capability assessment completed (`*capability-assessment`)
- Transformation backlog prioritized
- Architecture principles established

## Inputs
- Gap-Register.md
- Transformation-Backlog.md
- Gap-Prioritization.md
- Solution-Building-Blocks.md
- Business-Architecture.md
- Target-Architecture.md
- EA-Vision.md
- Business-Drivers.md
- Resource availability and constraints
- Budget constraints

## Process Steps

### Step 1: Define Transition Architectures
**Duration**: 3-5 days

**Activities**:
1. Review target architecture and gap analysis
2. Define logical transition states (plateaus)
3. Design architecture for each transition state
4. Define capabilities available at each plateau
5. Validate transition states with stakeholders
6. Document architectural runway for each plateau
7. Create transition architecture models
8. Ensure each plateau delivers business value

**Transition Architecture Concept**:
Transition architectures are intermediate architectures between current state and target state. They represent stable, value-delivering states during the transformation journey.

**Why Transition Architectures**:
- Can't transform everything at once
- Need to deliver value incrementally
- Risk management (smaller changes)
- Business continuity (can't stop operations)
- Resource constraints (phased investment)

**Transition State Characteristics**:
- **Stable**: Can operate in this state for period of time
- **Value-Delivering**: Provides business benefits
- **Self-Contained**: Complete and functional architecture
- **Forward-Compatible**: Path to next plateau is clear
- **Backward-Compatible**: Can rollback if needed

**Example Transition States**:
```
Current State (T0)
  ↓
Transition 1 (T1): 6 months - Foundation (cloud platform + data platform)
  ↓
Transition 2 (T2): 12 months - Core Apps (migrate critical apps, retire legacy)
  ↓
Transition 3 (T3): 18 months - Integration (API gateway, event-driven architecture)
  ↓
Target State (T4): 24 months - Optimized (full automation, AI/ML capabilities)
```

**Transition Architecture Elements**:
- Which applications exist at this plateau
- Which data is migrated/available
- Which infrastructure is in place
- Which processes are transformed
- Which capabilities are delivered
- What business value is realized

**ArchiMate Modeling**:
Use Implementation & Migration layer:
- **Plateau** elements (transition states)
- **Work Package** elements (groups of changes)
- **Deliverable** elements (outputs)
- **Implementation Event** (milestones)
- **Gap** elements (showing what's closed)

**Output**: Transition-Architecture-Definitions.md + Transition-Architecture-Models.drawio

### Step 2: Group Gaps into Work Packages
**Duration**: 4-6 days

**Activities**:
1. Review prioritized gap register
2. Group related gaps into work packages
3. Define work package scope and objectives
4. Assign work packages to transition plateaus
5. Define work package dependencies
6. Estimate work package effort and duration
7. Identify work package owners
8. Document work package business case
9. Create work package definitions

**Work Package Definition**:
A work package is a logical grouping of transformation activities (gap closures) that:
- Can be delivered as a discrete project
- Delivers specific business value
- Has clear scope and objectives
- Has defined success criteria
- Can be assigned to a team/vendor
- Has estimated cost and timeline

**Work Package Identification Criteria**:

**Group by**:
- **Capability**: All gaps for one capability
- **Business Domain**: All gaps in one domain (e.g., Customer Management)
- **Technology**: All gaps for one technology (e.g., Cloud Migration)
- **Timeline**: All gaps for one time period (e.g., Wave 1)
- **Dependencies**: Tightly coupled gaps that must be done together

**Work Package Sizing**:
- **Small**: 1-3 months, 2-5 people, < $500K
- **Medium**: 3-6 months, 5-10 people, $500K-$2M
- **Large**: 6-12 months, 10-20 people, $2M-$5M
- **Strategic**: 12+ months, 20+ people, > $5M

**Work Package Template**:
```
Work Package ID: WP-XX
Work Package Name: [Clear, business-focused name]

Business Objective: [Why we're doing this]
Business Value: [Expected benefits and outcomes]

Scope:
- Gaps Addressed: [GAP-XX, GAP-YY, GAP-ZZ]
- Capabilities Impacted: [Capability IDs]
- Systems Involved: [Applications and infrastructure]
- Processes Affected: [Business processes]

Success Criteria:
- [Measurable outcome 1]
- [Measurable outcome 2]
- [Measurable outcome 3]

Dependencies:
- Prerequisites: [WP-XX must complete first]
- Parallel Work: [Can run concurrently with WP-YY]
- Downstream: [WP-ZZ depends on this]

Deliverables:
- [Deliverable 1]
- [Deliverable 2]

Estimates:
- Duration: [X months]
- Cost: [$ ROM]
- Resources: [Team size and composition]

Risks:
- [Risk 1]: [Mitigation]
- [Risk 2]: [Mitigation]

Owner: [Business sponsor / IT owner]
Plateau: [Which transition state]
Priority: [Must/Should/Could/Won't]
```

**Example Work Packages**:
- WP-01: Customer Data Platform (MDM + data quality + integration)
- WP-02: Cloud Infrastructure Foundation (AWS setup + migration framework)
- WP-03: Legacy CRM Replacement (retire 3 old systems, implement 1 new)
- WP-04: API Gateway & Service Mesh (integration architecture)
- WP-05: Business Process Automation (5 key processes)

**Output**: Work-Package-Definitions/ (directory with WP-XX.md for each package)

### Step 3: Sequence Work Packages
**Duration**: 3-4 days

**Activities**:
1. Identify work package dependencies
2. Determine parallel vs. sequential execution
3. Consider resource constraints
4. Factor in business priorities
5. Assess risk and complexity
6. Create dependency diagram
7. Assign work packages to time periods (waves/quarters)
8. Validate sequence with stakeholders
9. Optimize critical path

**Sequencing Considerations**:

**Dependency Types**:
- **Hard Dependency**: Must complete WP-A before WP-B can start
- **Soft Dependency**: Prefer WP-A before WP-B, but not required
- **Parallel**: WP-A and WP-B can run concurrently
- **Alternative**: Either WP-A or WP-B, not both

**Resource Constraints**:
- Enterprise architect availability (can only guide N projects simultaneously)
- Development team capacity
- Budget availability by fiscal year/quarter
- Vendor availability
- Business stakeholder bandwidth (change capacity)

**Risk-Based Sequencing**:
- **Reduce Risk Early**: High-risk WPs early (more time to recover)
- **Prove Viability**: Technology pilots before large investments
- **Build Capability**: Training and skill-building before complex projects
- **Fail Fast**: Risky experiments early when investment is low

**Value-Based Sequencing**:
- **Quick Wins First**: Demonstrate value, build momentum
- **Foundation First**: Infrastructure and platforms before applications
- **High Value Early**: Maximize ROI in early periods
- **Strategic Enablers**: Capabilities that unlock other projects

**Sequencing Patterns**:

**Pattern 1: Foundation First**:
```
Quarter 1: Infrastructure (cloud platform)
Quarter 2: Data Platform (data lake, MDM)
Quarter 3: Integration Platform (API gateway)
Quarter 4: Applications (migrate apps to new platform)
```

**Pattern 2: Parallel Streams**:
```
Stream 1 (Infrastructure): Cloud → DevOps → Security
Stream 2 (Applications): CRM → ERP → Analytics
Stream 3 (Data): MDM → Data Lake → BI
(All streams run in parallel with synchronization points)
```

**Pattern 3: Agile Waves**:
```
Wave 1 (3 months): Quick wins + foundation
Wave 2 (3 months): Core capabilities
Wave 3 (3 months): Advanced features
Wave 4 (3 months): Optimization
(Iterative, value delivered every 3 months)
```

**Dependency Diagram**:
Create visual dependency graph showing:
- Work packages as nodes
- Dependencies as arrows
- Critical path highlighted
- Parallel work packages grouped
- Milestones marked

**Output**: Work-Package-Sequence.md + Dependency-Diagram.drawio

### Step 4: Define Implementation Projects
**Duration**: 2-3 days

**Activities**:
1. Map work packages to implementation projects
2. Define project charters (high-level)
3. Identify project managers/owners
4. Define project governance
5. Determine delivery method (waterfall/agile)
6. Identify vendor vs. internal delivery
7. Define project success criteria
8. Create project pipeline

**Work Package to Project Mapping**:

**One-to-One**:
- One work package = One project
- Typical for large, complex work packages
- Clear scope and deliverables

**Many-to-One**:
- Multiple small work packages = One program
- Used for related work packages
- Reduces overhead, increases efficiency

**One-to-Many**:
- One large work package = Multiple sub-projects
- Used for strategic initiatives
- Allows parallel execution

**Project Definition**:
```
Project ID: PROJ-XX
Project Name: [Aligned to work package]

Linked Work Packages: [WP-XX, WP-YY]

Project Objectives: [What will be delivered]
Success Criteria: [How we measure success]

Approach: [Waterfall/Agile/Hybrid]
Delivery Model: [Internal/Vendor/Hybrid]

Governance:
- Steering Committee: [Members]
- Project Sponsor: [Executive sponsor]
- Project Manager: [Name or TBD]
- Architecture Review: [ARB involvement]

Estimated Timeline: [Start date → End date]
Estimated Budget: [$ amount]
Team Size: [X people]

Risks:
- [Key risks and mitigations]

Next Steps:
- [ ] Obtain funding approval
- [ ] Assign project manager
- [ ] Initiate vendor selection (if applicable)
- [ ] Create detailed project plan
- [ ] Hand off to BMAD PM Agent
```

**Delivery Method Selection**:
- **Agile**: New development, high uncertainty, iterative value
- **Waterfall**: Well-defined, regulatory, fixed scope
- **Hybrid**: Large program with agile delivery streams

**Vendor vs. Internal**:
- **Vendor**: Specialized skills, capacity, specific technology
- **Internal**: Core capabilities, knowledge retention, cost
- **Hybrid**: Vendor leads, internal team learns

**Output**: Project-Pipeline.md + Project-Definitions/

### Step 5: Create Migration Timeline
**Duration**: 3-4 days

**Activities**:
1. Define timeline horizon (typically 2-3 years)
2. Map work packages to calendar timeline
3. Define milestones and checkpoints
4. Identify resource loading by period
5. Show capability maturity progression
6. Create Gantt chart or swimlane diagram
7. Identify critical path
8. Define contingency buffers
9. Create timeline communication materials

**Timeline Components**:

**Time Periods**:
- Years (strategic view)
- Quarters (planning cycles)
- Months (execution granularity)
- Sprints/Iterations (agile delivery)

**Milestones**:
- Plateau completion (transition architecture achieved)
- Major deliverable completion (system go-live)
- Business milestone (process transformation complete)
- Governance checkpoint (ARB review, stage gate)
- Funding decision point

**Timeline Views**:

**1. Gantt Chart View**:
- Work packages as bars
- Dependencies shown
- Milestones marked
- Critical path highlighted
- Resource loading shown

**2. Swimlane View**:
- One lane per domain (Business/Data/App/Tech)
- Shows parallel work
- Easy to see coordination points

**3. Roadmap View**:
- High-level, executive-friendly
- Shows transition plateaus
- Key capabilities delivered
- Business value realized

**4. Capability Maturity View**:
- Shows capability maturity progression over time
- Demonstrates continuous improvement
- Links to business outcomes

**Timeline Example**:
```
Year 1:
  Q1: WP-01 (Cloud Foundation) → Milestone: Cloud Platform Live
  Q2: WP-02 (Data Platform) + WP-03 (DevOps)
  Q3: WP-04 (API Gateway) → Milestone: Integration Platform Live
  Q4: WP-05 (CRM Migration Phase 1) → Plateau 1 Complete

Year 2:
  Q1: WP-06 (CRM Migration Phase 2) + WP-07 (Analytics)
  Q2: WP-08 (Process Automation) → Milestone: Process Automation Live
  Q3: WP-09 (Legacy Decommission) + WP-10 (Security Enhancement)
  Q4: WP-11 (AI/ML Platform) → Plateau 2 Complete / Target State Achieved
```

**Resource Loading**:
Show by quarter:
- Number of projects in flight
- Team capacity required
- Budget required
- Vendor resources

**Critical Path Identification**:
- Sequence of dependent work packages
- Cannot be delayed without delaying entire program
- Requires careful monitoring and risk management

**Output**: Migration-Timeline.drawio + Resource-Plan.md + Milestones.md

### Step 6: Estimate Resources and Costs
**Duration**: 3-4 days

**Activities**:
1. Estimate resources per work package
2. Aggregate resource needs by period
3. Identify skill requirements
4. Estimate costs (development, infrastructure, licenses)
5. Create budget plan by year/quarter
6. Identify funding sources
7. Define contingency reserves
8. Create financial summary
9. Validate with finance and procurement

**Resource Estimation**:

**Resource Categories**:
- **Architecture**: Enterprise architects, solution architects
- **Development**: Developers, QA, DevOps engineers
- **Business**: Process owners, business analysts, SMEs
- **Project Management**: PMs, program managers, scrum masters
- **Vendors**: System integrators, consultants, contractors

**Effort Estimation per Work Package**:
- Planning & Design: 15-20% of effort
- Development & Configuration: 50-60% of effort
- Testing & Quality Assurance: 15-20% of effort
- Deployment & Training: 10-15% of effort
- Project Management: 10-15% of effort (overhead)

**Skills Matrix**:
```
Skill                | Q1 | Q2 | Q3 | Q4
─────────────────────┼────┼────┼────┼────
Cloud Architect      |  2 |  3 |  2 |  1
Full Stack Dev       |  5 |  8 | 10 |  8
Data Engineer        |  3 |  4 |  4 |  3
DevOps Engineer      |  2 |  3 |  3 |  2
Business Analyst     |  3 |  3 |  4 |  3
QA Engineer          |  2 |  4 |  5 |  4
```

**Cost Estimation**:

**Cost Categories**:
- **Labor**: Internal staff + contractors/vendors
- **Software Licenses**: COTS licenses, SaaS subscriptions
- **Infrastructure**: Cloud costs, hardware, network
- **Services**: Consulting, training, support
- **Indirect**: Facilities, equipment, overhead

**Estimation Approach**:
- Rough Order of Magnitude (ROM): ±50% (early planning)
- Budget Estimate: ±25% (budgeting)
- Definitive Estimate: ±10% (detailed project planning)

**Budget Plan Example**:
```
Year 1:
  Q1: $800K (WP-01 Cloud Foundation)
  Q2: $1.2M (WP-02 Data + WP-03 DevOps)
  Q3: $900K (WP-04 API Gateway)
  Q4: $1.5M (WP-05 CRM Phase 1)
  Total Year 1: $4.4M

Year 2:
  Q1: $1.8M (WP-06 CRM Phase 2 + WP-07 Analytics)
  Q2: $1.0M (WP-08 Process Automation)
  Q3: $1.3M (WP-09 Decommission + WP-10 Security)
  Q4: $1.5M (WP-11 AI/ML Platform)
  Total Year 2: $5.6M

Total Program Cost: $10.0M
```

**Contingency Reserves**:
- Project Contingency: 10-15% per project (known unknowns)
- Management Reserve: 5-10% program level (unknown unknowns)

**Output**: Resource-Plan.md + Budget-Plan.md + Financial-Summary.md

### Step 7: Identify Dependencies, Risks, and Assumptions
**Duration**: 2-3 days

**Activities**:
1. Document all dependencies (internal and external)
2. Identify and assess risks
3. Define risk mitigation strategies
4. Document assumptions
5. Identify issues (current blockers)
6. Create RAID log (Risks, Assumptions, Issues, Dependencies)
7. Define risk monitoring and response procedures
8. Assign risk owners

**Dependencies**:

**Internal Dependencies**:
- Work package dependencies (WP-A must finish before WP-B)
- Resource dependencies (same team needed for multiple projects)
- Technology dependencies (platform must exist before apps)
- Business dependencies (process must change before system)

**External Dependencies**:
- Vendor deliveries (software, services)
- Third-party integrations (partner systems)
- Regulatory approvals (compliance certifications)
- Budget approvals (funding decisions)

**Dependency Management**:
- Track dependency status
- Escalate dependency issues early
- Have contingency plans for critical dependencies
- Regular dependency review meetings

**Risks**:

**Risk Categories**:
- **Technical**: Technology doesn't work as expected, integration complexity
- **Resource**: Key staff leave, skills not available, vendor delays
- **Business**: Changing requirements, stakeholder resistance
- **Financial**: Budget cuts, cost overruns
- **Schedule**: Dependencies slip, optimistic estimates
- **External**: Regulatory changes, vendor issues, market changes

**Risk Assessment**:
- **Probability**: Low (< 30%), Medium (30-70%), High (> 70%)
- **Impact**: Low (minor delay/cost), Medium (significant), High (program failure)
- **Risk Score**: Probability × Impact

**Risk Mitigation Strategies**:
- **Avoid**: Change plan to eliminate risk
- **Mitigate**: Reduce probability or impact
- **Transfer**: Insurance, vendor penalties
- **Accept**: Acknowledge and monitor (low priority risks)

**RAID Log Template**:
```
RAID-XXX
Type: [Risk/Assumption/Issue/Dependency]
Description: [Clear description]
Category: [Technical/Resource/Business/Financial/Schedule]
Impact: [What happens if this materializes]
Probability: [Low/Medium/High]
Severity: [Low/Medium/High]
Status: [Open/Mitigated/Closed]
Owner: [Who's responsible]
Mitigation/Action: [What we're doing about it]
Date Raised: [Date]
Target Closure: [Date]
```

**Assumptions**:
- Budget will be approved as requested
- Key resources will remain available
- Business stakeholders will be engaged
- Vendors will deliver on time
- Technology will perform as expected
- No major organizational changes

**Output**: RAID-Log.md (using RAID-Log-template.md)

### Step 8: Define Success Metrics and KPIs
**Duration**: 2-3 days

**Activities**:
1. Define program-level success criteria
2. Define work package success criteria
3. Identify key performance indicators (KPIs)
4. Define measurement approach
5. Establish baselines (current state)
6. Set targets (desired outcomes)
7. Define monitoring and reporting frequency
8. Create KPI dashboard design

**Success Metrics Categories**:

**Business Outcomes**:
- Revenue growth
- Cost reduction
- Customer satisfaction
- Time to market
- Competitive positioning
- Regulatory compliance

**Capability Maturity**:
- Capability maturity level improvements (L2 → L4)
- Process efficiency gains (cycle time reduction)
- Automation rate (manual → automated)
- Quality improvements (error reduction)

**Technical Metrics**:
- System availability/uptime
- Performance (response time, throughput)
- Scalability (capacity, elasticity)
- Security (vulnerabilities, incidents)
- Technical debt reduction

**Project Delivery**:
- On-time delivery rate
- Budget variance
- Scope change rate
- Stakeholder satisfaction
- Team velocity/productivity

**KPI Examples**:
```
KPI: Customer Onboarding Time
  Baseline: 10 days
  Target: 2 days (80% reduction)
  Measurement: Average days from application to active customer
  Frequency: Monthly
  Owner: Customer Operations VP

KPI: Order Processing Cost
  Baseline: $15 per order
  Target: $5 per order (67% reduction)
  Measurement: Total processing cost / orders processed
  Frequency: Quarterly
  Owner: CFO

KPI: System Availability
  Baseline: 95%
  Target: 99.9%
  Measurement: Uptime / Total time
  Frequency: Weekly
  Owner: CIO
```

**Measurement Framework**:
- **Leading Indicators**: Predict future outcomes (project velocity)
- **Lagging Indicators**: Measure past outcomes (cost savings realized)
- **Balanced Scorecard**: Financial, Customer, Internal, Learning

**KPI Dashboard**:
- Executive dashboard (high-level, quarterly)
- Program dashboard (detailed, monthly)
- Project dashboards (granular, weekly/sprint)

**Output**: Success-Metrics.md + KPI-Dashboard-Design.md

### Step 9: Create Governance Checkpoints
**Duration**: 2-3 days

**Activities**:
1. Define governance structure
2. Identify governance checkpoints (stage gates)
3. Define ARB review cadence
4. Establish program steering committee
5. Define decision-making authority (RACI)
6. Create governance meeting schedule
7. Define escalation procedures
8. Document governance processes

**Governance Structure**:

**Program Steering Committee**:
- **Members**: Executive sponsor, business leaders, CIO, CFO
- **Purpose**: Strategic direction, funding, major decisions
- **Frequency**: Quarterly
- **Decisions**: Budget, priorities, major scope changes

**Architecture Review Board (ARB)**:
- **Members**: Enterprise architects, lead engineers, security
- **Purpose**: Technical governance, standards compliance
- **Frequency**: Monthly (or per-project as needed)
- **Decisions**: Architecture approach, technology choices, exceptions

**Program Management Office (PMO)**:
- **Members**: Program manager, project managers, PMO staff
- **Purpose**: Execution oversight, coordination, reporting
- **Frequency**: Weekly/Bi-weekly
- **Decisions**: Operational, resource allocation, issue resolution

**Stage Gates**:
Decision points where program/project continues or stops:

**Gate 1: Business Case Approval**:
- Review: Business case, budget, roadmap
- Decision: Proceed to detailed planning OR revise

**Gate 2: Detailed Planning Approval**:
- Review: Detailed project plans, contracts, resources
- Decision: Proceed to execution OR revise

**Gate 3: Design Approval**:
- Review: Architecture design, technical approach
- Decision: Proceed to development OR revise

**Gate 4: Go-Live Approval**:
- Review: Testing results, deployment readiness, training
- Decision: Deploy to production OR delay

**Gate 5: Post-Implementation Review**:
- Review: Benefits realized, lessons learned
- Decision: Close project OR continue support

**ARB Review Cadence**:
- **Per Project**: At key milestones (design, pre-deployment)
- **Program Level**: Quarterly (portfolio review)
- **Ad-Hoc**: For major architecture decisions or issues

**Decision-Making Authority (RACI)**:
```
Decision Type          | Steering | ARB | PMO | PM
──────────────────────┼──────────┼─────┼─────┼────
Budget Approval        | A        | C   | R   | I
Architecture Approach  | I        | A   | C   | R
Project Scope Change   | A        | C   | R   | R
Resource Allocation    | C        | C   | A   | R
Technical Standards    | I        | A   | C   | C
```

**Governance Meetings**:
- Steering Committee: Quarterly
- ARB: Monthly (or as needed per project)
- PMO: Weekly
- Project Reviews: Monthly (or per project cadence)

**Output**: Governance-Framework.md + Meeting-Schedule.md + Decision-Authority-Matrix.md

### Step 10: Stakeholder Approval and Communication
**Duration**: 3-5 days

**Activities**:
1. Create roadmap presentation
2. Develop communication plan
3. Prepare executive summary
4. Present to steering committee
5. Present to ARB
6. Conduct stakeholder briefings
7. Address feedback and questions
8. Obtain formal approval
9. Communicate approved roadmap
10. Initiate first work packages

**Roadmap Presentation Contents**:

1. **Executive Summary** (5 slides):
   - Current state challenges
   - Target state vision
   - Transformation approach (3-5 key initiatives)
   - Investment required ($X over Y years)
   - Expected benefits and timeline

2. **Business Case** (5 slides):
   - Strategic alignment
   - Business value and ROI
   - Risk of not transforming
   - Success metrics

3. **Roadmap Overview** (3 slides):
   - Timeline with plateaus
   - Key work packages
   - Major milestones

4. **Investment and Resources** (2 slides):
   - Budget by year/quarter
   - Resource requirements
   - Funding approach

5. **Governance and Risk** (2 slides):
   - Governance structure
   - Key risks and mitigations
   - Success factors

6. **Next Steps** (1 slide):
   - Immediate actions
   - Decision needed
   - Timeline to start

**Communication Plan**:

**Stakeholder Groups**:
- **Executives**: Business case, ROI, timeline
- **Business Leaders**: Impact on operations, change management
- **IT Teams**: Technical approach, responsibilities
- **Employees**: What's changing, when, support available

**Communication Channels**:
- Executive presentations
- Town hall meetings
- Email updates
- Intranet/portal
- Team meetings
- Workshops

**Communication Frequency**:
- **Pre-Approval**: Frequent (building support)
- **Post-Approval**: Quarterly (major updates)
- **During Execution**: Monthly (progress updates)
- **Ad-Hoc**: As needed (major changes, issues)

**Approval Process**:
1. Steering Committee review → Approve/Request Changes
2. Address feedback → Revise roadmap
3. ARB review → Technical approval
4. Finance review → Budget approval
5. Formal sign-off → Document approval
6. Communicate to organization → Launch

**Handoff to BMAD**:

**CRITICAL: Work Package → PRD Handoff**

Once roadmap is approved, work packages are handed to BMAD PM Agent:

```
Architecture Roadmap Approved
  ↓
WP-01: Customer Data Platform
  ↓ (Hand off to PM Agent)
@pm create PRD for WP-01
  ↓ (PM Agent creates)
PRD-01: Customer MDM System
  ↓ (Standard BMAD workflow)
@architect design solution
@analyst create stories
@sm plan sprints
@developer implement
@qa test
  ↓ (Deployment)
Production Release → Capability Improved → WP-01 Complete
```

**PM Agent Context Auto-Loaded**:
When user mentions WP-XX, PM Agent automatically loads:
- Work package definition (WP-XX.md)
- Related capability map entries
- Architecture roadmap context
- Related architecture principles
- Relevant ADRs
- RAID log entries for this WP

**Output**: Roadmap-Presentation.pptx + Communication-Plan.md + Approval-Record.md

## Outputs

### Primary Deliverables
1. **Transition-Architecture-Definitions.md**: Intermediate architecture states
2. **Work-Package-Definitions/**: Directory with WP-XX.md for each work package
3. **Work-Package-Sequence.md**: Sequencing and dependencies
4. **Project-Pipeline.md**: Implementation projects derived from work packages
5. **Migration-Timeline.drawio**: Gantt chart or roadmap visualization
6. **Resource-Plan.md**: Resource requirements by period
7. **Budget-Plan.md**: Cost estimates by work package and period
8. **RAID-Log.md**: Risks, Assumptions, Issues, Dependencies
9. **Success-Metrics.md**: KPIs and measurement approach
10. **Governance-Framework.md**: Governance structure and processes
11. **Architecture-Roadmap.md**: Comprehensive roadmap document
12. **Roadmap-Presentation.pptx**: Executive presentation

### Supporting Artifacts
- Transition architecture models (ArchiMate)
- Dependency diagrams
- Resource loading charts
- Financial summaries
- Communication materials
- Approval documentation

## Duration
**Total**: 5-7 weeks

## Success Criteria
- [ ] Transition architectures defined
- [ ] All gaps grouped into work packages
- [ ] Work packages sequenced with dependencies
- [ ] Implementation projects defined
- [ ] Migration timeline created
- [ ] Resources and costs estimated
- [ ] RAID log complete
- [ ] Success metrics defined
- [ ] Governance framework established
- [ ] Stakeholder approval obtained
- [ ] First work packages ready to hand off to BMAD
- [ ] Communication plan executed

## Next Steps
After roadmap approval:
1. **Hand off Wave 1 work packages to BMAD PM Agent**
2. Initiate first projects (detailed planning)
3. Begin vendor selection processes (if needed)
4. Start architecture runway preparation
5. Initiate change management activities
6. Establish governance cadence
7. Begin monitoring and reporting

**BMAD Handoff Process**:
```bash
# User initiates handoff to PM Agent
@pm create PRD for WP-01

# PM Agent automatically:
# 1. Loads WP-01.md (work package definition)
# 2. Loads Architecture-Roadmap.md (context)
# 3. Loads Capability-Map.md (capability details)
# 4. Loads Architecture-Principles.md (constraints)
# 5. Loads related ADRs (technical decisions)
# 6. Creates PRD-01.md with EA context embedded

# Standard BMAD workflow continues:
@architect design solution  # Auto-loads technical standards
@analyst create stories      # Auto-loads business architecture
@sm plan sprint              # Continues with implementation
```

## Tips for Success

### Transition Architectures
- Don't over-design transition states
- Focus on business value at each plateau
- Ensure each plateau is stable and deliverable
- Keep number of plateaus manageable (3-4 typical)

### Work Package Definition
- Make packages business-focused (not just technical)
- Size appropriately (3-9 months typical)
- Ensure clear business value per package
- Define success criteria measurably
- Link to business drivers and capabilities

### Sequencing
- Balance quick wins with strategic initiatives
- Consider dependencies carefully
- Don't overload organization (change capacity)
- Build in buffer time (things take longer)
- Validate sequence with resource constraints

### Cost Estimation
- Use ROM early (±50% acceptable)
- Benchmark against similar projects
- Include contingency reserves
- Consider total cost of ownership
- Factor in organizational change costs

### Governance
- Keep governance lightweight initially
- Focus on value-add (not bureaucracy)
- Establish clear decision-making authority
- Regular cadence but not excessive meetings
- Escalate issues early

## Common Challenges

### Challenge: Too Many Work Packages
**Solution**:
- Consolidate related packages
- Defer lower-priority packages
- Use program structure (one program, multiple sub-projects)
- Phase over longer timeline

### Challenge: Everything Must Be Done Immediately
**Solution**:
- Show resource and budget constraints clearly
- Use prioritization framework (business value)
- Demonstrate risks of doing too much
- Phase into multiple waves
- Get executive alignment on trade-offs

### Challenge: Unclear Dependencies
**Solution**:
- Facilitate dependency mapping workshops
- Use visual dependency diagrams
- Document assumptions where unclear
- Plan to refine during execution
- Build in buffers for dependency uncertainties

### Challenge: Unrealistic Timeline
**Solution**:
- Use benchmarks from similar organizations
- Factor in organizational change capacity
- Include buffer time (20-30%)
- Show trade-offs (timeline vs. scope vs. cost)
- Be transparent about risks

### Challenge: Lack of Funding
**Solution**:
- Show ROI and business case clearly
- Prioritize ruthlessly (must-haves only)
- Phase over multiple budget cycles
- Consider alternative funding (CapEx vs. OpEx)
- Explore vendor financing options

## References
- TOGAF 10: Phase E - Opportunities and Solutions
- TOGAF 10: Phase F - Migration Planning
- ArchiMate 3.2: Implementation & Migration Layer
- Program Management Body of Knowledge (PMBoK)
- SAFe Program Increment Planning

## Template Files
Located in `_bmad/modules/bmea/templates/ea-templates/`:
- Architecture-Roadmap-template.md
- RAID-Log-template.md
- Requirements-EA-template.md (for work package requirements)

## ArchiMate Templates
Located in `_bmad/modules/bmea/templates/archimate/`:
- archimate-customer-template-v2.drawio (Implementation & Migration layer)
- Use Plateau, Work Package, Deliverable, Implementation Event elements

## Integration with BMAD

**CRITICAL INTEGRATION POINT**: EA Roadmap → BMAD Implementation

The EA roadmap workflow is the bridge from strategic EA planning to tactical BMAD implementation:

**Work Package Definition (WP-XX.md) Structure**:
```markdown
# WP-01: Customer Data Platform

## Business Objective
Implement customer master data management to create single source of truth for customer data.

## Gaps Addressed
- GAP-15: Customer data silos (data in 5 systems)
- GAP-23: Customer data quality (40% duplicate records)
- GAP-31: No customer golden record

## Capabilities Improved
- Capability 2.1.1 (Customer Data Capture): L2 → L4
- Capability 2.1.2 (Customer Profile Management): L1 → L3

## Success Criteria
- [X] Single customer database (all sources consolidated)
- [X] < 2% duplicate customer records
- [X] 360° customer view available to all systems

## BMAD Handoff
**PM Agent Context**: This work package becomes PRD-01
**Business Context**: See Business-Architecture.md Section 2.1
**Technical Constraints**: See Architecture-Principles.md + ADR-042 (Data Governance)
**Requirements**: See Requirements-WP01.md
```

**Document Discovery Auto-Loading**:
When PM creates PRD from work package:
```
User: @pm create PRD for WP-01

PM Agent Context Auto-Loaded:
1. WP-01.md (work package definition)
2. Architecture-Roadmap.md (roadmap context)
3. Capability-Map.md (capabilities 2.1.1, 2.1.2)
4. Business-Architecture.md (Section 2.1)
5. Architecture-Principles.md (data governance)
6. ADR-042.md (data governance decisions)
7. Requirements-WP01.md (FR, NFR, UC)
8. RAID-Log.md (risks related to WP-01)

PM Agent Creates:
PRD-01: Customer MDM Platform
- References: WP-01, Capability 2.1.1, 2.1.2
- Constrained by: Architecture-Principles, ADR-042
- Success Criteria: From WP-01
- Requirements: From Requirements-WP01.md
```

**Traceability Chain**:
```
Business Goal → Capability Gap → Work Package → PRD → Epic → Story → Code → Gap Closed
     ↓              ↓               ↓            ↓      ↓      ↓      ↓         ↓
 Improve CX    CDP L1→L4         WP-01       PRD-01  EP-5   US-42  commit  Capability L4
```

**Progress Tracking**:
- Work Package Status: Not Started / In Progress / Complete
- PRD Status: Links to work package
- Sprint Progress: Visible in BMAD dashboards
- Capability Maturity: Tracked and updated
- Business Value: Measured against KPIs

**Continuous Governance**:
- ARB reviews architecture compliance during BMAD implementation
- PM references work package for business case and priorities
- Architect enforces principles and ADRs during design
- SM monitors work package success criteria during sprints
- Steering committee reviews progress against roadmap quarterly

---

**Workflow Type**: Planning  
**Frequency**: Every 2-3 years, or with major strategic change  
**Complexity**: Very High  
**Stakeholder Involvement**: Very High  
**TOGAF Phases**: E - Opportunities and Solutions, F - Migration Planning
