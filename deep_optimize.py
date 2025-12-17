#!/usr/bin/env python3
"""
Deep optimization of chapter2 - target ~1800 lines from 7500+
"""

import re
from pathlib import Path

def find_section_boundaries(lines, start_marker, end_markers):
    """Find start and end of a section"""
    start = None
    for i, line in enumerate(lines):
        if start_marker in line:
            start = i
            break

    if start is None:
        return None, None

    end = None
    for i in range(start + 1, min(len(lines), start + 2000)):
        if any(marker in lines[i] for marker in end_markers):
            end = i + 1
            break

    return start, end

def deep_optimize(input_file):
    """Aggressive optimization"""

    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()

    lines = content.split('\n')
    total_lines = len(lines)
    print(f"📊 Starting with: {total_lines} lines\n")

    sections_to_remove = []

    # 1. Remove duplicate chain rule sections (keep only ONE comprehensive section)
    print("🔍 Finding chain rule sections...")
    chain_rule_count = 0
    i = 0
    while i < len(lines):
        if '链式法则' in lines[i] and ('<section' in lines[i] or 'class="section-card"' in '\n'.join(lines[max(0,i-5):i+5])):
            chain_rule_count += 1
            # Find section end
            section_start = i - 10 if i > 10 else i
            for j in range(i, min(len(lines), i + 500)):
                if '</section>' in lines[j]:
                    # Keep first chain rule section, remove others
                    if chain_rule_count > 1:
                        print(f"  ❌ Removing chain rule #{chain_rule_count}: lines {section_start+1}-{j+1}")
                        sections_to_remove.append((section_start, j + 1))
                    else:
                        print(f"  ✅ Keeping chain rule #1: lines {section_start+1}-{j+1}")
                    i = j
                    break
        i += 1

    # 2. Remove duplicate gradient vanishing sections (keep first detailed one)
    print("\n🔍 Finding gradient vanishing/explosion sections...")
    gradient_problem_count = 0
    i = 0
    while i < len(lines):
        if ('梯度消失' in lines[i] or '梯度爆炸' in lines[i]) and 'section' in '\n'.join(lines[max(0,i-10):i+10]):
            # Check if this is a major section (not just a mention)
            context = '\n'.join(lines[i:min(len(lines), i+50)])
            if '<h2' in context or '<h3' in context:
                gradient_problem_count += 1
                section_start = i - 20 if i > 20 else i
                for j in range(i, min(len(lines), i + 600)):
                    if '</section>' in lines[j] and 'gradient' not in lines[j].lower():
                        if gradient_problem_count > 1:
                            print(f"  ❌ Removing gradient section #{gradient_problem_count}: lines {section_start+1}-{j+1}")
                            sections_to_remove.append((section_start, j + 1))
                        else:
                            print(f"  ✅ Keeping gradient section #1: lines {section_start+1}-{j+1}")
                        i = j
                        break
        i += 1

    # 3. Remove excessive dialog scenes (keep only first 2-3)
    print("\n🔍 Finding dialog scenes...")
    dialog_count = 0
    i = 0
    while i < len(lines):
        if '小陈' in lines[i] or '王教授' in lines[i]:
            # Check if this is start of a dialog section
            if 'dialog' in lines[i].lower() or 'conversation' in '\n'.join(lines[max(0,i-10):i]):
                dialog_count += 1
                if dialog_count > 3:
                    # Find dialog section end
                    section_start = i
                    for j in range(i, min(len(lines), i + 150)):
                        if '</div>' in lines[j] and dialog_count > 3:
                            print(f"  ❌ Removing dialog #{dialog_count}: lines {section_start+1}-{j+1}")
                            sections_to_remove.append((section_start, j + 1))
                            i = j
                            break
        i += 1

    # 4. Remove excessive deep thinking modules (keep first 2)
    print("\n🔍 Finding deep-thinking modules...")
    deep_think_count = 0
    i = 0
    while i < len(lines):
        if 'ml-thinking' in lines[i] or '深度思考' in lines[i]:
            deep_think_count += 1
            if deep_think_count > 2:
                section_start = i
                depth = 0
                for j in range(i, min(len(lines), i + 200)):
                    if '<div' in lines[j]:
                        depth += 1
                    if '</div>' in lines[j]:
                        depth -= 1
                        if depth <= 0:
                            print(f"  ❌ Removing deep-think #{deep_think_count}: lines {section_start+1}-{j+1}")
                            sections_to_remove.append((section_start, j + 1))
                            i = j
                            break
        i += 1

    # 5. Remove sidebar (takes up ~200 lines, can be simplified)
    print("\n🔍 Finding sidebar...")
    for i, line in enumerate(lines):
        if 'class="sidebar"' in line:
            for j in range(i, min(len(lines), i + 300)):
                if '</nav>' in lines[j] or '</aside>' in lines[j]:
                    print(f"  ⚠️  Simplifying sidebar: lines {i+1}-{j+1}")
                    # Replace with minimal version
                    lines[i] = '<!-- Sidebar removed for size optimization -->'
                    sections_to_remove.append((i+1, j+1))
                    break
            break

    # 6. Remove buddy system (it's nice but takes up space)
    print("\n🔍 Finding learning buddy system...")
    for i, line in enumerate(lines):
        if 'learning-buddy' in line and 'class=' in line:
            for j in range(i, min(len(lines), i + 400)):
                if '</div>' in lines[j] and 'buddy' in '\n'.join(lines[max(0,j-10):j+10]):
                    print(f"  ⚠️  Removing buddy system: lines {i+1}-{j+1}")
                    sections_to_remove.append((i, j+1))
                    break
            break

    # 7. Simplify story cards (keep 1-2, remove others)
    print("\n🔍 Finding story cards...")
    story_count = 0
    i = 0
    while i < len(lines):
        if 'story-card' in lines[i]:
            story_count += 1
            if story_count > 2:
                section_start = i
                for j in range(i, min(len(lines), i + 200)):
                    if '</div>' in lines[j] and 'story' not in lines[j]:
                        print(f"  ❌ Removing story card #{story_count}: lines {section_start+1}-{j+1}")
                        sections_to_remove.append((section_start, j + 1))
                        i = j
                        break
        i += 1

    # Sort and apply removals (reverse order to maintain indices)
    sections_to_remove.sort(reverse=True, key=lambda x: x[0])

    print(f"\n🔨 Applying {len(sections_to_remove)} removals...")
    for start, end in sections_to_remove:
        del lines[start:end]

    # Additional cleanup: remove excessive blank lines
    cleaned_lines = []
    blank_count = 0
    for line in lines:
        if line.strip() == '':
            blank_count += 1
            if blank_count <= 2:  # Keep max 2 consecutive blank lines
                cleaned_lines.append(line)
        else:
            blank_count = 0
            cleaned_lines.append(line)

    lines = cleaned_lines

    # Write result
    optimized_content = '\n'.join(lines)
    final_lines = len(lines)

    with open(input_file, 'w', encoding='utf-8') as f:
        f.write(optimized_content)

    reduction = total_lines - final_lines
    reduction_pct = (reduction / total_lines) * 100

    print(f"\n✅ Deep optimization complete!")
    print(f"   Original: {total_lines} lines")
    print(f"   Optimized: {final_lines} lines")
    print(f"   Removed: {reduction} lines ({reduction_pct:.1f}%)")

    if final_lines > 2500:
        print(f"\n⚠️  Still {final_lines} lines (target: ~1800)")
        print("   Consider manual review of remaining content")
    elif final_lines < 1500:
        print(f"\n⚠️  Only {final_lines} lines - may be too aggressive")
    else:
        print(f"\n🎯 Target achieved! {final_lines} lines")

    return final_lines

if __name__ == '__main__':
    input_file = Path('/Users/wangshi05/WebstormProjects/正则化/深度学习/chapter2_optimized.html')
    deep_optimize(input_file)
