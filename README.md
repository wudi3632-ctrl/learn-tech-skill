# Learn Tech Skill for Claude Code

[English](README_EN.md) | 中文

一个 Claude Code 技能，能够根据技术名称自动搜索官方文档、梳理知识体系、设计学习路线，并生成带有代码示例的暗色主题 HTML 幻灯片演示。

## 功能特性

- **一条命令**：`/learn-tech <技术名称>` 触发完整的生成流程
- **实时调研**：使用 Context7 + Firecrawl 获取最新官方文档
- **8 章学习路线**：按照认知递进原则设计，从概述到最佳实践
- **完整代码示例**：每个知识点配有可运行的代码片段
- **暗色主题 HTML PPT**：键盘导航、进度条、目录侧边栏、响应式布局、打印友好
- **演讲者备注**：每张幻灯片包含隐藏备注（按 `N` 键切换显示）

## 安装

将 `.claude` 文件夹复制到你的项目根目录：

```bash
cp -r .claude /path/to/your/project/
```

或者直接克隆到项目中：

```bash
cd /path/to/your/project
git clone https://github.com/wudi3632/learn-tech-skill.git temp-skill
cp -r temp-skill/.claude .
rm -rf temp-skill
```

## 使用方法

在 Claude Code 中运行：

```
/learn-tech React
/learn-tech PyTorch
/learn-tech Kubernetes
/learn-tech LangChain和LangGraph
```

输出文件位于 `learning_output/<技术名>_slides.html`，用浏览器直接打开即可。

## 快捷键

| 按键 | 功能 |
|------|------|
| `←` / `→` | 上一页 / 下一页 |
| `Space` / `Enter` | 下一页 |
| `T` | 打开/关闭目录侧边栏 |
| `N` | 显示/隐藏演讲者备注 |
| `F` | 全屏切换 |
| `Home` / `End` | 跳到首页 / 末页 |

点击屏幕右侧 60% 区域前进，左侧 40% 区域后退。

## 文件结构

```
.claude/
  commands/
    learn-tech.md          # 主命令文件（5 阶段工作流定义）
  scripts/
    generate_html_ppt.py   # Python 生成脚本，将 JSON 转为 HTML
  references/
    ppt_template.html      # HTML 模板（含占位符）
    ppt_style.css          # 暗色主题样式（665 行）
```

## 工作原理

该技能按 5 个阶段执行：

1. **信息收集** — 通过 Context7 和 Firecrawl 搜索官方文档和教程
2. **路线设计** — 按认知递进原则设计 5~8 个章节
3. **内容撰写** — 为每个知识点编写要点、代码、备注和参考链接
4. **生成 PPT** — 使用 Python 脚本将结构化数据转为 HTML 幻灯片
5. **总结输出** — 输出学习路线表格、资源链接和下一步建议

## 环境要求

- [Claude Code](https://claude.ai/code) CLI
- Python 3.8+（用于生成脚本）
- Firecrawl MCP 服务器（推荐）或 Web 搜索访问
- Context7 MCP 服务器（推荐）用于获取最新库文档

## 示例输出

为 LangChain & LangGraph 生成的学习路线（21 张幻灯片，8 个章节）：

![Slides](https://img.shields.io/badge/slides-21-blue) ![Chapters](https://img.shields.io/badge/chapters-8-green)

## License

MIT
