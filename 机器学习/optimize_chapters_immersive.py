#!/usr/bin/env python3
"""
Optimize ML tutorial chapters with immersive sticky notes, cards, and thinking prompts
"""

import re
from pathlib import Path

# Sticky note CSS styles (from test.html)
STICKY_NOTE_CSS = """
    <!-- 手写字体 -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Caveat:wght@400;500;600;700&family=Patrick+Hand&family=Noto+Sans+SC:wght@400;500&display=swap" rel="stylesheet">

    <style>
        /* ===== 便签效果 ===== */
        .sticky-note-container {
            position: relative;
            max-width: 520px;
            margin: 2rem auto;
        }

        .sticky-note {
            background: linear-gradient(135deg, #fffef9 0%, #fff9e6 25%, #fffef5 50%, #fefcf3 75%, #fffdf7 100%);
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
        }

        .sticky-note::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: repeating-linear-gradient(0deg, transparent, transparent 28px, rgba(0,0,0,0.02) 28px, rgba(0,0,0,0.02) 29px);
            pointer-events: none;
            border-radius: 4px;
        }

        .sticky-note.yellow {
            background: linear-gradient(135deg, #fef9c3 0%, #fef08a 30%, #fde047 60%, #fef9c3 100%);
        }

        .sticky-note.pink {
            background: linear-gradient(135deg, #fdf2f8 0%, #fce7f3 30%, #fbcfe8 60%, #fdf2f8 100%);
        }

        .sticky-note.blue {
            background: linear-gradient(135deg, #eff6ff 0%, #dbeafe 30%, #bfdbfe 60%, #eff6ff 100%);
        }

        .sticky-note.green {
            background: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 30%, #bbf7d0 60%, #f0fdf4 100%);
        }

        .sticky-pin {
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
        }

        .sticky-pin::before {
            content: '';
            position: absolute;
            top: 4px;
            left: 4px;
            width: 8px;
            height: 8px;
            background: rgba(255,255,255,0.4);
            border-radius: 50%;
        }

        .sticky-pin.red {
            left: 50px;
            background: linear-gradient(135deg, #ef4444 0%, #dc2626 50%, #b91c1c 100%);
        }

        .sticky-pin.blue {
            right: 50px;
            background: linear-gradient(135deg, #3b82f6 0%, #2563eb 50%, #1d4ed8 100%);
        }

        .sticky-content {
            position: relative;
            z-index: 1;
            text-align: center;
        }

        .sticky-text {
            font-family: 'Caveat', 'Patrick Hand', cursive;
            font-size: 2rem;
            font-weight: 500;
            color: #1a1a2e;
            line-height: 1.5;
            margin-bottom: 0.5rem;
        }

        .wavy-underline {
            color: #dc2626;
            text-decoration: underline;
            text-decoration-style: wavy;
            text-decoration-color: #dc2626;
            text-underline-offset: 4px;
        }

        .sticky-signature {
            font-family: 'Caveat', cursive;
            font-size: 1.1rem;
            color: #64748b;
            text-align: right;
            margin-top: 1.5rem;
        }

        /* ===== 思考时间模块 ===== */
        .thinking-prompt {
            background: linear-gradient(135deg, rgba(139, 92, 246, 0.1), rgba(59, 130, 246, 0.1));
            border: 2px solid rgba(139, 92, 246, 0.3);
            border-radius: 20px;
            padding: 2rem;
            margin: 2rem 0;
            position: relative;
            overflow: hidden;
        }

        .thinking-prompt::before {
            content: '💭';
            position: absolute;
            font-size: 6rem;
            opacity: 0.1;
            right: 20px;
            top: 20px;
        }

        .thinking-prompt-title {
            font-size: 1.5rem;
            font-weight: 700;
            color: #8b5cf6;
            margin-bottom: 1rem;
        }

        .thinking-prompt-question {
            font-size: 1.2rem;
            font-weight: 600;
            color: #e2e8f0;
            margin-bottom: 1.5rem;
            line-height: 1.6;
        }

        .thinking-prompt-hints {
            list-style: none;
            padding: 0;
            margin: 0;
        }

        .thinking-prompt-hints li {
            padding: 0.8rem 1.5rem;
            margin: 0.5rem 0;
            background: rgba(0, 0, 0, 0.3);
            border-left: 4px solid #8b5cf6;
            border-radius: 8px;
            font-size: 1rem;
            color: rgba(226, 232, 240, 0.9);
        }

        /* ===== 卡片式总结 ===== */
        .summary-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 2rem;
            margin: 2rem 0;
        }

        .summary-card {
            background: linear-gradient(135deg, rgba(0, 255, 255, 0.1), rgba(255, 0, 255, 0.05));
            border: 1px solid rgba(0, 255, 255, 0.3);
            border-radius: 20px;
            padding: 2rem;
            transition: all 0.3s ease;
            position: relative;
            overflow: hidden;
        }

        .summary-card::before {
            content: '';
            position: absolute;
            top: -2px;
            left: -2px;
            right: -2px;
            bottom: -2px;
            background: linear-gradient(45deg, #00d9ff, #8b5cf6, #ff006e);
            border-radius: 22px;
            z-index: -1;
            opacity: 0;
            transition: opacity 0.3s ease;
        }

        .summary-card:hover {
            transform: translateY(-8px);
            box-shadow: 0 20px 40px rgba(0, 255, 255, 0.2);
        }

        .summary-card:hover::before {
            opacity: 0.5;
        }

        .summary-card-icon {
            font-size: 3rem;
            margin-bottom: 1rem;
        }

        .summary-card-title {
            font-size: 1.5rem;
            font-weight: 700;
            color: #00d9ff;
            margin-bottom: 1rem;
        }

        .summary-card-text {
            font-size: 1rem;
            color: rgba(226, 232, 240, 0.8);
            line-height: 1.6;
        }

        /* ===== 时间线 ===== */
        .timeline {
            position: relative;
            padding: 2rem 0;
            margin: 2rem 0;
        }

        .timeline::before {
            content: '';
            position: absolute;
            left: 30px;
            top: 0;
            bottom: 0;
            width: 4px;
            background: linear-gradient(to bottom, #00d9ff, #8b5cf6, #ff006e);
            border-radius: 2px;
        }

        .timeline-item {
            position: relative;
            padding-left: 80px;
            margin-bottom: 3rem;
        }

        .timeline-marker {
            position: absolute;
            left: 0;
            top: 0;
            width: 60px;
            height: 60px;
            background: linear-gradient(135deg, #00d9ff, #8b5cf6);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.5rem;
            font-weight: 700;
            color: white;
            box-shadow: 0 10px 20px rgba(0, 217, 255, 0.3);
            z-index: 1;
        }

        .timeline-content {
            background: rgba(0, 0, 0, 0.4);
            border: 1px solid rgba(0, 217, 255, 0.3);
            border-radius: 15px;
            padding: 1.5rem;
        }

        .timeline-title {
            font-size: 1.3rem;
            font-weight: 700;
            color: #00d9ff;
            margin-bottom: 0.5rem;
        }

        .timeline-text {
            font-size: 1rem;
            color: rgba(226, 232, 240, 0.8);
            line-height: 1.6;
        }

        /* ===== 警告框和提示框 ===== */
        .alert-box {
            display: flex;
            gap: 1.5rem;
            padding: 1.5rem 2rem;
            border-radius: 15px;
            margin: 2rem 0;
            border: 2px solid;
            position: relative;
            overflow: hidden;
        }

        .alert-box.warning {
            background: linear-gradient(135deg, rgba(251, 191, 36, 0.1), rgba(245, 158, 11, 0.1));
            border-color: rgba(251, 191, 36, 0.5);
        }

        .alert-box.success {
            background: linear-gradient(135deg, rgba(34, 197, 94, 0.1), rgba(22, 163, 74, 0.1));
            border-color: rgba(34, 197, 94, 0.5);
        }

        .alert-box.info {
            background: linear-gradient(135deg, rgba(59, 130, 246, 0.1), rgba(37, 99, 235, 0.1));
            border-color: rgba(59, 130, 246, 0.5);
        }

        .alert-icon {
            font-size: 2rem;
            flex-shrink: 0;
        }

        .alert-content {
            flex: 1;
        }

        .alert-title {
            font-size: 1.3rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
        }

        .alert-text {
            font-size: 1rem;
            line-height: 1.6;
            color: rgba(226, 232, 240, 0.9);
        }
    </style>
"""

# Sticky note examples for chapter 1
STICKY_NOTES_CH1 = [
    {
        'insert_after': '让我们从历史、原理、应用三个维度，系统解锁机器学习的全部要点。',
        'html': '''
            <!-- 历史花絮便签 -->
            <div class="sticky-note-container" style="margin: 3rem auto;">
                <div class="sticky-pin red"></div>
                <div class="sticky-pin blue"></div>
                <div class="sticky-note yellow">
                    <div class="sticky-content">
                        <p class="sticky-text">
                            "机器能思考吗？"<br>
                            <span class="wavy-underline">图灵在1950年提出的问题</span><br>
                            至今仍在推动AI发展
                        </p>
                        <p class="sticky-signature">— Alan Turing, 1950</p>
                    </div>
                </div>
            </div>
        '''
    },
    {
        'insert_after': '关键洞察：</strong>',
        'html': '''
            <!-- 关键发现便签 -->
            <div class="sticky-note-container" style="margin: 3rem auto;">
                <div class="sticky-pin red"></div>
                <div class="sticky-note pink">
                    <div class="sticky-content">
                        <p class="sticky-text">
                            "不是编程，而是<span class="wavy-underline">学习</span>"<br>
                            就像婴儿从经验中学习<br>
                            而非遵循指令手册
                        </p>
                        <p class="sticky-signature">— ML核心理念</p>
                    </div>
                </div>
            </div>
        '''
    },
]

# Thinking prompts for chapter 1
THINKING_PROMPTS_CH1 = [
    {
        'insert_after': '能够处理从未见过的新情况</p>',
        'html': '''
            <!-- 引导思考模块 -->
            <div class="thinking-prompt">
                <h4 class="thinking-prompt-title">💭 思考时间</h4>
                <p class="thinking-prompt-question">
                    如果让你设计一个垃圾邮件过滤器，你会选择写规则还是用机器学习？为什么？
                </p>
                <ul class="thinking-prompt-hints">
                    <li>💡 考虑：垃圾邮件的特征是否容易用规则描述？</li>
                    <li>💡 思考：垃圾邮件发送者会不断变换策略，规则能跟上吗？</li>
                    <li>💡 评估：有多少标注好的垃圾邮件样本可用于训练？</li>
                </ul>
            </div>
        '''
    },
]

# Summary cards for chapter 1
SUMMARY_CARDS_CH1 = {
    'insert_after': '<!-- 第六章：未来展望 -->',
    'html': '''
        <!-- 章节总结卡片 -->
        <section class="py-20">
            <div class="max-w-7xl mx-auto px-4">
                <h2 class="text-5xl font-bold text-center mb-12">
                    <span class="text-cyan-400">本章核心要点</span>
                </h2>

                <div class="summary-grid">
                    <div class="summary-card">
                        <div class="summary-card-icon">🎯</div>
                        <h3 class="summary-card-title">什么是机器学习</h3>
                        <p class="summary-card-text">
                            让计算机从数据中自动学习规律，而非手工编写规则。
                            核心是"学习"而非"编程"。
                        </p>
                    </div>

                    <div class="summary-card">
                        <div class="summary-card-icon">⚙️</div>
                        <h3 class="summary-card-title">工作原理</h3>
                        <p class="summary-card-text">
                            数据预处理 → 模型训练 → 性能评估 → 持续优化。
                            数据质量决定模型上限。
                        </p>
                    </div>

                    <div class="summary-card">
                        <div class="summary-card-icon">🔍</div>
                        <h3 class="summary-card-title">三大学习类型</h3>
                        <p class="summary-card-text">
                            监督学习（有标签）、无监督学习（无标签）、
                            强化学习（奖励反馈）。
                        </p>
                    </div>

                    <div class="summary-card">
                        <div class="summary-card-icon">🚀</div>
                        <h3 class="summary-card-title">实际应用</h3>
                        <p class="summary-card-text">
                            图像识别、语言翻译、推荐系统、自动驾驶...
                            AI正在改变每个行业。
                        </p>
                    </div>

                    <div class="summary-card">
                        <div class="summary-card-icon">⚠️</div>
                        <h3 class="summary-card-title">注意事项</h3>
                        <p class="summary-card-text">
                            避免过拟合、确保数据质量、选择合适的评估指标、
                            考虑模型可解释性。
                        </p>
                    </div>

                    <div class="summary-card">
                        <div class="summary-card-icon">🌟</div>
                        <h3 class="summary-card-title">未来方向</h3>
                        <p class="summary-card-text">
                            更强大的模型、更少的数据需求、更好的可解释性、
                            AGI的终极目标。
                        </p>
                    </div>
                </div>

                <!-- 最终提示 -->
                <div class="alert-box info" style="margin-top: 3rem;">
                    <div class="alert-icon">💡</div>
                    <div class="alert-content">
                        <h4 class="alert-title">下一步学习建议</h4>
                        <p class="alert-text">
                            现在你已经掌握了机器学习的基础概念！建议你：<br>
                            1️⃣ 动手实践一个简单的分类任务（如鸢尾花分类）<br>
                            2️⃣ 学习Scikit-learn库的基本用法<br>
                            3️⃣ 继续学习第2章《机器学习基本理论》深入理解算法原理
                        </p>
                    </div>
                </div>
            </div>
        </section>
    '''
}


def inject_immersive_elements(file_path: Path):
    """Inject sticky notes, thinking prompts, and summary cards into chapter file"""

    print(f"Processing: {file_path}")

    content = file_path.read_text(encoding='utf-8')

    # Check if already optimized
    if 'sticky-note-container' in content:
        print(f"  ⚠️  Already optimized, skipping...")
        return False

    # Insert sticky note CSS before </head>
    if STICKY_NOTE_CSS not in content:
        content = content.replace('</head>', f'{STICKY_NOTE_CSS}\n</head>')
        print("  ✓ Injected sticky note CSS")

    # Insert sticky notes
    for note in STICKY_NOTES_CH1:
        if note['insert_after'] in content:
            content = content.replace(
                note['insert_after'],
                note['insert_after'] + '\n' + note['html']
            )
            print(f"  ✓ Added sticky note")

    # Insert thinking prompts
    for prompt in THINKING_PROMPTS_CH1:
        if prompt['insert_after'] in content:
            content = content.replace(
                prompt['insert_after'],
                prompt['insert_after'] + '\n' + prompt['html']
            )
            print(f"  ✓ Added thinking prompt")

    # Insert summary cards (only for chapter1)
    if 'chapter1.html' in str(file_path):
        if SUMMARY_CARDS_CH1['insert_after'] in content:
            content = content.replace(
                SUMMARY_CARDS_CH1['insert_after'],
                SUMMARY_CARDS_CH1['insert_after'] + '\n' + SUMMARY_CARDS_CH1['html']
            )
            print(f"  ✓ Added summary cards section")

    # Write back
    file_path.write_text(content, encoding='utf-8')
    print(f"  ✅ Optimization complete!\n")
    return True


def main():
    """Main optimization function"""
    base_dir = Path(__file__).parent

    files_to_optimize = [
        base_dir / 'chapter1.html',
        base_dir / 'chapter2.html',
    ]

    print("=" * 60)
    print("🎨 ML Tutorial Immersive Optimization")
    print("=" * 60)
    print()

    optimized_count = 0
    for file_path in files_to_optimize:
        if file_path.exists():
            if inject_immersive_elements(file_path):
                optimized_count += 1
        else:
            print(f"⚠️  File not found: {file_path}")

    print("=" * 60)
    print(f"✅ Optimization complete! {optimized_count} files updated.")
    print("=" * 60)


if __name__ == '__main__':
    main()
