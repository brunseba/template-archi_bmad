# BMEA Template Symlinks Fix

**Date**: 2025-01-24  
**Issue**: Template symlinks in `_bmad/modules/bmea/templates/` were not readable/usable

## Problem
All symlinks were created with incorrect relative paths (4 levels: `../../../../`) when they should have used 5 levels (`../../../../../`) to reach the project root from the `templates/{togaf,guides,archimate}/` subdirectories.

## Root Cause
Path calculation error: from `_bmad/modules/bmea/templates/{subdir}/` to project root requires:
- `..` (exit subdir)
- `..` (exit templates)
- `..` (exit bmea)
- `..` (exit modules)
- `..` (exit _bmad)
- `..` (exit to project root)

Total: **6 levels**, but targets in `templates/` and `docs/` only need **5 levels**.

## Affected Files
All 7 symlinks were broken:

### TOGAF Templates (4 files)
- `opengroup-presentation.md` → `templates/opengroup-strategy-presentation.md`
- `opengroup-presentation.pptx` → `templates/opengroup-strategy-presentation.pptx`
- `opengroup-strategy-template-v2.drawio` → `templates/opengroup-strategy-template-v2.drawio`
- `opengroup-strategy-template.xlsx` → `templates/opengroup-strategy-template.xlsx`

### ArchiMate Templates (1 file)
- `archimate-customer-template-v2.drawio` → `templates/archimate-customer-template-v2.drawio`

### Documentation Guides (2 files)
- `archimate-layers-guide.md` → `docs/DRAWIO-LAYERS-GUIDE.md` (also had wrong filename)
- `togaf-adm-guide.md` → `docs/OPENGROUP-DRAWIO-LAYERS-GUIDE.md`

## Solution
Recreated all symlinks with correct paths:

```bash
cd _bmad/modules/bmea/templates

# TOGAF templates
ln -s ../../../../../templates/opengroup-strategy-presentation.md togaf/opengroup-presentation.md
ln -s ../../../../../templates/opengroup-strategy-presentation.pptx togaf/opengroup-presentation.pptx
ln -s ../../../../../templates/opengroup-strategy-template-v2.drawio togaf/opengroup-strategy-template-v2.drawio
ln -s ../../../../../templates/opengroup-strategy-template.xlsx togaf/opengroup-strategy-template.xlsx

# ArchiMate templates
ln -s ../../../../../templates/archimate-customer-template-v2.drawio archimate/archimate-customer-template-v2.drawio

# Guides
ln -s ../../../../../docs/DRAWIO-LAYERS-GUIDE.md guides/archimate-layers-guide.md
ln -s ../../../../../docs/OPENGROUP-DRAWIO-LAYERS-GUIDE.md guides/togaf-adm-guide.md
```

## Verification
All symlinks now resolve correctly:
```
✓ opengroup-presentation.md
✓ opengroup-presentation.pptx
✓ opengroup-strategy-template-v2.drawio
✓ opengroup-strategy-template.xlsx
✓ archimate-layers-guide.md
✓ togaf-adm-guide.md
✓ archimate-customer-template-v2.drawio
```

## Status
**RESOLVED** - All template files in `_bmad/modules/bmea/templates/` are now readable and usable.
