# Learn Tech Skill

English | [中文](README.md)

Search official docs, design a learning roadmap, and generate a dark-theme HTML slide deck — learn any technology with one command.

## Installation

### Option 1: Direct Copy (Recommended)

```bash
# Global install (available in all projects)
cp -r skills/learn-tech ~/.claude/skills/learn-tech

# Or project-level install (current project only)
cp -r skills/learn-tech .claude/skills/learn-tech
```

### Option 2: Git Clone

```bash
# Global
git clone https://github.com/wudi3632-ctrl/learn-tech-skill.git /tmp/lts
cp -r /tmp/lts/skills/learn-tech ~/.claude/skills/learn-tech
rm -rf /tmp/lts

# Project-level
git clone https://github.com/wudi3632-ctrl/learn-tech-skill.git /tmp/lts
cp -r /tmp/lts/skills/learn-tech .claude/skills/learn-tech
rm -rf /tmp/lts
```

### Option 3: Install as Plugin (Claude Code)

```bash
/plugin marketplace add wudi3632-ctrl/learn-tech-skill
/plugin install learn-tech-skill@wudi3632-ctrl/learn-tech-skill
```

## Usage

After installation, trigger the skill in Claude Code:

```
/learn-tech React
/learn-tech PyTorch
/learn-tech LangChain and LangGraph
```

Output: `learning_output/<TechName>_slides.html` — open in any browser.

## Controls

| Key | Action |
|-----|--------|
| `←` / `→` | Previous / Next slide |
| `Space` / `Enter` | Next slide |
| `T` | Table of contents sidebar |
| `N` | Speaker notes |
| `F` | Fullscreen |
| `Home` / `End` | First / Last slide |

## File Structure

```
skills/learn-tech/
├── SKILL.md                       # Skill entry point (YAML frontmatter + instructions)
├── scripts/
│   └── generate_html_ppt.py       # JSON → HTML generation script
└── references/
    ├── ppt_style.css              # Dark theme stylesheet (665 lines)
    └── ppt_template.html          # HTML template
```

## How It Works

1. **Research** — Search official docs, tutorials, best practices
2. **Roadmap** — Design 5–8 chapters following cognitive progression
3. **Content** — Write 3–5 slides per chapter with runnable code examples
4. **Generate** — Python script converts JSON to HTML slide deck
5. **Summary** — Roadmap table, resource links, next-step recommendations

## Requirements

- Claude Code / Claude.ai / any AI coding tool that supports SKILL.md
- Python 3.8+ (for the generation script)

## License

MIT
