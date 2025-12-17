#!/usr/bin/env python3
"""
SVG深度增强器
直接修改SVG内部元素，添加渐变、滤镜、动画等高级视觉效果
"""

import re
import os
from pathlib import Path
from datetime import datetime

# SVG增强模板库
GRADIENT_DEFINITIONS = """
    <!-- 增强型渐变定义 -->
    <defs>
        <!-- 主色渐变 - 蓝紫 -->
        <linearGradient id="premiumGradient1" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:#667eea;stop-opacity:1" />
            <stop offset="50%" style="stop-color:#764ba2;stop-opacity:1" />
            <stop offset="100%" style="stop-color:#f093fb;stop-opacity:1" />
        </linearGradient>

        <!-- 次色渐变 - 青绿 -->
        <linearGradient id="premiumGradient2" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:#4facfe;stop-opacity:1" />
            <stop offset="100%" style="stop-color:#00f2fe;stop-opacity:1" />
        </linearGradient>

        <!-- 成功色渐变 - 绿色 -->
        <linearGradient id="premiumGradient3" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:#11998e;stop-opacity:1" />
            <stop offset="100%" style="stop-color:#38ef7d;stop-opacity:1" />
        </linearGradient>

        <!-- 警告色渐变 - 橙色 -->
        <linearGradient id="premiumGradient4" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:#fa709a;stop-opacity:1" />
            <stop offset="100%" style="stop-color:#fee140;stop-opacity:1" />
        </linearGradient>

        <!-- 径向渐变 - 中心发光 -->
        <radialGradient id="radialGlow1">
            <stop offset="0%" style="stop-color:#667eea;stop-opacity:0.8" />
            <stop offset="50%" style="stop-color:#764ba2;stop-opacity:0.5" />
            <stop offset="100%" style="stop-color:#764ba2;stop-opacity:0" />
        </radialGradient>

        <!-- 高级滤镜定义 -->
        <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur stdDeviation="3" result="coloredBlur"/>
            <feMerge>
                <feMergeNode in="coloredBlur"/>
                <feMergeNode in="coloredBlur"/>
                <feMergeNode in="SourceGraphic"/>
            </feMerge>
        </filter>

        <filter id="strongGlow" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur stdDeviation="5" result="coloredBlur"/>
            <feMerge>
                <feMergeNode in="coloredBlur"/>
                <feMergeNode in="coloredBlur"/>
                <feMergeNode in="coloredBlur"/>
                <feMergeNode in="SourceGraphic"/>
            </feMerge>
        </filter>

        <filter id="softShadow" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur in="SourceAlpha" stdDeviation="3"/>
            <feOffset dx="2" dy="2" result="offsetblur"/>
            <feFlood flood-color="#000000" flood-opacity="0.3"/>
            <feComposite in2="offsetblur" operator="in"/>
            <feMerge>
                <feMergeNode/>
                <feMergeNode in="SourceGraphic"/>
            </feMerge>
        </filter>

        <!-- 动画定义 -->
        <animate id="pulseAnim" attributeName="opacity"
            values="1;0.6;1" dur="2s" repeatCount="indefinite"/>
        <animate id="rotateAnim" attributeName="transform"
            attributeType="XML" type="rotate" from="0 0 0" to="360 0 0"
            dur="20s" repeatCount="indefinite"/>
    </defs>
"""

def enhance_svg_elements(svg_content):
    """深度增强SVG元素"""

    # 1. 确保有<defs>标签并添加渐变定义
    if '<defs>' not in svg_content:
        # 在<svg>标签后插入defs
        svg_tag_match = re.search(r'<svg[^>]*>', svg_content)
        if svg_tag_match:
            svg_content = svg_content[:svg_tag_match.end()] + \
                '\n' + GRADIENT_DEFINITIONS + '\n' + \
                svg_content[svg_tag_match.end():]
    else:
        # 在现有defs中添加渐变
        defs_end = svg_content.find('</defs>')
        if defs_end != -1:
            svg_content = svg_content[:defs_end] + \
                '\n' + GRADIENT_DEFINITIONS.strip() + '\n' + \
                svg_content[defs_end:]

    # 2. 增强矩形元素
    def enhance_rect(match):
        rect_str = match.group(0)
        # 添加圆角
        if 'rx=' not in rect_str and 'ry=' not in rect_str:
            rect_str = rect_str.replace('<rect', '<rect rx="8" ry="8"')
        # 添加渐变填充
        if 'fill=' in rect_str and 'url(' not in rect_str:
            rect_str = re.sub(r'fill="([^"]+)"',
                lambda m: f'fill="url(#premiumGradient1)"' if m.group(1) != 'none' else 'fill="none"',
                rect_str)
        # 添加滤镜
        if 'filter=' not in rect_str:
            rect_str = rect_str.replace('<rect', '<rect filter="url(#softShadow)"')
        return rect_str

    svg_content = re.sub(r'<rect[^>]*>', enhance_rect, svg_content)

    # 3. 增强圆形元素
    def enhance_circle(match):
        circle_str = match.group(0)
        # 添加发光效果
        if 'filter=' not in circle_str:
            circle_str = circle_str.replace('<circle', '<circle filter="url(#glow)"')
        # 为填充的圆形添加渐变
        if 'fill=' in circle_str and 'url(' not in circle_str and 'none' not in circle_str:
            circle_str = circle_str.replace('fill="#', 'fill="url(#premiumGradient2)" fill-opacity="0.9" original-fill="#')
        return circle_str

    svg_content = re.sub(r'<circle[^>]*>', enhance_circle, svg_content)

    # 4. 增强路径元素
    def enhance_path(match):
        path_str = match.group(0)
        # 为重要路径添加渐变
        if 'stroke=' in path_str and 'url(' not in path_str:
            path_str = re.sub(r'stroke="([^"]+)"', 'stroke="url(#premiumGradient1)"', path_str)
        # 添加发光滤镜
        if 'filter=' not in path_str and 'stroke=' in path_str:
            path_str = path_str.replace('<path', '<path filter="url(#glow)"')
        return path_str

    svg_content = re.sub(r'<path[^>]*>', enhance_path, svg_content)

    # 5. 增强多边形元素
    def enhance_polygon(match):
        poly_str = match.group(0)
        if 'fill=' in poly_str and 'url(' not in poly_str and 'none' not in poly_str:
            poly_str = re.sub(r'fill="([^"]+)"', 'fill="url(#premiumGradient3)"', poly_str)
        if 'filter=' not in poly_str:
            poly_str = poly_str.replace('<poly', '<poly filter="url(#softShadow)"')
        return poly_str

    svg_content = re.sub(r'<polygon[^>]*>', enhance_polygon, svg_content)
    svg_content = re.sub(r'<polyline[^>]*>', enhance_polygon, svg_content)

    # 6. 增强文本元素
    def enhance_text(match):
        text_str = match.group(0)
        # 为重要文本添加渐变
        if 'font-size=' in text_str and 'fill=' in text_str and 'url(' not in text_str:
            text_str = re.sub(r'fill="([^"]+)"', 'fill="url(#premiumGradient1)"', text_str)
        return text_str

    svg_content = re.sub(r'<text[^>]*>', enhance_text, svg_content)

    # 7. 添加动画效果到关键元素
    def add_animation_to_elements(element_tag):
        """为指定元素添加动画"""
        pattern = f'<{element_tag}([^>]*class="[^"]*highlight[^"]*"[^>]*)>'
        if re.search(pattern, svg_content):
            svg_content = re.sub(
                pattern,
                lambda m: f'<{element_tag}{m.group(1)}>\n                <animate attributeName="opacity" values="0.7;1;0.7" dur="2s" repeatCount="indefinite"/>',
                svg_content
            )

    add_animation_to_elements('rect')
    add_animation_to_elements('circle')
    add_animation_to_elements('path')

    # 8. 添加交互动画（CSS样式）
    svg_styles = """
        <style type="text/css">
            <![CDATA[
                /* SVG内部样式 */
                rect { transition: all 0.3s ease; cursor: pointer; }
                rect:hover { opacity: 0.8; transform: scale(1.05); }
                circle { transition: all 0.3s ease; cursor: pointer; }
                circle:hover { filter: url(#strongGlow); }
                path { transition: all 0.3s ease; }
                path:hover { stroke-width: 3; }
            ]]>
        </style>
    """

    if '<style>' not in svg_content:
        svg_tag_match = re.search(r'<svg[^>]*>', svg_content)
        if svg_tag_match:
            svg_content = svg_content[:svg_tag_match.end()] + \
                '\n' + svg_styles + '\n' + \
                svg_content[svg_tag_match.end():]

    return svg_content

def enhance_svg_container(svg_html):
    """增强SVG容器HTML"""
    # 添加更好的背景和交互效果
    enhanced = svg_html.replace(
        'class="svg-container"',
        'class="svg-container enhanced-svg"'
    )

    # 添加数据属性用于动画
    if 'data-interactive' not in enhanced:
        enhanced = enhanced.replace(
            '<div class="svg-container',
            '<div class="svg-container" data-interactive="true"'
        )

    return enhanced

def process_file(file_path):
    """处理单个文件"""
    print(f"\n🎨 增强文件: {file_path.name}")

    # 读取文件
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 创建备份
    backup_path = file_path.parent / f"{file_path.stem}.deep-backup-{datetime.now().strftime('%Y%m%d-%H%M%S')}.html"
    with open(backup_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"  ✓ 备份已创建: {backup_path.name}")

    # 查找所有SVG并增强
    svg_pattern = re.compile(r'<svg[^>]*>.*?</svg>', re.DOTALL)

    enhanced_count = 0
    def enhance_svg_match(match):
        nonlocal enhanced_count
        svg_content = match.group(0)
        enhanced_svg = enhance_svg_elements(svg_content)
        enhanced_count += 1
        return enhanced_svg

    new_content = svg_pattern.sub(enhance_svg_match, content)

    # 增强SVG容器
    container_pattern = re.compile(r'<div class="svg-container"[^>]*>.*?</div>', re.DOTALL)
    new_content = container_pattern.sub(lambda m: enhance_svg_container(m.group(0)), new_content)

    # 添加增强标志
    if '<!-- Deep SVG Enhancement Applied' not in new_content:
        new_content = new_content.replace(
            '</head>',
            '\n    <!-- Deep SVG Enhancement Applied - ' + datetime.now().strftime('%Y-%m-%d %H:%M:%S') + ' -->\n</head>'
        )

    # 写回文件
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_content)

    print(f"  ✓ 增强了 {enhanced_count} 个SVG元素")

    return enhanced_count

def main():
    """主函数"""
    print("=" * 60)
    print("SVG深度增强器 - 高级视觉效果")
    print("=" * 60)

    # 获取当前目录
    script_dir = Path(__file__).parent
    os.chdir(script_dir)

    total_enhanced = 0

    # 处理所有章节文件
    chapter_files = sorted(script_dir.glob('chapter*.html'))
    index_file = script_dir / 'index.html'

    all_files = chapter_files + ([index_file] if index_file.exists() else [])

    print(f"\n找到 {len(all_files)} 个文件需要处理...")

    for file_path in all_files:
        count = process_file(file_path)
        total_enhanced += count

    print("\n" + "=" * 60)
    print(f"✨ 深度增强完成！")
    print(f"📊 总计增强 {total_enhanced} 个SVG元素")
    print(f"📁 处理了 {len(all_files)} 个文件")
    print(f"⏰ 完成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)

    print("\n🎯 增强效果包括：")
    print("  • 渐变填充 - 使用高级多色渐变")
    print("  • 发光滤镜 - 添加柔和光晕效果")
    print("  • 阴影效果 - 增加立体感")
    print("  • 交互动画 - hover时的动态效果")
    print("  • 脉冲动画 - 关键元素的呼吸效果")
    print("  • 自动圆角 - 矩形元素更加柔和")

    print("\n📖 查看效果：")
    print("  open chapter1.html  # 查看第一章效果")
    print("  open preview-enhancements.html  # 查看预览页面")

if __name__ == "__main__":
    main()