# Business Architecture Workflow

## Overview
Design the target state business architecture defining the operating model, value streams, business processes, organization structure, and business services. This is TOGAF Phase B focusing on the future state business architecture.

## Agent
**Business Architect**

## Workflow ID
`*business-architecture`

## Purpose
Create a comprehensive business architecture that defines how the organization will operate in the target state, including value delivery mechanisms, business capabilities, processes, services, and organizational structures required to achieve strategic objectives.

## TOGAF Phase
**Phase B** - Business Architecture (Target State)

## Prerequisites
- EA vision completed (`*ea-vision`)
- Capability assessment completed (`*capability-assessment`)
- Architecture principles established
- Stakeholder concerns documented
- Business strategy understood

## Inputs
- EA-Vision.md
- Architecture-Principles.md
- Capability-Map.md
- Capability-Maturity-Assessment.md
- Business-Drivers.md
- Stakeholder-Concerns.md
- Current business processes (if documented)
- Industry reference architectures

## Process Steps

### Step 1: Define Target Operating Model
**Duration**: 3-5 days

**Activities**:
1. Define strategic operating model choices
2. Determine organization structure approach
3. Define process standardization vs. flexibility
4. Determine centralization vs. decentralization
5. Define sourcing strategy (internal/external)
6. Document governance and decision rights
7. Create high-level operating model blueprint
8. Validate with leadership

**Operating Model Dimensions**:

**Standardization**:
- **High**: Common processes across organization (efficiency focus)
- **Low**: Diverse processes per business unit (customization focus)

**Integration**:
- **High**: Shared data and systems (coordination focus)
- **Low**: Independent operations (autonomy focus)

**Operating Model Types** (based on standardization + integration):
- **Coordination**: Low standardization, high integration (shared customer data)
- **Diversification**: Low standardization, low integration (holding company)
- **Replication**: High standardization, low integration (franchise model)
- **Unification**: High standardization, high integration (centralized operations)

**Key Decisions**:
- Centralized vs. decentralized functions
- Shared services vs. embedded capabilities
- Geographic operating model
- Customer engagement model
- Channel strategy
- Partner ecosystem approach

**Output**: Target-Operating-Model.md

### Step 2: Design Value Streams
**Duration**: 3-4 days

**Activities**:
1. Identify core value streams (end-to-end)
2. Define value stream stages
3. Map stakeholders involved in each stage
4. Identify capabilities required per stage
5. Document value delivered at each stage
6. Define value stream metrics
7. Create value stream maps (visual)
8. Validate with business stakeholders

**Value Stream Characteristics**:
- End-to-end perspective (trigger to outcome)
- Customer-centric or stakeholder-centric
- Cross-functional (spans organization)
- Measurable value delivery
- Repeatable and optimizable

**Example Value Streams**:
- Customer Acquisition (Marketing → Sales → Onboarding)
- Order-to-Cash (Order → Fulfillment → Payment)
- Service Delivery (Request → Delivery → Closure)
- Product Development (Concept → Launch → Support)
- Incident Resolution (Detection → Resolution → Prevention)

**Value Stream Mapping Elements**:
- **Stages**: Major steps in value delivery
- **Stakeholders**: Who is involved (customer, partners, internal)
- **Capabilities**: What capabilities are exercised
- **Value**: What value is created at each stage
- **Metrics**: How performance is measured (lead time, quality, cost)
- **Pain Points**: Current problems or inefficiencies
- **Opportunities**: Where improvements can be made

**ArchiMate Modeling**:
Use Strategy and Business layers:
- **Value Stream** (strategy layer)
- **Business Process** elements (business layer)
- **Business Actor** and **Business Role**
- **Flow** relationships showing sequence

**Output**: Value-Stream-Maps.drawio + Value-Stream-Definitions.md

### Step 3: Model Business Processes
**Duration**: 5-7 days

**Activities**:
1. Identify key business processes
2. Map processes to capabilities
3. Define process scope and boundaries
4. Document process steps (high-level)
5. Identify process inputs and outputs
6. Define process roles and responsibilities (RACI)
7. Specify process triggers and events
8. Create process models (BPMN or ArchiMate)
9. Validate with process owners

**Process Hierarchy**:
- **Level 0**: Value streams (end-to-end)
- **Level 1**: Core business processes (major functions)
- **Level 2**: Sub-processes (detailed activities)
- **Level 3**: Tasks and activities (if needed for key processes)

**Process Documentation Elements**:
- **Process Name**: Clear, action-oriented (verb-noun)
- **Purpose**: Why this process exists
- **Scope**: What's included/excluded
- **Trigger**: What initiates the process
- **Inputs**: Information or materials needed
- **Activities**: Steps to execute (sequence)
- **Decisions**: Choice points in the process
- **Outputs**: What the process produces
- **Roles**: Who performs each activity (RACI)
- **Systems**: Applications supporting the process
- **Metrics**: How process performance is measured

**ArchiMate Modeling**:
Use Business layer:
- **Business Process** elements
- **Business Service** (what process provides)
- **Business Object** (what process manipulates)
- **Business Actor/Role** (who performs)
- **Triggering** and **Flow** relationships

**Process Prioritization**:
Focus detailed modeling on:
- Processes undergoing transformation
- Processes with significant pain points
- Processes critical to strategic objectives
- Processes with high business value
- Processes requiring compliance

**Output**: Business-Process-Models.drawio + Process-Definitions.md

### Step 4: Define Organization Structure
**Duration**: 2-3 days

**Activities**:
1. Define target organizational structure
2. Identify key roles and responsibilities
3. Map roles to business processes
4. Define reporting relationships
5. Specify decision-making authority
6. Document accountability (RACI matrices)
7. Identify skill requirements per role
8. Address organizational changes from current state
9. Create organization models

**Organizational Elements to Define**:
- **Structure**: Hierarchical, matrix, flat, hybrid
- **Business Units**: Divisions, departments, teams
- **Roles**: Positions with specific responsibilities
- **Locations**: Geographic distribution
- **Reporting**: Solid line, dotted line relationships
- **Governance**: Decision rights and accountability

**RACI Matrix**:
Create RACI for key processes and capabilities:
- **R** (Responsible): Who does the work
- **A** (Accountable): Who approves/owns outcome
- **C** (Consulted): Who provides input
- **I** (Informed): Who needs to know

**Organizational Principles**:
Reference Architecture-Principles.md for:
- Span of control guidelines
- Decision delegation philosophy
- Centralized vs. decentralized functions
- Matrix vs. hierarchical approach

**Change Impact Analysis**:
- Roles to be created
- Roles to be eliminated or changed
- Skills to be developed
- Reporting relationships to change
- Change management implications

**Output**: Organization-Model.md + RACI-Matrix.md

### Step 5: Specify Business Services
**Duration**: 2-3 days

**Activities**:
1. Identify business services offered
2. Define service scope and purpose
3. Document service consumers (internal/external)
4. Specify service interfaces (how consumed)
5. Define service level expectations
6. Map services to capabilities
7. Map services to processes that realize them
8. Create business services catalog
9. Model in ArchiMate

**Business Service Definition**:
- **Service Name**: Clear, customer-facing name
- **Purpose**: What value the service provides
- **Consumers**: Who uses the service
- **Provider**: Which business unit provides it
- **Interface**: How service is accessed (channel, API, portal)
- **Service Level**: Performance expectations (response time, availability)
- **Capabilities Required**: What capabilities enable the service
- **Processes**: Which processes realize the service

**Service Types**:
- **Customer-Facing Services**: Directly consumed by external customers
- **Internal Services**: Consumed by internal business units
- **Shared Services**: Common services used across organization
- **Platform Services**: Foundation services (e.g., identity, payments)

**Example Services**:
- Customer Onboarding Service
- Order Management Service
- Payment Processing Service
- Customer Support Service
- Reporting and Analytics Service

**ArchiMate Modeling**:
- **Business Service** elements (business layer)
- **Serves** relationships to business actors
- **Realizes** by business processes
- **Accesses** business objects (data)

**Output**: Business-Services-Catalog.md

### Step 6: Model Business Objects
**Duration**: 2-3 days

**Activities**:
1. Identify key business objects (entities)
2. Define business object attributes (high-level)
3. Document business object lifecycle
4. Identify relationships between objects
5. Map objects to processes that create/use them
6. Define data ownership and stewardship
7. Create conceptual data model
8. Model in ArchiMate

**Business Objects to Identify**:
- **Core Business Objects**: Customer, Product, Order, Contract, etc.
- **Supporting Objects**: Invoice, Shipment, Payment, etc.
- **Reference Data**: Category, Status, Type, etc.

**Business Object Definition**:
- **Object Name**: Clear business term
- **Definition**: What the object represents
- **Key Attributes**: Important properties (high-level)
- **Lifecycle**: States the object goes through
- **Ownership**: Who is responsible for data quality
- **Relationships**: How it relates to other objects
- **Used By**: Which processes use this object

**Lifecycle States Example** (Order):
- Created → Validated → Approved → Fulfilled → Closed → Archived

**ArchiMate Modeling**:
- **Business Object** elements (business layer)
- **Association** relationships between objects
- **Access** by business processes
- **Represents** by data objects (application layer link)

**Output**: Business-Objects-Model.md + Conceptual-Data-Model.drawio

### Step 7: Create ArchiMate Business Layer Models
**Duration**: 3-4 days

**Activities**:
1. Create business motivation view (goals, outcomes)
2. Create capability realization view
3. Create value stream view
4. Create business process view
5. Create organization view
6. Create business service view
7. Create complete business architecture model
8. Document viewpoints for different stakeholders
9. Validate models with stakeholders

**ArchiMate Business Layer Views**:

**1. Business Motivation View**:
- Stakeholders, Drivers, Goals, Outcomes
- Capabilities required to achieve goals
- Value propositions

**2. Capability Realization View**:
- Capabilities (from capability map)
- Business processes that realize capabilities
- Business services that expose capabilities
- Organizational units responsible

**3. Value Stream View**:
- Value streams (end-to-end)
- Business processes in sequence
- Stakeholders involved
- Value delivered at each stage

**4. Business Process View**:
- Core business processes
- Process decomposition
- Process flow and relationships
- Roles performing processes
- Services provided by processes

**5. Organization View**:
- Business actors (roles, units)
- Relationships and reporting
- Process accountability

**6. Business Service View**:
- Business services offered
- Service consumers
- Processes realizing services
- Business objects accessed

**Viewpoint Selection**:
Tailor views to stakeholder needs:
- **Executive View**: Goals, outcomes, capabilities, value
- **Business Leader View**: Processes, organization, services
- **Process Owner View**: Detailed process, roles, objects
- **Architect View**: Complete model with all relationships

**Output**: Business-Architecture-Models.drawio (ArchiMate)

### Step 8: Validate with Stakeholders
**Duration**: 2-3 days

**Activities**:
1. Prepare validation materials
2. Conduct stakeholder review sessions
3. Walk through business architecture artifacts
4. Gather feedback and questions
5. Address concerns and gaps
6. Refine architecture based on feedback
7. Obtain stakeholder approval
8. Document decisions and assumptions

**Validation Approach**:
- One-on-one reviews with key stakeholders
- Workshop sessions for process validation
- Executive presentation for approval
- Use visual models (easier to understand)
- Focus on value and outcomes
- Address "what's different" explicitly

**Validation Questions**:
- Does this support our strategic objectives?
- Can we realistically implement this?
- What are the risks and dependencies?
- What is the business impact and value?
- What changes from current state?
- What's the timeline and investment required?
- Do we have the capabilities and skills?

**Feedback Incorporation**:
- Document all feedback
- Categorize (major change, minor refinement, clarification)
- Prioritize based on impact
- Update architecture artifacts
- Track decisions in decision log
- Communicate changes to stakeholders

**Output**: Validated Business-Architecture.md + Stakeholder-Approval.md

## Outputs

### Primary Deliverables
1. **Target-Operating-Model.md**: Strategic operating model definition
2. **Value-Stream-Maps.drawio**: End-to-end value stream visualizations
3. **Business-Process-Models.drawio**: Key business process models
4. **Organization-Model.md**: Target organizational structure and roles
5. **Business-Services-Catalog.md**: Complete business services catalog
6. **Business-Objects-Model.md**: Key business entities and relationships
7. **Business-Architecture-Models.drawio**: Complete ArchiMate business layer models
8. **Business-Architecture.md**: Comprehensive business architecture document

### Supporting Artifacts
- Process definitions (detailed for key processes)
- RACI matrices
- Decision logs
- Stakeholder validation records
- Change impact analysis
- ArchiMate viewpoints for different audiences

## Duration
**Total**: 3-6 weeks (depends on scope and complexity)

## Success Criteria
- [ ] Target operating model defined and agreed
- [ ] Core value streams mapped and validated
- [ ] Key business processes modeled
- [ ] Target organization structure defined
- [ ] Business services catalog complete
- [ ] Business objects identified and modeled
- [ ] ArchiMate business layer models created
- [ ] Stakeholder validation and approval obtained
- [ ] Clear linkage to EA vision and capabilities

## Next Steps
After completing business architecture:
1. Design target technology architecture: `*target-architecture` (Phases C-D)
2. Perform gap analysis between current and target: `*gap-analysis`
3. Create transformation roadmap: `*ea-roadmap`
4. Hand off process designs for detailed modeling
5. Begin change impact assessment

## Tips for Success

### Operating Model
- Start with strategy (don't just copy best practices)
- Make explicit choices (standardization, integration, sourcing)
- Link operating model to business strategy and goals
- Consider organizational culture and change capacity
- Be realistic about timeline for transformation

### Value Streams
- Focus on customer value (not internal efficiency alone)
- Keep value streams high-level (5-7 stages typical)
- Involve business stakeholders in mapping
- Identify pain points and opportunities explicitly
- Use value streams to drive process priorities

### Process Modeling
- Don't model everything (focus on strategic processes)
- Keep process models high-level initially
- Use standard notation (BPMN or ArchiMate)
- Document assumptions and decisions
- Validate with process owners and performers

### ArchiMate Modeling
- Start simple, add detail incrementally
- Use viewpoints for different stakeholders
- Keep models clean and readable
- Link business layer to strategy layer (motivation)
- Prepare for application layer linkage (next phase)

## Common Challenges

### Challenge: Too Much Detail Too Soon
**Solution**:
- Focus on strategic and transformational processes first
- Keep models high-level (Level 1-2 processes)
- Defer detailed modeling until implementation
- Use progressive elaboration approach
- Prioritize based on business value

### Challenge: Disagreement on Operating Model
**Solution**:
- Facilitate structured decision-making
- Use tradeoff analysis (pros/cons of options)
- Link choices to business strategy explicitly
- Consider phased approach (evolve operating model)
- Get executive alignment early

### Challenge: Organization Design Resistance
**Solution**:
- Involve stakeholders in design process
- Explain rationale for changes clearly
- Show link to business outcomes
- Address change concerns explicitly
- Phase organizational changes if needed
- Provide transition support plan

### Challenge: Process-Organization Misalignment
**Solution**:
- Processes should follow value streams (not org chart)
- Use RACI to clarify accountability without changing org
- Consider matrix structure if needed
- Align organization to key processes over time
- Accept some misalignment initially

### Challenge: Overwhelming Number of Services
**Solution**:
- Start with customer-facing services
- Add shared services that enable multiple processes
- Consolidate similar services
- Use service hierarchy (composite services)
- Defer detailed service design to later phase

## References
- TOGAF 10: Phase B - Business Architecture
- TOGAF 10: Operating Models
- ArchiMate 3.2: Business Layer
- ArchiMate 3.2: Strategy Layer
- Value Stream Mapping guides
- BPMN 2.0 Specification

## Template Files
Located in `_bmad/modules/bmea/templates/ea-templates/`:
- Business-Architecture-template.md
- Capability-Map-template.md (capability linkage)
- Requirements-EA-template.md (process requirements)

## ArchiMate Templates
Located in `_bmad/modules/bmea/templates/archimate/`:
- archimate-customer-template-v2.drawio (Business layer tabs)
- Use Business Process, Business Service, Business Actor, Business Object elements
- Link to Strategy layer (capabilities, goals)

## Integration with BMAD
Business architecture provides critical context for BMAD development:

**PM Agent Context**:
- Value streams guide epic and feature breakdown
- Business processes provide context for PRDs
- Business services define product boundaries

**Analyst Agent Context**:
- Business processes → user stories
- Business objects → data requirements
- Business services → acceptance criteria

**Architect Agent Context**:
- Business services → application services
- Business objects → data architecture
- Organization model → deployment and access control

**Traceability**:
```
Business Goal → Capability → Value Stream → Business Process → Business Service
  → PRD → Epic → Story → Application Service → Code
```

When implementing in BMAD:
- Business processes become user journeys
- Business services define feature boundaries
- Business objects drive data model design
- Value streams guide product roadmap

---

**Workflow Type**: Design  
**Frequency**: Every 2-3 years, or with major strategic change  
**Complexity**: High  
**Stakeholder Involvement**: Very High  
**TOGAF Phase**: B - Business Architecture (Target State)
