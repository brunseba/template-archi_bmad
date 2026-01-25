---
marp: true
theme: default
paginate: true
backgroundColor: #fff
backgroundImage: url('https://marp.app/assets/hero-background.svg')
style: |
  section {
    font-family: 'Arial', sans-serif;
  }
  .strategy { background-color: #FFF4C3; }
  .business { background-color: #FFE6CC; }
  .application { background-color: #B3E5FC; }
  .technology { background-color: #C8E6C9; }
  .columns { display: flex; gap: 20px; }
  .column { flex: 1; }
  h1 { color: #2c3e50; }
  h2 { color: #34495e; }
  table { font-size: 0.85em; }
---

<!-- _class: lead -->
<!-- _paginate: false -->

# ArchiMate Architecture
## Customer Information Capture

**[Customer Name]**
**[Date]**

---

## Agenda

1. Introduction to ArchiMate
2. Strategy Layer - Goals & Capabilities  
3. Business Layer - Processes & Services
4. Application Layer - Systems & Data
5. Technology Layer - Infrastructure
6. Relationships & Dependencies
7. Next Steps

---

## ArchiMate Framework Overview

<div class="columns">
<div class="column strategy">

### Strategy Layer
Goals, Capabilities, Resources

</div>
<div class="column business">

### Business Layer
Actors, Processes, Services

</div>
</div>

<div class="columns">
<div class="column application">

### Application Layer
Applications, Interfaces, Data

</div>
<div class="column technology">

### Technology Layer
Servers, Networks, Infrastructure

</div>
</div>

---

<!-- _class: strategy -->

## Strategy Layer
### Goals & Capabilities

<div class="columns">
<div class="column">

#### Business Goals
- [Goal 1]
- [Goal 2]
- [Goal 3]

#### Drivers
- [Driver 1]
- [Driver 2]

</div>
<div class="column">

#### Stakeholders
- [Stakeholder 1]
- [Stakeholder 2]
- [Stakeholder 3]

#### Capabilities
- [Capability 1]
- [Capability 2]

</div>
</div>

**Resources:** [List key resources]
**Course of Action:** [Strategic initiatives]

---

<!-- _class: strategy -->

## Strategy Layer - Detailed Questions

### Information to Gather:

1. **Primary Business Goals**
   - Short-term objectives?
   - Long-term vision?

2. **Key Stakeholders**
   - Who are the decision makers?
   - What are their concerns?

3. **Current Drivers**
   - Market pressures?
   - Regulatory requirements?
   - Technology trends?

4. **Strategic Capabilities**
   - What must the organization be able to do?
   - Current maturity level?

---

<!-- _class: business -->

## Business Layer
### Processes & Services

<div class="columns">
<div class="column">

#### Business Actors & Roles
- [Actor 1] - [Role]
- [Actor 2] - [Role]
- [Actor 3] - [Role]

#### Business Processes
- [Process 1]
- [Process 2]
- [Process 3]

</div>
<div class="column">

#### Business Services
- [Service 1]
- [Service 2]
- [Service 3]

#### Business Objects
- [Object 1]
- [Object 2]
- [Object 3]

</div>
</div>

---

<!-- _class: business -->

## Business Layer - Detailed Questions

### Information to Gather:

1. **Business Actors & Roles**
   - Who performs the work?
   - What are their responsibilities?

2. **Core Processes**
   - What are the key business processes?
   - Who owns each process?
   - What are the inputs/outputs?

3. **Business Services**
   - What services are provided to customers?
   - Internal vs external services?
   - SLA requirements?

4. **Business Objects**
   - What are the key data entities?
   - Who owns the data?

---

<!-- _class: application -->

## Application Layer
### Systems & Data

<div class="columns">
<div class="column">

#### Application Components
- [System 1] - [Purpose]
- [System 2] - [Purpose]
- [System 3] - [Purpose]

#### Application Services
- [Service 1]
- [Service 2]

#### Application Interfaces
- [API 1]
- [API 2]

</div>
<div class="column">

#### Data Objects
- [Database 1]
- [Database 2]
- [Data Store 3]

#### Application Functions
- [Function 1]
- [Function 2]
- [Function 3]

</div>
</div>

---

<!-- _class: application -->

## Application Layer - Detailed Questions

### Information to Gather:

1. **Application Components**
   - What systems are in use?
   - Vendor or custom-built?
   - Version and support status?

2. **Integration Points**
   - How do systems communicate?
   - APIs, messaging, file transfer?
   - Real-time vs batch?

3. **Data Architecture**
   - Where is data stored?
   - Data ownership and governance?
   - Data quality issues?

4. **Application Services**
   - What services do applications provide?
   - Dependencies between applications?

---

<!-- _class: technology -->

## Technology Layer
### Infrastructure

<div class="columns">
<div class="column">

#### Infrastructure Nodes
- [Server 1]
- [Server 2]
- [Cloud Service]

#### Devices & Equipment
- [Device 1]
- [Device 2]

#### System Software
- [OS/Platform 1]
- [OS/Platform 2]

</div>
<div class="column">

#### Technology Services
- [Service 1]
- [Service 2]
- [Service 3]

#### Networks & Communication
- [Network 1]
- [Network 2]

#### Artifacts
- [Deployment Package]
- [Configuration]

</div>
</div>

---

<!-- _class: technology -->

## Technology Layer - Detailed Questions

### Information to Gather:

1. **Infrastructure**
   - On-premise, cloud, or hybrid?
   - Server specifications?
   - Capacity and performance?

2. **Network Architecture**
   - Network topology?
   - Bandwidth and connectivity?
   - Security zones?

3. **System Software**
   - Operating systems?
   - Middleware and platforms?
   - Version management?

4. **Technology Services**
   - Infrastructure services provided?
   - Monitoring and management tools?

---

## Relationships & Dependencies

### Key Relationship Types in ArchiMate

| Type | Description | Example |
|------|-------------|---------|
| **Composition** | Element consists of other elements | Process composed of sub-processes |
| **Aggregation** | Elements grouped together | Services aggregated in portfolio |
| **Assignment** | Resource assigned to behavior | Role assigned to process |
| **Realization** | Element realizes another | Process realizes service |
| **Serving** | Element serves another | Application serves process |
| **Access** | Access to data/objects | Process accesses data |
| **Flow** | Transfer between elements | Data flow between processes |
| **Triggering** | Temporal dependency | Event triggers process |
| **Influence** | Impact on another element | Goal influences process |

---

## Relationships - Customer Mapping

### Document Key Relationships

| Source Element | Relationship | Target Element | Description |
|----------------|--------------|----------------|-------------|
| [Element 1] | Serves | [Element 2] | [Details] |
| [Element 3] | Realizes | [Element 4] | [Details] |
| [Element 5] | Assignment | [Element 6] | [Details] |
| [Element 7] | Flow | [Element 8] | [Details] |

**Action:** Fill in actual relationships discovered during the workshop

---

## Cross-Layer View Example

```
Strategy Layer:    [Goal] --------influences------->
                      |
Business Layer:    [Process] ----realizes----> [Service]
                      |                            |
Application Layer: [App] -------serves---------> [Process]
                      |
Technology Layer:  [Server] ----assignment----> [App]
```

**Key Insight:** Understanding how elements across layers relate helps identify dependencies and impact of changes.

---

## Workshop Questionnaire

### Section 1: Business Context
- Organization name and structure
- Business unit / department
- Key stakeholders and roles
- Primary business goals
- Current pain points and challenges

### Section 2: Business Processes
- Core business processes
- Process owners and responsibilities
- Business services provided
- Key business objects and data entities
- Process dependencies and interactions

---

## Workshop Questionnaire (continued)

### Section 3: Application Landscape
- Current applications and systems
- Application owners and vendors
- Integration points and interfaces
- Data stores and databases
- Critical APIs and services

### Section 4: Infrastructure
- Servers and nodes (on-prem/cloud)
- Network architecture
- System software and platforms
- Security components
- Monitoring and management tools

---

## Documentation Best Practices

### During the Workshop:

1. **Be Specific**
   - Use actual names, not generic terms
   - Document versions and owners
   - Note dependencies clearly

2. **Ask "Why"**
   - Understand the purpose of each element
   - Identify business drivers
   - Document constraints

3. **Validate Relationships**
   - Confirm connections between elements
   - Identify critical dependencies
   - Document integration patterns

4. **Capture Context**
   - Record assumptions
   - Note open questions
   - Document decisions made

---

## Common Pitfalls to Avoid

1. **Over-complicating**
   - Start simple, add detail progressively
   - Focus on what matters to stakeholders

2. **Missing Context**
   - Always link to business goals
   - Explain the "why" not just the "what"

3. **Ignoring Relationships**
   - Relationships are as important as elements
   - Document dependencies explicitly

4. **Static Documentation**
   - Architecture evolves
   - Plan for updates and maintenance

---

## ArchiMate Modeling Tips

### Element Naming Conventions:
- **Be consistent:** Use standard naming patterns
- **Be descriptive:** Names should be self-explanatory
- **Be concise:** Avoid overly long names

### Documentation:
- Use properties to capture detailed information
- Add notes for context and decisions
- Link to external documents where appropriate

### Viewpoints:
- Create views for different stakeholders
- Focus each view on specific concerns
- Keep views simple and readable

---

## Next Steps & Action Items

- [ ] Complete information gathering for all layers
- [ ] Validate relationships and dependencies
- [ ] Review with key stakeholders
- [ ] Document assumptions and constraints
- [ ] Define architecture principles
- [ ] Create detailed viewpoint diagrams
- [ ] Identify gaps and improvement opportunities
- [ ] Develop roadmap for changes
- [ ] Schedule follow-up workshop

---

<!-- _class: lead -->

## Thank You

### Questions & Discussion

**Next Steps:**
- Review captured information
- Schedule follow-up sessions
- Begin detailed modeling

**Contact:**
[Your Name]
[Your Email]
[Your Phone]

---

## Appendix: ArchiMate Element Reference

### Strategy Elements
- Resource, Capability, Course of Action
- Stakeholder, Driver, Assessment, Goal, Outcome, Principle, Requirement, Constraint

### Business Elements
- Business Actor, Business Role, Business Collaboration
- Business Process, Business Function, Business Interaction, Business Event, Business Service
- Business Object, Contract, Representation, Product

### Application Elements
- Application Component, Application Collaboration
- Application Function, Application Interaction, Application Process, Application Event, Application Service
- Data Object

---

## Appendix: ArchiMate Element Reference (continued)

### Technology Elements
- Node, Device, System Software, Technology Collaboration
- Path, Communication Network
- Technology Function, Technology Process, Technology Interaction, Technology Event, Technology Service
- Artifact

### Physical Elements
- Equipment, Facility, Distribution Network, Material

### Implementation & Migration Elements
- Work Package, Deliverable, Implementation Event, Plateau, Gap

---

## Appendix: Additional Resources

### ArchiMate Documentation
- **ArchiMate 3.1 Specification:** Official specification from The Open Group
- **Archi Tool:** Free, open-source ArchiMate modeling tool
- **ArchiMate Cookbook:** Practical patterns and examples

### Templates Provided
1. **DrawIO Template:** Visual diagramming with ArchiMate layers
2. **Excel Template:** Structured data collection workbook
3. **PowerPoint Template:** Presentation slides
4. **Marp Template:** This markdown-based presentation

### Online Communities
- ArchiMate Forum
- LinkedIn ArchiMate Groups
- Stack Overflow (archimate tag)
