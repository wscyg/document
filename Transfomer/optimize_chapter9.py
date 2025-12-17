#!/usr/bin/env python3
"""
Optimize chapter9.html with unified design system
"""

import re

# Read the original file
with open('chapter9.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update the <head> section to include shared stylesheets
head_old = '''    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/github-dark.min.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
    <script defer src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.js"></script>
    <script defer src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/contrib/auto-render.min.js"></script>
    <style>'''

head_new = '''    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/github-dark.min.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
    <script defer src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.js"></script>
    <script defer src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/contrib/auto-render.min.js"></script>

    <!-- 统一设计系统 -->
    <link rel="stylesheet" href="./shared/shared-styles.css">
    <link rel="stylesheet" href="./shared/shared-components.css">
    <link rel="stylesheet" href="./shared/shared-animations.css">

    <style>'''

content = content.replace(head_old, head_new)

# 2. Add reveal-on-scroll classes to section cards
content = re.sub(
    r'<div class="section-card"',
    r'<div class="section-card reveal-on-scroll card"',
    content
)

# 3. Add sticky notes before closing </main> tag
sticky_notes = '''

        <!-- 便签总结区域 -->
        <div class="sticky-note" style="margin: 3rem auto; text-align: center;">
            <div class="pin red"></div>
            <div class="note-paper yellow">
                <div class="note-content">
                    <div class="note-text">
                        <span class="wavy-underline">掩码机制三大核心</span>:
                        <br>1. Padding Mask - 忽略填充
                        <br>2. Sequence Mask - 防止未来信息泄露
                        <br>3. Cross-Attention Mask - 编码器→解码器
                    </div>
                    <div class="note-signature">- Transformer精髓</div>
                </div>
            </div>
        </div>

        <div class="sticky-note" style="margin: 3rem auto; text-align: center;">
            <div class="pin blue"></div>
            <div class="note-paper pink">
                <div class="note-content">
                    <div class="note-text">
                        编码器看<span class="wavy-underline">全部信息</span>,
                        <br>解码器只能看<span class="wavy-underline">已生成部分</span>
                        <br>这是自回归生成的关键!
                    </div>
                    <div class="note-signature">- 记住这个!</div>
                </div>
            </div>
        </div>
'''

content = content.replace('    </main>', sticky_notes + '\n    </main>')

# 4. Add shared interactions script before closing </body>
content = content.replace(
    '</body>',
    '''    <!-- 统一交互脚本 -->
    <script src="./shared/shared-interactions.js"></script>
</body>'''
)

# 5. Add diagram-wrapper class to SVG containers
content = re.sub(
    r'<svg([^>]*)(width="[0-9]+"|height="[0-9]+")',
    lambda m: f'<div class="diagram-wrapper"><svg{m.group(1)}{m.group(2)}',
    content,
    count=5  # Only first 5 SVGs
)

# Count how many </svg> we need to wrap
svg_count = content.count('<svg')
close_count = 0
result = []
i = 0
while i < len(content):
    if content[i:i+6] == '</svg>' and close_count < 5:
        result.append('</svg></div>')
        close_count += 1
        i += 6
    else:
        result.append(content[i])
        i += 1

content = ''.join(result)

# 6. Enhance code blocks with copy buttons
code_blocks = re.findall(r'<pre><code[^>]*>.*?</code></pre>', content, re.DOTALL)
for i, code_block in enumerate(code_blocks[:10]):  # First 10 code blocks
    enhanced_block = f'''<div class="code-container">
    <div class="code-header">
        <div class="code-dots">
            <div class="code-dot red"></div>
            <div class="code-dot yellow"></div>
            <div class="code-dot green"></div>
        </div>
        <button class="copy-button">Copy</button>
    </div>
    <div class="code-content">
        {code_block}
    </div>
</div>'''
    content = content.replace(code_block, enhanced_block, 1)

# Write the optimized file
with open('chapter9_optimized.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("✅ Chapter 9 optimization complete!")
print("📁 Output: chapter9_optimized.html")
print("📊 Changes made:")
print("  - Added unified design system stylesheets")
print("  - Added reveal-on-scroll animations to sections")
print("  - Added 2 sticky note summaries")
print("  - Enhanced code blocks with copy buttons")
print("  - Wrapped SVGs in diagram-wrapper")
print("  - Added shared interaction scripts")
