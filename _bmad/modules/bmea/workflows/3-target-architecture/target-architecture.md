# Target Architecture Workflow

## Overview
Design target state architecture across data, application, and technology domains. This comprehensive workflow covers TOGAF Phases C and D, defining the information systems and technology architecture required to enable the business architecture.

## Agent
**Enterprise Architect**

## Workflow ID
`*target-architecture`

## Purpose
Create detailed target state architecture covering data/information architecture, application architecture, and technology architecture that enables the business architecture and aligns with architecture principles and strategic objectives.

## TOGAF Phase
**Phase C** - Information Systems Architecture (Data + Application)  
**Phase D** - Technology Architecture

## Prerequisites
- EA vision completed (`*ea-vision`)
- Business architecture defined (`*business-architecture`)
- Architecture principles established
- Capability assessment completed (`*capability-assessment`)
- Current state understood

## Inputs
- EA-Vision.md
- Architecture-Principles.md
- Business-Architecture.md
- Capability-Map.md
- Business-Process-Models (from business architecture)
- Business-Services-Catalog.md
- Business-Objects-Model.md
- Current architecture documentation (if available)
- Industry reference architectures
- Technology trends and vendor landscape

## Process Steps

### Step 1: Design Data Architecture
**Duration**: 4-6 days

**Activities**:
1. Review business objects from business architecture
2. Define logical data model (entities and relationships)
3. Define data domains and ownership
4. Specify data governance approach
5. Define data quality requirements
6. Document data integration patterns
7. Define master data management strategy
8. Specify data security and privacy requirements
9. Document data lifecycle management
10. Create ArchiMate data architecture model

**Data Architecture Components**:

**Logical Data Model**:
- Core entities (Customer, Product, Order, etc.)
- Attributes for each entity
- Relationships between entities
- Business rules and constraints
- Cardinality and optionality

**Data Domains**:
Organize data into manageable domains:
- Customer Data (CRM)
- Product Data (PIM)
- Financial Data
- Operational Data
- Analytical Data
- Reference Data

**Data Governance**:
- Data ownership (business data owners)
- Data stewardship (data quality responsibility)
- Data classification (public, internal, confidential, restricted)
- Data retention policies
- Data access controls
- Metadata management

**Data Quality Framework**:
- Accuracy: Correct and reliable
- Completeness: All required data present
- Consistency: Uniform across systems
- Timeliness: Available when needed
- Validity: Conforms to business rules

**Master Data Management (MDM)**:
- Which entities require MDM (customer, product, location)
- Golden record strategy (system of record)
- Data synchronization approach
- Data matching and de-duplication
- MDM governance

**Data Integration Patterns**:
- Batch integration (ETL/ELT)
- Real-time integration (APIs, messaging)
- Event-driven architecture
- Data replication and caching
- Data virtualization

**Data Security & Privacy**:
- Encryption (at rest and in transit)
- Data masking and tokenization
- Privacy by design (GDPR, CCPA compliance)
- Data residency requirements
- Consent management

**Output**: Data-Architecture.md + Logical-Data-Model.drawio

### Step 2: Define Application Architecture
**Duration**: 5-7 days

**Activities**:
1. Identify application components required
2. Map applications to business services
3. Define application composition and boundaries
4. Specify application interfaces
5. Define application integration patterns
6. Document application portfolio strategy (build/buy/partner)
7. Create application architecture diagrams
8. Define application services and APIs
9. Document non-functional requirements
10. Model in ArchiMate (application layer)

**Application Architecture Components**:

**Application Component Identification**:
- Map business services → application services
- Group related functionality into components
- Define component boundaries and responsibilities
- Avoid monolithic components (use bounded contexts)
- Consider microservices vs. modular monolith tradeoffs

**Application Portfolio**:
Categorize applications:
- **Core Systems**: Mission-critical, strategic
- **Supporting Systems**: Important but not differentiating
- **Utility Systems**: Commodity (email, collaboration)
- **Emerging Systems**: New capabilities being developed

**Application Services**:
- Service name and purpose
- Service consumers (internal/external)
- Service operations (methods/endpoints)
- Service contracts (interface definitions)
- Service level requirements (performance, availability)

**Application Integration**:
- API gateway pattern (single entry point)
- Service mesh (microservices communication)
- Message broker (asynchronous integration)
- Integration platform (iPaaS)
- Point-to-point vs. hub-and-spoke

**Build vs. Buy Strategy**:
- **Build**: Core competency, unique requirements, competitive advantage
- **Buy**: Commodity functionality, faster time-to-market, lower TCO
- **Partner/SaaS**: Non-core, best-of-breed, rapid innovation

**Application Principles to Apply**:
Reference Architecture-Principles.md:
- API-first design
- Loose coupling, high cohesion
- Scalability and resilience
- Security by design
- Cloud-native principles (if applicable)

**ArchiMate Modeling**:
Application layer elements:
- **Application Component** (major applications/systems)
- **Application Service** (services exposed)
- **Application Interface** (access points)
- **Data Object** (data managed by applications)
- **Application Collaboration** (interactions)

**Output**: Application-Architecture.md + Application-Architecture-Models.drawio

### Step 3: Design Technology Architecture
**Duration**: 4-6 days

**Activities**:
1. Define infrastructure requirements
2. Specify compute, storage, network architecture
3. Define cloud vs. on-premise strategy
4. Specify platform services (containers, serverless)
5. Define DevOps and deployment architecture
6. Document disaster recovery and high availability
7. Specify monitoring and observability
8. Create technology architecture diagrams
9. Model in ArchiMate (technology layer)

**Technology Architecture Components**:

**Infrastructure Architecture**:
- **Compute**: Servers, VMs, containers, serverless
- **Storage**: Block, file, object storage; databases
- **Network**: LAN, WAN, VPN, CDN, load balancers
- **Facilities**: Data centers, co-location, cloud regions

**Cloud Strategy**:
- **Public Cloud**: AWS, Azure, GCP (multi-cloud or single)
- **Private Cloud**: On-premise infrastructure-as-a-service
- **Hybrid Cloud**: Mix of public and private
- **Multi-Cloud**: Workload distribution across providers

**Platform Services**:
- Container orchestration (Kubernetes)
- Serverless platforms (Lambda, Cloud Functions)
- API management
- Integration platforms
- Monitoring and logging platforms
- CI/CD platforms

**Deployment Architecture**:
- Deployment topology (regions, zones, availability sets)
- Deployment automation (IaC - Terraform, CloudFormation)
- CI/CD pipeline architecture
- Environment strategy (dev, test, staging, prod)
- Blue-green or canary deployments

**High Availability & DR**:
- Redundancy strategy (active-active, active-passive)
- Backup and restore procedures
- Disaster recovery site strategy
- Recovery time objective (RTO)
- Recovery point objective (RPO)
- Business continuity planning

**Observability**:
- Logging architecture (centralized logging)
- Monitoring and alerting
- Application performance monitoring (APM)
- Distributed tracing
- Metrics and dashboards

**ArchiMate Modeling**:
Technology layer elements:
- **Node** (physical or virtual devices)
- **Device** (hardware components)
- **System Software** (OS, middleware, databases)
- **Technology Service** (infrastructure services)
- **Network** (communication infrastructure)
- **Path** (communication paths)

**Output**: Technology-Architecture.md + Technology-Architecture-Models.drawio

### Step 4: Define Integration Architecture
**Duration**: 3-4 days

**Activities**:
1. Identify all integration points
2. Define integration patterns per use case
3. Specify API standards and conventions
4. Define messaging architecture
5. Document data exchange formats
6. Specify integration security
7. Define error handling and retry logic
8. Create integration architecture diagrams
9. Document integration governance

**Integration Architecture Components**:

**Integration Patterns**:
- **Synchronous**: REST APIs, GraphQL
- **Asynchronous**: Message queues, event streams
- **Batch**: ETL/ELT, file transfers
- **Real-time**: WebSockets, Server-Sent Events
- **Orchestration**: Workflow engines, BPM

**API Architecture**:
- API gateway (centralized management)
- API versioning strategy
- API documentation (OpenAPI/Swagger)
- API security (OAuth 2.0, API keys)
- Rate limiting and throttling
- API monitoring and analytics

**Messaging Architecture**:
- Message broker (RabbitMQ, Kafka, Azure Service Bus)
- Topics vs. queues
- Message persistence and delivery guarantees
- Dead letter queues
- Event sourcing and CQRS (if applicable)

**Data Exchange**:
- Data formats (JSON, XML, Protobuf, Avro)
- Schema management and validation
- Data transformation and mapping
- Canonical data model (if hub-and-spoke)

**Integration Security**:
- Authentication (service accounts, certificates)
- Authorization (OAuth scopes, JWT claims)
- Encryption (TLS/SSL for transport)
- API security best practices (OWASP)

**Integration Governance**:
- Integration standards and guidelines
- API approval process
- Change management for interfaces
- Deprecation policy
- Integration testing requirements

**Output**: Integration-Architecture.md + Integration-Patterns.drawio

### Step 5: Specify Security Architecture
**Duration**: 3-5 days

**Activities**:
1. Define security zones and segmentation
2. Specify identity and access management
3. Define authentication and authorization
4. Document encryption requirements
5. Specify threat detection and response
6. Define security monitoring and logging
7. Document compliance requirements
8. Perform threat modeling
9. Create security architecture diagrams
10. Document security controls

**Security Architecture Components**:

**Security Zones**:
- DMZ (demilitarized zone)
- Internal network zones
- Data center zones
- Cloud security groups/VPCs
- Micro-segmentation (zero trust)

**Identity and Access Management (IAM)**:
- User directory (Active Directory, Azure AD, Okta)
- Identity federation (SSO, SAML)
- Multi-factor authentication (MFA)
- Privileged access management (PAM)
- Service identities (service principals)

**Authentication & Authorization**:
- Authentication methods (passwords, certificates, biometrics)
- Authorization model (RBAC, ABAC, ACL)
- Token-based authentication (JWT, OAuth 2.0)
- API security (API keys, OAuth scopes)

**Encryption**:
- Data at rest encryption (databases, files, backups)
- Data in transit encryption (TLS 1.3)
- Key management (KMS, HSM)
- Certificate management

**Threat Detection & Response**:
- Intrusion detection/prevention (IDS/IPS)
- Security information and event management (SIEM)
- Endpoint detection and response (EDR)
- Security orchestration, automation, and response (SOAR)
- Incident response procedures

**Compliance**:
- Regulatory requirements (GDPR, HIPAA, PCI-DSS, SOC 2)
- Security frameworks (NIST, ISO 27001, CIS Controls)
- Audit logging requirements
- Data privacy requirements
- Compliance monitoring and reporting

**Security Controls** (per layer):
- Network security (firewalls, WAF, DDoS protection)
- Application security (OWASP Top 10 mitigation)
- Data security (encryption, masking, access control)
- Identity security (IAM, MFA, privilege management)

**Output**: Security-Architecture.md + Security-Zones.drawio

### Step 6: Document Technology Standards
**Duration**: 2-3 days

**Activities**:
1. Define approved technology stack
2. Specify programming languages and frameworks
3. Define database standards
4. Specify cloud services standards
5. Define DevOps tool standards
6. Document naming conventions
7. Specify versioning and support policies
8. Create technology radar (adopt/trial/assess/hold)
9. Document rationale for technology choices

**Technology Standards to Define**:

**Development Stack**:
- Programming languages (primary and approved)
- Web frameworks (backend and frontend)
- Mobile development frameworks
- Testing frameworks
- Build tools and dependency management

**Data Stack**:
- Relational databases (PostgreSQL, MySQL, SQL Server, Oracle)
- NoSQL databases (MongoDB, Cassandra, Redis)
- Data warehouses (Snowflake, Redshift, BigQuery)
- Data lakes and lakehouses
- Streaming platforms (Kafka, Kinesis)

**Cloud Services**:
- Compute services (EC2, App Service, Cloud Run)
- Storage services (S3, Blob Storage, Cloud Storage)
- Database services (RDS, Cosmos DB, Cloud SQL)
- Serverless services (Lambda, Functions, Cloud Functions)
- AI/ML services

**DevOps Tools**:
- Version control (Git, GitHub/GitLab/Bitbucket)
- CI/CD (Jenkins, GitHub Actions, Azure DevOps, GitLab CI)
- Infrastructure-as-Code (Terraform, CloudFormation, Pulumi)
- Container registry (Docker Hub, ECR, ACR, Artifact Registry)
- Configuration management (Ansible, Chef, Puppet)

**Monitoring & Observability**:
- Application monitoring (Datadog, New Relic, AppDynamics)
- Logging (ELK, Splunk, CloudWatch, Stackdriver)
- Distributed tracing (Jaeger, Zipkin, X-Ray)
- Metrics (Prometheus, Grafana)

**Technology Radar**:
- **Adopt**: Approved for use, supported
- **Trial**: Pilot projects, evaluate before broad adoption
- **Assess**: Investigate, research
- **Hold**: Deprecated, migrate away from

**Standards Documentation**:
- Technology selection criteria
- Rationale for standards
- Exception process
- Technology refresh cycle
- Support and maintenance commitments

**Output**: Technology-Standards.md + Technology-Radar.md

### Step 7: Create Target Architecture Models
**Duration**: 3-4 days

**Activities**:
1. Create comprehensive ArchiMate models
2. Link application layer to business layer
3. Link technology layer to application layer
4. Create viewpoints for different stakeholders
5. Document architecture decisions (ADRs)
6. Create architecture overview diagrams
7. Document traceability (business → technology)
8. Validate models for completeness and consistency

**ArchiMate Models to Create**:

**Application-Business Realization View**:
- Business services → Application services
- Business processes → Application components
- Business objects → Data objects
- Traceability from business to applications

**Application Structure View**:
- Application components
- Application services and interfaces
- Application collaboration and dependencies
- Data objects managed by applications

**Technology Infrastructure View**:
- Infrastructure nodes (servers, devices)
- System software (OS, databases, middleware)
- Technology services
- Network infrastructure

**Application-Technology Realization View**:
- Application components → Technology infrastructure
- Deployment mapping
- Infrastructure dependencies

**Integration View**:
- Application interfaces
- Integration services
- Message flows
- Data exchange

**Security View**:
- Security zones and boundaries
- Security services (IAM, encryption, monitoring)
- Security controls mapping to applications

**Viewpoints for Stakeholders**:
- **Executive View**: High-level capabilities and value
- **Business View**: Business services and processes
- **Architect View**: Complete models with all layers
- **Developer View**: Application and integration details
- **Operations View**: Technology infrastructure and deployments

**Output**: Target-Architecture-Models.drawio (comprehensive ArchiMate)

### Step 8: Validate Architecture Principles Compliance
**Duration**: 2-3 days

**Activities**:
1. Review Architecture-Principles.md
2. Assess target architecture against each principle
3. Document compliance for each principle
4. Identify deviations and exceptions
5. Document rationale for exceptions
6. Refine architecture to improve compliance
7. Create compliance matrix
8. Obtain approval for exceptions

**Principles Compliance Assessment**:

**For Each Principle**:
- Principle statement
- How target architecture complies
- Evidence of compliance
- Deviations or exceptions
- Rationale for exceptions
- Mitigation strategies
- Risk if principle violated

**Common Principles to Validate**:
- **Business-Driven**: Does architecture support business goals?
- **Technology Independence**: Avoid vendor lock-in?
- **Data as an Asset**: Proper data governance?
- **Security by Design**: Security integrated throughout?
- **Simplicity**: Architecture as simple as possible?
- **Reusability**: Components and services reusable?
- **Interoperability**: Systems integrate well?
- **Scalability**: Architecture can scale?
- **Compliance**: Meets regulatory requirements?
- **Cloud-First**: Leverages cloud where appropriate?

**Exception Handling**:
- Document exception clearly
- Provide business justification
- Assess risk and impact
- Define mitigation strategy
- Set review date
- Obtain governance approval

**Output**: Principles-Compliance-Matrix.md

### Step 9: Architecture Review Board (ARB) Review
**Duration**: 3-5 days (includes preparation and review meeting)

**Activities**:
1. Prepare ARB review package
2. Create executive presentation
3. Document key architecture decisions (ADRs)
4. Prepare detailed technical documentation
5. Submit for ARB review
6. Present to ARB
7. Address questions and feedback
8. Obtain ARB approval
9. Document approved architecture
10. Communicate approval to stakeholders

**ARB Review Package Contents**:

1. **Executive Summary** (2 pages):
   - Strategic alignment
   - Business value
   - Key architecture decisions
   - Investment requirements
   - Risks and mitigations

2. **Architecture Overview**:
   - Architecture vision and objectives
   - Scope and boundaries
   - Guiding principles
   - Key capabilities enabled

3. **Architecture Models**:
   - Business architecture summary
   - Application architecture
   - Data architecture
   - Technology architecture
   - Integration architecture
   - Security architecture

4. **Architecture Decision Records (ADRs)**:
   - Key decisions made
   - Options considered
   - Decision rationale
   - Consequences and tradeoffs

5. **Compliance and Risk**:
   - Principles compliance
   - Regulatory compliance
   - Security assessment
   - Risk register
   - Mitigation strategies

6. **Implementation Approach**:
   - High-level roadmap
   - Major work packages
   - Resource requirements
   - Timeline and milestones

**Key ADRs to Document** (use ADR-EA-template.md):
- Application architecture style (monolith, microservices, modular)
- Cloud strategy (public, private, hybrid, multi-cloud)
- Database strategy (SQL, NoSQL, polyglot persistence)
- Integration approach (API-first, event-driven)
- Deployment strategy (containers, serverless, VMs)
- Security approach (zero trust, perimeter security)

**ARB Review Focus Areas**:
- Strategic alignment with business goals
- Architecture principles compliance
- Technical feasibility
- Resource and cost implications
- Risk assessment and mitigation
- Readiness for implementation

**ARB Decision Outcomes**:
- **Approved**: Proceed as proposed
- **Approved with Conditions**: Changes required before implementation
- **Deferred**: More analysis needed
- **Rejected**: Major issues, requires rework

**Output**: ARB-Approval-Package.md + ADR-XXX.md (multiple ADRs) + ARB-Decision.md

## Outputs

### Primary Deliverables
1. **Data-Architecture.md**: Logical data model, governance, integration
2. **Application-Architecture.md**: Application components, services, interfaces
3. **Technology-Architecture.md**: Infrastructure, platforms, deployment
4. **Integration-Architecture.md**: Integration patterns, APIs, messaging
5. **Security-Architecture.md**: Security zones, IAM, controls, compliance
6. **Technology-Standards.md**: Approved technology stack and standards
7. **Target-Architecture-Models.drawio**: Complete ArchiMate models (all layers)
8. **Principles-Compliance-Matrix.md**: Compliance assessment
9. **ADR-XXX.md**: Architecture decision records (multiple files)
10. **ARB-Approval-Package.md**: Comprehensive review package

### Supporting Artifacts
- Logical data model diagrams
- Application topology diagrams
- Infrastructure diagrams
- Security zone diagrams
- Integration patterns catalog
- Technology radar
- ARB presentation deck
- Decision logs

## Duration
**Total**: 5-8 weeks (depends on scope and complexity)

## Success Criteria
- [ ] Data architecture defined and modeled
- [ ] Application architecture complete with components and services
- [ ] Technology architecture defined (infrastructure and platforms)
- [ ] Integration architecture documented
- [ ] Security architecture specified
- [ ] Technology standards documented
- [ ] Complete ArchiMate models created
- [ ] Architecture principles compliance validated
- [ ] Key architecture decisions documented (ADRs)
- [ ] ARB review completed and approval obtained
- [ ] Clear traceability from business to technology

## Next Steps
After completing target architecture:
1. Perform gap analysis: `*gap-analysis` (compare current vs. target)
2. Create transformation roadmap: `*ea-roadmap` (define implementation path)
3. Hand off to detailed design (technical specifications)
4. Begin technology pilots and proof-of-concepts
5. Start vendor selection processes (if needed)

## Tips for Success

### Data Architecture
- Start with business objects from business architecture
- Keep logical model business-focused (not physical design)
- Define data governance early (ownership, quality)
- Address data privacy and security upfront
- Plan for master data management from the start

### Application Architecture
- Map applications to business services clearly
- Define boundaries using domain-driven design
- Make build-vs-buy decisions based on strategic value
- Design for integration (API-first approach)
- Consider cloud-native patterns if using cloud

### Technology Architecture
- Align to architecture principles (cloud-first, etc.)
- Design for scalability, resilience, security
- Don't over-engineer (right-size for current and near-term needs)
- Consider total cost of ownership (TCO)
- Plan for observability from the start

### Integration
- Standardize on integration patterns
- Use API gateway for centralized management
- Design for asynchronous where appropriate
- Plan for error handling and retry logic
- Document all interfaces clearly

### ARB Review
- Prepare thoroughly (no surprises)
- Lead with business value
- Be transparent about risks and tradeoffs
- Have backup slides for technical deep-dives
- Be ready to defend key decisions
- Listen to feedback and be flexible

## Common Challenges

### Challenge: Monolith vs. Microservices Decision
**Solution**:
- Consider organization readiness (Conway's Law)
- Start with modular monolith if new to microservices
- Adopt microservices for specific use cases first
- Don't do microservices for technical reasons alone
- Document decision in ADR with rationale

### Challenge: Cloud vs. On-Premise
**Solution**:
- Evaluate based on business requirements (not trends)
- Consider regulatory and data residency constraints
- Assess organizational cloud readiness
- Calculate TCO over 3-5 years
- Consider hybrid approach for transition

### Challenge: Too Many Technology Choices
**Solution**:
- Limit technology diversity (reduce complexity)
- Standardize on proven technologies
- Use technology radar to evaluate new tech
- Make exceptions process clear
- Balance innovation with stability

### Challenge: Integration Complexity
**Solution**:
- Use integration patterns consistently
- Centralize integration logic (gateway, ESB, iPaaS)
- Design for loose coupling
- Use asynchronous integration where possible
- Document all integration points clearly

### Challenge: Security Afterthought
**Solution**:
- Embed security architect in architecture team
- Perform threat modeling early
- Design security in layers (defense in depth)
- Automate security testing in CI/CD
- Make security a cross-cutting concern

### Challenge: Lack of ARB Approval
**Solution**:
- Engage ARB members early (before formal review)
- Address concerns proactively
- Provide detailed risk assessment and mitigation
- Show alignment to business strategy
- Be willing to adjust architecture based on feedback

## References
- TOGAF 10: Phase C - Information Systems Architecture
- TOGAF 10: Phase D - Technology Architecture
- ArchiMate 3.2: Application Layer
- ArchiMate 3.2: Technology Layer
- Architecture Decision Records (ADR) template (adr.github.io)
- Cloud Architecture Patterns
- Integration Patterns (Enterprise Integration Patterns)
- Security Architecture Patterns

## Template Files
Located in `_bmad/modules/bmea/templates/ea-templates/`:
- Architecture-Principles-template.md (for compliance validation)
- ADR-EA-template.md (for architecture decision records)
- Requirements-EA-template.md (for NFRs)

## ArchiMate Templates
Located in `_bmad/modules/bmea/templates/archimate/`:
- archimate-customer-template-v2.drawio (Application and Technology layer tabs)
- Use Application Component, Application Service, Application Interface, Data Object
- Use Node, Device, System Software, Technology Service, Network

## Integration with BMAD
Target architecture provides critical technical context for BMAD development:

**Architect Agent Context** (AUTOMATIC LOADING):
- **Technology-Standards.md**: REQUIRED - Defines approved tech stack
- **Architecture-Principles.md**: REQUIRED - Technical principles and constraints
- **Application-Architecture.md**: Application components and services
- **Data-Architecture.md**: Logical data model and governance
- **Integration-Architecture.md**: Integration patterns and APIs
- **Security-Architecture.md**: Security requirements and controls
- **ADR-XXX.md**: Architecture decisions that constrain design

**Developer Agent Context**:
- Technology-Standards.md → Approved languages, frameworks, tools
- Security-Architecture.md → Security requirements (encryption, auth)
- Integration-Architecture.md → API standards and patterns
- ADR-XXX.md → Key technical decisions to follow

**Traceability**:
```
Business Service → Application Service → Application Component 
  → Technology Infrastructure → PRD → Architecture Doc → Code
```

**ADR Usage in BMAD**:
When developers implement features:
```
Story-123: Implement payment processing
  → Architect references ADR-042 (Payment Integration Strategy)
  → Developer uses approved payment gateway per ADR
  → Code comments reference ADR-042
  → Tests validate compliance with ADR requirements
```

**Technology Standards Enforcement**:
- CI/CD validates against Technology-Standards.md
- Code review checks adherence to approved stack
- Architecture reviews ensure principles compliance
- Automated tooling enforces naming conventions

---

**Workflow Type**: Design  
**Frequency**: Every 2-3 years, or with major technology shift  
**Complexity**: Very High  
**Stakeholder Involvement**: High (technical stakeholders)  
**TOGAF Phases**: C - Information Systems Architecture, D - Technology Architecture
