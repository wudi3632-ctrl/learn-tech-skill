#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tech Learning HTML PPT Generator
将结构化的学习内容生成为 HTML 幻灯片演示。

用法:
    python generate_html_ppt.py --tech "React" --input slides_data.json --output output.html
    python generate_html_ppt.py --tech "React" --output output.html  (从 stdin 读取 JSON)

JSON 格式:
{
    "tech_name": "React",
    "version": "18.x",
    "chapters": [
        {
            "title": "第1章 概述与环境搭建",
            "priority": "必学",
            "difficulty": "初级",
            "slides": [
                {
                    "title": "什么是 React",
                    "bullets": ["要点1", "要点2", "要点3"],
                    "code": {"language": "jsx", "content": "const App = () => ..."},
                    "notes": "演讲者备注",
                    "references": ["https://react.dev"]
                }
            ]
        }
    ]
}
"""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from html import escape


def load_template():
    """加载 HTML 模板"""
    template_path = Path(__file__).parent.parent / "references" / "ppt_template.html"
    if template_path.exists():
        with open(template_path, "r", encoding="utf-8") as f:
            return f.read()
    return DEFAULT_TEMPLATE


def load_css():
    """加载 CSS 样式"""
    css_path = Path(__file__).parent.parent / "references" / "ppt_style.css"
    if css_path.exists():
        with open(css_path, "r", encoding="utf-8") as f:
            return f.read()
    return DEFAULT_CSS


def generate_slide_html(slide, slide_index, total_slides):
    """生成单张幻灯片的 HTML"""
    title = escape(slide.get("title", f"Slide {slide_index}"))
    bullets = slide.get("bullets", [])
    code = slide.get("code", {})
    notes = slide.get("notes", "")
    references = slide.get("references", [])

    # 要点列表
    bullets_html = ""
    if bullets:
        items = "\n".join(f'<li>{escape(str(b))}</li>' for b in bullets)
        bullets_html = f'<ul class="slide-bullets">{items}</ul>'

    # 代码块
    code_html = ""
    if code and code.get("content"):
        lang = escape(code.get("language", "javascript"))
        content = escape(code["content"])
        code_html = f'''
        <div class="code-block">
            <div class="code-header">
                <span class="code-lang">{lang}</span>
                <button class="copy-btn" onclick="copyCode(this)">复制</button>
            </div>
            <pre><code class="language-{lang}">{content}</code></pre>
        </div>'''

    # 演讲者备注
    notes_html = ""
    if notes:
        notes_html = f'<aside class="speaker-notes">{escape(notes)}</aside>'

    # 参考链接
    refs_html = ""
    if references:
        ref_items = "\n".join(
            f'<li><a href="{escape(r)}" target="_blank">{escape(r)}</a></li>'
            for r in references
        )
        refs_html = f'<ul class="slide-refs">{ref_items}</ul>'

    # 布局类型判断
    has_code = bool(code_html)
    has_bullets = bool(bullets_html)
    layout_class = "slide-layout"
    if has_code and has_bullets:
        layout_class += " slide-split"
    elif has_code:
        layout_class += " slide-code-focus"
    else:
        layout_class += " slide-text-focus"

    progress = (slide_index / max(total_slides - 1, 1)) * 100

    return f'''
    <div class="slide {layout_class}" data-index="{slide_index}">
        <div class="slide-progress" style="width: {progress:.1f}%"></div>
        <div class="slide-header">
            <h2 class="slide-title">{title}</h2>
        </div>
        <div class="slide-body">
            {bullets_html}
            {code_html}
        </div>
        <div class="slide-footer">
            {refs_html}
            {notes_html}
            <span class="slide-counter">{slide_index + 1} / {total_slides}</span>
        </div>
    </div>'''


def generate_toc_html(chapters):
    """生成目录导航"""
    items = []
    slide_offset = 0
    for ch in chapters:
        ch_title = escape(ch.get("title", ""))
        priority = ch.get("priority", "")
        difficulty = ch.get("difficulty", "")
        badge = ""
        if priority:
            badge += f'<span class="badge badge-priority">{escape(priority)}</span>'
        if difficulty:
            badge += f'<span class="badge badge-difficulty">{escape(difficulty)}</span>'

        sub_items = []
        for i, s in enumerate(ch.get("slides", [])):
            s_title = escape(s.get("title", ""))
            s_idx = slide_offset + i
            sub_items.append(
                f'<li><a href="#" onclick="goToSlide({s_idx})">{s_title}</a></li>'
            )

        items.append(f'''
        <li class="toc-chapter">
            <div class="toc-chapter-title" onclick="toggleTocSection(this)">
                {ch_title} {badge}
                <span class="toc-arrow">&#9662;</span>
            </div>
            <ul class="toc-slides" style="display:none">
                {"".join(sub_items)}
            </ul>
        </li>''')
        slide_offset += len(ch.get("slides", []))

    return f'<ul class="toc-list">{"".join(items)}</ul>'


def generate_html(data):
    """生成完整 HTML"""
    tech_name = escape(data.get("tech_name", "Technology"))
    version = data.get("version", "")
    chapters = data.get("chapters", [])
    date_str = datetime.now().strftime("%Y-%m-%d")

    # 统计
    all_slides = []
    for ch in chapters:
        all_slides.extend(ch.get("slides", []))
    total_slides = len(all_slides)

    # 目录
    toc_html = generate_toc_html(chapters)

    # 幻灯片
    slides_html = ""
    for idx, slide in enumerate(all_slides):
        slides_html += generate_slide_html(slide, idx, total_slides)

    # 章节分隔标记
    chapter_markers = ""
    offset = 0
    for ch in chapters:
        ch_title = escape(ch.get("title", ""))
        n = len(ch.get("slides", []))
        if n > 0:
            chapter_markers += f'<div class="chapter-marker" data-slide="{offset}">{ch_title}</div>'
        offset += n

    css = load_css()

    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{tech_name} 学习路线{' (' + version + ')' if version else ''}</title>
    <style>{css}</style>
</head>
<body>
    <!-- 封面 -->
    <div class="slide slide-cover" data-index="-1">
        <div class="cover-content">
            <h1 class="cover-title">{tech_name}</h1>
            <p class="cover-subtitle">结构化学习路线</p>
            {f'<p class="cover-version">Version {escape(version)}</p>' if version else ''}
            <p class="cover-date">{date_str}</p>
            <p class="cover-stats">{total_slides} 张幻灯片 / {len(chapters)} 个章节</p>
            <button class="cover-start" onclick="nextSlide()">开始学习 →</button>
        </div>
    </div>

    <!-- 目录 -->
    <div class="slide slide-toc" data-index="-2">
        <h2 class="slide-title">学习路线目录</h2>
        {toc_html}
    </div>

    <!-- 幻灯片容器 -->
    <div class="slides-container">
        {slides_html}
    </div>

    <!-- 结尾 -->
    <div class="slide slide-ending" data-index="{total_slides}">
        <div class="ending-content">
            <h1>学习完成！</h1>
            <p>恭喜你完成了 <strong>{tech_name}</strong> 的学习路线</p>
            <div class="ending-resources">
                <h3>推荐继续学习</h3>
                <ul>
                    <li>阅读官方文档深入理解核心概念</li>
                    <li>动手完成实战项目巩固知识</li>
                    <li>参与社区讨论，关注技术动态</li>
                </ul>
            </div>
        </div>
    </div>

    <!-- 控制栏 -->
    <div class="controls">
        <button onclick="prevSlide()" title="上一页 (←)">◀</button>
        <button onclick="toggleToc()" title="目录 (T)">☰</button>
        <button onclick="toggleNotes()" title="备注 (N)">📝</button>
        <button onclick="toggleFullscreen()" title="全屏 (F)">⛶</button>
        <button onclick="nextSlide()" title="下一页 (→)">▶</button>
    </div>

    <!-- 侧边目录 -->
    <div class="sidebar-toc" id="sidebarToc" style="display:none">
        <div class="sidebar-toc-header">
            <h3>目录</h3>
            <button onclick="toggleToc()">✕</button>
        </div>
        {toc_html}
    </div>

    <script>
        // 幻灯片控制
        let currentSlide = -1;  // -1 = cover, -2 = toc
        const slides = [];
        let totalSlideCount = 0;

        function init() {{
            // 收集所有 slide 元素
            document.querySelectorAll('.slide').forEach((el, i) => {{
                slides.push(el);
            }});
            totalSlideCount = slides.length;
            showSlide(0);
        }}

        function showSlide(index) {{
            if (index < 0 || index >= totalSlideCount) return;
            slides.forEach(s => s.classList.remove('active'));
            slides[index].classList.add('active');
            currentSlide = index;
        }}

        function nextSlide() {{
            if (currentSlide < totalSlideCount - 1) showSlide(currentSlide + 1);
        }}

        function prevSlide() {{
            if (currentSlide > 0) showSlide(currentSlide - 1);
        }}

        function goToSlide(n) {{
            // 跳过 cover 和 toc，直接跳到第 n 张内容 slide
            showSlide(n + 2);  // +2 因为 cover 和 toc 占了前两个
        }}

        function toggleToc() {{
            const sb = document.getElementById('sidebarToc');
            sb.style.display = sb.style.display === 'none' ? 'block' : 'none';
        }}

        function toggleTocSection(el) {{
            const sub = el.nextElementSibling;
            const arrow = el.querySelector('.toc-arrow');
            if (sub.style.display === 'none') {{
                sub.style.display = 'block';
                arrow.innerHTML = '&#9662;';
            }} else {{
                sub.style.display = 'none';
                arrow.innerHTML = '&#9656;';
            }}
        }}

        function toggleNotes() {{
            document.body.classList.toggle('show-notes');
        }}

        function toggleFullscreen() {{
            if (!document.fullscreenElement) {{
                document.documentElement.requestFullscreen();
            }} else {{
                document.exitFullscreen();
            }}
        }}

        function copyCode(btn) {{
            const code = btn.closest('.code-block').querySelector('code');
            navigator.clipboard.writeText(code.textContent).then(() => {{
                btn.textContent = '已复制!';
                setTimeout(() => btn.textContent = '复制', 2000);
            }});
        }}

        // 键盘控制
        document.addEventListener('keydown', (e) => {{
            if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'Enter') {{
                e.preventDefault(); nextSlide();
            }} else if (e.key === 'ArrowLeft' || e.key === 'Backspace') {{
                e.preventDefault(); prevSlide();
            }} else if (e.key === 'f' || e.key === 'F') {{
                toggleFullscreen();
            }} else if (e.key === 't' || e.key === 'T') {{
                toggleToc();
            }} else if (e.key === 'n' || e.key === 'N') {{
                toggleNotes();
            }} else if (e.key === 'Home') {{
                showSlide(0);
            }} else if (e.key === 'End') {{
                showSlide(totalSlideCount - 1);
            }}
        }});

        // 点击翻页
        document.addEventListener('click', (e) => {{
            if (e.target.closest('.controls, .sidebar-toc, .code-block, .cover-start, a, button')) return;
            const rect = document.body.getBoundingClientRect();
            const x = e.clientX - rect.left;
            if (x > rect.width * 0.6) nextSlide();
            else if (x < rect.width * 0.4) prevSlide();
        }});

        // 打印样式
        if (window.matchMedia('print').matches) {{
            document.querySelectorAll('.slide').forEach(s => s.classList.add('active'));
        }}

        init();
    </script>
</body>
</html>'''

    return html


def main():
    parser = argparse.ArgumentParser(description="Generate HTML PPT for tech learning")
    parser.add_argument("--tech", required=True, help="Technology name")
    parser.add_argument("--input", help="Input JSON file path")
    parser.add_argument("--output", required=True, help="Output HTML file path")
    args = parser.parse_args()

    # 读取数据
    if args.input:
        with open(args.input, "r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        data = json.load(sys.stdin)

    if not data.get("tech_name"):
        data["tech_name"] = args.tech

    # 生成 HTML
    html = generate_html(data)

    # 确保输出目录存在
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    print(f"[OK] Generated: {output_path.resolve()}")
    print(f"     Slides: {sum(len(ch.get('slides', [])) for ch in data.get('chapters', []))}")
    print(f"     Chapters: {len(data.get('chapters', []))}")


# 默认 CSS（当 ppt_style.css 文件不存在时的回退）
DEFAULT_CSS = """
/* 默认样式，通常由 ppt_style.css 覆盖 */
* { margin: 0; padding: 0; box-sizing: border-box; }
body { font-family: -apple-system, "Segoe UI", "Noto Sans SC", sans-serif; background: #1a1a2e; color: #eee; overflow: hidden; height: 100vh; }
.slide { display: none; position: absolute; inset: 0; padding: 60px 80px; }
.slide.active { display: flex; flex-direction: column; }
"""

# 默认模板（通常不使用，由动态生成替代）
DEFAULT_TEMPLATE = "{{content}}"


if __name__ == "__main__":
    main()
