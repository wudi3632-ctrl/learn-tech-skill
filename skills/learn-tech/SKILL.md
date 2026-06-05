---
name: learn-tech
description: "Use this skill when the user wants to learn a technology, create a structured learning roadmap, or generate a tutorial slide deck. Triggers include: mentioning a technology name with intent to learn, asking for a learning path, requesting a tech tutorial or course outline. Do NOT use for general coding tasks unrelated to learning."
---

# Learn Tech — 技术学习路线生成器

搜索官方文档，设计学习路线，生成暗色主题 HTML 幻灯片。用户提供技术名称作为参数。

## Quick Reference

| 阶段 | 任务 |
|------|------|
| 1. 信息收集 | 搜索官方文档、教程、最佳实践 |
| 2. 路线设计 | 5~8 章，认知递进 |
| 3. 内容撰写 | 每章 3~5 张幻灯片 + 代码示例 |
| 4. 生成 PPT | 调用脚本生成 HTML |
| 5. 总结输出 | 表格 + 资源链接 + 建议 |

---

## 阶段 1：信息收集

用户参数记为 **{TECH}**。并行搜索：

1. `"{TECH} official documentation"` — 官方文档
2. `"{TECH} getting started tutorial"` — 入门教程
3. `"{TECH} best practices guide"` — 最佳实践
4. `"{TECH} learning roadmap beginner to advanced"` — 学习路线
5. `"{TECH} API reference key concepts"` — 核心概念

如果可用，使用 Context7 查找 {TECH} 的库文档。抓取前 3 个有价值的页面（优先官方文档）。

整理为结构化笔记：技术概览、官方链接、核心概念、API 要点、最佳实践。

---

## 阶段 2：学习路线设计

设计 **5~8 章**，遵循认知递进：

```
第1章：概述与环境搭建
第2章：核心概念
第3章：基础用法
第4章：进阶特性
第5章：实战项目
第6章：生态系统与集成
第7章：性能优化与最佳实践
第8章：调试/测试/部署
```

每章要求：
- 3~5 个知识点
- 每个知识点配 1 个完整可运行代码示例
- 标注优先级（必学/推荐/选修）和难度（初级/中级/高级）

---

## 阶段 3：内容撰写

每张幻灯片包含：
- **标题**：简洁明确
- **要点**：3~5 条短句（不要大段文字）
- **代码示例**：完整可运行，基于最新稳定版 API
- **备注**：演讲者补充说明
- **参考链接**：官方文档 URL

---

## 阶段 4：生成 HTML PPT

### Step 1: 写入 JSON

将所有章节内容组装为 JSON，写入 `learning_output/slides_data.json`。

JSON 格式：

```json
{
    "tech_name": "{TECH}",
    "version": "x.x",
    "chapters": [
        {
            "title": "第1章 概述",
            "priority": "必学",
            "difficulty": "初级",
            "slides": [
                {
                    "title": "什么是 {TECH}",
                    "bullets": ["要点1", "要点2"],
                    "code": {"language": "python", "content": "..."},
                    "notes": "演讲者备注",
                    "references": ["https://..."]
                }
            ]
        }
    ]
}
```

### Step 2: 调用生成脚本

```bash
python scripts/generate_html_ppt.py --tech "{TECH}" --input learning_output/slides_data.json --output "learning_output/{TECH}_slides.html"
```

脚本使用相对路径查找 `references/ppt_style.css` 和 `references/ppt_template.html`。如果脚本调用失败，直接用 Write 工具生成完整 HTML（读取 `references/ppt_style.css` 的样式内联）。

### 输出

`learning_output/{TECH}_slides.html` — 浏览器打开即可。

---

## 阶段 5：总结输出

1. **学习路线表格**：Markdown 表格展示全部章节
2. **资源链接**：整理所有参考链接
3. **文件路径**：告知 HTML PPT 位置
4. **下一步建议**：推荐 2~3 个进阶方向

---

## 注意事项

- 优先使用文档查询工具获取最新文档
- 搜索时使用当前年份
- 代码示例基于稳定版本，不用 beta/alpha API
- 内容用中文，代码和技术术语保留英文
