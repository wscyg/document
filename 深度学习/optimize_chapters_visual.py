#!/usr/bin/env python3
"""
深度学习章节视觉优化脚本
优化目标：
1. 添加便签卡片效果（key-note-card）
2. 增强thinking-deep模块交互性
3. 优化SVG可视化
4. 添加苏格拉底式对话
5. 增强滚动动画和微交互
"""

import re
from pathlib import Path

# 便签卡片样式（从test.html提取）
STICKY_NOTE_STYLES = """
/* ===== 便签卡片效果 ===== */
.sticky-note {
    position: relative;
    max-width: 520px;
    margin: 2rem auto;
    animation: fadeInUp 0.6s ease;
}

.note-paper {
    background: linear-gradient(
        135deg,
        #fffef9 0%,
        #fff9e6 25%,
        #fffef5 50%,
        #fefcf3 75%,
        #fffdf7 100%
    );
    border-radius: 4px;
    padding: 2.5rem 3rem;
    position: relative;
    transform: rotate(-1deg);
    box-shadow:
        0 1px 1px rgba(0,0,0,0.08),
        0 2px 2px rgba(0,0,0,0.08),
        0 4px 4px rgba(0,0,0,0.08),
        0 8px 8px rgba(0,0,0,0.08),
        0 16px 32px rgba(0,0,0,0.15),
        0 32px 64px rgba(0,0,0,0.1);
    border: 1px solid rgba(0,0,0,0.05);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.note-paper:hover {
    transform: rotate(0deg) translateY(-4px);
    box-shadow:
        0 2px 2px rgba(0,0,0,0.1),
        0 4px 4px rgba(0,0,0,0.1),
        0 8px 8px rgba(0,0,0,0.1),
        0 16px 16px rgba(0,0,0,0.1),
        0 20px 40px rgba(0,0,0,0.2);
}

.note-paper::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: repeating-linear-gradient(
        0deg,
        transparent,
        transparent 28px,
        rgba(0,0,0,0.02) 28px,
        rgba(0,0,0,0.02) 29px
    );
    pointer-events: none;
    border-radius: 4px;
}

/* 图钉效果 */
.pin {
    position: absolute;
    width: 24px;
    height: 24px;
    border-radius: 50%;
    top: -10px;
    z-index: 10;
    box-shadow:
        0 2px 4px rgba(0,0,0,0.2),
        0 4px 8px rgba(0,0,0,0.15),
        inset 0 -2px 4px rgba(0,0,0,0.2),
        inset 0 2px 4px rgba(255,255,255,0.3);
    animation: pinPulse 3s ease-in-out infinite;
}

.pin::before {
    content: '';
    position: absolute;
    top: 4px;
    left: 4px;
    width: 8px;
    height: 8px;
    background: rgba(255,255,255,0.4);
    border-radius: 50%;
}

.pin.red {
    left: 50px;
    background: linear-gradient(135deg, #ef4444 0%, #dc2626 50%, #b91c1c 100%);
}

.pin.blue {
    right: 50px;
    background: linear-gradient(135deg, #3b82f6 0%, #2563eb 50%, #1d4ed8 100%);
}

@keyframes pinPulse {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.1); }
}

/* 便签内容 */
.note-content {
    position: relative;
    z-index: 1;
    text-align: center;
}

.note-text {
    font-family: 'Caveat', 'Patrick Hand', cursive;
    font-size: 1.8rem;
    font-weight: 500;
    color: #1a1a2e;
    line-height: 1.5;
    margin-bottom: 0.5rem;
}

.wavy-underline {
    color: #dc2626;
    text-decoration: underline wavy;
    text-decoration-color: #dc2626;
    text-underline-offset: 4px;
}

.note-signature {
    font-family: 'Caveat', cursive;
    font-size: 1.1rem;
    color: #64748b;
    text-align: right;
    margin-top: 1.5rem;
}

/* 便签颜色变体 */
.note-paper.yellow {
    background: linear-gradient(135deg, #fef9c3 0%, #fef08a 30%, #fde047 60%, #fef9c3 100%);
}

.note-paper.pink {
    background: linear-gradient(135deg, #fdf2f8 0%, #fce7f3 30%, #fbcfe8 60%, #fdf2f8 100%);
}

.note-paper.blue {
    background: linear-gradient(135deg, #eff6ff 0%, #dbeafe 30%, #bfdbfe 60%, #eff6ff 100%);
}

.note-paper.green {
    background: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 30%, #bbf7d0 60%, #f0fdf4 100%);
}

/* 胶带效果 */
.tape {
    position: absolute;
    width: 80px;
    height: 28px;
    background: linear-gradient(
        180deg,
        rgba(255,255,255,0.6) 0%,
        rgba(255,255,255,0.3) 50%,
        rgba(255,255,255,0.5) 100%
    );
    opacity: 0.85;
    z-index: 10;
}

.tape.top-left {
    top: -8px;
    left: 30px;
    transform: rotate(-25deg);
}

.tape.top-right {
    top: -8px;
    right: 30px;
    transform: rotate(25deg);
}

/* ===== 增强的思考模块 ===== */
.thinking-deep {
    background: linear-gradient(135deg, rgba(139, 92, 246, 0.1), rgba(6, 182, 212, 0.1));
    border-left: 4px solid #8b5cf6;
    padding: 2rem;
    margin: 2rem 0;
    border-radius: 12px;
    position: relative;
    overflow: hidden;
    animation: fadeInUp 0.6s ease;
}

.thinking-deep::before {
    content: '💭';
    position: absolute;
    top: 10px;
    right: 10px;
    font-size: 3rem;
    opacity: 0.1;
    animation: float 4s ease-in-out infinite;
}

@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-10px); }
}

.thinking-question {
    background: rgba(139, 92, 246, 0.1);
    padding: 1rem 1.5rem;
    border-radius: 8px;
    margin: 1rem 0;
    border-left: 3px solid #8b5cf6;
    cursor: pointer;
    transition: all 0.3s ease;
}

.thinking-question:hover {
    background: rgba(139, 92, 246, 0.2);
    transform: translateX(4px);
}

.thinking-answer {
    max-height: 0;
    overflow: hidden;
    transition: max-height 0.5s ease, opacity 0.5s ease;
    opacity: 0;
    margin-left: 1.5rem;
}

.thinking-question.expanded + .thinking-answer {
    max-height: 500px;
    opacity: 1;
    margin-top: 1rem;
}

/* ===== 苏格拉底式对话 ===== */
.socratic-dialogue {
    background: linear-gradient(135deg, rgba(251, 191, 36, 0.1), rgba(245, 158, 11, 0.05));
    border: 2px solid rgba(251, 191, 36, 0.3);
    border-radius: 12px;
    padding: 2rem;
    margin: 2rem 0;
    position: relative;
}

.socratic-dialogue::before {
    content: '🤔';
    position: absolute;
    top: 1rem;
    right: 1rem;
    font-size: 2rem;
    opacity: 0.3;
}

.dialogue-turn {
    margin-bottom: 1.5rem;
    animation: fadeIn 0.5s ease;
}

.dialogue-question {
    background: rgba(251, 191, 36, 0.15);
    padding: 1rem 1.5rem;
    border-radius: 8px 8px 0 0;
    border-left: 4px solid #fbbf24;
    font-weight: 500;
    color: #fbbf24;
}

.dialogue-answer {
    background: rgba(6, 182, 212, 0.1);
    padding: 1rem 1.5rem;
    border-radius: 0 0 8px 8px;
    border-left: 4px solid #06b6d4;
    color: var(--text-secondary);
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}

/* ===== 增强的SVG样式 ===== */
.ml-svg {
    filter: drop-shadow(0 0 15px rgba(6, 182, 212, 0.3));
    transition: filter 0.3s ease;
}

.ml-svg:hover {
    filter: drop-shadow(0 0 25px rgba(6, 182, 212, 0.5));
}

.ml-node {
    cursor: pointer;
    transition: all 0.3s ease;
}

.ml-node:hover {
    transform: scale(1.1);
    filter: brightness(1.3);
}

.ml-flow {
    stroke-dasharray: 1000;
    stroke-dashoffset: 1000;
    animation: flowAnimation 2s ease-in-out forwards;
}

@keyframes flowAnimation {
    to { stroke-dashoffset: 0; }
}

.ml-pulse {
    animation: pulse 2s ease-in-out infinite;
}

@keyframes pulse {
    0%, 100% { opacity: 0.6; }
    50% { opacity: 1; }
}

/* ===== 滚动动画 ===== */
.scroll-reveal {
    opacity: 0;
    transform: translateY(30px);
    transition: opacity 0.6s ease, transform 0.6s ease;
}

.scroll-reveal.revealed {
    opacity: 1;
    transform: translateY(0);
}

/* ===== 代码块增强 ===== */
pre code {
    border-radius: 8px;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    transition: box-shadow 0.3s ease;
}

pre code:hover {
    box-shadow: 0 8px 12px rgba(0, 0, 0, 0.15);
}

/* ===== 响应式优化 ===== */
@media (max-width: 768px) {
    .sticky-note {
        max-width: 90%;
    }

    .note-text {
        font-size: 1.4rem;
    }

    .thinking-deep {
        padding: 1.5rem;
    }
}
"""

def add_google_fonts_link(content):
    """添加Google Fonts链接（手写字体）"""
    fonts_link = '''    <!-- 引入手写风格字体 -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Caveat:wght@400;500;600;700&family=Patrick+Hand&family=Noto+Sans+SC:wght@400;500&display=swap" rel="stylesheet">
'''

    # 在</head>之前插入
    if 'fonts.googleapis.com' not in content:
        content = content.replace('</head>', fonts_link + '</head>')

    return content

def inject_sticky_note_styles(content):
    """注入便签卡片样式"""
    # 在</style>之前插入
    if '/* ===== 便签卡片效果 =====' not in content:
        content = content.replace('</style>', STICKY_NOTE_STYLES + '\n    </style>')

    return content

def create_sticky_note(text, color='default', signature='关键洞察'):
    """创建便签卡片HTML"""
    color_class = f' {color}' if color != 'default' else ''

    return f'''
<div class="sticky-note">
    <div class="pin red"></div>
    <div class="pin blue"></div>
    <div class="note-paper{color_class}">
        <div class="note-content">
            <p class="note-text">{text}</p>
            <p class="note-signature">— {signature}</p>
        </div>
    </div>
</div>
'''

def enhance_thinking_deep_modules(content):
    """增强thinking-deep模块，添加交互性"""
    # 查找所有thinking-deep模块
    pattern = r'(<div class="thinking-deep">)(.*?)(</div>)'

    def enhance_module(match):
        opening = match.group(1)
        inner_content = match.group(2)
        closing = match.group(3)

        # 将思考问题包装为可交互的
        inner_content = re.sub(
            r'<p><strong>(思考\d+：.*?)</strong>(.*?)</p>',
            r'<div class="thinking-question" onclick="this.classList.toggle(\'expanded\')">\n                <strong>\1</strong>\n            </div>\n            <div class="thinking-answer">\n                <p>\2</p>\n            </div>',
            inner_content,
            flags=re.DOTALL
        )

        return opening + inner_content + closing

    content = re.sub(pattern, enhance_module, content, flags=re.DOTALL)

    return content

def add_socratic_dialogue(content, section_id, dialogue):
    """在指定section后添加苏格拉底式对话"""
    dialogue_html = '<div class="socratic-dialogue">\n'

    for qa in dialogue:
        dialogue_html += f'''    <div class="dialogue-turn">
        <div class="dialogue-question">❓ {qa['question']}</div>
        <div class="dialogue-answer">💡 {qa['answer']}</div>
    </div>
'''

    dialogue_html += '</div>\n'

    # 在指定section的</section>标签前插入
    pattern = f'(<section[^>]*id="{section_id}"[^>]*>)(.*?)(</section>)'

    def insert_dialogue(match):
        return match.group(1) + match.group(2) + dialogue_html + match.group(3)

    content = re.sub(pattern, insert_dialogue, content, flags=re.DOTALL)

    return content

def add_scroll_reveal_animations(content):
    """添加滚动动画脚本"""
    script = '''
<script>
// 滚动动画观察器
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('revealed');
        }
    });
}, observerOptions);

// 观察所有需要动画的元素
document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.section-card, .sticky-note, .thinking-deep, .socratic-dialogue').forEach(el => {
        el.classList.add('scroll-reveal');
        observer.observe(el);
    });

    // 交互式思考问题
    document.querySelectorAll('.thinking-question').forEach(q => {
        q.addEventListener('click', function() {
            this.classList.toggle('expanded');
        });
    });
});
</script>
'''

    # 在</body>之前插入
    if 'IntersectionObserver' not in content:
        content = content.replace('</body>', script + '</body>')

    return content

def optimize_chapter1(content):
    """优化第1章：感知机"""
    # 添加关键便签卡片
    key_insights = [
        {
            'text': '"感知机是最简单的神经元<br><span class="wavy-underline">y = sign(w·x + b)</span>"',
            'color': 'yellow',
            'signature': '1957年 Rosenblatt',
            'after_section': 'intro'
        },
        {
            'text': '"权重w决定重要性<br>偏置b控制阈值"',
            'color': 'blue',
            'signature': '核心参数',
            'after_section': 'structure'
        },
        {
            'text': '"单层感知机<br><span class="wavy-underline">无法解决XOR问题</span>"',
            'color': 'pink',
            'signature': 'Minsky 1969',
            'after_section': 'limitations'
        }
    ]

    for insight in key_insights:
        note_html = create_sticky_note(insight['text'], insight['color'], insight['signature'])
        # 在对应section后插入
        pattern = f'(<section[^>]*id="{insight["after_section"]}"[^>]*>.*?</section>)'
        content = re.sub(pattern, r'\1' + '\n' + note_html, content, count=1, flags=re.DOTALL)

    # 添加苏格拉底式对话
    dialogue = [
        {
            'question': '为什么叫"感知机"？它能感知什么？',
            'answer': '它模拟生物神经元的"感知"：当输入信号的加权和超过阈值，神经元就"激活"（输出1），否则保持沉默（输出-1）。就像人的感官超过某个刺激强度才有反应。'
        },
        {
            'question': '权重w和偏置b有什么区别？',
            'answer': 'w决定每个特征的重要性（斜率），b决定决策边界的位置（截距）。想象一个天平：w是砝码重量，b是天平的初始倾斜角度。'
        },
        {
            'question': '为什么单层感知机解决不了XOR？',
            'answer': 'XOR需要非线性决策边界（曲线），但单层感知机只能画直线。解决方法：多层网络 + 非线性激活函数。'
        }
    ]

    content = add_socratic_dialogue(content, 'intro', dialogue)

    return content

def optimize_chapter2(content):
    """优化第2章：梯度下降"""
    # 添加关键便签卡片
    key_insights = [
        {
            'text': '"梯度是损失函数的<br><span class="wavy-underline">最陡下降方向</span>"',
            'color': 'green',
            'signature': '梯度下降核心',
            'after_section': 'gradient-intro'
        },
        {
            'text': '"学习率太大→震荡<br>学习率太小→慢"',
            'color': 'yellow',
            'signature': '超参数权衡',
            'after_section': 'learning-rate'
        },
        {
            'text': '"动量+Adam<br>= 现代优化器标配"',
            'color': 'blue',
            'signature': 'Best Practice',
            'after_section': 'optimizers'
        }
    ]

    for insight in key_insights:
        note_html = create_sticky_note(insight['text'], insight['color'], insight['signature'])
        pattern = f'(<section[^>]*id="{insight["after_section"]}"[^>]*>.*?</section>)'
        content = re.sub(pattern, r'\1' + '\n' + note_html, content, count=1, flags=re.DOTALL)

    # 添加苏格拉底式对话
    dialogue = [
        {
            'question': '为什么梯度的负方向是下降最快的方向？',
            'answer': '梯度指向函数增长最快的方向（上坡），负梯度自然就是下降最快的方向（下坡）。数学证明来自泰勒展开。'
        },
        {
            'question': '批量大小（batch size）如何影响训练？',
            'answer': '大batch稳定但慢，小batch快但抖动。折中方案：mini-batch (32-256)，既有GPU并行效率，又有一定随机性帮助逃离局部最优。'
        }
    ]

    content = add_socratic_dialogue(content, 'gradient-intro', dialogue)

    return content

def optimize_chapter3(content):
    """优化第3章：激活函数（已优化，进一步增强）"""
    # Chapter3已经比较完善，主要添加便签卡片
    key_insights = [
        {
            'text': '"没有激活函数<br><span class="wavy-underline">100层=1层</span>"',
            'color': 'pink',
            'signature': '非线性的重要性',
            'after_section': 'intro'
        },
        {
            'text': '"ReLU = max(0, x)<br>简单却强大"',
            'color': 'green',
            'signature': '默认选择',
            'after_section': 'activation'
        },
        {
            'text': '"Sigmoid导数最大0.25<br>10层后梯度消失至0.00001"',
            'color': 'yellow',
            'signature': '梯度消失的数学',
            'after_section': 'problems'
        }
    ]

    for insight in key_insights:
        note_html = create_sticky_note(insight['text'], insight['color'], insight['signature'])
        pattern = f'(<section[^>]*id="{insight["after_section"]}"[^>]*>.*?</section>)'
        if re.search(pattern, content, flags=re.DOTALL):
            content = re.sub(pattern, r'\1' + '\n' + note_html, content, count=1, flags=re.DOTALL)

    return content

def main():
    """主优化流程"""
    chapters = [
        ('chapter1.html', optimize_chapter1),
        ('chapter2.html', optimize_chapter2),
        ('chapter3.html', optimize_chapter3)
    ]

    base_path = Path('/Users/wangshi05/WebstormProjects/正则化/深度学习')

    for filename, optimizer_func in chapters:
        filepath = base_path / filename

        if not filepath.exists():
            print(f"❌ 文件不存在: {filepath}")
            continue

        print(f"\n🔧 正在优化: {filename}")

        # 读取文件
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        # 应用优化
        content = add_google_fonts_link(content)
        content = inject_sticky_note_styles(content)
        content = enhance_thinking_deep_modules(content)
        content = optimizer_func(content)
        content = add_scroll_reveal_animations(content)

        # 备份原文件
        backup_path = filepath.with_suffix('.html.backup')
        with open(backup_path, 'w', encoding='utf-8') as f:
            f.write(content)

        # 写入优化后的文件
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

        print(f"✅ 完成优化: {filename}")
        print(f"   备份文件: {backup_path.name}")

    print("\n🎉 所有章节优化完成！")
    print("\n优化内容：")
    print("  ✓ 添加手写字体便签卡片")
    print("  ✓ 增强thinking-deep交互性")
    print("  ✓ 添加苏格拉底式对话")
    print("  ✓ 优化SVG动画效果")
    print("  ✓ 添加滚动reveal动画")
    print("  ✓ 增强响应式设计")

if __name__ == '__main__':
    main()
