# DrawIO Layers Feature - Quick Reference Guide

## Overview

The enhanced DrawIO template (`archimate-customer-template-v2.drawio`) uses **multiple layers within each diagram** to provide powerful organization and visualization capabilities.

## What are Layers?

Layers in DrawIO allow you to:
- **Organize elements** into logical groups within a single diagram
- **Toggle visibility** of specific element categories
- **Lock layers** to prevent accidental modifications
- **Create filtered views** for different stakeholders
- **Export selectively** - choose which layers appear in exports

## Accessing the Layers Panel

1. Open your diagram in draw.io
2. Go to **View → Layers** (or press **Ctrl+Shift+L** / **Cmd+Shift+L**)
3. The Layers panel appears on the right side

## Layer Panel Controls

Each layer has these controls:

| Icon | Action | Description |
|------|--------|-------------|
| 👁️ | Visibility | Click eye icon to show/hide layer |
| 🔒 | Lock | Click lock icon to prevent editing |
| ⋮ | Menu | Rename, duplicate, or delete layer |

## Enhanced Template Structure

### Strategy Layer Diagram

| Layer Name | Contains | Use Case |
|------------|----------|----------|
| **Background** | Guide text, background | Always visible for reference |
| **Motivation Elements** | Stakeholders, drivers, goals, outcomes | Show strategic motivation |
| **Strategy Elements** | Resources, capabilities, value streams | Show strategic means |
| **Relationships** | Connections between elements | Toggle to show/hide complexity |
| **Notes & Annotations** | Instructions, legend | Hide when presenting |

**Tip:** Hide "Notes" layer when exporting for executives

### Business Layer Diagram

| Layer Name | Contains | Use Case |
|------------|----------|----------|
| **Background** | Guide text | Reference only |
| **Actors & Roles** | Business actors, roles, collaborations | Focus on organizational structure |
| **Processes & Functions** | Processes, functions, interactions | Focus on behavior |
| **Objects & Data** | Business objects, contracts, products | Focus on information |
| **Relationships** | Connections | Toggle complexity |
| **Notes** | Tips and instructions | Hide in presentations |

**Tip:** Toggle individual layers to create views for different audiences (HR sees Actors, Operations sees Processes)

### Application Layer Diagram

| Layer Name | Contains | Use Case |
|------------|----------|----------|
| **Background** | Guide text | Reference |
| **Current State** | Existing/legacy systems | Show as-is architecture |
| **Target State** | Future/planned applications | Show to-be architecture |
| **Services & Interfaces** | APIs, services | Show integration points |
| **Integration** | Integration platforms, message bus | Show connectivity |
| **Documentation** | Migration notes, strategy | Planning reference |

**Tip:** Toggle between Current/Target to visualize migration path - show both for gap analysis

### Technology Layer Diagram

| Layer Name | Contains | Use Case |
|------------|----------|----------|
| **Background** | Guide text | Reference |
| **On-Premise** | Physical data center infrastructure | Show on-prem assets |
| **Cloud** | Cloud-based infrastructure | Show cloud resources |
| **Network** | Networks, VPNs, devices | Show connectivity |
| **System Software** | Operating systems, platforms | Show software stack |
| **Notes** | Instructions | Hide in presentations |

**Tip:** Hide "Cloud" layer to show only on-premise, or vice versa. Useful for hybrid cloud discussions.

### Cross-Layer View Diagram

| Layer Name | Contains | Use Case |
|------------|----------|----------|
| **Strategy Layer** | Strategic elements | Show/hide strategy context |
| **Business Layer** | Business elements | Show/hide business context |
| **Application Layer** | Application elements | Show/hide application context |
| **Technology Layer** | Technology elements | Show/hide infrastructure |
| **Cross-Layer Relationships** | Connections between layers | Toggle to show dependencies |
| **Instructions** | Usage guide | Hide in presentations |

**Tip:** Create filtered views by hiding layers - e.g., show only Business+Application for requirements discussions

## Common Workflows

### 1. Creating a Stakeholder-Specific View

**Scenario:** Executive wants high-level view without technical details

**Steps:**
1. Open Cross-Layer View diagram
2. Open Layers panel (View → Layers)
3. Hide "Technology Layer"
4. Hide "Cross-Layer Relationships"
5. Hide "Instructions"
6. Export as PDF

**Result:** Clean view showing only Strategy, Business, and Application layers

### 2. Migration Planning

**Scenario:** Planning application modernization

**Steps:**
1. Open Application Layer diagram
2. Show both "Current State" and "Target State" layers
3. Show "Integration" layer
4. Show "Documentation" layer for notes
5. Add migration paths as connections
6. Lock "Current State" to prevent changes to baseline

**Result:** Clear visualization of migration from legacy to modern systems

### 3. Infrastructure Comparison

**Scenario:** Comparing on-premise vs cloud costs

**Steps:**
1. Open Technology Layer diagram
2. **View 1:** Show only "On-Premise" layer
   - Export as "current-infrastructure.png"
3. **View 2:** Show only "Cloud" layer
   - Export as "cloud-option.png"
4. **View 3:** Show both layers
   - Export as "hybrid-architecture.png"

**Result:** Three different views from one diagram

### 4. Workshop Facilitation

**Scenario:** Capturing information in live workshop

**Steps:**
1. Start with all layers visible
2. As you capture info, place elements on appropriate layers
3. During review:
   - Hide "Notes" layer (working notes)
   - Show only relevant layers for current discussion
   - Lock completed layers to prevent accidental changes

**Result:** Organized capture with ability to focus discussions

## Advanced Techniques

### Duplicating Layers for Scenarios

**Use Case:** Comparing multiple architectural options

**Steps:**
1. Right-click on layer in Layers panel
2. Select "Duplicate Layer"
3. Rename to "Option A", "Option B", etc.
4. Modify elements in each layer
5. Toggle between layers to compare

### Layer-Based Export

**Use Case:** Create different document versions

**Steps:**
1. Configure layers for specific audience
2. File → Export as → PNG/PDF
3. In export dialog, check "Selection Only" if needed
4. Hidden layers won't be exported

### Locking Layers

**Use Case:** Protect baseline architecture

**Steps:**
1. Complete your baseline/current state
2. Click lock icon on those layers
3. Work on new layers without risk of changing baseline
4. Unlock when updates needed

## Best Practices

### Naming Conventions

- **Use descriptive names:** "Current Applications" not "Layer 1"
- **Indicate purpose:** "For Export" or "Working Notes"
- **Version markers:** "Option A - Cloud Native" vs "Option B - Hybrid"

### Layer Organization

1. **Background layers first:** Non-editable reference info
2. **Content layers:** Grouped by logical category
3. **Relationship layers:** Keep connections separate
4. **Note layers last:** Working information

### Color Coding

- Use consistent colors across layers within same category
- Match ArchiMate standard colors:
  - Yellow: Strategy
  - Orange: Business
  - Blue: Application
  - Green: Technology

### Performance Tips

- **Limit layer count:** Don't create more than 10 layers per diagram
- **Consolidate when possible:** Merge rarely-used layers
- **Delete unused layers:** Reduce file size

## Troubleshooting

### Can't see Layers panel

**Solution:** View → Layers or Ctrl+Shift+L

### Layer is locked, can't edit

**Solution:** Click lock icon in Layers panel

### Elements disappeared

**Solution:** Check if layer is hidden (eye icon)

### Export doesn't show all elements

**Solution:** Verify all needed layers are visible before export

### Can't move element between layers

**Solution:** Cut element, select target layer, paste

## Keyboard Shortcuts

| Action | Windows/Linux | macOS |
|--------|---------------|-------|
| Open Layers panel | Ctrl+Shift+L | Cmd+Shift+L |
| Hide/Show layer | Click eye icon | Click eye icon |
| Lock/Unlock layer | Click lock icon | Click lock icon |
| Duplicate layer | Right-click → Duplicate | Right-click → Duplicate |

## Examples from Template

### Example 1: Business Layer Organization

```
Business Layer Diagram
├── Background (locked, always visible)
├── Actors & Roles (visible)
│   ├── Business Actor: Sales Department
│   ├── Business Role: Account Manager
│   └── Business Collaboration: Sales Team
├── Processes & Functions (visible)
│   ├── Business Process: Order Processing
│   └── Business Service: Order Fulfillment
├── Objects & Data (visible)
│   └── Business Object: Customer Order
├── Relationships (visible)
│   └── Connections between all elements
└── Notes (hidden for presentations)
```

### Example 2: Application Migration

```
Application Layer Diagram
├── Background (reference)
├── Current State (visible in blue)
│   ├── Legacy System 1
│   ├── Legacy System 2
│   └── Current Database
├── Target State (visible in darker blue)
│   ├── New Cloud System
│   ├── SaaS Solution
│   └── Modern Data Platform
├── Integration (visible)
│   └── Message Bus connecting both states
└── Documentation (visible)
    └── Migration strategy notes
```

Toggle between:
- **Current only:** Baseline architecture
- **Target only:** Future vision
- **Both:** Migration path and dependencies

## Additional Resources

- [DrawIO Layers Documentation](https://www.diagrams.net/doc/layers)
- [ArchiMate Specification](https://pubs.opengroup.org/architecture/archimate3-doc/)
- Template README.md for complete template documentation

## Tips for Success

1. **Start simple:** Don't use all layers immediately
2. **Iterate:** Add layers as needs become clear
3. **Communicate:** Explain layer structure to stakeholders
4. **Document:** Note which layers are for which audiences
5. **Practice:** Try different layer combinations before workshops
6. **Backup:** Save versions before major layer reorganization

---

**Version:** 1.0  
**Last Updated:** January 2026  
**Template:** archimate-customer-template-v2.drawio
