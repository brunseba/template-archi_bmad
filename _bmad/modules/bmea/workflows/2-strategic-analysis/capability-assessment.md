# Capability Assessment Workflow

## Overview
Assess current business capabilities and maturity levels to identify gaps and prioritize improvements. This is a critical current state analysis that feeds into business architecture and transformation planning.

## Agent
**Business Architect** (primary), supported by **Enterprise Architect**

## Workflow ID
`*capability-assessment`

## Purpose
Evaluate the organization's current capability landscape, assess maturity levels, identify gaps against strategic requirements, and prioritize capability improvements to guide architecture and transformation planning.

## TOGAF Phase
**Phase B** (partial) - Business Architecture (Current State Analysis)

## Prerequisites
- EA vision completed (`*ea-vision`)
- Business strategy understood
- Strategic business drivers identified
- Stakeholder register available
- Architecture principles established

## Inputs
- Business strategy documents
- EA-Vision.md
- Business-Drivers.md
- Organizational structure
- Strategic initiatives list
- Current business processes documentation (if available)
- Industry capability models (reference)

## Process Steps

### Step 1: Identify Business Capabilities
**Duration**: 1-2 days

**Activities**:
1. Review business strategy and objectives
2. Identify top-level capability domains (typically 8-12)
3. Decompose capabilities hierarchically (Level 1 → 2 → 3)
4. Define each capability clearly
5. Validate with business stakeholders
6. Document capability definitions

**Capability Definition Guidelines**:
- Use nouns (what the business does, not how)
- Make capabilities stable (not tied to current organization)
- Keep level 1 broad (strategic view)
- Level 2 provides functional grouping
- Level 3 shows specific capabilities
- Level 4+ only if needed for clarity

**Example Capability Structure**:
```
1. Customer Management (L1)
   1.1 Customer Information Management (L2)
       1.1.1 Customer Data Capture (L3)
       1.1.2 Customer Profile Management (L3)
   1.2 Customer Engagement (L2)
       1.2.1 Customer Communications (L3)
       1.2.2 Customer Support (L3)
```

**Questions to Explore**:
- What does the business need to do to execute its strategy?
- What capabilities are critical to competitive advantage?
- What capabilities are table stakes (must have)?
- What capabilities differentiate us from competitors?
- Are there emerging capabilities needed for future strategy?

**Output**: Initial capability list (hierarchy)

### Step 2: Model Capability Map
**Duration**: 2-3 days

**Activities**:
1. Create visual capability map
2. Organize capabilities by domain
3. Show hierarchical relationships
4. Validate completeness with stakeholders
5. Refine based on feedback
6. Document in standard template
7. Create ArchiMate capability model

**Capability Map Organization**:
- Group by business domain (horizontal swim lanes)
- Show hierarchy (parent-child relationships)
- Use consistent naming conventions
- Color-code by domain or strategic importance
- Keep visual clean and readable
- Limit to 3-4 levels for clarity

**ArchiMate Modeling**:
Use ArchiMate Strategy layer:
- **Capability** elements (yellow rectangles)
- **Composition** relationships (solid lines)
- **Association** to business goals/outcomes
- **Realization** by business processes (from business layer)

**Validation Checklist**:
- [ ] All strategic objectives supported by capabilities
- [ ] Capabilities are business-focused (not IT)
- [ ] No overlap or duplication
- [ ] Complete coverage of business value chain
- [ ] Stakeholders recognize and understand capabilities

**Output**: Capability-Map.md + Visual capability map (DrawIO/ArchiMate)

### Step 3: Assess Current Maturity
**Duration**: 3-5 days (workshops required)

**Activities**:
1. Define maturity assessment criteria
2. Conduct stakeholder workshops
3. Assess each capability's current maturity
4. Document evidence and rationale
5. Identify maturity level for each capability
6. Document strengths and weaknesses
7. Validate assessments with leadership

**Maturity Model (5 Levels)**:

**Level 1 - Initial (Ad Hoc)**:
- No formal process
- Success depends on individual heroics
- Unpredictable results
- High variability

**Level 2 - Developing (Repeatable)**:
- Basic processes defined
- Some consistency in execution
- Relies on key individuals
- Limited documentation

**Level 3 - Defined (Standardized)**:
- Documented standard processes
- Consistent execution across organization
- Trained staff
- Performance measured

**Level 4 - Managed (Quantitatively Managed)**:
- Process performance measured and controlled
- Data-driven decision making
- Predictable results
- Continuous improvement processes

**Level 5 - Optimizing (Adaptive)**:
- Continuous innovation and optimization
- Industry-leading practices
- Agile response to change
- Competitive advantage source

**Assessment Criteria**:
- **Process Maturity**: Documented, standardized, measured
- **People**: Skills, training, capacity
- **Technology**: Tools, systems, automation
- **Governance**: Controls, accountability, compliance
- **Performance**: Metrics, SLAs, outcomes

**Assessment Approach**:
- Use workshops with capability owners
- Gather evidence (documentation, metrics)
- Interview key stakeholders
- Review process documentation
- Assess technology support
- Document findings and rationale

**Output**: Capability-Maturity-Assessment.md

### Step 4: Create Capability Heat Map
**Duration**: 1-2 days

**Activities**:
1. Assess strategic importance of each capability
2. Plot capabilities on heat map (maturity vs. importance)
3. Identify critical gaps (high importance, low maturity)
4. Identify over-investment areas (low importance, high maturity)
5. Create visual heat map
6. Present to leadership

**Strategic Importance Criteria**:
- **Critical**: Essential to strategy, competitive advantage
- **High**: Important to business operations, customer value
- **Medium**: Supporting functions, efficiency
- **Low**: Administrative, not differentiating

**Heat Map Quadrants**:

**Invest (High Importance, Low Maturity)**:
- Critical gaps requiring immediate attention
- Highest priority for investment
- May need external help or acquisition

**Maintain (High Importance, High Maturity)**:
- Competitive strengths to preserve
- Continuous improvement focus
- Protect from erosion

**Monitor (Low Importance, High Maturity)**:
- Potential over-investment
- Consider simplification or outsourcing
- Redeploy resources to higher priorities

**Divest (Low Importance, Low Maturity)**:
- Candidates for elimination or outsourcing
- Minimal investment
- Consider third-party solutions

**Color Coding**:
- Red: L1-2 maturity (invest urgently if important)
- Yellow: L3 maturity (defined but not optimized)
- Green: L4-5 maturity (well-managed)

**Output**: Capability-Heat-Map.drawio + Analysis document

### Step 5: Identify Capability Gaps
**Duration**: 2-3 days

**Activities**:
1. Define required maturity for each capability (target state)
2. Calculate gap (required - current maturity)
3. Categorize gaps by type (process, people, technology, governance)
4. Assess gap criticality (strategic impact)
5. Document root causes of gaps
6. Identify dependencies between gaps
7. Estimate rough effort to close gaps

**Gap Types**:
- **Capability Gaps**: Missing capabilities entirely
- **Maturity Gaps**: Capability exists but immature
- **Performance Gaps**: Capability exists but underperforming
- **Technology Gaps**: Process exists but lacks technology support
- **Skills Gaps**: Process exists but lacks skilled resources
- **Governance Gaps**: Capability lacks proper controls

**Gap Analysis Questions**:
- Why does this gap exist?
- What is the business impact of the gap?
- What would it take to close the gap?
- Are there dependencies on other capabilities?
- What is the risk of not addressing the gap?
- What is the opportunity if we close the gap?

**Gap Categorization**:
- **Critical**: Blocks strategic objectives, high business risk
- **High**: Significant business impact, competitive disadvantage
- **Medium**: Efficiency or quality issues, moderate impact
- **Low**: Minor inconvenience, low business impact

**Output**: Capability-Gap-Analysis.md

### Step 6: Prioritize Improvements
**Duration**: 2-3 days

**Activities**:
1. Define prioritization criteria
2. Score each gap against criteria
3. Apply prioritization framework (MoSCoW, Weighted Scoring)
4. Consider dependencies and sequencing
5. Assess resource constraints
6. Create prioritized improvement backlog
7. Validate priorities with leadership

**Prioritization Criteria**:
- **Strategic Alignment**: Supports strategic objectives
- **Business Value**: Revenue impact, cost reduction, risk mitigation
- **Urgency**: Time sensitivity, regulatory drivers
- **Feasibility**: Technical complexity, resource availability, cost
- **Risk**: Risk of not doing, risk of doing
- **Dependencies**: Prerequisites, sequencing

**Prioritization Framework (MoSCoW)**:
- **Must Have**: Critical to strategy, regulatory requirement, high risk
- **Should Have**: Important business value, competitive necessity
- **Could Have**: Good to have, efficiency improvements
- **Won't Have (now)**: Low priority, deferred to later phases

**Weighted Scoring Example**:
```
Score = (Strategic Value × 40%) + (Business Impact × 30%) + 
        (Feasibility × 20%) + (Urgency × 10%)
```

**Sequencing Considerations**:
- Quick wins first (build momentum)
- Foundation capabilities before dependent capabilities
- Risk reduction early
- Balance short-term and long-term improvements
- Consider resource availability and budget cycles

**Output**: Capability-Improvement-Priorities.md

### Step 7: Document Findings and Recommendations
**Duration**: 2-3 days

**Activities**:
1. Synthesize assessment results
2. Document key findings
3. Create executive summary
4. Develop recommendations
5. Estimate investment requirements
6. Create presentation materials
7. Present to stakeholders and governance
8. Obtain approval for next steps

**Report Structure**:
1. Executive Summary
2. Current State Overview
3. Capability Maturity Assessment
4. Gap Analysis
5. Heat Map Analysis
6. Prioritized Recommendations
7. Investment Estimates
8. Next Steps

**Key Findings to Document**:
- Critical capability gaps
- Strengths to leverage
- Over-investment areas
- Quick win opportunities
- Strategic risks
- Resource implications

**Recommendations Format**:
```
Recommendation: [Clear action statement]
Rationale: [Why this is important]
Business Impact: [Expected outcomes]
Investment: [Rough order of magnitude]
Timeline: [Estimated duration]
Dependencies: [Prerequisites or sequencing]
Risk: [What if we don't do this]
```

**Output**: Capability-Assessment-Report.md + Executive presentation

## Outputs

### Primary Deliverables
1. **Capability-Map.md**: Complete capability hierarchy with definitions
2. **Capability-Maturity-Assessment.md**: Current maturity for each capability
3. **Capability-Heat-Map.drawio**: Visual heat map (maturity vs. importance)
4. **Capability-Gap-Analysis.md**: Detailed gap analysis
5. **Capability-Improvement-Priorities.md**: Prioritized improvement backlog
6. **Capability-Assessment-Report.md**: Comprehensive findings and recommendations

### Supporting Artifacts
- ArchiMate capability models
- Workshop notes and evidence
- Stakeholder interview summaries
- Maturity assessment scorecards
- Executive presentation deck

## Duration
**Total**: 2-4 weeks (depends on organization size and complexity)

## Success Criteria
- [ ] Complete capability map created and validated
- [ ] Maturity assessed for all capabilities (with evidence)
- [ ] Heat map analysis completed
- [ ] Critical gaps identified and prioritized
- [ ] Improvement priorities agreed by leadership
- [ ] Investment requirements estimated
- [ ] Executive approval to proceed with improvements
- [ ] Stakeholder alignment on priorities

## Next Steps
After completing capability assessment:
1. Create target state business architecture: `*business-architecture`
2. Proceed to target architecture design: `*target-architecture`
3. Perform detailed gap analysis: `*gap-analysis`
4. Create transformation roadmap: `*ea-roadmap`
5. Hand off to BMAD for implementation of prioritized improvements

## Tips for Success

### Capability Identification
- Start with industry reference models (adapt, don't adopt wholesale)
- Use business language (avoid IT jargon)
- Keep capabilities stable (not tied to current org structure)
- Don't confuse capabilities with processes or applications
- Involve business leaders early and often

### Maturity Assessment
- Use objective evidence (not just opinions)
- Be consistent in assessment criteria
- Document rationale for each assessment
- Don't make it too complex (5 levels is sufficient)
- Focus on business outcomes, not just process maturity

### Stakeholder Engagement
- Run workshops with capability owners
- Validate findings at each step
- Use heat maps for visual impact
- Tell the story (current state → gaps → recommendations)
- Address resistance to findings openly

### Prioritization
- Link priorities to business strategy
- Be realistic about resources and timeline
- Show quick wins alongside strategic improvements
- Balance across domains (avoid favoring one area)
- Get executive alignment on priorities

## Common Challenges

### Challenge: Too Many Capabilities
**Solution**:
- Limit to 3-4 levels
- Focus on strategically important capabilities
- Consolidate similar capabilities
- Use "other" or "supporting" categories for minor capabilities

### Challenge: Disagreement on Maturity Levels
**Solution**:
- Use objective evidence and criteria
- Facilitate discussion to understand perspectives
- Document rationale for assessments
- Accept that some subjectivity is normal
- Focus on relative maturity, not absolute scores

### Challenge: Everything is High Priority
**Solution**:
- Apply strict prioritization criteria
- Force rank if needed
- Show resource constraints clearly
- Identify true "must haves" (regulatory, strategic)
- Phase improvements over time

### Challenge: Lack of Current State Data
**Solution**:
- Use workshops and interviews
- Accept qualitative assessments where data unavailable
- Document assumptions and confidence levels
- Plan to gather better data over time
- Focus on relative maturity

### Challenge: Capability Model Doesn't Match Organization Structure
**Solution**:
- Explain that capabilities are business functions, not org chart
- Show how multiple orgs may contribute to one capability
- Use RACI to show organizational accountability
- Don't force capabilities to match current structure
- View misalignment as insight (org structure issues)

## References
- TOGAF 10: Business Architecture
- TOGAF 10: Business Capability Mapping
- ArchiMate 3.2: Capability Element
- Capability Maturity Model Integration (CMMI)
- Industry capability reference models (specific to your industry)

## Template Files
Located in `_bmad/modules/bmea/templates/ea-templates/`:
- Capability-Map-template.md
- Business-Architecture-template.md (includes capability section)
- Requirements-EA-template.md (for capability requirements)

## ArchiMate Templates
Located in `_bmad/modules/bmea/templates/archimate/`:
- archimate-customer-template-v2.drawio (Strategy layer for capabilities)
- Use Capability elements, Composition relationships
- Link capabilities to strategic goals and business processes

## Integration with BMAD
Capability assessment feeds directly into:
- **Business Architecture**: Target state capability map
- **Gap Analysis**: Current vs. target comparison
- **Roadmap**: Capability improvements become work packages
- **Requirements**: Capability gaps drive functional requirements
- **BMAD Context**: Capability map loaded by PM, Analyst, and Architect agents

When work packages are created in the roadmap, they reference capabilities:
```
WP-01: Improve Customer Data Management (Capability 1.1.1)
→ PM Agent creates PRD-01 with capability context
→ Analyst creates stories aligned to capability
→ Implementation improves capability maturity
```

---

**Workflow Type**: Analysis  
**Frequency**: Annually, or when strategy changes significantly  
**Complexity**: Medium-High  
**Stakeholder Involvement**: Very High  
**TOGAF Phase**: B - Business Architecture (Current State)
