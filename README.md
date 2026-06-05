# Learn Tech Skill

[English](README_EN.md) | 中文

搜索官方文档、设计学习路线、生成暗色主题 HTML 幻灯片——一条命令学会任何技术。

## 安装

### 方式 1：直接复制（推荐）

```bash
# 全局安装（所有项目可用）
cp -r skills/learn-tech ~/.claude/skills/learn-tech

# 或项目级安装（仅当前项目）
cp -r skills/learn-tech .claude/skills/learn-tech
```

### 方式 2：Git Clone

```bash
# 全局
git clone https://github.com/wudi3632-ctrl/learn-tech-skill.git /tmp/lts
cp -r /tmp/lts/skills/learn-tech ~/.claude/skills/learn-tech
rm -rf /tmp/lts

# 项目级
git clone https://github.com/wudi3632-ctrl/learn-tech-skill.git /tmp/lts
cp -r /tmp/lts/skills/learn-tech .claude/skills/learn-tech
rm -rf /tmp/lts
```

### 方式 3：作为 Plugin 安装（Claude Code）

```bash
/plugin marketplace add wudi3632-ctrl/learn-tech-skill
/plugin install learn-tech-skill@wudi3632-ctrl/learn-tech-skill
```

## 使用

安装后在 Claude Code 中直接触发：

```
/learn-tech React
/learn-tech PyTorch
/learn-tech LangChain和LangGraph
```

输出文件：`learning_output/<技术名>_slides.html`，浏览器打开即可。

## 快捷键

| 按键 | 功能 |
|------|------|
| `←` / `→` | 上一页 / 下一页 |
| `Space` / `Enter` | 下一页 |
| `T` | 目录侧边栏 |
| `N` | 演讲者备注 |
| `F` | 全屏 |
| `Home` / `End` | 首页 / 末页 |

## 文件结构

```
skills/learn-tech/
├── SKILL.md                       # Skill 入口（YAML frontmatter + 指令）
├── scripts/
│   └── generate_html_ppt.py       # JSON → HTML 生成脚本
└── references/
    ├── ppt_style.css              # 暗色主题样式（665 行）
    └── ppt_template.html          # HTML 模板
```

## 工作原理

1. **信息收集** — 搜索官方文档、教程、最佳实践
2. **路线设计** — 5~8 章认知递进式学习路线
3. **内容撰写** — 每章 3~5 张幻灯片 + 完整代码示例
4. **生成 PPT** — Python 脚本将 JSON 转为 HTML 幻灯片
5. **总结输出** — 表格、资源链接、下一步建议

## 环境要求

- Claude Code / Claude.ai / 支持 SKILL.md 的 AI 编程工具
- Python 3.8+（用于生成脚本）

## License

MIT
