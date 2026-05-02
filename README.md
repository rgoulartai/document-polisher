# Document Polisher

Transform plain documents into professionally-styled masterpieces with world-class brand aesthetics.

A comprehensive collection of Claude Code skills for document generation, styling, and manipulation. Apply premium brand styling from McKinsey, Deloitte, Stripe, Apple, and 6 more leading brands to your DOCX documents.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Claude Code](https://img.shields.io/badge/Claude%20Code-Skills-orange.svg)

---

## Features

### 10 Premium Brand Themes

Transform your documents with professional styling:

| Category | Brands | Best For |
|----------|--------|----------|
| **Editorial** | The Economist | Reports, analysis, thought leadership |
| **Consulting** | McKinsey, Deloitte, KPMG | Strategy decks, executive summaries, audits |
| **Tech** | Stripe, Apple, IBM, Linear | API docs, developer guides, product specs |
| **Productivity** | Notion | Wikis, project plans, documentation |
| **Design** | Figma | Creative briefs, design docs, brand guidelines |

### Core Document Skills

- **document-polisher** - Apply premium brand styling to DOCX documents
- **docx** - Create and edit Word documents with full formatting support
- **pdf** - Generate, merge, split, and fill PDF forms
- **xlsx** - Work with spreadsheets including formulas and data analysis
- **pptx** - Create and modify PowerPoint presentations

### Additional Creative Skills

- **canvas-design** - Create PNG/PDF visual designs
- **algorithmic-art** - Generate p5.js-based generative art
- **frontend-design** - Build production-grade frontend interfaces
- **theme-factory** - Apply themes to various artifacts

---

## Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/rgoulartai/document-polisher.git
cd document-polisher
```

### 2. Set Up Python Environment

```bash
cd claude-code-polished-documents-skills

# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate  # macOS/Linux
# or
.\venv\Scripts\activate   # Windows

# Install dependencies
pip install python-docx
```

### 3. Copy Skills to Claude Code

```bash
# For global skills (available in all projects)
cp -r .claude/skills/* ~/.claude/skills/

# Or for project-specific skills
cp -r .claude/skills /path/to/your/project/.claude/
```

### 4. Use in Claude Code

Simply ask Claude Code to polish your documents:

```
Polish my report.docx with the McKinsey style
```

Or use the skill directly:

```
/document-polisher
```

---

## Usage Examples

### Apply Brand Styling

```bash
# In Claude Code
Polish my quarterly-report.docx with the Deloitte style

# Or via command line
python claude-code-polished-documents-skills/.claude/skills/document-polisher/scripts/apply_brand.py \
    input.docx \
    mckinsey \
    output.docx
```

### Available Brands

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

---

## Documentation

Comprehensive documentation is available in the `claude-code-polished-documents-skills` directory:

- [Full README](claude-code-polished-documents-skills/README.md) - Complete features and usage
- [Setup Guide](claude-code-polished-documents-skills/docs/SETUP.md) - Detailed installation instructions
- [Quick Start Prompts](claude-code-polished-documents-skills/quick-start/QUICK-START.md) - Copy-paste prompts
- [MCP Servers](claude-code-polished-documents-skills/docs/MCP-SERVERS.md) - FireCrawl integration for custom brands
- [Troubleshooting](claude-code-polished-documents-skills/docs/TROUBLESHOOTING.md) - Common issues and solutions

---

## Creating Custom Brands

### Using FireCrawl (Recommended)

Extract brand identity from any website:

```
Use FireCrawl to extract branding from https://company.com and add it as a new brand
```

### Manual Configuration

Add your brand to `claude-code-polished-documents-skills/.claude/skills/document-polisher/templates/brand-mapping.json` with colors, typography, and styling preferences.

---

## Requirements

- Python 3.7+
- python-docx library
- Claude Code CLI
- Microsoft Word (for viewing styled documents)

---

## Repository Structure

```
document-polisher/
├── README.md                                    # This file
├── .gitignore                                   # Excludes sensitive files
└── claude-code-polished-documents-skills/       # Main skills collection
    ├── README.md                                # Full documentation
    ├── .claude/skills/                          # All skills
    │   ├── document-polisher/                   # Main styling skill
    │   ├── docx/                                # Word document tools
    │   ├── pdf/                                 # PDF manipulation
    │   ├── xlsx/                                # Spreadsheet tools
    │   └── pptx/                                # PowerPoint tools
    ├── docs/                                    # Detailed guides
    ├── quick-start/                             # Quick setup prompts
    └── venv/                                    # Python virtual environment
```

---

## Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-brand`)
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

---

## License

MIT License - see [LICENSE](claude-code-polished-documents-skills/LICENSE) for details.

---

## Support

- **Issues**: [GitHub Issues](https://github.com/rgoulartai/document-polisher/issues)
- **Claude Code Help**: Run `/help` in Claude Code

---

Made with Claude Code
