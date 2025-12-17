#!/usr/bin/env python3
"""
Optimize Transformer Tutorial Chapters 1-4
Adds unified design system, sticky notes, and reveal-on-scroll animations
"""

import re
import sys

def add_unified_design_system(content, chapter_num):
    """Add unified design system CSS links before </head>"""

    # Find the </head> tag
    head_pattern = r'(</style>\s*)(</head>)'

    design_system_links = '''
    <!-- 🎨 Unified Design System -->
    <link rel="stylesheet" href="shared/shared-styles.css">
    <link rel="stylesheet" href="shared/shared-components.css">
    <link rel="stylesheet" href="shared/shared-animations.css">

'''

    # Check if already added
    if 'Unified Design System' in content:
        print(f"  ✓ Chapter {chapter_num}: Design system already added")
        return content

    replacement = r'\1' + design_system_links + r'\2'
    content = re.sub(head_pattern, replacement, content, count=1)

    print(f"  ✓ Chapter {chapter_num}: Added unified design system")
    return content

def add_shared_interactions(content, chapter_num):
    """Add shared interactions script before </body>"""

    body_pattern = r'(</script>\s*)(</body>)'

    shared_script = '''
<!-- 🚀 Shared Interactions -->
<script src="shared/shared-interactions.js"></script>
'''

    # Check if already added
    if 'Shared Interactions' in content:
        print(f"  ✓ Chapter {chapter_num}: Shared interactions already added")
        return content

    replacement = r'\1' + shared_script + r'\2'
    content = re.sub(body_pattern, replacement, content, count=1, flags=re.MULTILINE)

    print(f"  ✓ Chapter {chapter_num}: Added shared interactions")
    return content

def add_reveal_on_scroll(content, chapter_num):
    """Add reveal-on-scroll and card classes to main content sections"""

    # Patterns to match different card types
    patterns = [
        (r'class="knowledge-card"', 'class="knowledge-card reveal-on-scroll card"'),
        (r'class="section-card"', 'class="section-card reveal-on-scroll card"'),
        (r'class="concept-card"', 'class="concept-card reveal-on-scroll card"'),
    ]

    count = 0
    for pattern, replacement in patterns:
        matches = len(re.findall(pattern, content))
        if matches > 0:
            content = re.sub(pattern, replacement, content)
            count += matches

    if count > 0:
        print(f"  ✓ Chapter {chapter_num}: Added reveal-on-scroll to {count} cards")

    return content

def add_sticky_notes_chapter3(content):
    """Add sticky notes to chapter 3"""

    # Find a good place to add sticky notes (before closing main or last section)
    sticky_notes_html = '''
    <!-- 📝 Sticky Notes Summary -->
    <div style="max-width: 1200px; margin: 3rem auto; display: flex; gap: 2rem; flex-wrap: wrap; justify-content: center;">
        <!-- Sticky Note 1 -->
        <div class="sticky-note">
            <div class="pin red"></div>
            <div class="note-paper yellow">
                <div class="note-content">
                    <p class="note-text">
                        Q, K, V三剑客:<br>
                        🔍 Query → "我要找什么"<br>
                        🔑 Key → "我有什么"<br>
                        📦 Value → "实际内容"
                    </p>
                    <p class="note-signature">— 注意力的三要素 💡</p>
                </div>
            </div>
        </div>

        <!-- Sticky Note 2 -->
        <div class="sticky-note">
            <div class="pin blue"></div>
            <div class="note-paper pink">
                <div class="note-content">
                    <p class="note-text">
                        <span class="wavy-underline">分离Query和Key</span><br>
                        让模型学会:<br>
                        "什么时候该注意什么"<br>
                        而不是简单比较相似度!
                    </p>
                    <p class="note-signature">— 设计精髓 ✨</p>
                </div>
            </div>
        </div>
    </div>
'''

    # Look for a section before closing tags
    if '</main>' in content:
        content = content.replace('</main>', sticky_notes_html + '\n</main>')
        print("  ✓ Chapter 3: Added sticky notes")
    elif '</section>\n</body>' in content:
        content = content.replace('</section>\n</body>', '</section>\n' + sticky_notes_html + '\n</body>')
        print("  ✓ Chapter 3: Added sticky notes")

    return content

def add_sticky_notes_chapter4(content):
    """Add sticky notes to chapter 4"""

    sticky_notes_html = '''
    <!-- 📝 Sticky Notes Summary -->
    <div style="max-width: 1200px; margin: 3rem auto; display: flex; gap: 2rem; flex-wrap: wrap; justify-content: center;">
        <!-- Sticky Note 1 -->
        <div class="sticky-note">
            <div class="pin red"></div>
            <div class="note-paper green">
                <div class="note-content">
                    <p class="note-text">
                        Softmax的作用:<br>
                        📊 归一化权重 → 总和为1<br>
                        🎯 放大差异 → 抑制噪声<br>
                        ⚡ 可微分 → 能反向传播
                    </p>
                    <p class="note-signature">— 注意力的润滑剂 🔥</p>
                </div>
            </div>
        </div>

        <!-- Sticky Note 2 -->
        <div class="sticky-note">
            <div class="pin blue"></div>
            <div class="note-paper blue">
                <div class="note-content">
                    <p class="note-text">
                        <span class="wavy-underline">完整Self-Attention</span><br>
                        = Softmax(Q·K^T / √d_k) · V<br><br>
                        一个公式,统治整个Transformer!
                    </p>
                    <p class="note-signature">— 魔法核心 ⚡</p>
                </div>
            </div>
        </div>
    </div>
'''

    if '</main>' in content:
        content = content.replace('</main>', sticky_notes_html + '\n</main>')
        print("  ✓ Chapter 4: Added sticky notes")
    elif '</section>\n</body>' in content:
        content = content.replace('</section>\n</body>', '</section>\n' + sticky_notes_html + '\n</body>')
        print("  ✓ Chapter 4: Added sticky notes")

    return content

def optimize_chapter(filepath, chapter_num):
    """Optimize a single chapter file"""

    print(f"\n📖 Optimizing Chapter {chapter_num}: {filepath}")

    # Read the file
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"  ❌ Error reading file: {e}")
        return False

    original_size = len(content)

    # Apply optimizations
    content = add_unified_design_system(content, chapter_num)
    content = add_shared_interactions(content, chapter_num)
    content = add_reveal_on_scroll(content, chapter_num)

    # Add chapter-specific sticky notes
    if chapter_num == 3:
        content = add_sticky_notes_chapter3(content)
    elif chapter_num == 4:
        content = add_sticky_notes_chapter4(content)

    # Write the optimized content back
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
    except Exception as e:
        print(f"  ❌ Error writing file: {e}")
        return False

    new_size = len(content)
    size_diff = new_size - original_size
    percent_change = (size_diff / original_size) * 100

    print(f"  ✓ Chapter {chapter_num}: File size: {original_size:,} → {new_size:,} (+{size_diff:,} bytes, +{percent_change:.2f}%)")
    print(f"  ✓ Chapter {chapter_num}: Optimization complete!")

    return True

def main():
    """Main optimization function"""

    print("=" * 60)
    print("Transformer Tutorial Chapters 3-4 Optimizer")
    print("=" * 60)

    base_path = "/Users/wangshi05/WebstormProjects/正则化/Transfomer"

    chapters = [
        (f"{base_path}/chapter3.html", 3),
        (f"{base_path}/chapter4.html", 4),
    ]

    success_count = 0
    for filepath, chapter_num in chapters:
        if optimize_chapter(filepath, chapter_num):
            success_count += 1

    print("\n" + "=" * 60)
    print(f"✨ Optimization Summary: {success_count}/{len(chapters)} chapters successfully optimized")
    print("=" * 60)

    return 0 if success_count == len(chapters) else 1

if __name__ == "__main__":
    sys.exit(main())
