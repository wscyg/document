#!/usr/bin/env python3
"""
LoRA教程 SVG可视化自动优化脚本
自动为所有SVG添加高级视觉效果
"""

import re
import os
from pathlib import Path

# 高级SVG效果模板
PREMIUM_DEFS = '''<defs>
        <!-- 高级渐变定义 -->
        <linearGradient id="grad-premium-primary" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:#667eea;stop-opacity:1"/>
            <stop offset="50%" style="stop-color:#764ba2;stop-opacity:1"/>
            <stop offset="100%" style="stop-color:#f093fb;stop-opacity:0.9"/>
        </linearGradient>

        <linearGradient id="grad-premium-success" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:#11998e;stop-opacity:1"/>
            <stop offset="100%" style="stop-color:#38ef7d;stop-opacity:1"/>
        </linearGradient>

        <linearGradient id="grad-premium-warning" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:#f093fb;stop-opacity:1"/>
            <stop offset="100%" style="stop-color:#f5576c;stop-opacity:1"/>
        </linearGradient>

        <linearGradient id="grad-premium-info" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:#4facfe;stop-opacity:1"/>
            <stop offset="100%" style="stop-color:#00f2fe;stop-opacity:1"/>
        </linearGradient>

        <linearGradient id="grad-premium-cosmic" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" style="stop-color:#2e3192;stop-opacity:1"/>
            <stop offset="50%" style="stop-color:#1bffff;stop-opacity:1"/>
            <stop offset="100%" style="stop-color:#fa709a;stop-opacity:1"/>
        </linearGradient>

        <!-- 高级滤镜效果 -->
        <filter id="premium-glow">
            <feGaussianBlur stdDeviation="4" result="coloredBlur"/>
            <feMerge>
                <feMergeNode in="coloredBlur"/>
                <feMergeNode in="coloredBlur"/>
                <feMergeNode in="SourceGraphic"/>
            </feMerge>
        </filter>

        <filter id="premium-shadow">
            <feDropShadow dx="0" dy="8" stdDeviation="16" flood-opacity="0.4" flood-color="#000"/>
        </filter>

        <filter id="premium-shadow-sm">
            <feDropShadow dx="0" dy="4" stdDeviation="8" flood-opacity="0.3" flood-color="#000"/>
        </filter>

        <filter id="premium-neon">
            <feGaussianBlur stdDeviation="6" result="coloredBlur"/>
            <feMerge>
                <feMergeNode in="coloredBlur"/>
                <feMergeNode in="coloredBlur"/>
                <feMergeNode in="coloredBlur"/>
                <feMergeNode in="SourceGraphic"/>
            </feMerge>
        </filter>

        <!-- 高级箭头标记 -->
        <marker id="arrow-premium" markerWidth="12" markerHeight="12" refX="6" refY="6" orient="auto">
            <polygon points="0 0, 12 6, 0 12" fill="url(#grad-premium-primary)" filter="url(#premium-glow)"/>
        </marker>

        <marker id="arrow-premium-success" markerWidth="12" markerHeight="12" refX="6" refY="6" orient="auto">
            <polygon points="0 0, 12 6, 0 12" fill="url(#grad-premium-success)"/>
        </marker>

        <marker id="arrow-premium-warning" markerWidth="12" markerHeight="12" refX="6" refY="6" orient="auto">
            <polygon points="0 0, 12 6, 0 12" fill="url(#grad-premium-warning)"/>
        </marker>
    </defs>'''

def enhance_svg_visual(svg_content):
    """增强SVG的视觉效果"""

    # 如果SVG中还没有premium defs，添加它们
    if 'grad-premium-primary' not in svg_content:
        # 在第一个 <defs> 后或第一个内容前添加
        if '<defs>' in svg_content:
            svg_content = svg_content.replace('<defs>', '<defs>\n' + PREMIUM_DEFS)
        else:
            # 在 svg 标签后添加
            svg_content = re.sub(
                r'(<svg[^>]*>)',
                r'\1\n' + PREMIUM_DEFS,
                svg_content,
                count=1
            )

    # 增强矩形元素（添加圆角和阴影）
    svg_content = re.sub(
        r'(<rect[^>]*?)>',
        lambda m: m.group(1) + (' rx="8"' if 'rx=' not in m.group(1) else '') +
                  (' filter="url(#premium-shadow-sm)"' if 'filter=' not in m.group(1) and 'class=' not in m.group(1) else '') + '>',
        svg_content
    )

    # 增强连接线（添加更好的端点）
    svg_content = re.sub(
        r'(<line[^>]*?)stroke-width="(\d+)"',
        r'\1stroke-width="\2" stroke-linecap="round"',
        svg_content
    )

    # 增强路径（添加圆角端点）
    svg_content = re.sub(
        r'(<path[^>]*?)stroke-width="(\d+)"',
        r'\1stroke-width="\2" stroke-linecap="round" stroke-linejoin="round"',
        svg_content
    )

    return svg_content

def optimize_chapter_file(file_path):
    """优化单个章节文件"""
    print(f"优化文件: {file_path}")

    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 查找所有SVG并增强
    svg_pattern = r'(<svg[^>]*>)(.*?)(</svg>)'

    def enhance_match(match):
        svg_start = match.group(1)
        svg_content = match.group(2)
        svg_end = match.group(3)

        enhanced_content = enhance_svg_visual(svg_start + svg_content + svg_end)
        return enhanced_content

    optimized_content = re.sub(svg_pattern, enhance_match, content, flags=re.DOTALL)

    # 保存优化后的文件
    backup_path = file_path.replace('.html', '.backup.html')
    if not os.path.exists(backup_path):
        with open(backup_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"  → 创建备份: {backup_path}")

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(optimized_content)

    # 统计SVG数量
    svg_count = len(re.findall(r'<svg', optimized_content))
    print(f"  ✓ 优化完成，包含 {svg_count} 个SVG")

    return svg_count

def main():
    """主函数"""
    lora_dir = Path(__file__).parent

    # 查找所有章节文件
    chapter_files = sorted(lora_dir.glob('chapter*.html'))

    print("=" * 60)
    print("LoRA教程 SVG可视化自动优化")
    print("=" * 60)
    print(f"\n找到 {len(chapter_files)} 个章节文件\n")

    total_svgs = 0
    for chapter_file in chapter_files:
        svg_count = optimize_chapter_file(chapter_file)
        total_svgs += svg_count
        print()

    print("=" * 60)
    print(f"✓ 优化完成！共优化 {total_svgs} 个SVG")
    print(f"✓ 所有原始文件已备份为 .backup.html")
    print("=" * 60)

if __name__ == '__main__':
    main()
