---
description: "Search official docs, design a learning roadmap, and generate a dark-theme HTML slide presentation with code examples for any technology."
when_to_use: "User wants to learn a technology, create a structured learning path, or generate a tech tutorial presentation."
argument-hint: "<technology-name>"
arguments:
  - name: "tech-name"
    description: "Technology to learn, e.g. React, PyTorch, Kubernetes, Rust"
allowed-tools:
  - "mcp__context7__resolve-library-id"
  - "mcp__context7__query-docs"
  - "mcp__firecrawl__firecrawl_search"
  - "mcp__firecrawl__firecrawl_scrape"
  - "mcp__firecrawl__firecrawl_search_feedback"
  - "mcp__web-search-prime__web_search_prime"
  - "mcp__web-reader__webReader"
  - "WebSearch"
  - "Bash"
  - "Read"
  - "Write"
  - "Glob"
  - "Task"
  - "TodoWrite"
---

# Learn Tech Skill — 技术学习路线生成器

根据用户提供的技术名称，搜索官方文档和高质量学习资源，梳理技术知识体系，制定结构化学习路线，并生成带有示例代码的 HTML 幻灯片演示。

## 参数

- `$ARGUMENTS` — 技术名称（必填），如 `React`、`PyTorch`、`Kubernetes`、`Rust` 等

## 执行流程

请严格按照以下 5 个阶段执行。用户提供的参数为：**$ARGUMENTS**

---

### 阶段 1：信息收集（Research）

1. 使用 `firecrawl_search` 或 `web_search_prime` 搜索以下内容（可并行）：
   - `"$ARGUMENTS official documentation"` — 官方文档首页
   - `"$ARGUMENTS getting started tutorial 2025"` — 入门教程
   - `"$ARGUMENTS best practices guide"` — 最佳实践
   - `"$ARGUMENTS learning roadmap beginner to advanced"` — 学习路线
   - `"$ARGUMENTS API reference key concepts"` — 核心概念与 API

2. 使用 `context7` 的 `resolve-library-id` 查找 `$ARGUMENTS` 的 Context7 库 ID，然后用 `query-docs` 获取关键文档。

3. 如果搜索到有价值的 URL，使用 `firecrawl_scrape` 抓取前 3 个最有价值的页面内容（优先官方文档）。

4. 将收集到的所有信息整理为结构化笔记，包含：
   - 技术概览（是什么、解决什么问题、核心特性）
   - 官方资源链接列表
   - 核心概念列表
   - API/语法要点
   - 最佳实践与注意事项

---

### 阶段 2：学习路线设计（Roadmap）

根据收集的信息，设计 **5~8 个章节**的学习路线，遵循认知递进原则：

```
第1章：概述与环境搭建（Overview & Setup）
第2章：核心概念（Core Concepts）
第3章：基础用法（Fundamentals）
第4章：进阶特性（Advanced Features）
第5章：实战项目（Practical Project）
第6章：生态系统与集成（Ecosystem & Integration）
第7章：性能优化与最佳实践（Optimization & Best Practices）
第8章：调试/测试/部署（Testing & Deployment）
```

**每章要求**：
- 3~5 个知识点
- 每个知识点配 1 个可运行的代码示例（代码必须准确、完整）
- 标注学习优先级（必学/推荐/选修）
- 标注预估难度（初级/中级/高级）

---

### 阶段 3：内容撰写（Content Generation）

为每章生成幻灯片内容，严格遵循以下格式：

每张幻灯片包含：
- **标题**：简洁明确
- **要点**：3~5 条核心要点（短句，不要大段文字）
- **代码示例**：使用 ```language 代码块，代码需完整可运行
- **备注**：演讲者备注（补充说明、注意事项）
- **参考链接**：相关官方文档链接

**代码示例要求**：
- 必须基于最新稳定版 API
- 包含注释说明关键步骤
- 输入输出示例完整
- 错误处理示例使用真实场景

---

### 阶段 4：生成 HTML PPT

1. 将所有章节内容组装为 JSON 数据，格式参见 `references/data_format.md`。
2. 使用本 skill 目录下的生成脚本和样式资源：
   - 脚本：`skills/learn-tech/scripts/generate_html_ppt.py`
   - 样式：`skills/learn-tech/references/ppt_style.css`
   - 模板：`skills/learn-tech/references/ppt_template.html`

3. 先将 JSON 数据写入临时文件，然后调用生成脚本：

```bash
python skills/learn-tech/scripts/generate_html_ppt.py --tech "$ARGUMENTS" --input learning_output/slides_data.json --output "learning_output/$ARGUMENTS_slides.html"
```

如果脚本路径不存在（直接安装到 `.claude/skills/` 的场景），使用备选路径：

```bash
python .claude/skills/learn-tech/scripts/generate_html_ppt.py --tech "$ARGUMENTS" --input learning_output/slides_data.json --output "learning_output/$ARGUMENTS_slides.html"
```

如果脚本调用失败，则直接用 Write 工具根据 `ppt_style.css` 中的样式生成完整 HTML 文件。

**输出文件路径**：`learning_output/$ARGUMENTS_slides.html`

---

### 阶段 5：总结输出

最后输出以下内容：

1. **学习路线概览**：以 Markdown 表格展示全部章节和知识点
2. **关键资源链接**：整理所有参考链接
3. **HTML PPT 路径**：告知用户文件位置
4. **下一步建议**：推荐 2~3 个进阶学习方向

---

## 输出格式要求

- 所有内容使用中文撰写（代码和技术术语保留英文）
- 代码示例附带中文注释
- HTML PPT 需支持：
  - 键盘左右箭头/点击翻页
  - 进度条显示
  - 目录导航
  - 代码高亮
  - 响应式布局
  - 打印友好

## 注意事项

- 优先使用 Context7 获取最新文档，避免使用过时的 API
- 搜索时使用当前年份确保获取最新信息
- 代码示例必须基于稳定版本，不使用 beta/alpha API
- 如果技术较新，说明版本号和发布日期
