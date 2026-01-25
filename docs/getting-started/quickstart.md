# Quick Start

Get started with BMAD Enterprise Architecture templates in 5 minutes!

## 1. Choose Your Path

### Path A: Visual Architecture Modeling (2 minutes)
```bash
# Open ArchiMate template
open templates/archimate-customer-template-v2.drawio
```
- Navigate between layer tabs (Strategy, Business, Application, Technology)
- Use View → Layers to toggle layer visibility
- Start modeling your architecture

### Path B: TOGAF ADM Implementation (2 minutes)
```bash
# Open TOGAF template
open templates/opengroup-strategy-template-v2.drawio
```
- View TOGAF ADM cycle tab
- Explore 34 layers across 5 tabs
- Plan your architecture development

### Path C: Complete EA Program with BMEA (5 minutes)
```bash
# Read BMEA introduction
cat _bmad/modules/bmea/HOWTO-USE-BMEA.md | head -50

# Load Enterprise Architect agent
@enterprise-architect

# Initialize EA program
*ea-init
```

## 2. Quick Wins

### Create Your First Capability Map (10 minutes)
1. Open `templates/archimate-customer-template-v2.drawio`
2. Go to Strategy Layer tab
3. Add capabilities using Capability shapes
4. Organize in hierarchy (Level 1 → Level 2 → Level 3)
5. Export as PNG for presentations

### Document Architecture Principles (15 minutes)
1. Copy template: `cp _bmad/modules/bmea/templates/ea-templates/Architecture-Principles-template.md my-principles.md`
2. Edit and fill in your principles
3. Share with stakeholders

### Create Architecture Roadmap (30 minutes)
1. Load Business Architect: `@business-architect`
2. Run capability assessment: `*capability-assessment`
3. Identify top 5 gaps
4. Create work packages
5. Sequence and prioritize

## Next Steps

- [BMEA Introduction](../bmea/introduction.md)
- [Templates Guide](../index.md)
- [Workflows](../bmea/workflows.md)
