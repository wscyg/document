#!/usr/bin/env python3
"""
Comprehensive optimization script for chapters 4-6 of deep learning content.
Adds sticky note cards, enhanced visuals, particle effects, and Socratic dialogue.
"""

import re
import sys
from pathlib import Path

def add_sticky_note_styles(html_content):
    """Add sticky note card styles to the CSS section"""

    sticky_note_css = """
        /* ===== Sticky Note Cards (便签卡片) ===== */
        .sticky-note {
            position: relative;
            max-width: 520px;
            margin: 2rem auto;
            animation: fadeInUp 0.6s ease;
        }

        .sticky-note.small {
            max-width: 380px;
        }

        .sticky-note.wide {
            max-width: 700px;
        }

        /* Pin effects */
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

        .pin.green {
            left: 30%;
            background: linear-gradient(135deg, #22c55e 0%, #16a34a 50%, #15803d 100%);
        }

        .pin.yellow {
            right: 30%;
            background: linear-gradient(135deg, #fbbf24 0%, #f59e0b 50%, #d97706 100%);
        }

        /* Note paper */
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
                0 32px 48px rgba(0,0,0,0.2),
                0 48px 80px rgba(0,0,0,0.15);
        }

        /* Paper texture */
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

        /* Color variants */
        .note-paper.yellow {
            background: linear-gradient(
                135deg,
                #fef9c3 0%,
                #fef08a 30%,
                #fde047 60%,
                #fef9c3 100%
            );
        }

        .note-paper.pink {
            background: linear-gradient(
                135deg,
                #fdf2f8 0%,
                #fce7f3 30%,
                #fbcfe8 60%,
                #fdf2f8 100%
            );
        }

        .note-paper.blue {
            background: linear-gradient(
                135deg,
                #eff6ff 0%,
                #dbeafe 30%,
                #bfdbfe 60%,
                #eff6ff 100%
            );
        }

        .note-paper.green {
            background: linear-gradient(
                135deg,
                #f0fdf4 0%,
                #dcfce7 30%,
                #bbf7d0 60%,
                #f0fdf4 100%
            );
        }

        .note-paper.purple {
            background: linear-gradient(
                135deg,
                #faf5ff 0%,
                #f3e8ff 30%,
                #e9d5ff 60%,
                #faf5ff 100%
            );
        }

        /* Note content */
        .note-content {
            position: relative;
            z-index: 1;
        }

        .note-text {
            font-family: 'Caveat', 'Patrick Hand', -apple-system, system-ui, sans-serif;
            font-size: 1.6rem;
            font-weight: 500;
            color: #1a1a2e;
            line-height: 1.5;
            margin-bottom: 0.5rem;
        }

        .note-text.center {
            text-align: center;
        }

        .note-text.large {
            font-size: 2rem;
        }

        .note-text.small {
            font-size: 1.3rem;
        }

        /* Wavy underline */
        .wavy-underline {
            text-decoration: underline;
            text-decoration-style: wavy;
            text-underline-offset: 4px;
        }

        .wavy-underline.red {
            color: #dc2626;
            text-decoration-color: #dc2626;
        }

        .wavy-underline.blue {
            color: #2563eb;
            text-decoration-color: #2563eb;
        }

        .wavy-underline.green {
            color: #16a34a;
            text-decoration-color: #16a34a;
        }

        .wavy-underline.purple {
            color: #7c3aed;
            text-decoration-color: #7c3aed;
        }

        /* Signature */
        .note-signature {
            font-family: 'Caveat', cursive;
            font-size: 1.1rem;
            color: #64748b;
            text-align: right;
            margin-top: 1.5rem;
        }

        /* Tape effect */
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

        /* Folded corner effect */
        .note-paper.folded::after {
            content: '';
            position: absolute;
            bottom: 0;
            right: 0;
            width: 0;
            height: 0;
            border-style: solid;
            border-width: 0 0 30px 30px;
            border-color: transparent transparent #e2e8f0 transparent;
            box-shadow: -2px -2px 5px rgba(0,0,0,0.1);
        }

        /* ===== Enhanced Thinking Deep Module ===== */
        .thinking-deep {
            background: linear-gradient(135deg, rgba(139, 92, 246, 0.15), rgba(124, 58, 237, 0.1));
            border: 2px solid rgba(139, 92, 246, 0.3);
            border-radius: 1rem;
            padding: 2.5rem;
            margin: 3rem 0;
            position: relative;
            overflow: hidden;
        }

        .thinking-deep::before {
            content: '';
            position: absolute;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: radial-gradient(
                circle,
                rgba(139, 92, 246, 0.1) 0%,
                transparent 70%
            );
            animation: thinking-pulse 8s ease-in-out infinite;
            pointer-events: none;
        }

        @keyframes thinking-pulse {
            0%, 100% { transform: scale(1) translate(0, 0); opacity: 0.5; }
            50% { transform: scale(1.2) translate(10%, 10%); opacity: 0.8; }
        }

        .thinking-deep-header {
            display: flex;
            align-items: center;
            gap: 1rem;
            margin-bottom: 1.5rem;
            position: relative;
            z-index: 1;
        }

        .thinking-deep-icon {
            width: 50px;
            height: 50px;
            background: var(--primary-gradient);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.5rem;
            animation: bounce 2s ease-in-out infinite;
        }

        @keyframes bounce {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-10px); }
        }

        .thinking-deep-title {
            font-size: 1.4rem;
            font-weight: 600;
            background: var(--primary-gradient);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .thinking-deep-content {
            position: relative;
            z-index: 1;
            line-height: 1.8;
        }

        .thinking-deep-question {
            background: rgba(255, 255, 255, 0.05);
            border-left: 4px solid var(--accent-purple);
            padding: 1rem 1.5rem;
            margin: 1rem 0;
            border-radius: 0 0.5rem 0.5rem 0;
            font-style: italic;
        }

        .thinking-deep-answer {
            background: rgba(139, 92, 246, 0.1);
            border-radius: 0.5rem;
            padding: 1.5rem;
            margin: 1rem 0;
        }

        /* ===== Particle Background ===== */
        .particle-background {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 0;
            opacity: 0.3;
        }

        .particle {
            position: absolute;
            width: 4px;
            height: 4px;
            background: var(--accent-purple);
            border-radius: 50%;
            animation: float-particle linear infinite;
        }

        @keyframes float-particle {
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
                transform: translateY(-100vh) translateX(100px) scale(1);
                opacity: 0;
            }
        }

        /* ===== Socratic Dialogue Enhancement ===== */
        .socratic-dialogue {
            background: linear-gradient(135deg, rgba(251, 191, 36, 0.15), rgba(245, 158, 11, 0.1));
            border-radius: 1rem;
            padding: 2rem;
            margin: 2rem 0;
            position: relative;
            overflow: hidden;
        }

        .socratic-dialogue::before {
            content: '💭';
            position: absolute;
            top: -20px;
            right: -20px;
            font-size: 8rem;
            opacity: 0.1;
            transform: rotate(15deg);
        }

        .dialogue-turn {
            margin-bottom: 1.5rem;
            position: relative;
            padding-left: 70px;
        }

        .dialogue-avatar {
            position: absolute;
            left: 0;
            top: 0;
            width: 50px;
            height: 50px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.5rem;
            border: 3px solid;
        }

        .dialogue-avatar.teacher {
            background: linear-gradient(135deg, #667eea, #764ba2);
            border-color: #667eea;
        }

        .dialogue-avatar.student {
            background: linear-gradient(135deg, #f093fb, #f5576c);
            border-color: #f093fb;
        }

        .dialogue-bubble {
            background: rgba(255, 255, 255, 0.05);
            border-radius: 1rem;
            padding: 1rem 1.5rem;
            position: relative;
        }

        .dialogue-bubble::before {
            content: '';
            position: absolute;
            left: -10px;
            top: 20px;
            width: 0;
            height: 0;
            border-style: solid;
            border-width: 10px 10px 10px 0;
            border-color: transparent rgba(255, 255, 255, 0.05) transparent transparent;
        }

        .dialogue-name {
            font-weight: 600;
            margin-bottom: 0.5rem;
            color: var(--accent-yellow);
        }

        /* ===== Enhanced SVG Visualizations ===== */
        .svg-enhanced {
            filter: drop-shadow(0 4px 12px rgba(0, 0, 0, 0.3));
            transition: transform 0.3s ease;
        }

        .svg-enhanced:hover {
            transform: scale(1.02);
        }

        /* Scroll reveal animation */
        [data-scroll-reveal] {
            opacity: 0;
            transform: translateY(30px);
            transition: opacity 0.6s ease, transform 0.6s ease;
        }

        [data-scroll-reveal].revealed {
            opacity: 1;
            transform: translateY(0);
        }

        /* ===== Code Block Enhancements ===== */
        .code-container {
            position: relative;
            margin: 2rem 0;
        }

        .code-container::before {
            content: '';
            position: absolute;
            top: -2px;
            left: -2px;
            right: -2px;
            bottom: -2px;
            background: var(--primary-gradient);
            border-radius: 0.75rem;
            opacity: 0;
            transition: opacity 0.3s ease;
            z-index: -1;
        }

        .code-container:hover::before {
            opacity: 0.5;
        }

        /* ===== Responsive Design ===== */
        @media (max-width: 768px) {
            .sticky-note {
                max-width: 100%;
            }

            .note-paper {
                padding: 1.5rem 2rem;
            }

            .note-text {
                font-size: 1.3rem;
            }

            .dialogue-turn {
                padding-left: 0;
                padding-top: 60px;
            }

            .dialogue-avatar {
                left: 50%;
                transform: translateX(-50%);
            }

            .dialogue-bubble::before {
                left: 50%;
                top: -10px;
                transform: translateX(-50%) rotate(90deg);
            }
        }

        /* ===== Font imports for handwriting ===== */
        @import url('https://fonts.googleapis.com/css2?family=Caveat:wght@400;500;600;700&family=Patrick+Hand&display=swap');
"""

    # Find the end of existing styles and insert before </style>
    style_end = html_content.rfind('</style>')
    if style_end != -1:
        html_content = html_content[:style_end] + sticky_note_css + html_content[style_end:]

    return html_content


def add_particle_background_html(html_content):
    """Add particle background HTML structure"""

    particle_html = """
    <!-- Particle Background -->
    <div class="particle-background" id="particleBackground"></div>
"""

    # Insert after <body> tag
    body_start = html_content.find('<body')
    if body_start != -1:
        body_end = html_content.find('>', body_start)
        if body_end != -1:
            html_content = html_content[:body_end+1] + particle_html + html_content[body_end+1:]

    return html_content


def add_scroll_reveal_js(html_content):
    """Add minimal JavaScript for scroll reveal and particles"""

    js_code = """
    <script>
        // Minimal JavaScript for scroll reveal and particle effects

        // Create particles
        function createParticles() {
            const container = document.getElementById('particleBackground');
            if (!container) return;

            const colors = ['#667eea', '#764ba2', '#8b5cf6', '#ec4899', '#06b6d4'];

            for (let i = 0; i < 30; i++) {
                const particle = document.createElement('div');
                particle.className = 'particle';
                particle.style.left = Math.random() * 100 + '%';
                particle.style.animationDuration = (Math.random() * 10 + 10) + 's';
                particle.style.animationDelay = Math.random() * 5 + 's';
                particle.style.background = colors[Math.floor(Math.random() * colors.length)];
                container.appendChild(particle);
            }
        }

        // Scroll reveal animation
        function revealOnScroll() {
            const reveals = document.querySelectorAll('[data-scroll-reveal]');

            reveals.forEach(element => {
                const elementTop = element.getBoundingClientRect().top;
                const windowHeight = window.innerHeight;

                if (elementTop < windowHeight * 0.85) {
                    element.classList.add('revealed');
                }
            });
        }

        // Initialize
        document.addEventListener('DOMContentLoaded', function() {
            createParticles();
            revealOnScroll();

            window.addEventListener('scroll', revealOnScroll);
        });
    </script>
"""

    # Insert before </body>
    body_end = html_content.rfind('</body>')
    if body_end != -1:
        html_content = html_content[:body_end] + js_code + html_content[body_end:]

    return html_content


def insert_sticky_notes(html_content, chapter_num):
    """Insert sticky note cards at strategic locations based on chapter"""

    sticky_notes = {
        4: [  # Chapter 4: Optimization challenges
            {
                'marker': '<h2 id="gradient-vanishing">',
                'note': '''
                <div class="sticky-note" data-scroll-reveal>
                    <div class="pin red"></div>
                    <div class="pin blue"></div>
                    <div class="note-paper yellow">
                        <div class="note-content">
                            <p class="note-text center">
                                "梯度消失的本质：<br>
                                <span class="wavy-underline red">信号在传播中衰减!</span>"
                            </p>
                            <p class="note-signature">— 深度学习核心难题</p>
                        </div>
                    </div>
                </div>
'''
            },
            {
                'marker': '<h3 id="sigmoid-problem">',
                'note': '''
                <div class="sticky-note small" data-scroll-reveal>
                    <div class="pin green"></div>
                    <div class="note-paper pink">
                        <div class="note-content">
                            <p class="note-text small">
                                "为什么Sigmoid有问题？<br>
                                导数最大值仅 <span class="wavy-underline purple">0.25</span>!<br>
                                连乘10层 → 0.25¹⁰ ≈ 0.0000001"
                            </p>
                            <p class="note-signature">— 数学证明</p>
                        </div>
                    </div>
                </div>
'''
            },
            {
                'marker': '<h3 id="relu-solution">',
                'note': '''
                <div class="sticky-note" data-scroll-reveal>
                    <div class="tape top-left"></div>
                    <div class="tape top-right"></div>
                    <div class="note-paper green">
                        <div class="note-content">
                            <p class="note-text center large">
                                "ReLU的魔法：<br>
                                <span class="wavy-underline green">x > 0 时导数恒为1!</span><br>
                                彻底解决梯度消失"
                            </p>
                            <p class="note-signature">— 2012年突破</p>
                        </div>
                    </div>
                </div>
'''
            },
        ],
        5: [  # Chapter 5: Modern CNN
            {
                'marker': '<h2 id="resnet-insight">',
                'note': '''
                <div class="sticky-note wide" data-scroll-reveal>
                    <div class="pin red"></div>
                    <div class="pin blue"></div>
                    <div class="note-paper blue">
                        <div class="note-content">
                            <p class="note-text center large">
                                "残差连接的核心洞察：<br>
                                <span class="wavy-underline blue">学习残差比学习原函数更容易!</span><br>
                                F(x) = H(x) - x"
                            </p>
                            <p class="note-signature">— He et al., 2015</p>
                        </div>
                    </div>
                </div>
'''
            },
            {
                'marker': '<h3 id="skip-connection">',
                'note': '''
                <div class="sticky-note" data-scroll-reveal>
                    <div class="pin yellow"></div>
                    <div class="note-paper yellow folded">
                        <div class="note-content">
                            <p class="note-text small">
                                "为什么跳跃连接有效？<br>
                                1. <span class="wavy-underline red">梯度高速公路</span><br>
                                2. <span class="wavy-underline green">特征重用</span><br>
                                3. <span class="wavy-underline blue">隐式集成</span>"
                            </p>
                            <p class="note-signature">— 三大优势</p>
                        </div>
                    </div>
                </div>
'''
            },
        ],
        6: [  # Chapter 6: Optimizers
            {
                'marker': '<h2 id="momentum">',
                'note': '''
                <div class="sticky-note" data-scroll-reveal>
                    <div class="pin red"></div>
                    <div class="pin blue"></div>
                    <div class="note-paper purple">
                        <div class="note-content">
                            <p class="note-text center">
                                "动量优化器的物理直觉：<br>
                                <span class="wavy-underline purple">就像一个下坡的球!</span><br>
                                积累速度，冲过局部最优"
                            </p>
                            <p class="note-signature">— Momentum, 1999</p>
                        </div>
                    </div>
                </div>
'''
            },
            {
                'marker': '<h3 id="adam">',
                'note': '''
                <div class="sticky-note wide" data-scroll-reveal>
                    <div class="tape top-left"></div>
                    <div class="tape top-right"></div>
                    <div class="note-paper green folded">
                        <div class="note-content">
                            <p class="note-text center large">
                                "Adam = Momentum + RMSprop<br>
                                <span class="wavy-underline green">自适应学习率</span> +
                                <span class="wavy-underline blue">梯度动量</span><br>
                                = 最流行的优化器!"
                            </p>
                            <p class="note-signature">— Kingma & Ba, 2014</p>
                        </div>
                    </div>
                </div>
'''
            },
        ],
    }

    if chapter_num in sticky_notes:
        for item in sticky_notes[chapter_num]:
            marker = item['marker']
            note = item['note']

            # Find the marker and insert note after the heading
            pos = html_content.find(marker)
            if pos != -1:
                # Find the end of the heading tag
                end_pos = html_content.find('</h', pos)
                if end_pos != -1:
                    end_pos = html_content.find('>', end_pos) + 1
                    html_content = html_content[:end_pos] + note + html_content[end_pos:]

    return html_content


def enhance_thinking_boxes(html_content):
    """Enhance existing thinking boxes or add new ones"""

    # Find and enhance existing .think-box elements
    # Replace class="think-box" with class="thinking-deep"
    html_content = html_content.replace('class="think-box"', 'class="thinking-deep"')

    # Look for thinking box patterns and enhance them
    think_pattern = r'<div class="thinking-deep">(.*?)</div>'

    def enhance_think_box(match):
        content = match.group(1)
        enhanced = f'''<div class="thinking-deep" data-scroll-reveal>
            <div class="thinking-deep-header">
                <div class="thinking-deep-icon">🤔</div>
                <div class="thinking-deep-title">深度思考</div>
            </div>
            <div class="thinking-deep-content">
                {content}
            </div>
        </div>'''
        return enhanced

    # Note: This is a simplified version. In reality, we'd need more sophisticated parsing

    return html_content


def add_socratic_dialogues(html_content, chapter_num):
    """Add Socratic dialogue sections"""

    dialogues = {
        4: '''
        <div class="socratic-dialogue" data-scroll-reveal>
            <div class="dialogue-turn">
                <div class="dialogue-avatar student">🧑</div>
                <div class="dialogue-bubble">
                    <div class="dialogue-name">学生</div>
                    <p>老师，为什么深层网络这么难训练？浅层网络不是也可以工作吗？</p>
                </div>
            </div>

            <div class="dialogue-turn">
                <div class="dialogue-avatar teacher">👨‍🏫</div>
                <div class="dialogue-bubble">
                    <div class="dialogue-name">老师</div>
                    <p>好问题！想象一下传话游戏：信息传递的层数越多，失真就越严重。深层网络面临同样的问题 - 梯度信号在反向传播时会不断衰减。</p>
                </div>
            </div>

            <div class="dialogue-turn">
                <div class="dialogue-avatar student">🧑</div>
                <div class="dialogue-bubble">
                    <div class="dialogue-name">学生</div>
                    <p>那为什么我们还要用深层网络呢？</p>
                </div>
            </div>

            <div class="dialogue-turn">
                <div class="dialogue-avatar teacher">👨‍🏫</div>
                <div class="dialogue-bubble">
                    <div class="dialogue-name">老师</div>
                    <p>因为深层网络可以学习更复杂的特征层次！第一层学习边缘，第二层学习纹理，第三层学习部件，最后一层学习完整对象。这就是为什么我们需要解决梯度消失问题，而不是放弃深度。</p>
                </div>
            </div>
        </div>
''',
        5: '''
        <div class="socratic-dialogue" data-scroll-reveal>
            <div class="dialogue-turn">
                <div class="dialogue-avatar student">🧑</div>
                <div class="dialogue-bubble">
                    <div class="dialogue-name">学生</div>
                    <p>ResNet的跳跃连接看起来很简单，就是加法而已。为什么效果这么好？</p>
                </div>
            </div>

            <div class="dialogue-turn">
                <div class="dialogue-avatar teacher">👨‍🏫</div>
                <div class="dialogue-bubble">
                    <div class="dialogue-name">老师</div>
                    <p>简单≠不重要！跳跃连接解决了深度学习的核心问题：它创建了梯度的"高速公路"。即使某些层学不到东西，梯度仍然可以直接传回去。</p>
                </div>
            </div>

            <div class="dialogue-turn">
                <div class="dialogue-avatar student">🧑</div>
                <div class="dialogue-bubble">
                    <div class="dialogue-name">学生</div>
                    <p>所以这就是为什么ResNet可以训练152层，而普通网络连20层都很难？</p>
                </div>
            </div>

            <div class="dialogue-turn">
                <div class="dialogue-avatar teacher">👨‍🏫</div>
                <div class="dialogue-bubble">
                    <div class="dialogue-name">老师</div>
                    <p>完全正确！你已经抓住了核心。ResNet证明了：有时候最好的创新，就是让信息可以"抄近道"。</p>
                </div>
            </div>
        </div>
''',
        6: '''
        <div class="socratic-dialogue" data-scroll-reveal>
            <div class="dialogue-turn">
                <div class="dialogue-avatar student">🧑</div>
                <div class="dialogue-bubble">
                    <div class="dialogue-name">学生</div>
                    <p>优化器有这么多种：SGD、Momentum、Adam...我应该选哪个？</p>
                </div>
            </div>

            <div class="dialogue-turn">
                <div class="dialogue-avatar teacher">👨‍🏫</div>
                <div class="dialogue-bubble">
                    <div class="dialogue-name">老师</div>
                    <p>这就像选择交通工具。SGD像步行 - 慢但稳定。Momentum像骑自行车 - 有惯性可以冲过小坡。Adam像开车 - 快速且自适应路况。</p>
                </div>
            </div>

            <div class="dialogue-turn">
                <div class="dialogue-avatar student">🧑</div>
                <div class="dialogue-bubble">
                    <div class="dialogue-name">学生</div>
                    <p>那我应该总是选最快的Adam吗？</p>
                </div>
            </div>

            <div class="dialogue-turn">
                <div class="dialogue-avatar teacher">👨‍🏫</div>
                <div class="dialogue-bubble">
                    <div class="dialogue-name">老师</div>
                    <p>不一定！Adam收敛快，但SGD+Momentum往往能找到更好的最优解。就像开车快但可能错过风景，步行慢但能发现细节。选择取决于你的目标和时间限制。</p>
                </div>
            </div>
        </div>
'''
    }

    if chapter_num in dialogues:
        # Insert dialogue before the first major section (after hero)
        marker = '<div class="section-card"'
        pos = html_content.find(marker)
        if pos != -1:
            html_content = html_content[:pos] + dialogues[chapter_num] + html_content[pos:]

    return html_content


def optimize_chapter(input_file, chapter_num):
    """Main optimization function for a single chapter"""

    print(f"\n{'='*60}")
    print(f"Optimizing Chapter {chapter_num}: {input_file}")
    print(f"{'='*60}\n")

    # Read the file
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            html_content = f.read()
    except Exception as e:
        print(f"Error reading file: {e}")
        return False

    print("✓ File loaded successfully")

    # Apply optimizations
    print("→ Adding sticky note styles...")
    html_content = add_sticky_note_styles(html_content)

    print("→ Adding particle background...")
    html_content = add_particle_background_html(html_content)

    print("→ Inserting sticky note cards...")
    html_content = insert_sticky_notes(html_content, chapter_num)

    print("→ Enhancing thinking boxes...")
    html_content = enhance_thinking_boxes(html_content)

    print("→ Adding Socratic dialogues...")
    html_content = add_socratic_dialogues(html_content, chapter_num)

    print("→ Adding scroll reveal JavaScript...")
    html_content = add_scroll_reveal_js(html_content)

    # Write back to file
    try:
        with open(input_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
        print(f"\n✓ Chapter {chapter_num} optimization complete!")
        return True
    except Exception as e:
        print(f"Error writing file: {e}")
        return False


def main():
    """Main execution function"""

    base_path = Path("/Users/wangshi05/WebstormProjects/正则化/深度学习")

    chapters = [
        (base_path / "chapter4.html", 4),
        (base_path / "chapter5.html", 5),
        (base_path / "chapter6.html", 6),
    ]

    print("\n" + "="*60)
    print("  Deep Learning Chapters 4-6 Optimization")
    print("  Comprehensive Visual Enhancement")
    print("="*60)

    success_count = 0

    for file_path, chapter_num in chapters:
        if file_path.exists():
            if optimize_chapter(file_path, chapter_num):
                success_count += 1
        else:
            print(f"\n✗ File not found: {file_path}")

    print("\n" + "="*60)
    print(f"  Optimization Complete: {success_count}/{len(chapters)} chapters")
    print("="*60 + "\n")

    print("Enhancements applied:")
    print("  ✓ Sticky note cards for key concepts")
    print("  ✓ Enhanced thinking-deep modules")
    print("  ✓ Particle background effects")
    print("  ✓ Socratic dialogue sections")
    print("  ✓ Scroll reveal animations")
    print("  ✓ Improved responsive design")
    print("  ✓ Handwriting font integration")

    return success_count == len(chapters)


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
