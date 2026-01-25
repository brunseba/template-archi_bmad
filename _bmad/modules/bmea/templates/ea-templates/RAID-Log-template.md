# RAID Log
## Risks, Assumptions, Issues, Dependencies

**Program/Project**: [EA Program / Work Package Name]  
**Version**: 1.0  
**Date**: YYYY-MM-DD  
**Owner**: [Program Manager / Enterprise Architect]  
**Review Frequency**: Weekly

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | YYYY-MM-DD | [Author] | Initial creation |

---

## 1. Overview

**Purpose**: Track and manage Risks, Assumptions, Issues, and Dependencies (RAID) for the Enterprise Architecture program or work package.

**RAID Summary**:
| Category | Total | Open | Closed | High Priority |
|----------|-------|------|--------|---------------|
| Risks | [N] | [N] | [N] | [N] |
| Assumptions | [N] | [N] | [N] | [N] |
| Issues | [N] | [N] | [N] | [N] |
| Dependencies | [N] | [N] | [N] | [N] |

**Status Indicators**:
- 🔴 Critical/High - Immediate attention required
- 🟡 Medium - Monitor closely
- 🟢 Low - Track and manage
- ✅ Closed - Resolved/Completed

---

## 2. RISKS

### 2.1 Risk Register

| ID | Risk Description | Category | Impact | Probability | Score | Status | Owner | Mitigation Plan | Review Date |
|----|------------------|----------|--------|-------------|-------|--------|-------|-----------------|-------------|
| R-001 | [Risk description] | Technical | High | Medium | 🔴 15 | Open | [Name] | [Mitigation strategy] | YYYY-MM-DD |
| R-002 | [Risk description] | Business | Medium | High | 🟡 12 | Open | [Name] | [Mitigation strategy] | YYYY-MM-DD |
| R-003 | [Risk description] | Resource | Low | Medium | 🟢 6 | Open | [Name] | [Mitigation strategy] | YYYY-MM-DD |
| R-004 | [Risk description] | Financial | High | Low | 🟡 9 | Closed | [Name] | [How resolved] | YYYY-MM-DD |

### 2.2 Risk Categories

**Technical Risks**: Technology complexity, integration challenges, skills gaps  
**Business Risks**: Change resistance, process impact, operational disruption  
**Resource Risks**: Staff availability, funding, vendor capability  
**Financial Risks**: Budget overrun, ROI not achieved, cost increase  
**Schedule Risks**: Timeline delays, dependency issues, resource constraints  
**External Risks**: Regulatory changes, vendor stability, market shifts

### 2.3 Risk Scoring

**Impact Scale** (1-5):
- 1: Negligible - Minimal impact
- 2: Minor - Small delays or cost increases
- 3: Moderate - Noticeable impact on schedule/budget
- 4: Major - Significant impact, may require scope changes
- 5: Critical - Program/project at risk of failure

**Probability Scale** (1-5):
- 1: Rare - <10% chance
- 2: Unlikely - 10-25% chance
- 3: Possible - 25-50% chance
- 4: Likely - 50-75% chance
- 5: Almost Certain - >75% chance

**Risk Score** = Impact × Probability

**Priority Levels**:
- 🔴 High (15-25): Immediate action required
- 🟡 Medium (6-14): Monitor and plan mitigation
- 🟢 Low (1-5): Track and manage

### 2.4 Detailed Risk Analysis

#### Risk R-001: [Technical Integration Complexity]

**Description**: Integration between legacy systems and new EA platform may be more complex than anticipated, leading to delays and increased costs.

**Category**: Technical  
**Impact**: High (4) - Could delay Phase 1 by 6-8 weeks  
**Probability**: Medium (3) - Integration always has unknowns  
**Risk Score**: 🔴 12

**Triggers**:
- Discovery of undocumented system dependencies
- Legacy system API limitations
- Data format incompatibilities

**Impact Analysis**:
- Schedule: +6-8 weeks delay
- Budget: +$200K for additional integration effort
- Quality: Potential for data quality issues
- Stakeholders: Business units dependent on integration affected

**Mitigation Strategy**:
1. **Preventive**: 
   - Conduct detailed integration assessment before Phase 1 start
   - Engage legacy system SMEs early
   - Create integration proof-of-concept
   - Document all system dependencies upfront

2. **Contingency**:
   - Allocate 20% contingency time for integration
   - Identify alternative integration approaches
   - Have vendor integration specialists on standby

**Mitigation Owner**: [Solution Architect]  
**Budget**: $50K for PoC, $150K contingency  
**Timeline**: Assessment in Q1, PoC in Q2  

**Monitoring**:
- Weekly integration status reviews
- Monthly dependency mapping updates
- Track integration velocity metrics

**Status**: Open - Mitigation in progress  
**Next Review**: YYYY-MM-DD

[Repeat structure for other high-priority risks]

---

## 3. ASSUMPTIONS

### 3.1 Assumption Register

| ID | Assumption | Category | Impact if False | Validation Method | Owner | Validated? | Date |
|----|------------|----------|-----------------|-------------------|-------|------------|------|
| A-001 | [Assumption text] | Resource | High | Resource commitments | [Name] | ✅ Yes | YYYY-MM-DD |
| A-002 | [Assumption text] | Business | Medium | Stakeholder confirmation | [Name] | ⏳ Pending | YYYY-MM-DD |
| A-003 | [Assumption text] | Technical | High | Technical PoC | [Name] | ❌ No | YYYY-MM-DD |
| A-004 | [Assumption text] | Financial | Critical | Budget approval | [Name] | ✅ Yes | YYYY-MM-DD |

### 3.2 Assumption Categories

**Resource Assumptions**: Staff availability, skills, capacity  
**Business Assumptions**: Process stability, change readiness, prioritization  
**Technical Assumptions**: Technology maturity, performance, compatibility  
**Financial Assumptions**: Budget availability, cost estimates, ROI projections  
**External Assumptions**: Vendor delivery, regulatory stability, market conditions

### 3.3 Detailed Assumption Analysis

#### Assumption A-001: [Business Unit Resource Commitment]

**Assumption**: Business units will provide dedicated subject matter experts (SMEs) for 50% of their time during requirements and testing phases (Q2-Q3 2026).

**Category**: Resource  
**Criticality**: High - Without SME support, requirements will be incomplete and testing inadequate

**Impact if False**:
- Requirements gathering delayed by 4-6 weeks
- Testing quality compromised
- User adoption at risk due to poor fit
- Potential project failure

**Validation Method**:
1. Written commitment from each BU VP
2. Named SME assignments with backups
3. Resource calendars blocked in advance
4. Monthly resource availability checks

**Validation Owner**: [Program Manager]  
**Target Validation Date**: End of Q1 2026  
**Status**: ✅ Validated - Commitments received from all BUs

**Evidence**:
- Email confirmations from 5 VPs (dated 2026-01-15)
- Named SMEs: [List names and roles]
- Backups identified for each SME
- Resource calendars updated

**Contingency if False**:
- Hire external consultants to supplement ($200K)
- Reduce scope to focus on critical capabilities
- Extend timeline by 2 months

**Last Reviewed**: YYYY-MM-DD  
**Next Review**: YYYY-MM-DD

[Repeat for other critical assumptions]

---

## 4. ISSUES

### 4.1 Issue Register

| ID | Issue Description | Category | Priority | Impact | Raised Date | Owner | Resolution Plan | Target Date | Status |
|----|-------------------|----------|----------|--------|-------------|-------|-----------------|-------------|--------|
| I-001 | [Issue description] | Technical | 🔴 High | High | YYYY-MM-DD | [Name] | [Resolution plan] | YYYY-MM-DD | Open |
| I-002 | [Issue description] | Resource | 🟡 Medium | Medium | YYYY-MM-DD | [Name] | [Resolution plan] | YYYY-MM-DD | In Progress |
| I-003 | [Issue description] | Process | 🟢 Low | Low | YYYY-MM-DD | [Name] | [Resolution plan] | YYYY-MM-DD | Open |
| I-004 | [Issue description] | Business | 🔴 High | High | YYYY-MM-DD | [Name] | [How resolved] | YYYY-MM-DD | Closed |

### 4.2 Issue Categories

**Technical Issues**: System defects, performance problems, integration failures  
**Resource Issues**: Staff unavailability, skills gaps, capacity constraints  
**Business Issues**: Process conflicts, policy constraints, stakeholder concerns  
**Vendor Issues**: Delivery delays, quality problems, contract disputes  
**Process Issues**: Workflow bottlenecks, approval delays, communication gaps

### 4.3 Issue Priority

**🔴 High (Critical)**:
- Blocking work or critical path
- Significant cost or schedule impact
- High stakeholder visibility
- **Resolution target**: 1-3 days

**🟡 Medium**:
- Impact on quality or scope
- Moderate cost or schedule impact
- **Resolution target**: 1-2 weeks

**🟢 Low**:
- Minor inconvenience
- Minimal impact
- **Resolution target**: 1 month or backlog

### 4.4 Detailed Issue Analysis

#### Issue I-001: [Architecture Review Board Capacity]

**Description**: ARB can only meet bi-weekly but work packages require weekly architecture reviews for Phase 1. Current 2-week review cycle causing delays.

**Category**: Process  
**Priority**: 🔴 High  
**Impact**: High - 1-week delay per design, 4-6 weeks cumulative delay in Phase 1

**Raised By**: [Solution Architect]  
**Raised Date**: 2026-01-10  
**Blocking**: Work packages WP-01, WP-03

**Root Cause Analysis**:
- ARB members have conflicting priorities
- ARB agenda overloaded with operational items
- No clear criteria for what requires full ARB vs sub-group review

**Resolution Plan**:
1. **Short-term** (1 week):
   - Add weekly ARB "express" sessions for critical Phase 1 items
   - Delegate non-critical reviews to Architecture Sub-Committee
   - Pre-review designs offline to reduce meeting time

2. **Long-term** (1 month):
   - Define clear escalation criteria (ARB vs sub-committee)
   - Create fast-track review process for standard patterns
   - Increase ARB capacity by adding domain architects
   - Implement async review for low-risk decisions

**Owner**: [Enterprise Architect]  
**Support**: [Program Manager, ARB Chair]  
**Budget**: $0 (process change)  
**Target Resolution**: 2026-01-20  

**Status**: In Progress
- ✅ Express sessions scheduled (Tue/Thu 3-4pm)
- ✅ Sub-committee terms of reference drafted
- ⏳ Escalation criteria in review
- ⏳ Fast-track process being piloted

**Progress Updates**:
- 2026-01-12: Proposed express sessions, ARB agreed
- 2026-01-15: First express session held, reviewed 2 designs
- 2026-01-18: Sub-committee charter approved

**Next Actions**:
- Finalize escalation criteria (by 2026-01-20)
- Document fast-track process (by 2026-01-25)
- Assess effectiveness after 2 weeks

**Last Reviewed**: YYYY-MM-DD  
**Next Review**: YYYY-MM-DD

[Repeat for other high-priority issues]

---

## 5. DEPENDENCIES

### 5.1 Dependency Register

| ID | Dependency Description | Type | Dependent On | Required By | Owner | Status | Due Date | Risk |
|----|------------------------|------|--------------|-------------|-------|--------|----------|------|
| D-001 | [Dependency description] | Internal | [WP-02] | [WP-01] | [Name] | 🟢 On Track | YYYY-MM-DD | Low |
| D-002 | [Dependency description] | External | [Vendor] | [WP-03] | [Name] | 🟡 At Risk | YYYY-MM-DD | Medium |
| D-003 | [Dependency description] | Technical | [Platform] | [WP-05] | [Name] | 🔴 Blocked | YYYY-MM-DD | High |
| D-004 | [Dependency description] | Business | [BU Approval] | [WP-04] | [Name] | ✅ Complete | YYYY-MM-DD | - |

### 5.2 Dependency Types

**Internal Dependencies**: Between work packages, teams, or components within the program  
**External Dependencies**: On external parties (vendors, partners, other programs)  
**Technical Dependencies**: Technology platform, infrastructure, tools  
**Business Dependencies**: Business decisions, approvals, process changes  
**Resource Dependencies**: Staff availability, budget approval, facilities

### 5.3 Dependency Status

**🟢 On Track**: Dependency on schedule to be met  
**🟡 At Risk**: Potential delay or issue identified  
**🔴 Blocked**: Dependency not being met, causing delays  
**✅ Complete**: Dependency satisfied  

### 5.4 Detailed Dependency Analysis

#### Dependency D-001: [Data Governance Framework Required for CDP]

**Description**: Work Package WP-01 (Customer Data Platform) depends on WP-02 (Data Governance Framework) to define data quality rules, ownership model, and stewardship processes.

**Type**: Internal - Work Package Dependency  
**Dependent**: WP-01 (Customer Data Platform)  
**Dependency**: WP-02 (Data Governance Framework)  
**Criticality**: High - Without governance, CDP data quality will be poor

**Timeline**:
- WP-02 must complete: End of Month 2 (Q1 2026)
- WP-01 requires governance: Start of Month 3 (Q1 2026)
- Buffer: 2 weeks

**Owner**: [CDO / Data Governance Lead]  
**Stakeholders**: [CDP Project Manager, Business Analysts]

**Specific Requirements from WP-02**:
1. Data quality rules defined
2. Data ownership model established
3. Data steward roles assigned
4. Master data management process documented
5. Data governance tools selected

**Impact if Not Met**:
- WP-01 delayed by 4 weeks
- CDP data quality targets not achievable (65% vs 90% target)
- Business adoption at risk
- Phase 1 milestone at risk

**Mitigation Plan**:
1. **Advance Planning**:
   - Start WP-02 governance design in Month 1
   - Run WP-02 governance workshops early
   - Define minimum viable governance for WP-01

2. **Contingency**:
   - If WP-02 delayed, implement interim governance rules
   - Phase WP-01 to start with less complex data
   - Add 2-week buffer in WP-01 schedule

**Monitoring**:
- Weekly checkpoint between WP-01 and WP-02 leads
- WP-02 milestones tracked on critical path
- Early warning if WP-02 slips by >3 days

**Status**: 🟢 On Track  
**Progress**: 60% complete
- ✅ Data quality rules drafted
- ✅ Ownership model defined
- ⏳ Steward assignments in progress
- ⏳ MDM process being documented

**Last Reviewed**: YYYY-MM-DD  
**Next Checkpoint**: YYYY-MM-DD

[Repeat for other critical dependencies]

---

## 6. RAID Management Process

### 6.1 Identification

**How items are identified**:
- Weekly team meetings
- Stakeholder feedback
- Status reports
- Architecture reviews
- Lessons learned sessions

**Who can raise RAID items**:
- Any team member
- Stakeholders
- Vendors
- External parties

### 6.2 Assessment

**Risk Assessment**: Evaluate impact and probability, calculate score  
**Assumption Validation**: Identify validation method and owner  
**Issue Prioritization**: Assess urgency and impact  
**Dependency Mapping**: Identify type, criticality, and timeline

### 6.3 Response Planning

**Risks**: Define mitigation strategy (avoid, reduce, transfer, accept)  
**Assumptions**: Create validation plan and contingency  
**Issues**: Develop resolution plan with timeline  
**Dependencies**: Establish monitoring and contingency plans

### 6.4 Monitoring and Review

**Review Frequency**:
- **Weekly**: Program team reviews all RAID items
- **Monthly**: Steering committee reviews high-priority items
- **Quarterly**: Comprehensive RAID review and cleanup

**Escalation Criteria**:
- Risk score ≥15 → Escalate to Steering Committee
- Issue blocking critical path → Escalate immediately
- Assumption validation failed → Escalate to sponsor
- Dependency blocked >1 week → Escalate to PMO

### 6.5 Closure

**Risks**: Can be closed when mitigated, transferred, or accepted  
**Assumptions**: Closed when validated or converted to risk/issue  
**Issues**: Closed when resolved and solution verified  
**Dependencies**: Closed when satisfied or no longer relevant

---

## 7. RAID Dashboard

### 7.1 Current Status Summary

**As of**: [Date]

```
RISKS                    ASSUMPTIONS
━━━━━━━━━━━━━━━━━━━━    ━━━━━━━━━━━━━━━━━━━━
Total:     15            Total:     12
🔴 High:    4            ✅ Validated: 8
🟡 Medium:  7            ⏳ Pending:   3
🟢 Low:     4            ❌ Invalid:   1

ISSUES                   DEPENDENCIES
━━━━━━━━━━━━━━━━━━━━    ━━━━━━━━━━━━━━━━━━━━
Total:      8            Total:     10
🔴 High:    2            🟢 On Track:  6
🟡 Medium:  3            🟡 At Risk:   2
🟢 Low:     3            🔴 Blocked:   1
                         ✅ Complete:  1
```

### 7.2 Trends

**Risks**:
- New risks identified this week: [N]
- Risks closed this week: [N]
- Trend: [↑ Increasing / → Stable / ↓ Decreasing]

**Assumptions**:
- Assumptions validated this week: [N]
- New assumptions identified: [N]
- Invalid assumptions converted to risks: [N]

**Issues**:
- New issues raised this week: [N]
- Issues resolved this week: [N]
- Average resolution time: [X days]

**Dependencies**:
- Dependencies at risk: [N]
- Dependencies blocked: [N]
- Dependencies completed: [N]

---

## 8. Action Items

### 8.1 Critical Actions Required

| ID | Action | Owner | Due Date | Status |
|----|--------|-------|----------|--------|
| ACT-001 | [Action from risk R-001] | [Name] | YYYY-MM-DD | Open |
| ACT-002 | [Action from issue I-001] | [Name] | YYYY-MM-DD | In Progress |
| ACT-003 | [Action from dependency D-002] | [Name] | YYYY-MM-DD | Open |

### 8.2 Escalations Required

| Item | Type | Reason | Escalate To | By Date |
|------|------|--------|-------------|---------|
| R-001 | Risk | High score (20), needs exec decision | Steering Committee | YYYY-MM-DD |
| A-003 | Assumption | Validation failed | Executive Sponsor | YYYY-MM-DD |
| I-001 | Issue | Blocking critical path >1 week | PMO Director | YYYY-MM-DD |

---

## 9. Integration Points

### 9.1 Related Documents
- EA Vision: [Link] - Strategic context for risks
- Architecture Roadmap: [Link] - Source of dependencies
- Work Package Plans: [Links] - Detailed risk/issue context
- Governance Framework: [Link] - Escalation procedures

### 9.2 TOGAF Integration
- **Phase E-F (Roadmap)**: RAID log feeds into risk management section
- **Architecture Governance**: RAID items tracked in ARB reviews
- **Requirements Management**: Dependencies link to requirements traceability

### 9.3 BMAD Integration
- **RAID items** → **BMAD SM Agent** → Risk register in backlog
- **Dependencies** → **BMAD PM Agent** → Sprint planning constraints
- **Issues** → **BMAD Developer** → Blockers tracked in daily standup
- **Assumptions** → **BMAD Analyst** → Requirements validation

---

## 10. Appendices

### 10.1 RAID Item Template

**RAID-[Type]-[###]**: [Title]

**Category**: [Category]  
**Priority/Score**: [Priority/Score]  
**Description**: [Detailed description]  
**Impact**: [Impact analysis]  
**Owner**: [Name]  
**Status**: [Status]  
**Date Raised**: YYYY-MM-DD  
**Target Date**: YYYY-MM-DD  

**Response Plan**: [Mitigation/Resolution/Validation/Monitoring plan]  
**Progress**: [Current status and updates]  
**Next Actions**: [Specific next steps]

### 10.2 Change Log

| Date | RAID Item | Change | Changed By |
|------|-----------|--------|------------|
| YYYY-MM-DD | R-005 | Added new technical risk | [Name] |
| YYYY-MM-DD | I-002 | Closed - resolved | [Name] |
| YYYY-MM-DD | D-001 | Updated status to at risk | [Name] |

---

## Approval

| Role | Name | Date Reviewed |
|------|------|---------------|
| Program Manager | [Name] | YYYY-MM-DD |
| Enterprise Architect | [Name] | YYYY-MM-DD |
| Steering Committee | [Name] | YYYY-MM-DD |

---

**Last Updated**: YYYY-MM-DD  
**Next Review**: YYYY-MM-DD (Weekly)  
**Distribution**: Program team, Steering Committee, ARB
