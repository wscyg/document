#!/usr/bin/env python3
"""
Comprehensive Chapter Optimization Script
Integrates unified design system while preserving all content
"""
import re
from pathlib import Path

def optimize_chapter_html(filepath):
    """
    Optimize a single chapter HTML file with unified design system
    """
    print(f"\n🔧 Processing: {filepath.name}")

    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    original_length = len(content)

    # ============================================
    # STEP 1: Update <head> section
    # ============================================

    # Check if shared styles are already included
    has_shared_styles = 'shared-styles.css' in content

    if not has_shared_styles:
        # Add shared CSS links before the <style> tag
        head_addition = '''    <!-- 🎨 Unified Design System -->
    <link rel="stylesheet" href="shared/shared-styles.css">
    <link rel="stylesheet" href="shared/shared-components.css">
    <link rel="stylesheet" href="shared/shared-animations.css">

'''
        content = re.sub(
            r'(\s*<style>)',
            head_addition + r'\1',
            content,
            count=1
        )
        print("  ✓ Added unified design system CSS links")

    # ============================================
    # STEP 2: Optimize inline CSS variables
    # ============================================

    # Replace common color values with design tokens
    color_replacements = [
        # Backgrounds
        (r'background:\s*linear-gradient\(135deg,\s*#0f172a[^)]+\)', 'background: var(--bg-primary)'),
        (r'background:\s*rgba\(15,\s*23,\s*42,\s*0\.9[0-9]*\)', 'background: var(--bg-secondary)'),
        (r'background:\s*rgba\(30,\s*41,\s*59,\s*0\.9[0-9]*\)', 'background: var(--bg-tertiary)'),

        # Common text colors
        (r'(?<!-)color:\s*#e2e8f0\b', 'color: var(--text-primary)'),
        (r'(?<!-)color:\s*#cbd5e1\b', 'color: var(--text-secondary)'),
        (r'(?<!-)color:\s*#64748b\b', 'color: var(--text-tertiary)'),

        # Accent colors - be careful with these
        (r'(?<!border-)(?<!outline-)color:\s*#22c55e\b', 'color: var(--color-success)'),
        (r'(?<!border-)(?<!outline-)color:\s*#fbbf24\b', 'color: var(--color-warning)'),
        (r'(?<!border-)(?<!outline-)color:\s*#ef4444\b', 'color: var(--color-error)'),
    ]

    replacements_made = 0
    for pattern, replacement in color_replacements:
        before = content
        content = re.sub(pattern, replacement, content)
        if content != before:
            replacements_made += 1

    if replacements_made > 0:
        print(f"  ✓ Replaced {replacements_made} CSS color declarations with design tokens")

    # ============================================
    # STEP 3: Add reveal-on-scroll animations
    # ============================================

    # Add reveal-on-scroll to major content sections that don't have it
    patterns_to_enhance = [
        (r'(<div class="matrix-viz-container")', r'\1 reveal-on-scroll'),
        (r'(<div class="exercise-box")', r'\1 reveal-on-scroll'),
        (r'(<div class="concept-explanation")', r'\1 reveal-on-scroll'),
    ]

    animations_added = 0
    for pattern, replacement in patterns_to_enhance:
        before = content
        content = re.sub(pattern, replacement, content)
        if content != before:
            animations_added += 1

    if animations_added > 0:
        print(f"  ✓ Added reveal-on-scroll animations to {animations_added} sections")

    # ============================================
    # STEP 4: Wrap SVG diagrams in diagram-wrapper
    # ============================================

    # Find SVG elements that aren't already in diagram-wrapper
    # This is complex, so we'll do it carefully
    svg_pattern = r'(<svg[^>]*>.*?</svg>)'

    def wrap_svg_if_needed(match):
        svg_block = match.group(0)
        # Check if already wrapped
        # Look back in content to see if it's in a diagram-wrapper
        # This is a simplified check
        return svg_block  # Skip for now - too complex without proper HTML parsing

    # ============================================
    # STEP 5: Ensure shared-interactions.js is loaded
    # ============================================

    has_shared_js = 'shared-interactions.js' in content

    if not has_shared_js:
        # Add script before </body>
        js_addition = '''
    <!-- 🎯 Shared Interactions -->
    <script src="shared/shared-interactions.js"></script>
'''
        content = re.sub(
            r'(\s*</body>)',
            js_addition + r'\1',
            content,
            count=1
        )
        print("  ✓ Added shared interactions script")

    # ============================================
    # STEP 6: Add sticky notes for key concepts
    # ============================================

    # Look for key sections that should have sticky notes
    # This would require semantic understanding - skip for automated script

    # ============================================
    # STEP 7: Enhance code blocks
    # ============================================

    # Ensure code containers use the unified .code-container class
    content = re.sub(
        r'<div class="code-block"',
        r'<div class="code-container"',
        content
    )

    # ============================================
    # STEP 8: Write optimized content
    # ============================================

    new_length = len(content)
    diff = new_length - original_length

    print(f"  📊 Size change: {diff:+d} characters ({new_length:,} total)")

    return content

def main():
    """Main optimization routine"""
    base_dir = Path('/Users/wangshi05/WebstormProjects/正则化/Transfomer')
    chapters = ['chapter5.html', 'chapter6.html', 'chapter7.html', 'chapter8.html']

    print("=" * 60)
    print("🚀 Transformer Tutorial Chapter Optimization")
    print("=" * 60)

    for chapter_name in chapters:
        chapter_path = base_dir / chapter_name

        if not chapter_path.exists():
            print(f"\n❌ File not found: {chapter_name}")
            continue

        try:
            # Optimize
            optimized_content = optimize_chapter_html(chapter_path)

            # Write back
            with open(chapter_path, 'w', encoding='utf-8') as f:
                f.write(optimized_content)

            print(f"  ✅ Successfully optimized {chapter_name}")

        except Exception as e:
            print(f"  ❌ Error optimizing {chapter_name}: {e}")
            import traceback
            traceback.print_exc()

    print("\n" + "=" * 60)
    print("✨ Optimization complete!")
    print("=" * 60)

if __name__ == '__main__':
    main()
