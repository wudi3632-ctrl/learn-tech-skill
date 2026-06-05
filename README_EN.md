# Learn Tech Skill for Claude Code

English | [中文](README.md)

A Claude Code skill that automatically searches official documentation, organizes knowledge, designs a learning roadmap, and generates a polished dark-theme HTML slide presentation with code examples — all from a technology name.

## Features

- **One command**: `/learn-tech <technology-name>` triggers the full pipeline
- **Live research**: Uses Context7 + Firecrawl to fetch up-to-date documentation
- **8-chapter roadmap**: Designed following cognitive progression — from overview to best practices
- **Runnable code examples**: Every concept comes with a complete, copy-pasteable code snippet
- **Dark-theme HTML PPT**: Keyboard navigation, progress bar, TOC sidebar, responsive layout, print-friendly
- **Speaker notes**: Each slide includes hidden presenter notes (toggle with `N` key)

## Installation

Copy the `.claude` folder into your project root:

```bash
cp -r .claude /path/to/your/project/
```

Or clone directly into your project:

```bash
cd /path/to/your/project
git clone https://github.com/wudi3632/learn-tech-skill.git temp-skill
cp -r temp-skill/.claude .
rm -rf temp-skill
```

## Usage

In Claude Code, run:

```
/learn-tech React
/learn-tech PyTorch
/learn-tech Kubernetes
/learn-tech LangChain and LangGraph
```

Output is saved to `learning_output/<TechName>_slides.html`. Open in any browser.

## Controls

| Key | Action |
|-----|--------|
| `←` / `→` | Previous / Next slide |
| `Space` / `Enter` | Next slide |
| `T` | Toggle table of contents sidebar |
| `N` | Toggle speaker notes |
| `F` | Toggle fullscreen |
| `Home` / `End` | Jump to first / last slide |

Click the right 60% of the screen to go forward, left 40% to go back.

## File Structure

```
.claude/
  commands/
    learn-tech.md          # Main skill command (5-phase workflow definition)
  scripts/
    generate_html_ppt.py   # Python script: JSON → HTML conversion
  references/
    ppt_template.html      # HTML template with placeholders
    ppt_style.css          # Dark-theme CSS stylesheet (665 lines)
```

## How It Works

The skill executes in 5 phases:

1. **Research** — Search official docs and tutorials via Context7 and Firecrawl
2. **Roadmap** — Design 5–8 chapters following cognitive progression
3. **Content** — Write slide content with bullet points, code, notes, and references
4. **Generate** — Convert structured data to an HTML slide deck using the Python script
5. **Summary** — Output the roadmap table, resource links, and next-step recommendations

## Requirements

- [Claude Code](https://claude.ai/code) CLI
- Python 3.8+ (for the generation script)
- Firecrawl MCP server (recommended) or web search access
- Context7 MCP server (recommended) for fetching up-to-date library docs

## Example Output

Generated for LangChain & LangGraph (21 slides, 8 chapters):

![Slides](https://img.shields.io/badge/slides-21-blue) ![Chapters](https://img.shields.io/badge/chapters-8-green)

## License

MIT
