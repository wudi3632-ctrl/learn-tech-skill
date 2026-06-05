# Learn Tech Skill for Claude Code

A Claude Code skill that generates structured HTML slide presentations for learning any technology. Search official docs, design a learning roadmap, and produce a polished dark-theme HTML PPT with code examples.

## Features

- **One command**: `/learn-tech <technology-name>` triggers the full pipeline
- **Live research**: Uses Context7 + Firecrawl to fetch up-to-date documentation
- **8-chapter roadmap**: Follows a cognitive progression from overview to best practices
- **Code examples**: Every concept comes with a complete, runnable code snippet
- **Dark-theme HTML PPT**: Keyboard navigation, progress bar, TOC sidebar, responsive layout, print-friendly
- **Speaker notes**: Each slide includes hidden notes (toggle with `N` key)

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
```

Output goes to `learning_output/<TechName>_slides.html`. Open in any browser.

## Controls

| Key | Action |
|-----|--------|
| `←` / `→` | Previous / Next slide |
| `Space` / `Enter` | Next slide |
| `T` | Toggle table of contents |
| `N` | Toggle speaker notes |
| `F` | Toggle fullscreen |
| `Home` / `End` | First / Last slide |

Click the right 60% of the screen to go forward, left 40% to go back.

## File Structure

```
.claude/
  commands/
    learn-tech.md          # Main skill command (5-phase workflow)
  scripts/
    generate_html_ppt.py   # Python script to generate HTML from JSON
  references/
    ppt_template.html      # HTML template with placeholders
    ppt_style.css          # Dark-theme CSS (665 lines)
```

## How It Works

The skill executes 5 phases:

1. **Research** - Search official docs via Context7 and Firecrawl
2. **Roadmap** - Design 5-8 chapters following cognitive progression
3. **Content** - Write slides with bullets, code, notes, references
4. **Generate** - Produce the HTML file using the Python script
5. **Summary** - Output roadmap table, resource links, and next steps

## Requirements

- [Claude Code](https://claude.ai/code) CLI
- Python 3.8+ (for the generation script)
- Firecrawl MCP server (recommended) or web search access
- Context7 MCP server (recommended) for library docs

## Example Output

Generated for LangChain & LangGraph (21 slides, 8 chapters):

![Cover slide](https://img.shields.io/badge/slides-21-blue) ![Chapters](https://img.shields.io/badge/chapters-8-green)

## License

MIT
