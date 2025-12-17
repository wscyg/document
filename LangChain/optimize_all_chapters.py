#!/usr/bin/env python3
"""
LangChain 全章节 SVG 优化脚本
将所有代码块转换为精美的 SVG 可视化
"""

import re
import html as html_module
from pathlib import Path
import hashlib

# 专业配色方案
COLORS = {
    'bg_dark': '#0f172a',
    'bg_code': '#1e293b',
    'keyword': '#c678dd',      # 紫色 - 关键字
    'string': '#98c379',       # 绿色 - 字符串
    'function': '#61afef',     # 蓝色 - 函数名
    'comment': '#5c6370',      # 灰色 - 注释
    'number': '#d19a66',       # 橙色 - 数字
    'class_name': '#e5c07b',   # 黄色 - 类名
    'variable': '#abb2bf',     # 浅灰 - 变量
    'operator': '#56b6c2',     # 青色 - 运算符
    'parameter': '#e06c75',    # 红色 - 参数
    'decorator': '#c678dd',    # 紫色 - 装饰器
    'text': '#e5e7eb',
    'line_num': '#6b7280',
    'border': '#3b82f6',
}


def get_unique_id(content):
    """生成唯一ID"""
    return hashlib.md5(content.encode()).hexdigest()[:8]


def parse_code_line(html_line):
    """解析HTML代码行，提取带颜色的文本片段"""
    parts = []

    # 匹配 span 标签或纯文本
    pattern = r'<span class="([^"]*)">(.*?)</span>|([^<]+)'

    for match in re.finditer(pattern, html_line, re.DOTALL):
        class_name = match.group(1)
        span_text = match.group(2)
        plain_text = match.group(3)

        if span_text is not None:
            # 映射class到颜色
            color_map = {
                'keyword': COLORS['keyword'],
                'string': COLORS['string'],
                'function': COLORS['function'],
                'comment': COLORS['comment'],
                'number': COLORS['number'],
                'class-name': COLORS['class_name'],
                'class': COLORS['class_name'],
                'variable': COLORS['variable'],
                'operator': COLORS['operator'],
                'parameter': COLORS['parameter'],
                'decorator': COLORS['decorator'],
                'builtin': COLORS['function'],
                'punctuation': COLORS['variable'],
            }
            color = color_map.get(class_name, COLORS['text'])
            text = html_module.unescape(span_text)
            parts.append((text, color, class_name == 'keyword'))
        elif plain_text:
            text = html_module.unescape(plain_text)
            parts.append((text, COLORS['text'], False))

    return parts


def create_svg_code_block(code_html, title="Python Code", width=950):
    """创建精美的SVG代码块"""

    # 清理代码
    code_clean = code_html.strip()
    code_clean = re.sub(r'^\s*<pre>\s*<code[^>]*>', '', code_clean)
    code_clean = re.sub(r'</code>\s*</pre>\s*$', '', code_clean)

    lines = code_clean.split('\n')

    # 计算尺寸
    line_height = 22
    padding_top = 55
    padding_bottom = 25
    height = padding_top + (len(lines) * line_height) + padding_bottom

    uid = get_unique_id(code_html + title)

    svg_parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}"
     class="svg-code-block" style="width:100%;height:auto;max-width:{width}px;display:block;margin:1.5rem auto;">
  <defs>
    <linearGradient id="bgGrad{uid}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:{COLORS['bg_code']};stop-opacity:1"/>
      <stop offset="100%" style="stop-color:{COLORS['bg_dark']};stop-opacity:1"/>
    </linearGradient>
    <linearGradient id="headerGrad{uid}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#1e40af;stop-opacity:0.6"/>
      <stop offset="100%" style="stop-color:#7c3aed;stop-opacity:0.6"/>
    </linearGradient>
    <filter id="glow{uid}">
      <feGaussianBlur stdDeviation="2" result="coloredBlur"/>
      <feMerge><feMergeNode in="coloredBlur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="shadow{uid}">
      <feDropShadow dx="0" dy="4" stdDeviation="8" flood-opacity="0.4"/>
    </filter>
  </defs>

  <!-- 背景 -->
  <rect width="{width}" height="{height}" rx="12" fill="url(#bgGrad{uid})" filter="url(#shadow{uid})"/>
  <rect width="{width}" height="{height}" rx="12" fill="none" stroke="{COLORS['border']}" stroke-width="1" opacity="0.3"/>

  <!-- 标题栏 -->
  <rect width="{width}" height="42" rx="12" fill="url(#headerGrad{uid})"/>
  <rect y="30" width="{width}" height="12" fill="url(#headerGrad{uid})"/>

  <!-- macOS 窗口按钮 -->
  <circle cx="20" cy="21" r="6" fill="#ef4444" opacity="0.9">
    <animate attributeName="opacity" values="0.7;1;0.7" dur="2s" repeatCount="indefinite"/>
  </circle>
  <circle cx="42" cy="21" r="6" fill="#fbbf24" opacity="0.9">
    <animate attributeName="opacity" values="0.7;1;0.7" dur="2s" begin="0.3s" repeatCount="indefinite"/>
  </circle>
  <circle cx="64" cy="21" r="6" fill="#22c55e" opacity="0.9">
    <animate attributeName="opacity" values="0.7;1;0.7" dur="2s" begin="0.6s" repeatCount="indefinite"/>
  </circle>

  <!-- 标题 -->
  <text x="{width/2}" y="26" text-anchor="middle" fill="#e5e7eb"
        font-family="'SF Mono',Monaco,Consolas,monospace" font-size="13" font-weight="600">
    {html_module.escape(title)}
  </text>

  <!-- 行号背景 -->
  <rect x="0" y="42" width="50" height="{height-42}" fill="{COLORS['bg_dark']}" opacity="0.5"/>
''']

    # 渲染代码行
    y_pos = padding_top + 12

    for line_num, line in enumerate(lines, 1):
        # 行号
        svg_parts.append(f'''  <text x="28" y="{y_pos}" text-anchor="middle" fill="{COLORS['line_num']}"
        font-family="'SF Mono',Monaco,monospace" font-size="11">{line_num}</text>''')

        # 解析并渲染代码
        parts = parse_code_line(line)
        x_pos = 60
        char_width = 7.8

        for text, color, is_keyword in parts:
            if text:
                escaped_text = html_module.escape(text)
                glow = f' filter="url(#glow{uid})"' if is_keyword else ''
                weight = ' font-weight="600"' if is_keyword else ''
                svg_parts.append(f'''  <text x="{x_pos}" y="{y_pos}" fill="{color}"
        font-family="'SF Mono',Monaco,monospace" font-size="13"{weight}{glow}>{escaped_text}</text>''')
                x_pos += len(text) * char_width

        y_pos += line_height

    svg_parts.append('</svg>')
    return '\n'.join(svg_parts)


def create_architecture_svg(chapter_num):
    """为不同章节创建架构图"""

    if chapter_num == 1:
        return '''
<div class="arch-diagram" style="margin:2rem 0;">
<svg viewBox="0 0 900 400" style="width:100%;max-width:900px;display:block;margin:0 auto;">
  <defs>
    <linearGradient id="archGrad1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#00C896"/>
      <stop offset="100%" style="stop-color:#007965"/>
    </linearGradient>
    <filter id="archGlow"><feGaussianBlur stdDeviation="4"/></filter>
    <marker id="arrow1" markerWidth="10" markerHeight="7" refX="9" refY="3.5" orient="auto">
      <polygon points="0 0, 10 3.5, 0 7" fill="#00C896"/>
    </marker>
  </defs>
  <rect width="900" height="400" rx="16" fill="#0f172a"/>
  <text x="450" y="40" text-anchor="middle" fill="#e5e7eb" font-size="22" font-weight="700">LangChain 核心架构</text>

  <!-- 用户输入 -->
  <g transform="translate(50,100)">
    <rect width="150" height="80" rx="12" fill="url(#archGrad1)" opacity="0.9"/>
    <text x="75" y="35" text-anchor="middle" fill="white" font-size="14" font-weight="600">用户输入</text>
    <text x="75" y="55" text-anchor="middle" fill="#d1fae5" font-size="11">User Query</text>
  </g>

  <!-- Prompt Template -->
  <g transform="translate(250,100)">
    <rect width="150" height="80" rx="12" fill="url(#archGrad1)" opacity="0.9"/>
    <text x="75" y="35" text-anchor="middle" fill="white" font-size="14" font-weight="600">提示模板</text>
    <text x="75" y="55" text-anchor="middle" fill="#d1fae5" font-size="11">Prompt Template</text>
  </g>

  <!-- LLM -->
  <g transform="translate(450,100)">
    <rect width="150" height="80" rx="12" fill="url(#archGrad1)" opacity="0.9"/>
    <text x="75" y="35" text-anchor="middle" fill="white" font-size="14" font-weight="600">大语言模型</text>
    <text x="75" y="55" text-anchor="middle" fill="#d1fae5" font-size="11">LLM (GPT/Claude)</text>
  </g>

  <!-- Output -->
  <g transform="translate(650,100)">
    <rect width="150" height="80" rx="12" fill="url(#archGrad1)" opacity="0.9"/>
    <text x="75" y="35" text-anchor="middle" fill="white" font-size="14" font-weight="600">智能输出</text>
    <text x="75" y="55" text-anchor="middle" fill="#d1fae5" font-size="11">Structured Output</text>
  </g>

  <!-- Memory -->
  <g transform="translate(350,250)">
    <rect width="200" height="70" rx="12" fill="#7c3aed" opacity="0.8"/>
    <text x="100" y="30" text-anchor="middle" fill="white" font-size="14" font-weight="600">记忆系统</text>
    <text x="100" y="50" text-anchor="middle" fill="#ddd6fe" font-size="11">Memory & Context</text>
  </g>

  <!-- 箭头 -->
  <line x1="200" y1="140" x2="250" y2="140" stroke="#00C896" stroke-width="3" marker-end="url(#arrow1)"/>
  <line x1="400" y1="140" x2="450" y2="140" stroke="#00C896" stroke-width="3" marker-end="url(#arrow1)"/>
  <line x1="600" y1="140" x2="650" y2="140" stroke="#00C896" stroke-width="3" marker-end="url(#arrow1)"/>
  <line x1="450" y1="180" x2="450" y2="250" stroke="#7c3aed" stroke-width="2" stroke-dasharray="5,5"/>
</svg>
</div>'''

    elif chapter_num == 5:
        return '''
<div class="arch-diagram" style="margin:2rem 0;">
<svg viewBox="0 0 900 450" style="width:100%;max-width:900px;display:block;margin:0 auto;">
  <defs>
    <linearGradient id="agentGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#f97316"/>
      <stop offset="100%" style="stop-color:#fbbf24"/>
    </linearGradient>
    <marker id="arrow5" markerWidth="10" markerHeight="7" refX="9" refY="3.5" orient="auto">
      <polygon points="0 0, 10 3.5, 0 7" fill="#f97316"/>
    </marker>
  </defs>
  <rect width="900" height="450" rx="16" fill="#0f172a"/>
  <text x="450" y="40" text-anchor="middle" fill="#e5e7eb" font-size="22" font-weight="700">Agent 智能体架构</text>

  <!-- LLM Brain -->
  <g transform="translate(350,80)">
    <rect width="200" height="100" rx="16" fill="url(#agentGrad)" opacity="0.95">
      <animate attributeName="opacity" values="0.85;1;0.85" dur="2s" repeatCount="indefinite"/>
    </rect>
    <text x="100" y="40" text-anchor="middle" fill="white" font-size="16" font-weight="700">🧠 LLM 大脑</text>
    <text x="100" y="65" text-anchor="middle" fill="#fef3c7" font-size="12">决策与推理中心</text>
  </g>

  <!-- Tools -->
  <g transform="translate(50,250)">
    <rect width="160" height="80" rx="12" fill="#3b82f6" opacity="0.9"/>
    <text x="80" y="35" text-anchor="middle" fill="white" font-size="14" font-weight="600">🔍 搜索工具</text>
    <text x="80" y="55" text-anchor="middle" fill="#bfdbfe" font-size="11">Web Search</text>
  </g>

  <g transform="translate(250,250)">
    <rect width="160" height="80" rx="12" fill="#8b5cf6" opacity="0.9"/>
    <text x="80" y="35" text-anchor="middle" fill="white" font-size="14" font-weight="600">🗄️ 数据库</text>
    <text x="80" y="55" text-anchor="middle" fill="#ddd6fe" font-size="11">Database Query</text>
  </g>

  <g transform="translate(450,250)">
    <rect width="160" height="80" rx="12" fill="#ec4899" opacity="0.9"/>
    <text x="80" y="35" text-anchor="middle" fill="white" font-size="14" font-weight="600">📊 计算器</text>
    <text x="80" y="55" text-anchor="middle" fill="#fbcfe8" font-size="11">Calculator</text>
  </g>

  <g transform="translate(650,250)">
    <rect width="160" height="80" rx="12" fill="#14b8a6" opacity="0.9"/>
    <text x="80" y="35" text-anchor="middle" fill="white" font-size="14" font-weight="600">🌐 API</text>
    <text x="80" y="55" text-anchor="middle" fill="#99f6e4" font-size="11">External APIs</text>
  </g>

  <!-- 连接线 -->
  <line x1="450" y1="180" x2="130" y2="250" stroke="#f97316" stroke-width="2" stroke-dasharray="5,5">
    <animate attributeName="stroke-dashoffset" from="0" to="10" dur="0.5s" repeatCount="indefinite"/>
  </line>
  <line x1="450" y1="180" x2="330" y2="250" stroke="#f97316" stroke-width="2" stroke-dasharray="5,5">
    <animate attributeName="stroke-dashoffset" from="0" to="10" dur="0.5s" repeatCount="indefinite"/>
  </line>
  <line x1="450" y1="180" x2="530" y2="250" stroke="#f97316" stroke-width="2" stroke-dasharray="5,5">
    <animate attributeName="stroke-dashoffset" from="0" to="10" dur="0.5s" repeatCount="indefinite"/>
  </line>
  <line x1="450" y1="180" x2="730" y2="250" stroke="#f97316" stroke-width="2" stroke-dasharray="5,5">
    <animate attributeName="stroke-dashoffset" from="0" to="10" dur="0.5s" repeatCount="indefinite"/>
  </line>

  <!-- ReAct 循环 -->
  <g transform="translate(700,100)">
    <rect width="150" height="70" rx="10" fill="#22c55e" opacity="0.8"/>
    <text x="75" y="30" text-anchor="middle" fill="white" font-size="13" font-weight="600">ReAct 循环</text>
    <text x="75" y="50" text-anchor="middle" fill="#bbf7d0" font-size="10">思考→行动→观察</text>
  </g>

  <text x="450" y="420" text-anchor="middle" fill="#64748b" font-size="12" font-style="italic">
    Agent 自主选择工具并执行任务
  </text>
</svg>
</div>'''

    return ''


def add_enhanced_styles(content):
    """添加增强的SVG样式"""

    svg_styles = '''
    <!-- SVG Enhancement Styles -->
    <style>
        .svg-code-block {
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            cursor: default;
        }

        .svg-code-block:hover {
            transform: translateY(-4px);
            filter: drop-shadow(0 20px 40px rgba(59, 130, 246, 0.4));
        }

        .arch-diagram svg {
            transition: all 0.3s ease;
        }

        .arch-diagram svg:hover {
            transform: scale(1.02);
        }

        .code-container {
            position: relative;
            margin: 2rem 0;
        }

        .svg-wrapper {
            border-radius: 12px;
            overflow: hidden;
        }

        @media (max-width: 768px) {
            .svg-code-block {
                font-size: 11px;
            }
        }

        @keyframes codeGlow {
            0%, 100% { filter: drop-shadow(0 0 10px rgba(59,130,246,0.2)); }
            50% { filter: drop-shadow(0 0 25px rgba(59,130,246,0.5)); }
        }
    </style>
'''

    if '</head>' in content:
        content = content.replace('</head>', svg_styles + '\n</head>', 1)

    return content


def process_code_blocks(content, chapter_num):
    """处理所有代码块"""

    # 查找代码容器
    patterns = [
        (r'<div class="code-content">\s*<pre><code[^>]*>(.*?)</code></pre>\s*</div>', 'code-content'),
        (r'<div class="code-block[^"]*">\s*<pre><code[^>]*>(.*?)</code></pre>\s*</div>', 'code-block'),
    ]

    block_count = 0

    for pattern, block_type in patterns:
        matches = list(re.finditer(pattern, content, re.DOTALL))

        for i, match in enumerate(matches):
            code_html = match.group(1)

            # 确定标题
            title = f"Python Code {block_count + 1}"
            if 'pip install' in code_html or 'apt-get' in code_html:
                title = "Shell Command"
            elif 'API_KEY' in code_html or 'export ' in code_html[:50]:
                title = "Environment Config"
            elif 'import ' in code_html[:100]:
                title = f"Python - Example {block_count + 1}"

            # 生成SVG
            svg_code = create_svg_code_block(code_html, title)

            # 替换
            new_block = f'''<div class="code-container svg-enhanced">
    <div class="svg-wrapper">
        {svg_code}
    </div>
</div>'''

            content = content.replace(match.group(0), new_block, 1)
            block_count += 1

    return content, block_count


def process_chapter(file_path, chapter_num):
    """处理单个章节文件"""

    print(f"\n{'='*60}")
    print(f"优化章节 {chapter_num}: {file_path.name}")
    print('='*60)

    # 读取文件
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    original_size = len(content)
    print(f"原始大小: {original_size:,} 字节")

    # 添加样式
    content = add_enhanced_styles(content)
    print("✓ 添加了SVG增强样式")

    # 处理代码块
    content, block_count = process_code_blocks(content, chapter_num)
    print(f"✓ 转换了 {block_count} 个代码块为SVG")

    # 添加架构图（针对特定章节）
    if chapter_num in [1, 5]:
        arch_svg = create_architecture_svg(chapter_num)
        # 在第一个 section 后插入
        first_section = content.find('</section>')
        if first_section > 0:
            content = content[:first_section+10] + arch_svg + content[first_section+10:]
            print(f"✓ 添加了章节{chapter_num}架构图")

    # 写回文件
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

    new_size = len(content)
    print(f"新大小: {new_size:,} 字节 ({new_size-original_size:+,})")
    print(f"✅ 章节 {chapter_num} 优化完成!")

    return block_count


def main():
    """主函数"""

    base_dir = Path('/Users/wangshi05/WebstormProjects/正则化/LangChain')

    print("\n" + "="*60)
    print("   LangChain 全章节 SVG 可视化优化工具")
    print("="*60)
    print("\n功能特性:")
    print("  ✓ 代码块转换为精美SVG")
    print("  ✓ IDE风格窗口控件")
    print("  ✓ 语法高亮 (8种颜色)")
    print("  ✓ 行号显示")
    print("  ✓ 悬停发光效果")
    print("  ✓ 动画效果")
    print("  ✓ 响应式设计")

    # 要处理的章节
    chapters = [
        ('chapter1.html', 1),
        ('chapter2.html', 2),
        ('chapter3.html', 3),
        ('chapter4.html', 4),
        ('chapter5.html', 5),
        ('chapter6.html', 6),
        ('chapter7.html', 7),
        ('chapter8.html', 8),
        ('chapter10.html', 10),
    ]

    total_blocks = 0
    processed_files = 0

    for filename, chapter_num in chapters:
        file_path = base_dir / filename
        if file_path.exists():
            try:
                blocks = process_chapter(file_path, chapter_num)
                total_blocks += blocks
                processed_files += 1
            except Exception as e:
                print(f"✗ 错误处理 {filename}: {e}")
        else:
            print(f"\n⚠ 文件不存在: {filename}")

    print("\n" + "="*60)
    print("   优化完成!")
    print("="*60)
    print(f"\n📊 统计:")
    print(f"   处理文件: {processed_files}")
    print(f"   转换代码块: {total_blocks}")
    print(f"\n🎉 所有章节已优化为精美的SVG可视化!")
    print("="*60 + "\n")


if __name__ == '__main__':
    main()
