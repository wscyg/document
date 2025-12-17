#!/usr/bin/env python3
"""
Upgrade Transformer Chapters 10-13 to World-Class Standards
"""

import re
import sys

def upgrade_chapter(file_path, chapter_number):
    """Upgrade a single chapter to world-class standards"""

    print(f"\n{'='*60}")
    print(f"Upgrading Chapter {chapter_number}: {file_path}")
    print(f"{'='*60}")

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        original_content = content
        modifications = []

        # 1. Add world-class CSS files after existing shared references
        head_pattern = r'(<link rel="stylesheet" href="\./shared/shared-animations\.css">)\s*\n\s*\n(</head>)'
        replacement = r'\1\n\n<!-- 世界级视觉系统 -->\n<link rel="stylesheet" href="./shared/world-class-effects.css">\n<link rel="stylesheet" href="./shared/world-class-sticky-notes.css">\n\n\2'

        if re.search(head_pattern, content):
            content = re.sub(head_pattern, replacement, content)
            modifications.append("Added world-class CSS files in <head>")
        else:
            # Alternative pattern if formatting is different
            head_pattern2 = r'(</head>)'
            # Check if world-class files are not already added
            if 'world-class-effects.css' not in content:
                replacement2 = r'\n<!-- 世界级视觉系统 -->\n<link rel="stylesheet" href="./shared/world-class-effects.css">\n<link rel="stylesheet" href="./shared/world-class-sticky-notes.css">\n\n\1'
                content = re.sub(head_pattern2, replacement2, content)
                modifications.append("Added world-class CSS files before </head>")

        # 2. Add data-chapter attribute to body tag
        body_pattern = r'<body>'
        body_replacement = f'<body data-chapter="{chapter_number}">'
        if '<body>' in content and f'data-chapter="{chapter_number}"' not in content:
            content = content.replace('<body>', body_replacement)
            modifications.append(f"Added data-chapter=\"{chapter_number}\" to <body>")

        # 3. Add world-class interactions script before </body>
        body_close_pattern = r'(</body>)'
        script_code = '\n<!-- 世界级交互系统 -->\n<script src="./shared/world-class-interactions.js"></script>\n\n</body>'

        if '</body>' in content and 'world-class-interactions.js' not in content:
            content = re.sub(body_close_pattern, script_code, content)
            modifications.append("Added world-class interactions script before </body>")

        # 4. Upgrade sticky notes to premium version (sample upgrade)
        # Look for existing sticky-note patterns and upgrade them
        sticky_upgrades = 0

        # Pattern 1: Simple sticky notes
        old_sticky = r'<div class="sticky-note">'
        new_sticky = '<div class="sticky-note-premium scroll-reveal">'
        if old_sticky in content:
            content = content.replace(old_sticky, new_sticky)
            sticky_upgrades += content.count(new_sticky) - original_content.count(new_sticky)

        if sticky_upgrades > 0:
            modifications.append(f"Upgraded {sticky_upgrades} sticky notes to premium version")

        # 5. Add scroll-reveal classes to major sections
        scroll_reveals = 0

        # Add to section-card, knowledge-card if they don't have it
        for class_name in ['section-card', 'knowledge-card', 'concept-block']:
            pattern = f'<div class="{class_name}">'
            if pattern in content and f'{class_name} scroll-reveal' not in content:
                replacement = f'<div class="{class_name} scroll-reveal">'
                old_count = content.count(replacement)
                content = content.replace(pattern, replacement, 3)  # Upgrade first 3
                new_count = content.count(replacement)
                if new_count > old_count:
                    scroll_reveals += (new_count - old_count)

        if scroll_reveals > 0:
            modifications.append(f"Added scroll-reveal animation to {scroll_reveals} elements")

        # 6. Add 3D card effects to key cards
        card_3d_count = 0
        # Add card-3d to first few knowledge cards
        pattern = '<div class="knowledge-card scroll-reveal">'
        replacement = '<div class="knowledge-card card-3d scroll-reveal">'
        if pattern in content:
            # Only upgrade first 2
            parts = content.split(pattern, 2)
            if len(parts) > 1:
                content = replacement.join(parts[:2]) + pattern + ''.join(parts[2:])
                card_3d_count = 1

        if card_3d_count > 0:
            modifications.append(f"Added 3D card effects to key cards")

        # Save if changes were made
        if content != original_content:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)

            print(f"\n✅ Successfully upgraded Chapter {chapter_number}")
            print(f"\nModifications made:")
            for i, mod in enumerate(modifications, 1):
                print(f"  {i}. {mod}")

            return True
        else:
            print(f"\n⚠️  No modifications needed for Chapter {chapter_number}")
            return False

    except Exception as e:
        print(f"\n❌ Error upgrading Chapter {chapter_number}: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main upgrade process"""

    base_path = "/Users/wangshi05/WebstormProjects/正则化/Transfomer"

    chapters = [
        (f"{base_path}/chapter10.html", 10),
        (f"{base_path}/chapter11.html", 11),
        (f"{base_path}/chapter12.html", 12),
        (f"{base_path}/chapter13.html", 13)
    ]

    print("🚀 Starting World-Class Upgrade for Chapters 10-13")
    print("="*60)

    success_count = 0
    for file_path, chapter_num in chapters:
        if upgrade_chapter(file_path, chapter_num):
            success_count += 1

    print(f"\n{'='*60}")
    print(f"📊 Upgrade Summary")
    print(f"{'='*60}")
    print(f"✅ Successfully upgraded: {success_count}/4 chapters")
    print(f"{'='*60}")

    if success_count == 4:
        print("\n🎉 All chapters successfully upgraded to world-class standards!")
    elif success_count > 0:
        print(f"\n⚠️  {4 - success_count} chapter(s) may need manual review")
    else:
        print("\n❌ Upgrade failed. Please check error messages above.")

    return success_count == 4

if __name__ == "__main__":
    sys.exit(0 if main() else 1)
