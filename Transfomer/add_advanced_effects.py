#!/usr/bin/env python3
"""
Advanced Visual Enhancements for Chapters 10-13
Adds premium sticky notes, 3D effects, glass cards, and scroll animations
"""

import re

def add_premium_sticky_note(chapter_num):
    """Generate a premium sticky note for the chapter"""

    sticky_notes = {
        10: {
            'title': 'Dropout核心要点',
            'content': '''<ul class="note-list-premium">
                <li>Dropout是Transformer的核心正则化技术</li>
                <li>四层防御体系防止过拟合</li>
                <li>训练时随机失活,推理时恢复全部</li>
                <li>合理配置dropout率是关键</li>
            </ul>''',
            'color': 'yellow',
            'pin_color': 'gold'
        },
        11: {
            'title': '完整实现精要',
            'content': '''<ul class="note-list-premium">
                <li>编码器-解码器架构是核心</li>
                <li>多头注意力需要精心实现</li>
                <li>前馈网络使用GELU激活</li>
                <li>正确的初始化至关重要</li>
            </ul>''',
            'color': 'blue',
            'pin_color': 'blue'
        },
        12: {
            'title': '优化策略总览',
            'content': '''<ul class="note-list-premium">
                <li>混合精度训练加速2-3倍</li>
                <li>梯度累积突破显存限制</li>
                <li>学习率预热是必须的</li>
                <li>多种优化技术可组合使用</li>
            </ul>''',
            'color': 'green',
            'pin_color': 'green'
        },
        13: {
            'title': 'KV Cache要点',
            'content': '''<ul class="note-list-premium">
                <li>自回归生成存在大量重复计算</li>
                <li>KV Cache缓存历史计算结果</li>
                <li>推理速度可提升10倍以上</li>
                <li>显存占用需要仔细规划</li>
            </ul>''',
            'color': 'pink',
            'pin_color': 'gold'
        }
    }

    note_data = sticky_notes.get(chapter_num, sticky_notes[10])

    return f'''
<!-- 高级便签纸总结 -->
<div class="sticky-note-premium scroll-reveal-scale">
    <div class="pin-premium {note_data['pin_color']}"></div>
    <div class="note-paper-premium {note_data['color']}">
        <div class="note-content-premium">
            <div class="note-title-premium">{note_data['title']}</div>
            <div class="note-text-premium">
                {note_data['content']}
            </div>
        </div>
    </div>
</div>
'''

def add_advanced_effects(file_path, chapter_num):
    """Add advanced visual effects to a chapter"""

    print(f"\n{'='*60}")
    print(f"Adding Advanced Effects to Chapter {chapter_num}")
    print(f"{'='*60}")

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        original_content = content
        enhancements = []

        # 1. Add premium sticky note near the beginning (after first section-card)
        # Find the first major section and insert sticky note after it
        first_section_pattern = r'(</div><!-- \.section-card -->)'
        sticky_note = add_premium_sticky_note(chapter_num)

        if re.search(first_section_pattern, content):
            # Insert after first section-card
            parts = content.split(first_section_pattern, 1)
            if len(parts) == 2:
                content = parts[0] + first_section_pattern.replace('(', '').replace(')', '') + sticky_note + parts[1]
                enhancements.append("Added premium sticky note summary")

        # 2. Upgrade specific cards to glass-premium with neon-glow
        glass_upgrades = 0
        # Pattern for knowledge-card or section-card that already has scroll-reveal
        for pattern in [
            (r'<div class="knowledge-card scroll-reveal">', '<div class="knowledge-card glass-premium neon-glow scroll-reveal">'),
            (r'<div class="section-card scroll-reveal">', '<div class="section-card glass-premium scroll-reveal-left">'),
        ]:
            old_pattern, new_pattern = pattern
            if old_pattern in content:
                # Upgrade first 2 occurrences
                parts = content.split(old_pattern, 2)
                if len(parts) > 1:
                    content = new_pattern.join(parts[:2]) + old_pattern + ''.join(parts[2:])
                    glass_upgrades += 1

        if glass_upgrades > 0:
            enhancements.append(f"Added glass-premium effects to {glass_upgrades} key sections")

        # 3. Add text-shimmer to section headers
        shimmer_count = 0
        header_patterns = [
            (r'<h2 class="section-title">', '<h2 class="section-title text-shimmer">'),
            (r'<h3 class="subsection-title">', '<h3 class="subsection-title text-shimmer">'),
        ]

        for old, new in header_patterns:
            if old in content:
                # Upgrade first 3 occurrences
                parts = content.split(old, 3)
                if len(parts) > 1:
                    content = new.join(parts[:3]) + old + ''.join(parts[3:])
                    shimmer_count += 1

        if shimmer_count > 0:
            enhancements.append(f"Added text shimmer effects to {shimmer_count} headers")

        # 4. Add scroll-reveal variants to different sections
        scroll_variants = 0

        # Add scroll-reveal-left to odd sections, scroll-reveal-right to even
        section_pattern = r'<div class="content-section">'
        sections = content.split(section_pattern)

        if len(sections) > 1:
            new_content = sections[0]
            for i, section in enumerate(sections[1:], 1):
                if i <= 6:  # Only first 6 sections
                    variant = 'scroll-reveal-left' if i % 2 == 1 else 'scroll-reveal-right'
                    new_content += f'<div class="content-section {variant}">' + section
                    scroll_variants += 1
                else:
                    new_content += section_pattern + section

            if scroll_variants > 0:
                content = new_content
                enhancements.append(f"Added directional scroll animations to {scroll_variants} sections")

        # 5. Add card-3d to code examples or important boxes
        card_3d_count = 0
        code_pattern = r'<div class="code-block">'
        code_replacement = '<div class="code-block card-3d">'

        if code_pattern in content:
            # Upgrade first 2 code blocks
            parts = content.split(code_pattern, 2)
            if len(parts) > 1:
                content = code_replacement.join(parts[:2]) + code_pattern + ''.join(parts[2:])
                card_3d_count += 1

        if card_3d_count > 0:
            enhancements.append(f"Added 3D effects to {card_3d_count} code blocks")

        # Save if changes were made
        if content != original_content:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)

            print(f"\n✅ Successfully enhanced Chapter {chapter_num}")
            print(f"\nEnhancements added:")
            for i, enh in enumerate(enhancements, 1):
                print(f"  {i}. {enh}")

            return True
        else:
            print(f"\n⚠️  No additional enhancements made to Chapter {chapter_num}")
            return False

    except Exception as e:
        print(f"\n❌ Error enhancing Chapter {chapter_num}: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main enhancement process"""

    base_path = "/Users/wangshi05/WebstormProjects/正则化/Transfomer"

    chapters = [
        (f"{base_path}/chapter10.html", 10),
        (f"{base_path}/chapter11.html", 11),
        (f"{base_path}/chapter12.html", 12),
        (f"{base_path}/chapter13.html", 13)
    ]

    print("✨ Adding Advanced Visual Enhancements to Chapters 10-13")
    print("="*60)

    success_count = 0
    for file_path, chapter_num in chapters:
        if add_advanced_effects(file_path, chapter_num):
            success_count += 1

    print(f"\n{'='*60}")
    print(f"📊 Enhancement Summary")
    print(f"{'='*60}")
    print(f"✅ Successfully enhanced: {success_count}/4 chapters")
    print(f"{'='*60}")

    if success_count == 4:
        print("\n🎉 All chapters enhanced with premium features!")
        print("\n🌟 Added Features:")
        print("  • Premium sticky note summaries")
        print("  • Glass-morphism effects")
        print("  • 3D card animations")
        print("  • Text shimmer effects")
        print("  • Directional scroll reveals")
        print("  • Neon glow highlights")
    elif success_count > 0:
        print(f"\n⚠️  {4 - success_count} chapter(s) may need manual review")
    else:
        print("\n❌ Enhancement failed. Please check error messages above.")

    return success_count == 4

if __name__ == "__main__":
    import sys
    sys.exit(0 if main() else 1)
