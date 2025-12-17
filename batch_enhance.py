#!/usr/bin/env python3
"""
批量增强HTML文件 - 添加高级可视化系统
"""
import os
import re
import sys

def enhance_html_file(filepath):
    """为HTML文件添加增强系统引用"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        # 检查是否已经增强过
        if 'advanced-visualizations.css' in content and 'advanced-visualizations.js' in content:
            return False, "已经增强过"

        modified = False

        # 1. 在</head>之前添加CSS引用（如果还没有）
        if 'advanced-visualizations.css' not in content:
            # 查找</head>标签
            head_match = re.search(r'</head>', content, re.IGNORECASE)
            if head_match:
                css_link = '''
    <!-- 高级可视化系统 -->
    <link rel="stylesheet" href="../shared-enhancements.css">
    <link rel="stylesheet" href="../advanced-visualizations.css">
'''
                content = content[:head_match.start()] + css_link + content[head_match.start():]
                modified = True

        # 2. 在</body>之前添加JS引用（如果还没有）
        if 'advanced-visualizations.js' not in content:
            # 查找</body>标签
            body_match = re.search(r'</body>', content, re.IGNORECASE)
            if body_match:
                js_script = '''
<!-- 高级可视化系统JS -->
<script src="../shared-enhancements.js"></script>
<script src="../advanced-visualizations.js"></script>

<script>
// 自动加载高级可视化（如果页面有相应的容器）
document.addEventListener('DOMContentLoaded', function() {
    console.log('✨ 高级可视化系统已加载');

    // 检测并自动添加可视化组件
    if (typeof window.AdvancedViz !== 'undefined') {
        console.log('✅ AdvancedViz组件库可用');

        // 可以在这里添加自动化的可视化插入逻辑
        // 例如：检测特定的class或id，自动添加相应的可视化
    }
});
</script>

'''
                content = content[:body_match.start()] + js_script + content[body_match.start():]
                modified = True

        if modified:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            return True, "成功增强"
        else:
            return False, "无需修改"

    except Exception as e:
        return False, f"错误: {str(e)}"

def main():
    # 定义要处理的目录
    directories = [
        '/Users/wangshi05/WebstormProjects/正则化/Transfomer',
        '/Users/wangshi05/WebstormProjects/正则化/NLP',
        '/Users/wangshi05/WebstormProjects/正则化/深度学习',
        '/Users/wangshi05/WebstormProjects/正则化/机器学习'
    ]

    stats = {
        'total': 0,
        'enhanced': 0,
        'skipped': 0,
        'errors': 0
    }

    for directory in directories:
        print(f"\n{'='*60}")
        print(f"处理目录: {os.path.basename(directory)}")
        print(f"{'='*60}")

        if not os.path.exists(directory):
            print(f"⚠️  目录不存在: {directory}")
            continue

        # 获取所有HTML文件
        html_files = [f for f in os.listdir(directory) if f.endswith('.html')]

        for filename in sorted(html_files):
            filepath = os.path.join(directory, filename)
            stats['total'] += 1

            success, message = enhance_html_file(filepath)

            if success:
                print(f"✅ {filename:40s} - {message}")
                stats['enhanced'] += 1
            elif '错误' in message:
                print(f"❌ {filename:40s} - {message}")
                stats['errors'] += 1
            else:
                print(f"⏭️  {filename:40s} - {message}")
                stats['skipped'] += 1

    # 打印统计信息
    print(f"\n{'='*60}")
    print(f"批量处理完成！")
    print(f"{'='*60}")
    print(f"总文件数: {stats['total']}")
    print(f"成功增强: {stats['enhanced']}")
    print(f"已跳过: {stats['skipped']}")
    print(f"出现错误: {stats['errors']}")
    print(f"{'='*60}\n")

if __name__ == '__main__':
    main()
