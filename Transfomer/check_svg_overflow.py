#!/usr/bin/env python3
"""
检查test.html中所有SVG是否有内容溢出问题
"""
import re

# 读取文件
with open('/Users/wangshi05/WebstormProjects/正则化/Transfomer/test.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 查找所有SVG
svg_pattern = r'<svg[^>]*viewBox="0 0 (\d+) (\d+)"[^>]*>.*?</svg>'
svgs = list(re.finditer(svg_pattern, content, re.DOTALL))

print(f"找到 {len(svgs)} 个SVG\n")

potential_issues = []

for i, match in enumerate(svgs, 1):
    svg_content = match.group(0)
    width = int(match.group(1))
    height = int(match.group(2))
    start_line = content[:match.start()].count('\n') + 1

    # 查找SVG内所有的y坐标
    y_coords = []

    # 查找 y="数字"
    for y_match in re.finditer(r'y="(\d+)"', svg_content):
        y_coords.append(int(y_match.group(1)))

    # 查找 transform="translate(x, y)"
    for t_match in re.finditer(r'transform="translate\([^,]+,\s*(\d+)\)"', svg_content):
        y_coords.append(int(t_match.group(1)))

    # 查找可能包含的最大y值
    max_y = max(y_coords) if y_coords else 0

    # 查找是否有SVG标题（包含"SVG"字样）
    svg_title = ""
    title_match = re.search(r'(SVG \d+[^<]*)', svg_content)
    if title_match:
        svg_title = title_match.group(1).strip()

    # 计算利用率
    usage_percent = (max_y / height * 100) if height > 0 else 0

    # 如果最大y值超过viewBox高度的90%，可能有溢出
    if usage_percent > 90:
        status = "⚠️ 可能溢出"
        potential_issues.append({
            'num': i,
            'title': svg_title,
            'line': start_line,
            'width': width,
            'height': height,
            'max_y': max_y,
            'usage': usage_percent
        })
    elif usage_percent > 80:
        status = "🟡 接近边界"
    else:
        status = "✅ 正常"

    if svg_title and usage_percent > 75:  # 只显示有标题且使用率>75%的
        print(f"{status} [{i}] {svg_title}")
        print(f"   行号: {start_line}, viewBox: {width}×{height}, 最大y: {max_y}, 利用率: {usage_percent:.1f}%\n")

print("\n" + "="*80)
print(f"潜在问题SVG (利用率>90%): {len(potential_issues)}个\n")

for issue in potential_issues:
    print(f"🔴 [{issue['num']}] {issue['title']}")
    print(f"   行号: {issue['line']}, viewBox高度: {issue['height']}, 最大y: {issue['max_y']}, 利用率: {issue['usage']:.1f}%")
    print(f"   建议增加: {max(100, int((issue['max_y'] - issue['height']) * 1.2))}px\n")
