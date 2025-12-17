#!/usr/bin/env python3
"""
全面优化深度学习第7-9章（CNN、LSTM、Attention）
添加便签卡片效果、增强thinking-deep模块、视觉优化、沉浸式体验
"""

import re
from pathlib import Path

# 便签卡片样式CSS
STICKY_NOTE_CSS = """
/* ===== 便签卡片效果 ===== */
.sticky-notes-container {
    display: flex;
    flex-wrap: wrap;
    gap: 2rem;
    margin: 3rem 0;
    justify-content: center;
}

.sticky-note {
    position: relative;
    max-width: 350px;
    min-width: 280px;
    flex: 1;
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
    border-radius: 8px;
    padding: 2rem 2.5rem;
    position: relative;
    transform: rotate(-1deg);
    box-shadow:
        0 1px 1px rgba(0,0,0,0.08),
        0 2px 2px rgba(0,0,0,0.08),
        0 4px 4px rgba(0,0,0,0.08),
        0 8px 8px rgba(0,0,0,0.08),
        0 16px 32px rgba(0,0,0,0.15);
    border: 1px solid rgba(0,0,0,0.05);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.sticky-note:hover .note-paper {
    transform: rotate(-1deg) translateY(-5px);
    box-shadow:
        0 1px 1px rgba(0,0,0,0.08),
        0 2px 2px rgba(0,0,0,0.08),
        0 8px 8px rgba(0,0,0,0.10),
        0 16px 16px rgba(0,0,0,0.10),
        0 24px 48px rgba(0,0,0,0.20);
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
    border-radius: 8px;
}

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

.note-paper.purple {
    background: linear-gradient(135deg, #faf5ff 0%, #f3e8ff 30%, #e9d5ff 60%, #faf5ff 100%);
}

.note-paper.orange {
    background: linear-gradient(135deg, #fff7ed 0%, #ffedd5 30%, #fed7aa 60%, #fff7ed 100%);
}

.pin {
    position: absolute;
    width: 20px;
    height: 20px;
    border-radius: 50%;
    top: -8px;
    z-index: 10;
    box-shadow:
        0 2px 4px rgba(0,0,0,0.2),
        0 4px 8px rgba(0,0,0,0.15),
        inset 0 -2px 4px rgba(0,0,0,0.2),
        inset 0 2px 4px rgba(255,255,255,0.3);
}

.pin::before {
    content: '';
    position: absolute;
    top: 3px;
    left: 3px;
    width: 7px;
    height: 7px;
    background: rgba(255,255,255,0.4);
    border-radius: 50%;
}

.pin.red {
    left: 40px;
    background: linear-gradient(135deg, #ef4444 0%, #dc2626 50%, #b91c1c 100%);
}

.pin.blue {
    right: 40px;
    background: linear-gradient(135deg, #3b82f6 0%, #2563eb 50%, #1d4ed8 100%);
}

.note-content {
    position: relative;
    z-index: 1;
}

.note-title {
    font-family: 'Caveat', 'Patrick Hand', cursive;
    font-size: 1.6rem;
    font-weight: 600;
    color: #1a1a2e;
    margin-bottom: 1rem;
    text-align: center;
}

.note-text {
    font-family: 'Caveat', 'Patrick Hand', cursive;
    font-size: 1.3rem;
    font-weight: 500;
    color: #2d3748;
    line-height: 1.6;
}

.note-signature {
    font-family: 'Caveat', cursive;
    font-size: 1rem;
    color: #64748b;
    text-align: right;
    margin-top: 1rem;
    font-style: italic;
}

.wavy-underline {
    text-decoration: underline;
    text-decoration-style: wavy;
    text-decoration-color: #dc2626;
    text-underline-offset: 4px;
    color: #dc2626;
}

/* ===== 增强的thinking-deep模块 ===== */
.thinking-deep {
    background: linear-gradient(135deg, rgba(139, 92, 246, 0.15) 0%, rgba(59, 130, 246, 0.1) 100%);
    border: 2px solid var(--accent-purple);
    border-radius: 1.5rem;
    padding: 2.5rem;
    margin: 3rem 0;
    position: relative;
    overflow: hidden;
}

.thinking-deep::before {
    content: '🤔';
    position: absolute;
    top: -30px;
    right: 30px;
    font-size: 8rem;
    opacity: 0.08;
    transform: rotate(-15deg);
}

.thinking-deep-title {
    color: var(--accent-purple);
    font-size: 1.8rem;
    margin-bottom: 1.5rem;
    display: flex;
    align-items: center;
    gap: 1rem;
    font-weight: 600;
}

.thinking-deep-title::before {
    content: '💭';
    font-size: 2rem;
}

.thinking-question {
    background: rgba(255, 255, 255, 0.1);
    padding: 1.5rem;
    border-radius: 1rem;
    margin: 1.5rem 0;
    border-left: 4px solid var(--accent-purple);
    font-size: 1.15rem;
    line-height: 1.8;
}

.thinking-question::before {
    content: '🔍 ';
    font-size: 1.2rem;
}

.thinking-hint {
    background: rgba(251, 191, 36, 0.15);
    padding: 1rem 1.5rem;
    border-radius: 0.75rem;
    margin: 1rem 0;
    border-left: 3px solid var(--accent-yellow);
    font-size: 1rem;
    color: var(--text-secondary);
}

.thinking-hint::before {
    content: '💡 提示：';
    color: var(--accent-yellow);
    font-weight: 600;
}

.thinking-answer {
    background: rgba(34, 197, 94, 0.15);
    padding: 1.5rem;
    border-radius: 1rem;
    margin: 1.5rem 0;
    border-left: 4px solid var(--accent-green);
}

.thinking-answer-title {
    color: var(--accent-green);
    font-weight: 600;
    margin-bottom: 0.75rem;
    font-size: 1.1rem;
}

.thinking-answer-title::before {
    content: '✅ ';
}

/* ===== 苏格拉底式对话 ===== */
.socratic-dialog {
    background: linear-gradient(135deg, rgba(236, 72, 153, 0.1) 0%, rgba(139, 92, 246, 0.1) 100%);
    border-radius: 1.5rem;
    padding: 2.5rem;
    margin: 3rem 0;
    border: 2px solid rgba(236, 72, 153, 0.3);
}

.socratic-title {
    color: var(--accent-pink);
    font-size: 1.8rem;
    margin-bottom: 2rem;
    text-align: center;
    font-weight: 600;
}

.dialog-exchange {
    margin: 1.5rem 0;
    display: flex;
    flex-direction: column;
    gap: 1rem;
}

.dialog-question {
    background: rgba(236, 72, 153, 0.2);
    padding: 1.5rem;
    border-radius: 1rem 1rem 1rem 0;
    border-left: 4px solid var(--accent-pink);
    margin-left: 0;
    margin-right: 2rem;
}

.dialog-question::before {
    content: '🧑‍🏫 问：';
    color: var(--accent-pink);
    font-weight: 600;
    display: block;
    margin-bottom: 0.5rem;
}

.dialog-answer {
    background: rgba(59, 130, 246, 0.15);
    padding: 1.5rem;
    border-radius: 1rem 1rem 0 1rem;
    border-right: 4px solid var(--accent-blue);
    margin-left: 2rem;
    margin-right: 0;
}

.dialog-answer::before {
    content: '🧑‍🎓 答：';
    color: var(--accent-blue);
    font-weight: 600;
    display: block;
    margin-bottom: 0.5rem;
}

/* ===== 增强的粒子动画 ===== */
.enhanced-particles {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    pointer-events: none;
    z-index: -1;
    overflow: hidden;
}

.particle {
    position: absolute;
    width: 3px;
    height: 3px;
    background: rgba(139, 92, 246, 0.6);
    border-radius: 50%;
    animation: particleFloat 15s infinite ease-in-out;
}

@keyframes particleFloat {
    0% {
        transform: translateY(100vh) translateX(0) scale(0);
        opacity: 0;
    }
    10% {
        opacity: 1;
    }
    90% {
        opacity: 1;
    }
    100% {
        transform: translateY(-100px) translateX(100px) scale(1);
        opacity: 0;
    }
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

/* ===== 代码块优化 ===== */
.code-showcase {
    background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
    border-radius: 1rem;
    padding: 2rem;
    margin: 2rem 0;
    border: 1px solid rgba(255, 255, 255, 0.1);
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
    position: relative;
    overflow: hidden;
}

.code-showcase::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 40px;
    background: linear-gradient(90deg, #ef4444 0%, #f59e0b 33%, #10b981 66%, #3b82f6 100%);
    opacity: 0.5;
}

.code-header {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    margin-bottom: 1rem;
    padding-top: 1rem;
}

.code-dot {
    width: 12px;
    height: 12px;
    border-radius: 50%;
}

.code-dot.red { background: #ef4444; }
.code-dot.yellow { background: #f59e0b; }
.code-dot.green { background: #10b981; }

/* ===== 响应式设计 ===== */
@media (max-width: 768px) {
    .sticky-notes-container {
        flex-direction: column;
        align-items: center;
    }

    .sticky-note {
        max-width: 100%;
    }

    .dialog-question,
    .dialog-answer {
        margin-left: 0;
        margin-right: 0;
    }

    .thinking-deep-title {
        font-size: 1.4rem;
    }

    .note-title {
        font-size: 1.4rem;
    }

    .note-text {
        font-size: 1.1rem;
    }
}
"""

# 便签卡片模板
def create_sticky_note(title, content, signature, color="yellow", rotation=-1):
    """创建便签卡片HTML"""
    return f'''
<div class="sticky-note">
    <div class="pin red"></div>
    <div class="pin blue"></div>
    <div class="note-paper {color}" style="transform: rotate({rotation}deg);">
        <div class="note-content">
            <p class="note-title">{title}</p>
            <p class="note-text">{content}</p>
            <p class="note-signature">{signature}</p>
        </div>
    </div>
</div>
'''

# 增强thinking-deep模块
def create_thinking_deep(title, questions, hints=None, answers=None):
    """创建增强的思考模块"""
    html = f'''
<div class="thinking-deep scroll-reveal">
    <h3 class="thinking-deep-title">{title}</h3>
'''

    for i, question in enumerate(questions):
        html += f'''
    <div class="thinking-question">{question}</div>
'''
        if hints and i < len(hints):
            html += f'''
    <div class="thinking-hint">{hints[i]}</div>
'''
        if answers and i < len(answers):
            html += f'''
    <div class="thinking-answer">
        <div class="thinking-answer-title">思考解答</div>
        <p>{answers[i]}</p>
    </div>
'''

    html += '''
</div>
'''
    return html

# 苏格拉底对话模块
def create_socratic_dialog(title, exchanges):
    """创建苏格拉底式对话"""
    html = f'''
<div class="socratic-dialog scroll-reveal">
    <h3 class="socratic-title">{title}</h3>
'''

    for exchange in exchanges:
        html += f'''
    <div class="dialog-exchange">
        <div class="dialog-question">{exchange['question']}</div>
        <div class="dialog-answer">{exchange['answer']}</div>
    </div>
'''

    html += '''
</div>
'''
    return html

def add_enhancements_to_chapter(file_path, chapter_notes, thinking_modules, socratic_dialogs):
    """为章节添加增强内容"""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 添加Google Fonts引用（手写字体）
    if '<link rel="stylesheet"' in content and 'fonts.googleapis.com' not in content:
        fonts_link = '''
    <!-- 手写风格字体 -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Caveat:wght@400;500;600;700&family=Patrick+Hand&display=swap" rel="stylesheet">
'''
        content = content.replace('</head>', fonts_link + '\n</head>')

    # 在</style>前添加便签卡片CSS
    if '</style>' in content and 'sticky-note' not in content:
        content = content.replace('</style>', STICKY_NOTE_CSS + '\n</style>')

    # 在章节Hero后添加便签卡片总结
    if chapter_notes and '</section>' in content:
        notes_html = '\n<div class="container"><div class="sticky-notes-container scroll-reveal">\n'
        for note in chapter_notes:
            notes_html += create_sticky_note(**note)
        notes_html += '</div></div>\n'

        # 在第一个section结束后插入
        content = re.sub(
            r'(</section>\s*<section[^>]*class="[^"]*container[^"]*">)',
            notes_html + r'\1',
            content,
            count=1
        )

    # 添加粒子背景
    if '<body>' in content and 'enhanced-particles' not in content:
        particles_html = '''
<div class="enhanced-particles">
    <!-- JavaScript will generate particles -->
</div>
'''
        content = content.replace('<body>', '<body>' + particles_html)

    # 在</body>前添加滚动动画和粒子JavaScript
    if '</body>' in content:
        js_code = '''
<script>
// 粒子生成
function createParticles() {
    const container = document.querySelector('.enhanced-particles');
    if (!container) return;

    const colors = [
        'rgba(139, 92, 246, 0.6)',
        'rgba(236, 72, 153, 0.6)',
        'rgba(59, 130, 246, 0.6)',
        'rgba(34, 197, 94, 0.6)'
    ];

    for (let i = 0; i < 30; i++) {
        const particle = document.createElement('div');
        particle.className = 'particle';
        particle.style.left = Math.random() * 100 + '%';
        particle.style.background = colors[Math.floor(Math.random() * colors.length)];
        particle.style.animationDelay = Math.random() * 15 + 's';
        particle.style.animationDuration = (15 + Math.random() * 10) + 's';
        container.appendChild(particle);
    }
}

// 滚动显示动画
function revealOnScroll() {
    const reveals = document.querySelectorAll('.scroll-reveal');

    reveals.forEach(element => {
        const elementTop = element.getBoundingClientRect().top;
        const elementVisible = 150;

        if (elementTop < window.innerHeight - elementVisible) {
            element.classList.add('revealed');
        }
    });
}

// 初始化
document.addEventListener('DOMContentLoaded', function() {
    createParticles();
    revealOnScroll();
    window.addEventListener('scroll', revealOnScroll);
});
</script>
'''
        content = content.replace('</body>', js_code + '\n</body>')

    return content

# 第7章（RNN）的增强内容
CHAPTER7_NOTES = [
    {
        'title': '核心洞察',
        'content': '为什么需要<span class="wavy-underline">循环</span>？<br>因为传统神经网络没有<span class="wavy-underline">记忆</span>！<br>每次输入都是独立处理',
        'signature': '— RNN核心问题',
        'color': 'yellow',
        'rotation': -2
    },
    {
        'title': '关键突破',
        'content': '隐藏状态 h<sub>t</sub><br>= 前一刻的记忆 + 当前输入<br>h<sub>t</sub> = tanh(W<sub>hh</sub>h<sub>t-1</sub> + W<sub>xh</sub>x<sub>t</sub>)',
        'signature': '— RNN公式精髓',
        'color': 'pink',
        'rotation': 1
    },
    {
        'title': '致命缺陷',
        'content': '梯度消失<br>= tanh导数 < 1<br>× 连续相乘 → 0<br>长期依赖问题！',
        'signature': '— 为何需要LSTM',
        'color': 'blue',
        'rotation': -1
    }
]

# 第8章（LSTM）的增强内容
CHAPTER8_NOTES = [
    {
        'title': '设计智慧',
        'content': '3个门控 + 1个细胞状态<br>遗忘门：决定<span class="wavy-underline">忘什么</span><br>输入门：决定<span class="wavy-underline">记什么</span><br>输出门：决定<span class="wavy-underline">说什么</span>',
        'signature': '— LSTM架构',
        'color': 'green',
        'rotation': -1.5
    },
    {
        'title': '数学魔法',
        'content': 'C<sub>t</sub> = f<sub>t</sub> ⊙ C<sub>t-1</sub> + i<sub>t</sub> ⊙ C̃<sub>t</sub><br>梯度高速公路！<br>加法 → 梯度流通畅',
        'signature': '— 解决梯度消失',
        'color': 'yellow',
        'rotation': 1
    },
    {
        'title': '记忆哲学',
        'content': '人类也是这样：<br>选择性遗忘 × 选择性记忆<br>× 选择性表达',
        'signature': '— 仿生学启示',
        'color': 'purple',
        'rotation': -0.5
    }
]

# 第9章（Attention）的增强内容
CHAPTER9_NOTES = [
    {
        'title': '注意力革命',
        'content': 'RNN: 顺序处理<br>Attention: <span class="wavy-underline">并行关注</span><br>每个词都能"看到"所有词',
        'signature': '— 范式转换',
        'color': 'orange',
        'rotation': -2
    },
    {
        'title': 'Q, K, V 哲学',
        'content': 'Query: 我要找什么？<br>Key: 我提供什么？<br>Value: 我的内容是什么？<br>就像<span class="wavy-underline">数据库查询</span>！',
        'signature': '— 注意力本质',
        'color': 'blue',
        'rotation': 1.5
    },
    {
        'title': '数学美学',
        'content': 'Attention(Q,K,V) = softmax(QK<sup>T</sup>/√d<sub>k</sub>)V<br>点积 → 相似度<br>softmax → 权重分配',
        'signature': '— 优雅的公式',
        'color': 'pink',
        'rotation': -1
    }
]

def main():
    """主函数"""
    base_path = Path('/Users/wangshi05/WebstormProjects/正则化/深度学习')

    chapters = [
        {
            'file': base_path / 'chapter7.html',
            'notes': CHAPTER7_NOTES,
            'thinking': [],
            'socratic': []
        },
        {
            'file': base_path / 'chapter8.html',
            'notes': CHAPTER8_NOTES,
            'thinking': [],
            'socratic': []
        },
        {
            'file': base_path / 'chapter9.html',
            'notes': CHAPTER9_NOTES,
            'thinking': [],
            'socratic': []
        }
    ]

    for chapter in chapters:
        print(f"优化 {chapter['file'].name}...")
        enhanced_content = add_enhancements_to_chapter(
            chapter['file'],
            chapter['notes'],
            chapter['thinking'],
            chapter['socratic']
        )

        # 写入优化后的内容
        with open(chapter['file'], 'w', encoding='utf-8') as f:
            f.write(enhanced_content)

        print(f"✓ {chapter['file'].name} 优化完成")

    print("\n所有章节优化完成！")
    print("增强内容包括：")
    print("  ✓ 便签卡片总结")
    print("  ✓ 增强thinking-deep模块样式")
    print("  ✓ 苏格拉底式对话组件")
    print("  ✓ 粒子动画背景")
    print("  ✓ 滚动显示动画")
    print("  ✓ 手写字体支持")

if __name__ == '__main__':
    main()
