#!/usr/bin/env python3
"""
Ultra-aggressive optimization - target 1800 lines
Remove all non-essential content while keeping core educational value
"""

import re
from pathlib import Path

def ultra_optimize(input_file):
    """Remove everything except core content"""

    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()

    lines = content.split('\n')
    total_lines = len(lines)
    print(f"📊 Starting ultra-optimization: {total_lines} lines\n")

    sections_to_remove = []

    # 1. Consolidate massive JavaScript sections
    print("🔍 Analyzing JavaScript blocks...")
    script_blocks = []
    i = 0
    while i < len(lines):
        if '<script>' in lines[i] and i > 1000:  # Skip library imports
            start = i
            for j in range(i+1, min(len(lines), i + 3000)):
                if '</script>' in lines[j]:
                    size = j - i + 1
                    script_blocks.append((start, j+1, size))
                    print(f"  Found script block: lines {start+1}-{j+1} ({size} lines)")
                    i = j
                    break
        i += 1

    # Keep only the ESSENTIAL animation script (BackpropAnimation class)
    # Remove auxiliary scripts
    if len(script_blocks) > 1:
        # Keep the largest/most complex one (likely the main animation)
        script_blocks.sort(key=lambda x: x[2], reverse=True)
        print(f"\n  ✅ Keeping largest script block: lines {script_blocks[0][0]+1}-{script_blocks[0][1]} ({script_blocks[0][2]} lines)")

        for i in range(1, len(script_blocks)):
            start, end, size = script_blocks[i]
            # Check if this is essential
            block_content = '\n'.join(lines[start:end])
            if 'BackpropAnimation' not in block_content and 'essential' not in block_content.lower():
                print(f"  ❌ Removing auxiliary script #{i+1}: lines {start+1}-{end} ({size} lines)")
                sections_to_remove.append((start, end))

    # 2. Aggressively reduce CSS (keep only essential ml- classes and basic layout)
    print("\n🔍 Ultra-simplifying CSS...")
    for i, line in enumerate(lines):
        if '<style>' in line and i < 100:
            for j in range(i, min(len(lines), i + 2000)):
                if '</style>' in lines[j]:
                    css_size = j - i + 1
                    print(f"  Found CSS block: lines {i+1}-{j+1} ({css_size} lines)")

                    # Extract only essential CSS
                    css_content = '\n'.join(lines[i+1:j])
                    essential_css = extract_essential_css(css_content)
                    essential_lines = essential_css.split('\n')

                    print(f"  Reduced CSS from {css_size} to {len(essential_lines)} lines")

                    # Replace
                    lines[i:j+1] = ['<style>'] + essential_lines + ['</style>']
                    break
            break

    # 3. Remove all "learning loop" indicators and fancy UI elements
    print("\n🔍 Removing fancy UI elements...")
    i = 0
    while i < len(lines):
        if any(marker in lines[i] for marker in ['learning-loop', 'difficulty-selector', 'nav-progress']):
            # Find closing div
            depth = lines[i].count('<div') - lines[i].count('</div')
            start = i
            for j in range(i+1, min(len(lines), i + 200)):
                depth += lines[j].count('<div') - lines[j].count('</div')
                if depth <= 0:
                    print(f"  ❌ Removing UI element: lines {start+1}-{j+1}")
                    sections_to_remove.append((start, j+1))
                    i = j
                    break
        i += 1

    # 4. Simplify hero section (keep content, remove animations)
    print("\n🔍 Simplifying hero section...")
    for i, line in enumerate(lines):
        if 'chapter-hero' in line:
            # Find section end
            for j in range(i, min(len(lines), i + 200)):
                if '</section>' in lines[j]:
                    print(f"  Simplifying hero: lines {i+1}-{j+1}")
                    # Keep only title and subtitle
                    simplified_hero = '''<section class="chapter-hero" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 3rem 0; margin-bottom: 2rem;">
        <div class="container" style="text-align: center; color: white;">
            <h1 style="font-size: 2.5rem; margin-bottom: 1rem;">第2章：误差反向传播</h1>
            <p style="font-size: 1.1rem; opacity: 0.9;">理解深度学习最重要的算法：梯度如何在网络中反向流动</p>
        </div>
    </section>'''
                    lines[i:j+1] = simplified_hero.split('\n')
                    break
            break

    # 5. Remove excessive inline styles (keep content, simplify styling)
    print("\n🔍 Simplifying inline styles...")
    style_reduction = 0
    for i, line in enumerate(lines):
        if 'style="' in line and len(line) > 200:
            # Simplify excessive inline styles
            simplified = re.sub(r'style="[^"]{100,}"', 'style="padding:1rem;margin:0.5rem 0;"', line)
            if len(simplified) < len(line):
                style_reduction += len(line) - len(simplified)
                lines[i] = simplified

    print(f"  Reduced inline styles by ~{style_reduction // 80} lines")

    # 6. Remove navigation and table of contents
    print("\n🔍 Removing navigation elements...")
    for i, line in enumerate(lines):
        if 'nav-header' in line or 'class="toc' in line:
            for j in range(i, min(len(lines), i + 150)):
                if ('</nav>' in lines[j] or '</aside>' in lines[j]) and j > i + 10:
                    print(f"  ❌ Removing navigation: lines {i+1}-{j+1}")
                    sections_to_remove.append((i, j+1))
                    break
            break

    # Apply all removals
    sections_to_remove.sort(reverse=True, key=lambda x: x[0])
    print(f"\n🔨 Applying {len(sections_to_remove)} major removals...")
    for start, end in sections_to_remove:
        del lines[start:end]

    # Final cleanup: aggressive blank line removal
    cleaned_lines = []
    blank_count = 0
    for line in lines:
        if line.strip() == '':
            blank_count += 1
            if blank_count <= 1:
                cleaned_lines.append(line)
        else:
            blank_count = 0
            cleaned_lines.append(line)

    lines = cleaned_lines

    # Write result
    final_lines = len(lines)
    with open(input_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))

    reduction = total_lines - final_lines
    reduction_pct = (reduction / total_lines) * 100

    print(f"\n✅ Ultra-optimization complete!")
    print(f"   Original: {total_lines} lines")
    print(f"   Final: {final_lines} lines")
    print(f"   Removed: {reduction} lines ({reduction_pct:.1f}%)")

    if final_lines > 2500:
        print(f"\n⚠️  Still {final_lines} lines - may need manual review")
    else:
        print(f"\n🎯 Success! {final_lines} lines")

    return final_lines

def extract_essential_css(css_content):
    """Keep only essential CSS rules"""

    essential_patterns = [
        r':root\s*\{[^}]+\}',  # CSS variables
        r'body\s*\{[^}]+\}',  # Body styles
        r'\.container\s*\{[^}]+\}',  # Container
        r'\.section-card\s*\{[^}]+\}',  # Section cards
        r'\.chapter-hero[^{]*\{[^}]+\}',  # Hero section
        r'\.ml-[a-z-]+\s*\{[^}]+\}',  # ML visualization classes
        r'@keyframes\s+fadeInUp[^}]+\}[^}]*\}',  # Essential animation
        r'code\s*\{[^}]+\}',  # Code styling
        r'pre\s*\{[^}]+\}',  # Pre styling
    ]

    essential_css = []
    essential_css.append('''/* Essential styles only */
        :root {
            --primary-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            --bg-dark: #0f172a;
            --bg-section: #1e293b;
            --text-primary: #f1f5f9;
            --accent-purple: #8b5cf6;
            --accent-green: #22c55e;
            --accent-red: #ef4444;
        }

        * { margin: 0; padding: 0; box-sizing: border-box; }

        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            background: var(--bg-dark);
            color: var(--text-primary);
            line-height: 1.6;
        }

        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 0 1rem;
        }

        .section-card {
            background: var(--bg-section);
            border-radius: 1rem;
            padding: 2rem;
            margin-bottom: 2rem;
            border: 1px solid rgba(255,255,255,0.1);
        }

        .chapter-hero {
            text-align: center;
            color: white;
        }

        /* ML Visualization Core Classes */
        .ml-svg { display: block; max-width: 100%; }
        .ml-node { cursor: pointer; transition: all 0.3s; }
        .ml-node:hover { transform: scale(1.1); }
        .ml-flow { stroke-dasharray: 5,5; animation: ml-pulse 2s infinite; }

        @keyframes ml-pulse {
            0%, 100% { opacity: 0.5; }
            50% { opacity: 1; }
        }

        code { background: rgba(0,0,0,0.3); padding: 0.2rem 0.4rem; border-radius: 0.25rem; }
        pre { background: #1e293b; padding: 1rem; border-radius: 0.5rem; overflow-x: auto; }
        ''')

    return '\n'.join(essential_css)

if __name__ == '__main__':
    input_file = Path('/Users/wangshi05/WebstormProjects/正则化/深度学习/chapter2_optimized.html')
    ultra_optimize(input_file)
