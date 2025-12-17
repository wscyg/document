#!/usr/bin/env python3
"""
Add sticky notes to key concepts in chapters
"""
import re
from pathlib import Path

# Sticky note templates
STICKY_NOTE_TEMPLATES = {
    'yellow': '''
    <!-- 关键概念便签 -->
    <div class="sticky-note" style="margin: 2rem auto; text-align: center;">
        <div class="pin red"></div>
        <div class="note-paper yellow">
            <div class="note-content">
                <p class="note-text">
                    {text}
                </p>
                <p class="note-signature">- 记住这个</p>
            </div>
        </div>
    </div>
''',

    'pink': '''
    <!-- 重要提示便签 -->
    <div class="sticky-note" style="margin: 2rem auto; text-align: center;">
        <div class="pin blue"></div>
        <div class="note-paper pink">
            <div class="note-content">
                <p class="note-text">
                    {text}
                </p>
                <p class="note-signature">- 重要</p>
            </div>
        </div>
    </div>
''',

    'blue': '''
    <!-- 技巧便签 -->
    <div class="sticky-note" style="margin: 2rem auto; text-align: center;">
        <div class="pin gold"></div>
        <div class="note-paper blue">
            <div class="note-content">
                <p class="note-text">
                    {text}
                </p>
                <p class="note-signature">- 小技巧</p>
            </div>
        </div>
    </div>
''',

    'green': '''
    <!-- 总结便签 -->
    <div class="sticky-note" style="margin: 2rem auto; text-align: center;">
        <div class="pin red"></div>
        <div class="note-paper green">
            <div class="note-content">
                <p class="note-text">
                    {text}
                </p>
                <p class="note-signature">- 本章总结</p>
            </div>
        </div>
    </div>
'''
}

# Key concepts to add sticky notes for each chapter
CHAPTER_NOTES = {
    'chapter5.html': [
        {
            'anchor': '<h1 class="hero-title">第5章：极简版Transformer诞生</h1>',
            'note': {
                'color': 'yellow',
                'text': 'Transformer = <span class="wavy-underline">Self-Attention</span> + <span class="wavy-underline">前馈网络</span> + 残差连接'
            },
            'position': 'after'
        },
        {
            'anchor': '<!-- 第1节：',
            'note': {
                'color': 'pink',
                'text': '词嵌入是将<span class="wavy-underline">离散的词ID</span>转换为<span class="wavy-underline">连续向量</span>的关键步骤！'
            },
            'position': 'after'
        }
    ],

    'chapter6.html': [
        {
            'anchor': '<h1',
            'note': {
                'color': 'yellow',
                'text': '多头注意力 = 并行的多个<span class="wavy-underline">单头注意力</span>，捕获不同维度的信息'
            },
            'position': 'after'
        }
    ],

    'chapter7.html': [
        {
            'anchor': '<h1',
            'note': {
                'color': 'blue',
                'text': '位置编码让Transformer知道<span class="wavy-underline">词的顺序</span>，解决了注意力机制的顺序盲点'
            },
            'position': 'after'
        }
    ],

    'chapter8.html': [
        {
            'anchor': '<h1',
            'note': {
                'color': 'green',
                'text': '完整的Transformer = <span class="wavy-underline">编码器</span> + <span class="wavy-underline">解码器</span>，强大而优雅！'
            },
            'position': 'after'
        }
    ]
}

def add_sticky_notes(filepath):
    """Add sticky notes to a chapter file"""
    print(f"\n📌 Adding sticky notes to: {filepath.name}")

    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    chapter_key = filepath.name

    if chapter_key not in CHAPTER_NOTES:
        print(f"  ⚠️  No notes defined for {chapter_key}")
        return content

    notes = CHAPTER_NOTES[chapter_key]
    notes_added = 0

    for note_config in notes:
        anchor = note_config['anchor']
        note_data = note_config['note']
        position = note_config.get('position', 'after')

        # Generate sticky note HTML
        template = STICKY_NOTE_TEMPLATES[note_data['color']]
        sticky_html = template.format(text=note_data['text'])

        # Find anchor and insert note
        if anchor in content:
            if position == 'after':
                # Find end of the line containing anchor
                pattern = f'({re.escape(anchor)}[^\\n]*\\n)'
                content = re.sub(
                    pattern,
                    r'\1' + sticky_html,
                    content,
                    count=1
                )
                notes_added += 1
                print(f"  ✓ Added {note_data['color']} sticky note")
        else:
            print(f"  ⚠️  Anchor not found: {anchor[:50]}...")

    print(f"  📊 Total notes added: {notes_added}")

    return content

def main():
    base_dir = Path('/Users/wangshi05/WebstormProjects/正则化/Transfomer')
    chapters = ['chapter5.html', 'chapter6.html', 'chapter7.html', 'chapter8.html']

    print("=" * 60)
    print("📌 Adding Sticky Notes to Key Concepts")
    print("=" * 60)

    for chapter_name in chapters:
        chapter_path = base_dir / chapter_name

        if not chapter_path.exists():
            print(f"\n❌ File not found: {chapter_name}")
            continue

        try:
            content = add_sticky_notes(chapter_path)

            # Write back
            with open(chapter_path, 'w', encoding='utf-8') as f:
                f.write(content)

            print(f"  ✅ Updated {chapter_name}")

        except Exception as e:
            print(f"  ❌ Error: {e}")

    print("\n" + "=" * 60)
    print("✨ Sticky notes added!")
    print("=" * 60)

if __name__ == '__main__':
    main()
