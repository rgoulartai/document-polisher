# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

This repository contains a collection of Claude Code skills for document generation, styling, and manipulation. The flagship skill is **Document Polisher**, which applies premium brand styling (McKinsey, Deloitte, Stripe, Apple, and 6 more) to DOCX documents. Additional skills cover DOCX, PDF, XLSX, and PPTX manipulation, as well as creative tools like canvas design, algorithmic art, and theme factories.

## Architecture

### Skills Organization

All skills are located in `.claude/skills/` with the following structure:

```
.claude/skills/
├── document-polisher/    # Main brand styling skill
│   ├── SKILL.md         # Skill definition and instructions
│   ├── brands/          # Brand reference markdown files (economist.md, mckinsey.md, etc.)
│   ├── templates/       # brand-mapping.json - structured brand data
│   └── scripts/         # apply_brand.py - Python script using python-docx
├── docx/                # Word document manipulation
├── pdf/                 # PDF generation and form filling
├── xlsx/                # Spreadsheet manipulation
├── pptx/                # PowerPoint manipulation
├── theme-factory/       # Theme generation for artifacts
├── canvas-design/       # PNG/PDF visual design
├── algorithmic-art/     # p5.js generative art
├── frontend-design/     # Production-grade frontend components
├── internal-comms/      # Internal communications templates
├── mcp-builder/         # MCP server development guide
├── skill-creator/       # Skill development toolkit
└── web-artifacts-builder/ # Multi-component HTML artifacts
```

### Document Polisher Architecture

The Document Polisher skill follows this workflow:

1. **Brand Selection**: User chooses from 10 pre-configured brands via a formatted menu
2. **Brand Loading**: The `apply_brand.py` script reads brand configuration from `templates/brand-mapping.json`
3. **Document Processing**: Using `python-docx`, the script:
   - Reads the source DOCX file
   - Creates a fresh document with brand styles applied
   - Copies content while preserving structure (headings, lists, tables, formatting)
4. **Output**: Saves the styled document without corrupting the original

**Key Design Decision**: The script recreates documents from scratch rather than modifying XML directly to prevent corruption and ensure cross-platform compatibility.

### Brand Configuration System

Each brand has two representations:

1. **JSON Configuration** (`templates/brand-mapping.json`): Machine-readable structured data with:
   - Colors (primary, accent, text colors)
   - Typography (fonts, weights)
   - Styles (heading sizes, colors, bold/italic)
   - Elements (border radius, table style, accent usage)

2. **Markdown Reference** (`brands/<brand>.md`): Human-readable brand guidelines with:
   - Visual identity description
   - Typography details
   - Color palette
   - Design principles
   - Best use cases

### MCP Integration

The repository supports MCP (Model Context Protocol) servers, particularly:
- **FireCrawl MCP**: Extracts brand identity from websites to create custom brand configurations
- Configuration stored in `~/.claude/mcp_servers.json` or project-level `.claude/mcp_servers.json`

## Python Environment

### Virtual Environment Setup

The repository requires a Python virtual environment for dependency isolation:

```bash
# Create virtual environment
python3 -m venv venv

# Activate
source venv/bin/activate  # macOS/Linux
.\venv\Scripts\activate   # Windows

# Install dependencies
pip install python-docx
```

**Important**: Always activate the virtual environment before running Python scripts or using Claude Code with Python-based skills.

### Dependencies

Core Python dependencies:
- `python-docx`: DOCX file manipulation (required for document-polisher, docx skills)

The repository uses only `python-docx` to keep dependencies minimal. Skills like PDF, PPTX may require additional packages if extended.

## Common Commands

### Setup Commands

```bash
# Clone and navigate to repository
git clone https://github.com/YOUR_USERNAME/claude-code-skills.git
cd claude-code-skills

# Set up Python environment
python3 -m venv venv
source venv/bin/activate
pip install python-docx

# Copy skills globally (available in all projects)
cp -r .claude/skills/* ~/.claude/skills/

# Copy skills locally (project-specific)
cp -r .claude/skills/* /path/to/project/.claude/skills/
```

### Document Polisher Commands

```bash
# Apply brand styling to a document
python .claude/skills/document-polisher/scripts/apply_brand.py input.docx <brand_name> output.docx

# Examples:
python .claude/skills/document-polisher/scripts/apply_brand.py report.docx economist polished_report.docx
python .claude/skills/document-polisher/scripts/apply_brand.py proposal.docx mckinsey styled_proposal.docx

# List available brands
python .claude/skills/document-polisher/scripts/apply_brand.py --list
```

### Available Brand Names

- `economist` - The Economist (editorial, serif, red accents)
- `mckinsey` - McKinsey & Company (consulting, Georgia headings, sharp blue)
- `deloitte` - Deloitte (consulting, Calibri, teal-blue)
- `kpmg` - KPMG (consulting, Calibri, two-tone blue)
- `stripe` - Stripe (tech, Arial, dark blue + purple)
- `apple` - Apple (tech, Arial, minimalist)
- `ibm` - IBM (tech, Arial, enterprise blue)
- `notion` - Notion (productivity, Segoe UI/Arial, clean)
- `linear` - Linear (tech, Arial, modern purple)
- `figma` - Figma (design, Arial, multi-color)

### Skill Usage in Claude Code

```bash
# Invoke document polisher skill
/skill document-polisher

# Invoke other skills
/skill docx
/skill pdf
/skill xlsx
/skill pptx
```

Or simply ask Claude Code naturally:
```
Polish my report.docx with the McKinsey style
Apply Stripe branding to this API documentation
Create a DOCX document with...
```

## Development Patterns

### Adding New Brands

To add a custom brand:

1. **Extract branding from a website** (if using FireCrawl MCP):
   ```
   Extract branding from https://company.com and add it as a new brand theme
   ```

2. **Manual configuration**:
   - Add entry to `.claude/skills/document-polisher/templates/brand-mapping.json`
   - Create reference file at `.claude/skills/document-polisher/brands/brand_name.md`
   - Use cross-platform fonts only (Arial, Calibri, Georgia, Times New Roman, Segoe UI)

### Font Compatibility

The repository prioritizes cross-platform compatibility:
- **Always use web-safe fonts**: Arial, Calibri, Georgia, Times New Roman, Segoe UI
- **Avoid system-specific fonts**: Helvetica (Mac-only), San Francisco (Mac-only)
- The script sets fonts via XML attributes (`w:ascii`, `w:hAnsi`, `w:eastAsia`, `w:cs`) for maximum compatibility

### Document Processing

When working with documents:
- **Never modify DOCX XML directly** - use python-docx API to prevent corruption
- **Always create new documents** rather than editing in-place
- **Preserve original files** - script saves to new output path
- **Handle structure carefully** - maintain heading hierarchy, list types, table structure

### Permissions Configuration

Skills may require permissions in `.claude/settings.local.json`:

```json
{
  "permissions": {
    "allow": [
      "Bash(python:*)",
      "Bash(python3:*)",
      "Bash(pip install:*)",
      "Skill(document-polisher)",
      "Skill(docx)",
      "Bash(python \".claude/skills/document-polisher/scripts/apply_brand.py\":*)"
    ]
  }
}
```

## File Paths and Locations

### Skills Installation

Skills can be installed in two locations:
- **Global**: `~/.claude/skills/` - Available to all projects
- **Project-specific**: `<project>/.claude/skills/` - Available only to that project

### Script Paths

When running Python scripts, use paths relative to project root:
```bash
python .claude/skills/document-polisher/scripts/apply_brand.py input.docx brand output.docx
```

Or use absolute paths for reliability:
```bash
python /full/path/to/.claude/skills/document-polisher/scripts/apply_brand.py input.docx brand output.docx
```

### Virtual Environment Activation

Always activate the virtual environment before running scripts:
```bash
source venv/bin/activate  # macOS/Linux
.\venv\Scripts\activate   # Windows
```

The script will fail with an import error if `python-docx` is not installed in the active environment.

## Key Implementation Details

### Brand Style Application Process

The `apply_brand.py` script follows this algorithm:

1. Load brand configuration from JSON
2. Open source DOCX with python-docx
3. Create new Document instance
4. Configure document-level styles (Normal, Heading 1-3, Title)
5. Iterate through source document paragraphs:
   - Detect paragraph type (heading level, list, table, normal text)
   - Create corresponding paragraph in new document
   - Apply brand styling (font, size, color, spacing)
   - Copy formatting (bold, italic, underline)
   - Preserve alignment and indentation
6. Save new document to output path

### Style Hierarchy

Styles are applied in this priority order:
1. **Document-level styles** (Heading 1, Heading 2, Normal, etc.)
2. **Direct paragraph formatting** (font, size, color)
3. **Run-level formatting** (bold, italic, underline)

This ensures consistent styling while preserving intentional formatting overrides.

### XML Font Attributes

The script sets all four font XML attributes for cross-platform compatibility:
- `w:ascii` - ASCII characters
- `w:hAnsi` - High ANSI characters
- `w:eastAsia` - East Asian languages
- `w:cs` - Complex scripts

This prevents font substitution issues when opening documents on different systems.

## Testing and Verification

### Test Document Polisher Installation

```bash
# List available brands
python .claude/skills/document-polisher/scripts/apply_brand.py --list

# Expected output shows all 10 brands with descriptions
```

### Test Full Workflow

```bash
# In Claude Code:
Create a test document with a title, heading, and paragraph

# Then apply styling:
Polish this document with the McKinsey style

# Verify the output document has correct styling
```

### Common Issues

1. **"Module not found: docx"**: Install python-docx in active virtual environment
2. **Font not rendering**: Ensure source document uses standard Word styles (Heading 1, 2, 3, Normal)
3. **Script path errors**: Run from project root or use absolute paths
4. **Permission errors**: Add required Bash/Skill permissions to `.claude/settings.local.json`

## Documentation

- `README.md` - Main documentation with features and usage examples
- `docs/SETUP.md` - Detailed setup guide with Python environment configuration
- `docs/MCP-SERVERS.md` - MCP server configuration for FireCrawl integration
- `docs/TROUBLESHOOTING.md` - Common issues and solutions
- `quick-start/QUICK-START.md` - Copy-paste prompts for fast setup
- `quick-start/PROMPTS.md` - Ready-to-use prompts for all use cases
- `.claude/skills/*/SKILL.md` - Individual skill documentation

## Additional Skills

Beyond Document Polisher, this repository includes:

- **docx**: Comprehensive DOCX manipulation (creation, editing, extraction)
- **pdf**: PDF generation, merging, splitting, form filling
- **xlsx**: Spreadsheet work with formulas, formatting, analysis
- **pptx**: PowerPoint creation and modification
- **theme-factory**: Apply themes to various artifacts (slides, docs, HTML)
- **canvas-design**: Create PNG/PDF visual designs with design philosophy
- **algorithmic-art**: Generate p5.js-based generative art with seeded randomness
- **frontend-design**: Build production-grade frontend interfaces
- **internal-comms**: Internal communications templates and formats
- **mcp-builder**: Guide for building MCP servers (Python FastMCP or Node/TypeScript)
- **skill-creator**: Tools for creating new Claude Code skills
- **web-artifacts-builder**: Create elaborate multi-component HTML artifacts (React, Tailwind, shadcn/ui)

Each skill has its own `SKILL.md` file with specific instructions and usage patterns.
