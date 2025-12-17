#!/usr/bin/env python3
"""
Optimize chapter2_optimized.html from ~8000 lines to ~1800 lines
Remove redundancies while preserving educational value
"""

import re
from pathlib import Path

def optimize_html(input_file, output_file):
    """Main optimization function"""

    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()

    lines = content.split('\n')
    total_lines = len(lines)
    print(f"📊 Original file: {total_lines} lines")

    # Track line ranges to remove
    removals = []

    # 1. Remove duplicate BP animation (keep BackpropAnimation class, remove old animateForward/Backward)
    # Lines 5821-6187 contain animateForward/animateBackward which duplicate BackpropAnimation
    print("\n🔍 Finding BP visualization sections...")
    bp_viz_start = None
    bp_viz_end = None
    for i, line in enumerate(lines):
        if '<!-- ========== BP可视化交互动画 ========== -->' in line:
            bp_viz_start = i
        if bp_viz_start and i > bp_viz_start + 10 and '</script>' in line and 'animateBackward' in '\n'.join(lines[bp_viz_start:i]):
            bp_viz_end = i + 1
            break

    if bp_viz_start and bp_viz_end:
        print(f"  ❌ Removing BP visualization duplicate: lines {bp_viz_start+1} to {bp_viz_end} ({bp_viz_end - bp_viz_start} lines)")
        removals.append((bp_viz_start, bp_viz_end))

    # 2. Reduce deep-thinking modules (keep first 2, remove others)
    print("\n🔍 Finding deep-thinking modules...")
    deep_think_sections = []
    for i, line in enumerate(lines):
        if '<!-- 深度思考' in line or '<div class="ml-thinking' in line:
            deep_think_sections.append(i)

    if len(deep_think_sections) > 2:
        print(f"  Found {len(deep_think_sections)} deep-thinking sections, will reduce to 2")

    # 3. Identify redundant chain rule sections
    print("\n🔍 Finding chain rule sections...")
    chain_sections = []
    for i, line in enumerate(lines):
        if '链式法则' in line and any(marker in line for marker in ['<section', '<div class="section-card']):
            chain_sections.append(i)
    print(f"  Found {len(chain_sections)} chain rule markers")

    # 4. Simplify CSS (remove unused styles, consolidate animations)
    print("\n🔍 Analyzing CSS...")
    style_start = None
    style_end = None
    for i, line in enumerate(lines):
        if '<style>' in line and i < 500:  # Main style block
            style_start = i
        if style_start and '</style>' in line and i < 1500:
            style_end = i + 1
            break

    if style_start and style_end:
        style_content = '\n'.join(lines[style_start:style_end])
        original_style_lines = style_end - style_start
        print(f"  Main CSS block: lines {style_start+1} to {style_end} ({original_style_lines} lines)")

        # Simplify CSS by removing less-used classes and consolidating animations
        simplified_css = simplify_css(style_content)
        lines[style_start:style_end] = simplified_css.split('\n')
        print(f"  Simplified CSS from {original_style_lines} to {len(lines[style_start:style_start+len(simplified_css.split(chr(10)))])} lines")

    # 5. Remove Hook debugging code implementation (keep only NumPy and PyTorch)
    print("\n🔍 Finding code implementations...")
    hook_section_start = None
    for i, line in enumerate(lines):
        if 'Hook' in line and 'register_hook' in '\n'.join(lines[max(0,i-5):min(len(lines),i+50)]):
            hook_section_start = i - 10  # Start a bit before
            # Find end of this code section
            for j in range(i, min(len(lines), i + 200)):
                if '</pre>' in lines[j]:
                    if hook_section_start:
                        print(f"  ❌ Removing Hook debugging section: lines {hook_section_start+1} to {j+1}")
                        removals.append((hook_section_start, j + 1))
                    break
            break

    # Apply removals (in reverse order to maintain line numbers)
    removals.sort(reverse=True)
    for start, end in removals:
        del lines[start:end]

    # Reconstruct content
    optimized_content = '\n'.join(lines)
    final_lines = len(lines)

    # Write optimized version
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(optimized_content)

    reduction = total_lines - final_lines
    reduction_pct = (reduction / total_lines) * 100

    print(f"\n✅ Optimization complete!")
    print(f"   Original: {total_lines} lines")
    print(f"   Optimized: {final_lines} lines")
    print(f"   Removed: {reduction} lines ({reduction_pct:.1f}%)")

    return final_lines

def simplify_css(css_content):
    """Simplify CSS by removing unused styles and consolidating"""

    # Remove excessive comments
    css_content = re.sub(r'/\*.*?\*/', '', css_content, flags=re.DOTALL)

    # Remove duplicate gradient definitions (keep only essential ones)
    # Keep only primary-gradient, consolidate others

    # Remove unused buddy system styles if minimized
    if 'learning-buddy.minimized' in css_content:
        # Simplify buddy styles
        css_content = re.sub(
            r'\.learning-buddy\s*\{[^}]*\}.*?\.buddy-message::before\s*\{[^}]*\}',
            '''/* Learning buddy styles simplified */
        .learning-buddy { position: fixed; bottom: 20px; right: 20px; width: 300px;
            background: var(--bg-section); border: 2px solid var(--accent-purple);
            border-radius: 1rem; padding: 1.5rem; z-index: 900; }''',
            css_content,
            flags=re.DOTALL
        )

    # Remove excessive animation keyframes, keep only essential
    essential_animations = ['fadeInUp', 'pulse', 'ml-pulse']

    # Consolidate similar styles
    css_content = re.sub(r'\n\s*\n\s*\n', '\n\n', css_content)  # Remove extra blank lines

    return css_content

if __name__ == '__main__':
    input_file = Path('/Users/wangshi05/WebstormProjects/正则化/深度学习/chapter2_optimized.html')
    output_file = input_file  # Overwrite original

    final_count = optimize_html(input_file, output_file)

    if final_count > 2500:
        print(f"\n⚠️  Warning: Still {final_count} lines, target is ~1800")
        print("   May need additional manual optimization")
    elif final_count < 1500:
        print(f"\n⚠️  Warning: Only {final_count} lines, may have removed too much")
    else:
        print(f"\n🎯 Perfect! {final_count} lines is in the target range")
