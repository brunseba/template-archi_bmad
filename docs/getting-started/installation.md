# Installation

This guide will help you set up the BMAD Enterprise Architecture Template repository on your system.

## Prerequisites

### Required
- **Git** 2.0+ - Version control
- **draw.io** - For visual modeling (desktop or web app)
- **Text Editor** - VS Code, Sublime, or any editor

### Optional (for template generation/customization)
- **Python** 3.10+ with uv package manager
- **MkDocs** with Material theme (for local documentation)

### For BMEA Module
- **BMAD Method** - For EA-to-delivery integration

## Installation Steps

### 1. Clone the Repository

```bash
# Clone via HTTPS
git clone https://github.com/your-username/template-archi_bmad.git

# Or clone via SSH
git clone git@github.com:your-username/template-archi_bmad.git

# Navigate to repository
cd template-archi_bmad
```

### 2. Verify Structure

```bash
# List contents
ls -la

# Expected structure:
# ├── README.md
# ├── CHANGELOG.md
# ├── docs/
# ├── templates/
# ├── _bmad/
# ├── scripts/
# └── mkdocs.yml
```

### 3. Install draw.io (Visual Modeling)

**Desktop App** (Recommended):
- Download from [https://www.diagrams.net/](https://www.diagrams.net/)
- Install for your platform (Windows/macOS/Linux)

**Web App**:
- Use [https://app.diagrams.net/](https://app.diagrams.net/)
- No installation needed

### 4. Install Python Dependencies (Optional)

Only needed if you want to generate/customize templates or run local documentation.

```bash
# Install uv (Python package manager)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create virtual environment
uv venv

# Activate virtual environment
source .venv/bin/activate  # macOS/Linux
.venv\Scripts\activate     # Windows

# Install dependencies
uv pip install -r requirements.txt
```

**Or** using standard pip:

```bash
# Create virtual environment
python3 -m venv .venv

# Activate
source .venv/bin/activate  # macOS/Linux
.venv\Scripts\activate     # Windows

# Install
pip install openpyxl python-pptx mkdocs mkdocs-material
```

### 5. Install MkDocs (Optional - for local docs)

```bash
# Using uv
uv pip install mkdocs mkdocs-material \
  mkdocs-git-revision-date-localized-plugin \
  mkdocs-git-committers-plugin-2 \
  mkdocs-with-pdf

# Or using pip
pip install mkdocs mkdocs-material \
  mkdocs-git-revision-date-localized-plugin \
  mkdocs-git-committers-plugin-2 \
  mkdocs-with-pdf
```

### 6. Verify Installation

```bash
# Check Python (if installed)
python --version
# Expected: Python 3.10 or higher

# Check Git
git --version
# Expected: git version 2.x.x

# Test MkDocs (if installed)
mkdocs --version
# Expected: mkdocs, version 1.5.x
```

## Quick Test

### Test Templates

1. **Open an ArchiMate template**:
   ```bash
   # Open with draw.io desktop
   open templates/archimate-customer-template-v2.drawio
   
   # Or drag file into draw.io web app
   ```

2. **Open TOGAF template**:
   ```bash
   open templates/opengroup-strategy-template-v2.drawio
   ```

3. **Test Excel template**:
   - Open `templates/archimate-customer-template.xlsx`
   - Verify all sheets load correctly

### Test Documentation

```bash
# Serve documentation locally (if MkDocs installed)
mkdocs serve

# Open browser to http://127.0.0.1:8000
# Should see this documentation site
```

### Test BMEA Module

```bash
# Read BMEA README
cat _bmad/modules/bmea/README.md

# Browse workflows
ls _bmad/modules/bmea/workflows/
```

## Platform-Specific Notes

### macOS

```bash
# Install Homebrew (if needed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python via Homebrew
brew install python@3.11

# Install draw.io
brew install --cask drawio
```

### Windows

```bash
# Install Python from python.org
# Download: https://www.python.org/downloads/

# Install draw.io
# Download: https://github.com/jgraph/drawio-desktop/releases

# Install Git
# Download: https://git-scm.com/download/win
```

### Linux (Ubuntu/Debian)

```bash
# Install Python
sudo apt update
sudo apt install python3.11 python3-pip

# Install draw.io
sudo snap install drawio

# Git usually pre-installed
sudo apt install git
```

## Troubleshooting

### Issue: Git clone fails

**Solution**:
- Check internet connection
- Verify repository URL
- Try HTTPS instead of SSH (or vice versa)

### Issue: draw.io files won't open

**Solution**:
- Ensure draw.io is installed
- Try web app at app.diagrams.net
- Files are XML-based - view in text editor if needed

### Issue: Python dependencies fail

**Solution**:
```bash
# Upgrade pip
pip install --upgrade pip

# Install dependencies one by one
pip install openpyxl
pip install python-pptx
pip install mkdocs
```

### Issue: MkDocs serve fails

**Solution**:
```bash
# Check mkdocs.yml syntax
mkdocs build --strict

# Install missing plugins
pip install mkdocs-material mkdocs-git-revision-date-localized-plugin
```

## Next Steps

1. **[Quick Start Guide](quickstart.md)** - Get started in 5 minutes
2. **[BMEA Introduction](../bmea/introduction.md)** - Learn about EA workflows
3. **[Templates Overview](../index.md)** - Explore all templates

## Additional Resources

- **draw.io Help**: [https://www.diagrams.net/doc/](https://www.diagrams.net/doc/)
- **MkDocs Documentation**: [https://www.mkdocs.org/](https://www.mkdocs.org/)
- **Python Documentation**: [https://docs.python.org/3/](https://docs.python.org/3/)
- **Git Documentation**: [https://git-scm.com/doc](https://git-scm.com/doc)

---

**Version**: 2.0  
**Last Updated**: January 25, 2026
