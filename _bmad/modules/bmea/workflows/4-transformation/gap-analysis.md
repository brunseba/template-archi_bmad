# Gap Analysis Workflow

## Overview
Perform comprehensive gap analysis comparing current state architecture to target state architecture, identifying gaps, assessing their impact, and prioritizing transformation initiatives. This is a critical bridge between architecture design and transformation planning.

## Agent
**Enterprise Architect**

## Workflow ID
`*gap-analysis`

## Purpose
Systematically compare current and target architectures across all domains (business, data, application, technology), identify and categorize gaps, assess their business impact, and create a prioritized transformation backlog that feeds into roadmap planning.

## TOGAF Phase
**Phase E** (partial) - Opportunities and Solutions

## Prerequisites
- Capability assessment completed (`*capability-assessment`)
- Business architecture defined (`*business-architecture`)
- Target architecture defined (`*target-architecture`)
- Architecture principles established
- Current state documented (at least at high level)

## Inputs
- Capability-Maturity-Assessment.md (current state)
- Capability-Map.md (target capabilities)
- Business-Architecture.md (target business)
- Target-Architecture.md (data/app/tech target)
- Current architecture documentation
- Business-Drivers.md (strategic priorities)
- Architecture-Principles.md

## Process Steps

### Step 1: Baseline Current State Architecture
**Duration**: 3-5 days

**Activities**:
1. Document current state business architecture
2. Document current state application landscape
3. Document current state data architecture
4. Document current state technology infrastructure
5. Identify current capability maturity levels
6. Document current processes and services
7. Create current state architecture models
8. Validate current state with stakeholders

**Current State Elements to Document**:

**Business Architecture (Current)**:
- Current operating model
- Existing business processes (as-is)
- Current organization structure
- Business services currently provided
- Business objects/data currently managed

**Application Architecture (Current)**:
- Application inventory (all systems)
- Application dependencies and integrations
- Application age and technical debt
- Application business criticality
- Application licenses and vendors

**Data Architecture (Current)**:
- Current data sources and systems of record
- Data silos and redundancy
- Data quality issues
- Data governance maturity
- Data integration landscape

**Technology Architecture (Current)**:
- Infrastructure inventory (servers, storage, network)
- Technology stack (languages, frameworks, platforms)
- Deployment patterns (on-premise, cloud, hybrid)
- Technical debt and obsolescence
- Monitoring and operational maturity

**Documentation Approach**:
- Use interviews and workshops
- Review existing documentation (if available)
- Conduct technical assessments
- Document "as-is" not "as-documented"
- Focus on facts, not opinions
- Identify pain points and issues

**Output**: Current-State-Architecture.md + Current-State-Models.drawio

### Step 2: Compare Current vs Target
**Duration**: 3-4 days

**Activities**:
1. Compare business capabilities (current vs target maturity)
2. Compare business processes (current vs target)
3. Compare application landscape (current vs target)
4. Compare data architecture (current vs target)
5. Compare technology architecture (current vs target)
6. Map current components to target components
7. Identify components to retire, retain, transform, replace
8. Create gap analysis matrices

**Comparison Dimensions**:

**Capability Maturity Gaps**:
- Current maturity level (L1-5)
- Target maturity level (L1-5)
- Maturity gap (target - current)
- Strategic importance
- Priority for improvement

**Business Process Gaps**:
- Missing processes (not exist in current state)
- Process inefficiencies (exist but inefficient)
- Process automation opportunities
- Process standardization needs
- Process digitalization gaps

**Application Gaps**:
- Missing applications (functionality not available)
- Redundant applications (multiple systems, same function)
- Outdated applications (technical debt)
- Integration gaps (systems don't integrate)
- Build vs. buy decisions (should we build or buy)

**Data Gaps**:
- Missing data (needed but not captured)
- Data quality issues (inaccurate, incomplete)
- Data silos (not shared across systems)
- Data governance gaps (no ownership, standards)
- Master data management gaps

**Technology Gaps**:
- Infrastructure capacity gaps (insufficient compute/storage)
- Technology obsolescence (unsupported versions)
- Cloud readiness gaps (not cloud-native)
- Security gaps (vulnerabilities, compliance)
- DevOps maturity gaps

**Comparison Matrix Example**:
```
Current State | Target State | Gap Type | Action
─────────────────────────────────────────────────
Manual CRM    | Automated CRM| New      | Build/Buy
3 Order Sys   | 1 Order Sys  | Redundant| Consolidate
No MDM        | Customer MDM | Missing  | Implement
On-Prem       | Cloud-Native | Transform| Migrate
```

**Output**: Gap-Analysis-Matrix.md + Comparison-Models.drawio

### Step 3: Identify Gaps
**Duration**: 2-3 days

**Activities**:
1. List all identified gaps
2. Describe each gap clearly
3. Document gap context (why it exists)
4. Identify gap owner (who's responsible)
5. Link gaps to business drivers
6. Link gaps to architecture principles
7. Document gap dependencies
8. Create comprehensive gap register

**Gap Identification Categories**:

**Missing Capabilities**:
- Business capabilities that don't exist
- Application functionality not available
- Data not captured or managed
- Infrastructure not provisioned

**Maturity Gaps**:
- Capabilities exist but are immature
- Processes are manual (should be automated)
- Data quality is poor (should be high quality)
- Technology is outdated (should be modern)

**Performance Gaps**:
- Capabilities exist but underperform
- Applications are slow or unreliable
- Data is stale or inaccurate
- Infrastructure doesn't scale

**Compliance Gaps**:
- Regulatory requirements not met
- Security standards not satisfied
- Audit requirements not fulfilled
- Privacy requirements not addressed

**Integration Gaps**:
- Systems don't communicate
- Data isn't shared
- Processes aren't connected
- APIs don't exist or are inadequate

**Gap Description Template**:
```
Gap ID: GAP-XXX
Gap Name: [Clear, concise name]
Description: [What is the gap]
Current State: [What we have today]
Target State: [What we need]
Gap Type: [Missing/Maturity/Performance/Compliance/Integration]
Business Impact: [How it affects business]
Linked to: [Business drivers, capabilities, principles]
Dependencies: [Prerequisites or related gaps]
Owner: [Business/IT owner]
```

**Output**: Gap-Register.md (comprehensive list)

### Step 4: Categorize Gaps
**Duration**: 2-3 days

**Activities**:
1. Categorize gaps by domain (business/data/app/tech)
2. Categorize gaps by type (missing/maturity/performance/etc.)
3. Categorize gaps by action (build/buy/retire/transform)
4. Tag gaps with business drivers
5. Tag gaps with capabilities impacted
6. Create gap categorization matrix
7. Identify gap clusters (related gaps)

**Domain Categorization**:
- **Business**: Processes, services, organization
- **Data**: Data entities, quality, governance
- **Application**: Systems, functionality, integration
- **Technology**: Infrastructure, platforms, tools
- **Cross-Cutting**: Security, governance, compliance

**Action Categorization**:
- **Build**: Develop new capability internally
- **Buy**: Purchase commercial solution
- **Partner**: Use SaaS or managed service
- **Transform**: Modify existing system/process
- **Replace**: Retire old, implement new
- **Retire**: Decommission without replacement
- **Retain**: Keep as-is (not a gap)

**Gap Tagging**:
Tag each gap with:
- Business driver (which strategic objective)
- Capability impacted (capability ID)
- Architecture principle (if related)
- Regulatory requirement (if compliance gap)
- Strategic importance (critical/high/medium/low)

**Gap Clusters**:
Identify related gaps that should be addressed together:
- Customer data gaps (MDM + data quality + integration)
- Legacy modernization (replace app + migrate data + new infrastructure)
- Cloud migration (app refactor + infrastructure + DevOps)

**Output**: Gap-Categorization-Matrix.md + Gap-Clusters.md

### Step 5: Assess Gap Impact
**Duration**: 3-4 days

**Activities**:
1. Assess business impact of each gap
2. Assess technical complexity to close gap
3. Estimate cost to close gap (rough order of magnitude)
4. Estimate timeline to close gap
5. Identify risks of not closing gap
6. Identify risks of closing gap
7. Assess dependencies between gaps
8. Create impact assessment matrix

**Business Impact Assessment**:

**Revenue Impact**:
- Revenue at risk if not addressed
- Revenue opportunity if addressed
- Customer impact (acquisition, retention, satisfaction)

**Cost Impact**:
- Operational costs (inefficiency, manual work)
- Compliance costs (fines, penalties)
- Risk costs (security breaches, outages)

**Strategic Impact**:
- Enables strategic initiative (blocks if not addressed)
- Competitive advantage (differentiation)
- Time to market (speed, agility)

**Operational Impact**:
- Process efficiency (productivity gains)
- Quality improvement (error reduction)
- Risk reduction (security, compliance, resilience)

**Impact Scoring** (1-5 scale):
- **5 - Critical**: Blocks strategic objective, high business risk
- **4 - High**: Significant business impact, competitive disadvantage
- **3 - Medium**: Moderate impact, efficiency/quality issues
- **2 - Low**: Minor inconvenience, small impact
- **1 - Minimal**: Negligible impact

**Technical Complexity Assessment**:

**Complexity Factors**:
- Technical difficulty (simple to very complex)
- Dependencies (number of systems/processes affected)
- Data migration complexity
- Integration complexity
- Organizational change complexity
- Vendor dependency
- Skills availability

**Complexity Scoring** (1-5 scale):
- **5 - Very Complex**: Multiple systems, major change, high risk
- **4 - Complex**: Significant technical challenge, some risk
- **3 - Moderate**: Standard complexity, manageable
- **2 - Simple**: Straightforward technical solution
- **1 - Trivial**: Minimal technical effort

**Cost Estimation**:
Rough order of magnitude (ROM):
- Development/implementation cost
- Infrastructure/platform cost
- License/subscription cost
- Migration cost
- Training cost
- Ongoing operational cost

**Timeline Estimation**:
- Quick win: 1-3 months
- Short term: 3-6 months
- Medium term: 6-12 months
- Long term: 12-24 months
- Strategic: 24+ months

**Output**: Gap-Impact-Assessment.md + Impact-Matrix.md

### Step 6: Define Solution Building Blocks
**Duration**: 2-3 days

**Activities**:
1. Define reusable solution components
2. Map solution building blocks to gaps
3. Identify common patterns across gaps
4. Define standard solutions for gap types
5. Identify opportunities for reuse
6. Document build vs. buy recommendations
7. Create solution building blocks catalog

**Solution Building Blocks (SBBs)**:

**Definition**:
- Reusable architectural components
- Standard solutions to common problems
- Can be physical (app, platform) or logical (pattern, standard)
- Used across multiple projects/work packages

**Types of SBBs**:

**Application Building Blocks (ABBs)**:
- Packaged applications (CRM, ERP, etc.)
- Custom applications or microservices
- Integration platforms
- Data platforms
- AI/ML platforms

**Technology Building Blocks (TBBs)**:
- Cloud platforms (AWS, Azure, GCP)
- Container orchestration (Kubernetes)
- CI/CD platforms
- Monitoring platforms
- Security platforms

**Pattern Building Blocks**:
- Integration patterns (API gateway, event-driven)
- Data patterns (MDM, data lake, CDC)
- Deployment patterns (blue-green, canary)
- Security patterns (zero trust, IAM)

**SBB Documentation**:
```
SBB ID: SBB-XXX
SBB Name: [Clear name]
Type: [ABB/TBB/Pattern]
Description: [What it does]
Addresses Gaps: [Gap IDs]
Build/Buy: [Build internally or buy]
Vendor Options: [If buy, which vendors]
Cost: [ROM cost]
Timeline: [Time to implement]
Dependencies: [Other SBBs required]
Standards: [Standards it implements]
```

**Build vs. Buy Analysis**:

**Build When**:
- Core competency or competitive advantage
- Unique requirements not met by COTS
- Integration with proprietary systems
- Long-term cost advantage

**Buy When**:
- Commodity functionality
- Proven solutions available
- Faster time to market
- Lower total cost of ownership
- Skills not available internally

**Output**: Solution-Building-Blocks.md + Build-Buy-Analysis.md

### Step 7: Prioritize Gaps
**Duration**: 2-3 days

**Activities**:
1. Define prioritization criteria
2. Score gaps against criteria
3. Calculate priority scores
4. Rank gaps by priority
5. Group gaps into waves/phases
6. Consider dependencies and sequencing
7. Validate priorities with leadership
8. Create prioritized transformation backlog

**Prioritization Criteria**:

**Business Value** (40% weight):
- Strategic alignment
- Revenue impact
- Cost reduction
- Risk mitigation
- Customer impact

**Urgency** (20% weight):
- Regulatory deadlines
- Competitive pressure
- Business pain level
- Strategic timeline

**Feasibility** (25% weight):
- Technical complexity
- Cost (affordability)
- Resource availability
- Risk (implementation risk)
- Dependencies

**Architectural Fit** (15% weight):
- Principles compliance
- Reusability potential
- Strategic architecture alignment
- Technical debt reduction

**Priority Scoring Formula**:
```
Priority Score = (Business Value × 0.40) + (Urgency × 0.20) + 
                 (Feasibility × 0.25) + (Architectural Fit × 0.15)
```

**Prioritization Framework** (MoSCoW):
- **Must Have**: Critical, regulatory, high business value, low risk
- **Should Have**: Important, high value, manageable complexity
- **Could Have**: Desirable, good value, lower priority
- **Won't Have (now)**: Defer to future, low priority, high complexity

**Sequencing Considerations**:
- **Quick wins first**: Build momentum, demonstrate value
- **Foundation before dependent**: Infrastructure before applications
- **High value, low complexity**: Maximize ROI early
- **Strategic enablers**: Capabilities that enable other projects
- **Risk reduction**: Address high-risk gaps early

**Transformation Waves**:
- **Wave 1 (0-6 months)**: Quick wins + critical gaps
- **Wave 2 (6-12 months)**: High value gaps + infrastructure
- **Wave 3 (12-18 months)**: Major transformations
- **Wave 4 (18-24 months)**: Strategic initiatives
- **Wave 5 (24+ months)**: Continuous improvement

**Output**: Gap-Prioritization.md + Transformation-Backlog.md

### Step 8: Create Gap Register
**Duration**: 2-3 days

**Activities**:
1. Consolidate all gap analysis artifacts
2. Create comprehensive gap register
3. Document gaps with full details
4. Link gaps to work packages (preview)
5. Create executive summary
6. Prepare gap analysis report
7. Create stakeholder presentations
8. Obtain approval to proceed to roadmapping

**Gap Register Contents**:

**For Each Gap**:
- Gap ID and name
- Description (current → target)
- Domain and category
- Business impact score
- Technical complexity score
- Cost estimate (ROM)
- Timeline estimate
- Priority score and ranking
- Recommended action (build/buy/transform/etc.)
- Solution building blocks
- Dependencies
- Risks
- Owner

**Gap Register Organization**:
- Prioritized list (high to low)
- Grouped by domain (business/data/app/tech)
- Grouped by wave (1-5)
- Grouped by capability
- Filterable by multiple dimensions

**Gap Analysis Report Structure**:
1. **Executive Summary**
   - Key findings (top gaps)
   - Transformation scope and scale
   - Investment requirements
   - Timeline and phases

2. **Current State Assessment**
   - Current architecture overview
   - Key strengths to leverage
   - Major pain points and issues

3. **Target Architecture Overview**
   - Target state vision
   - Key differences from current

4. **Gap Analysis**
   - Gap summary (count by type/domain)
   - Critical gaps (must address)
   - High-impact gaps
   - Gap clusters

5. **Prioritization**
   - Prioritization approach
   - Transformation waves
   - Quick wins
   - Strategic initiatives

6. **Investment and Timeline**
   - Cost estimates by wave
   - Resource requirements
   - Timeline overview

7. **Risks and Dependencies**
   - Critical dependencies
   - Key risks
   - Mitigation strategies

8. **Next Steps**
   - Roadmap development
   - Work package definition
   - Governance approach

**Approval Requirements**:
- Executive sponsor sign-off
- Architecture Review Board approval
- Transformation governance approval
- Budget and resource commitment

**Output**: Gap-Register.md + Gap-Analysis-Report.md + Executive-Presentation.pptx

## Outputs

### Primary Deliverables
1. **Current-State-Architecture.md**: Documented current state
2. **Gap-Analysis-Matrix.md**: Current vs target comparison
3. **Gap-Register.md**: Comprehensive list of all gaps
4. **Gap-Categorization-Matrix.md**: Gaps organized by domain/type/action
5. **Gap-Impact-Assessment.md**: Business impact and complexity assessment
6. **Solution-Building-Blocks.md**: Reusable solution components
7. **Gap-Prioritization.md**: Prioritized transformation backlog
8. **Transformation-Backlog.md**: Phased list of gaps to address
9. **Gap-Analysis-Report.md**: Comprehensive report for stakeholders

### Supporting Artifacts
- Current state models (ArchiMate or diagrams)
- Comparison matrices
- Impact scoring matrices
- Build vs. buy analysis
- Executive presentation
- Stakeholder validation records

## Duration
**Total**: 3-5 weeks

## Success Criteria
- [ ] Current state architecture documented and validated
- [ ] Comprehensive gap analysis completed (all domains)
- [ ] All gaps categorized and described
- [ ] Business impact assessed for each gap
- [ ] Solution building blocks defined
- [ ] Gaps prioritized and sequenced
- [ ] Transformation waves defined
- [ ] Gap register complete and approved
- [ ] Executive and governance approval obtained
- [ ] Ready to proceed to roadmap planning

## Next Steps
After completing gap analysis:
1. Create transformation roadmap: `*ea-roadmap` (define work packages and timeline)
2. Define work packages for each gap or gap cluster
3. Begin detailed planning for Wave 1 initiatives
4. Start ARB reviews for major initiatives
5. Initiate vendor selection processes (if buy decisions)

## Tips for Success

### Current State Documentation
- Focus on facts, not blame
- Document "as-is" not "as-should-be"
- Identify pain points and issues
- Engage stakeholders for validation
- Don't spend too long on current state (timebox it)

### Gap Identification
- Be comprehensive but not exhaustive
- Focus on strategic gaps (not every small issue)
- Link gaps to business drivers
- Document dependencies clearly
- Group related gaps into clusters

### Impact Assessment
- Use consistent criteria
- Get business input on business impact
- Be realistic about complexity
- Consider total cost of ownership
- Factor in organizational change

### Prioritization
- Link to business strategy (not just technical merit)
- Balance quick wins with strategic initiatives
- Consider dependencies and sequencing
- Get executive alignment early
- Be willing to defer lower-priority gaps

## Common Challenges

### Challenge: Incomplete Current State Knowledge
**Solution**:
- Timebox current state assessment
- Focus on high-level (don't go too deep)
- Accept gaps in current state knowledge
- Document assumptions
- Refine during implementation

### Challenge: Too Many Gaps
**Solution**:
- Focus on strategic gaps (not every issue)
- Consolidate similar gaps
- Group gaps into clusters
- Ruthlessly prioritize
- Phase over multiple years

### Challenge: Everything is High Priority
**Solution**:
- Apply strict prioritization criteria
- Force rank if needed
- Show resource constraints clearly
- Get executive alignment on trade-offs
- Phase initiatives over multiple waves

### Challenge: Disagreement on Priorities
**Solution**:
- Use objective criteria and data
- Facilitate structured decision-making
- Show business value clearly
- Link to strategic objectives
- Escalate to governance if needed
- Accept that some subjectivity is normal

### Challenge: Lack of Cost Data
**Solution**:
- Use rough order of magnitude (ROM)
- Benchmark against similar projects
- Use vendor estimates (if buy)
- Document assumptions
- Refine estimates during roadmap planning

## References
- TOGAF 10: Phase E - Opportunities and Solutions
- TOGAF 10: Gap Analysis Technique
- ArchiMate 3.2: Implementation & Migration Layer (for gap modeling)
- Prioritization frameworks (MoSCoW, WSJF, Cost of Delay)

## Template Files
Located in `_bmad/modules/bmea/templates/ea-templates/`:
- RAID-Log-template.md (for tracking gaps as risks/issues)
- Architecture-Roadmap-template.md (gaps become work packages)

## Integration with BMAD
Gap analysis directly feeds BMAD implementation:

**PM Agent Context**:
- Gap Register → Work package priorities
- Solution Building Blocks → Product features
- Business impact → Business case for PRDs

**Transformation Flow**:
```
Gap-123: Customer MDM capability missing
  ↓ (grouped into work package)
WP-05: Implement Customer Master Data Management
  ↓ (handed to PM)
PRD-05: Customer MDM Platform
  ↓ (BMAD development)
Implementation using BMAD Method
  ↓ (gap closed)
Capability maturity improved (L1 → L3)
```

**Traceability**:
- Gap → Work Package → PRD → Epic → Story → Code → Gap Closure
- Gap Impact → Business Value → KPIs → Measurement

**Gap Register Usage**:
- RAID-Log-template.md tracks gaps as issues/risks
- Architecture-Roadmap-template.md converts gaps to work packages
- PM Agent references gap analysis when creating PRDs
- SM Agent monitors gap closure progress

---

**Workflow Type**: Analysis  
**Frequency**: Every 2-3 years, or when major architecture changes  
**Complexity**: Medium-High  
**Stakeholder Involvement**: High  
**TOGAF Phase**: E - Opportunities and Solutions
