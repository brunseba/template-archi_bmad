# EA Vision Workflow

## Overview
Create Enterprise Architecture Vision that defines the strategic direction, scope, and high-level approach for the architecture development cycle. This is TOGAF Phase A - Architecture Vision.

## Agent
**Enterprise Architect**

## Workflow ID
`*ea-vision`

## Purpose
Establish clear vision for architecture initiative, secure stakeholder buy-in, and define scope and approach for architecture development.

## TOGAF Phase
**Phase A** - Architecture Vision

## Prerequisites
- EA initialization completed (`*ea-init`)
- Business strategy understood
- Key stakeholders identified
- Architecture principles established

## Inputs
- Business strategy and goals
- EA-Scope.md (from ea-init)
- Stakeholder-Register.md
- Architecture-Principles.md
- Current business challenges and opportunities
- Strategic initiatives

## Process Steps

### Step 1: Understand Business Context
**Duration**: 4-6 hours

**Activities**:
1. Review business strategy documents
2. Interview executive sponsors
3. Identify strategic business drivers
4. Understand competitive landscape
5. Document current business challenges
6. Identify business opportunities

**Key Business Drivers**:
- Revenue growth targets
- Cost reduction goals
- Market expansion plans
- Regulatory compliance requirements
- Digital transformation initiatives
- Customer experience improvements
- Operational efficiency goals

**Questions to Explore**:
- What are the top 3-5 strategic priorities?
- What business challenges is the organization facing?
- What opportunities exist in the market?
- What are the competitive pressures?
- What regulatory changes are coming?
- What customer expectations are changing?

**Output**: Business-Drivers.md

### Step 2: Define Architecture Vision Statement
**Duration**: 3-4 hours

**Activities**:
1. Draft vision statement
2. Link vision to business strategy
3. Define architecture objectives
4. Identify target outcomes
5. Set measurable goals
6. Get stakeholder feedback
7. Refine and finalize

**Vision Statement Components**:
- **Purpose**: Why this architecture initiative exists
- **Scope**: What it will cover
- **Target State**: Where we want to be
- **Benefits**: Value it will deliver
- **Timeline**: When outcomes will be realized

**Example Vision Structure**:
```
We will create a [flexible/integrated/customer-centric] architecture that enables
[key business capability] through [approach/technology/method], delivering 
[measurable benefit] by [timeframe].
```

**Output**: Architecture-Vision-Statement.md

### Step 3: Define Architecture Scope
**Duration**: 2-3 hours

**Activities**:
1. Confirm architectural domains (Business, Data, Application, Technology)
2. Define depth and breadth of coverage
3. Identify focus areas and priorities
4. Define what's in scope and out of scope
5. Establish time boundaries (current state baseline, target state date)
6. Define geographic boundaries if applicable

**Scope Dimensions**:
- **Domains**: Which architecture domains (all 4 or subset)?
- **Breadth**: Enterprise-wide or specific business units?
- **Depth**: High-level or detailed?
- **Timeframe**: Baseline date and target date
- **Systems**: All systems or specific applications?

**Output**: Updated EA-Scope.md

### Step 4: Identify Stakeholders and Concerns
**Duration**: 3-4 hours

**Activities**:
1. Review stakeholder register
2. Conduct stakeholder interviews
3. Document each stakeholder's concerns
4. Categorize concerns (strategic, operational, technical, compliance)
5. Prioritize concerns
6. Map concerns to architecture viewpoints
7. Create stakeholder influence/interest matrix

**Stakeholder Concerns Categories**:
- **Strategic**: Business alignment, competitive advantage, ROI
- **Operational**: Efficiency, reliability, usability, productivity
- **Technical**: Performance, scalability, security, integration, maintainability
- **Compliance**: Regulatory requirements, standards, policies
- **Financial**: Cost, budget, TCO, business case
- **Organizational**: Change impact, skills, resources, governance

**Concern Mapping**:
Map each concern to TOGAF viewpoints:
- Business Viewpoint
- Application Viewpoint
- Technology Viewpoint
- Information Viewpoint
- Security Viewpoint

**Output**: Stakeholder-Concerns.md

### Step 5: Create High-Level Solution Concept
**Duration**: 4-6 hours

**Activities**:
1. Develop conceptual architecture
2. Identify key capabilities required
3. Define major architecture components
4. Show how solution addresses business drivers
5. Illustrate key architectural principles applied
6. Create high-level diagrams (ArchiMate Strategy layer)
7. Identify technology approach (cloud, on-premise, hybrid)

**Solution Concept Elements**:
- **Business Capabilities**: What capabilities are needed
- **Application Components**: Major systems/applications
- **Technology Infrastructure**: High-level technology approach
- **Data Strategy**: How data will be managed
- **Integration Approach**: How components will connect

**ArchiMate Models to Create**:
- Strategy layer: Goals, outcomes, capabilities
- High-level business layer: Key processes and services
- Conceptual application layer: Major application domains
- Technology layer: Infrastructure approach

**Output**: Solution-Concept.md + Conceptual-Architecture.archimate

### Step 6: Define Architecture Scope and Constraints
**Duration**: 2-3 hours

**Activities**:
1. Document assumptions
2. Identify constraints (technical, financial, organizational)
3. Note dependencies (external systems, vendors, regulations)
4. Define risks
5. Identify issues requiring resolution
6. Document decisions made

**Types of Constraints**:
- **Budget**: Available funding
- **Timeline**: Required delivery dates
- **Technology**: Existing investments, approved technologies
- **Organizational**: Skills, structure, culture
- **Regulatory**: Compliance requirements
- **Vendor**: Existing contracts and relationships

**Output**: Architecture-Constraints.md

### Step 7: Create Work Plan and Next Steps
**Duration**: 2-3 hours

**Activities**:
1. Identify subsequent ADM phases to execute
2. Define approach (iterative, full cycle, focused)
3. Estimate effort and duration
4. Identify resources needed
5. Create high-level schedule
6. Define deliverables for each phase
7. Establish milestones and checkpoints

**ADM Phases to Plan**:
- Phase B: Business Architecture
- Phase C: Information Systems Architecture (Data + Application)
- Phase D: Technology Architecture
- Phase E: Opportunities and Solutions
- Phase F: Migration Planning

**Output**: Architecture-Work-Plan.md

### Step 8: Obtain Approval to Proceed
**Duration**: 2-4 hours + meeting time

**Activities**:
1. Prepare executive presentation
2. Document Statement of Architecture Work
3. Present vision to sponsors and governance body
4. Address questions and concerns
5. Refine based on feedback
6. Obtain formal approval
7. Communicate approval to stakeholders

**Approval Package**:
- Architecture Vision presentation
- Business case (if required)
- Statement of Architecture Work
- Resource requirements
- Timeline and milestones
- Risk assessment

**Output**: Statement-of-Architecture-Work.md + Approval documentation

## Outputs

### Primary Deliverables
1. **Business-Drivers.md**: Strategic drivers and business context
2. **Architecture-Vision-Statement.md**: Clear vision statement
3. **EA-Scope.md**: Updated scope definition
4. **Stakeholder-Concerns.md**: Complete stakeholder concerns analysis
5. **Solution-Concept.md**: High-level conceptual solution
6. **Conceptual-Architecture.archimate**: Visual architecture models
7. **Architecture-Constraints.md**: Assumptions, constraints, dependencies
8. **Architecture-Work-Plan.md**: Plan for subsequent ADM phases
9. **Statement-of-Architecture-Work.md**: Formal approval document

### Supporting Artifacts
- Executive presentation deck
- Stakeholder communication materials
- Business case (if required)
- Risk register
- Decision log

## Duration
**Total**: 2-4 weeks

## Success Criteria
- [ ] Business drivers clearly documented
- [ ] Vision statement articulated and compelling
- [ ] Stakeholder concerns captured and prioritized
- [ ] Solution concept defined at high level
- [ ] Constraints and assumptions documented
- [ ] Work plan created for subsequent phases
- [ ] Executive approval obtained
- [ ] Stakeholders aligned on vision and approach

## Next Steps
After completing EA vision:
1. Execute architecture development phases:
   - `*business-architecture` (Phase B)
   - `*target-architecture` (Phases C-D)
   - `*gap-analysis` and `*ea-roadmap` (Phases E-F)
2. Conduct capability assessment: `*capability-assessment`
3. Engage stakeholders: `*plan-communication`

## Tips for Success

### Vision Statement
- Make it inspiring and achievable
- Link directly to business strategy
- Make it measurable
- Keep it concise (1-2 paragraphs)
- Use business language, not technical jargon
- Focus on outcomes, not solutions

### Stakeholder Engagement
- Interview key stakeholders individually first
- Use workshops for alignment sessions
- Address concerns explicitly in vision
- Show how architecture solves their problems
- Build coalition of supporters
- Identify and manage resistance early

### Solution Concept
- Keep it high-level (avoid premature detail)
- Focus on capabilities, not specific technologies
- Show how it addresses business drivers
- Illustrate key architectural decisions
- Use visual models (ArchiMate)
- Make it easy to understand

### Approval Process
- Know your audience (executives vs. technical)
- Lead with business value and ROI
- Be transparent about risks and constraints
- Have backup slides for deep-dive questions
- Practice the presentation
- Be prepared to adjust based on feedback

## Common Challenges

### Challenge: Vague Business Strategy
**Solution**:
- Work with strategy team to clarify
- Interview executives to understand intent
- Use proxy strategies if needed (industry trends, competitive analysis)
- Document assumptions explicitly

### Challenge: Too Many Stakeholder Concerns
**Solution**:
- Prioritize concerns (critical vs. important vs. nice-to-have)
- Group similar concerns
- Address critical concerns in vision
- Defer lower-priority concerns to later phases
- Be explicit about what won't be addressed

### Challenge: Lack of Executive Engagement
**Solution**:
- Escalate through sponsor
- Show business impact of lack of engagement
- Adjust schedule to accommodate exec calendars
- Use one-on-one meetings instead of large sessions
- Demonstrate quick wins to build credibility

### Challenge: Scope Creep
**Solution**:
- Be explicit about what's in and out of scope
- Document scope changes formally
- Assess impact of scope changes on timeline/resources
- Get approval for scope changes from governance
- Use "parking lot" for out-of-scope items

## References
- TOGAF 10: Phase A - Architecture Vision
- TOGAF 10: Stakeholder Management
- TOGAF 10: Architecture Principles
- ArchiMate 3.2: Strategy Layer
- ArchiMate 3.2: Motivation Elements

## Template Files
Located in `_bmad/modules/bmea/templates/ea-templates/`:
- EA-Vision-template.md
- Business-Drivers-template.md
- Solution-Concept-template.md
- Statement-of-Architecture-Work-template.md

## ArchiMate Templates
Located in `_bmad/modules/bmea/templates/archimate/`:
- archimate-customer-template-v2.drawio (use Strategy layer tab)
- TOGAF template for Architecture Vision diagrams

## Integration with BMAD
The Architecture Vision defines the strategic direction that will guide all subsequent architecture and development work. Vision elements (business drivers, capabilities, principles) become context for BMAD agents throughout the development lifecycle.

---

**Workflow Type**: Strategic Planning  
**Frequency**: Once per architecture cycle (12-24 months), or per major initiative  
**Complexity**: Medium-High  
**Stakeholder Involvement**: Very High  
**TOGAF Phase**: A - Architecture Vision
