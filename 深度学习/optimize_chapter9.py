#!/usr/bin/env python3
"""
优化第9章（Attention）- 添加便签卡片、粒子效果、滚动动画
"""

import re

# CSS和HTML增强内容
STICKY_NOTE_CSS = '''
        /* ===== 便签卡片效果 ===== */
        .sticky-notes-container {
            display: flex;
            flex-wrap: wrap;
            gap: 2.5rem;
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
            background: linear-gradient(135deg, #fffef9 0%, #fff9e6 25%, #fffef5 50%, #fefcf3 75%, #fffdf7 100%);
            border-radius: 8px;
            padding: 2rem 2.5rem;
            position: relative;
            transform: rotate(-1deg);
            box-shadow: 0 1px 1px rgba(0,0,0,0.08), 0 2px 2px rgba(0,0,0,0.08), 0 4px 4px rgba(0,0,0,0.08),
                        0 8px 8px rgba(0,0,0,0.08), 0 16px 32px rgba(0,0,0,0.15);
            border: 1px solid rgba(0,0,0,0.05);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }

        .sticky-note:hover .note-paper {
            transform: rotate(-1deg) translateY(-8px);
            box-shadow: 0 1px 1px rgba(0,0,0,0.08), 0 2px 2px rgba(0,0,0,0.08), 0 8px 8px rgba(0,0,0,0.10),
                        0 16px 16px rgba(0,0,0,0.10), 0 24px 48px rgba(0,0,0,0.20);
        }

        .note-paper::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: repeating-linear-gradient(0deg, transparent, transparent 28px, rgba(0,0,0,0.02) 28px, rgba(0,0,0,0.02) 29px);
            pointer-events: none;
            border-radius: 8px;
        }

        .note-paper.yellow { background: linear-gradient(135deg, #fef9c3 0%, #fef08a 30%, #fde047 60%, #fef9c3 100%); }
        .note-paper.pink { background: linear-gradient(135deg, #fdf2f8 0%, #fce7f3 30%, #fbcfe8 60%, #fdf2f8 100%); }
        .note-paper.blue { background: linear-gradient(135deg, #eff6ff 0%, #dbeafe 30%, #bfdbfe 60%, #eff6ff 100%); }
        .note-paper.green { background: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 30%, #bbf7d0 60%, #f0fdf4 100%); }
        .note-paper.purple { background: linear-gradient(135deg, #faf5ff 0%, #f3e8ff 30%, #e9d5ff 60%, #faf5ff 100%); }
        .note-paper.orange { background: linear-gradient(135deg, #fff7ed 0%, #ffedd5 30%, #fed7aa 60%, #fff7ed 100%); }

        .pin {
            position: absolute;
            width: 20px;
            height: 20px;
            border-radius: 50%;
            top: -8px;
            z-index: 10;
            box-shadow: 0 2px 4px rgba(0,0,0,0.2), 0 4px 8px rgba(0,0,0,0.15),
                        inset 0 -2px 4px rgba(0,0,0,0.2), inset 0 2px 4px rgba(255,255,255,0.3);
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
            line-height: 1.7;
        }

        .note-signature {
            font-family: 'Caveat', cursive;
            font-size: 1rem;
            color: #64748b;
            text-align: right;
            margin-top: 1.2rem;
            font-style: italic;
        }

        .wavy-underline {
            text-decoration: underline wavy;
            text-decoration-color: #dc2626;
            text-underline-offset: 4px;
            color: #dc2626;
        }

        /* ===== 增强粒子动画 ===== */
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
            0% { transform: translateY(100vh) translateX(0) scale(0); opacity: 0; }
            10% { opacity: 1; }
            90% { opacity: 1; }
            100% { transform: translateY(-100px) translateX(100px) scale(1); opacity: 0; }
        }

        /* ===== 滚动显示动画 ===== */
        .scroll-reveal {
            opacity: 0;
            transform: translateY(30px);
            transition: opacity 0.6s ease, transform 0.6s ease;
        }

        .scroll-reveal.revealed {
            opacity: 1;
            transform: translateY(0);
        }

        /* ===== 响应式优化 ===== */
        @media (max-width: 768px) {
            .sticky-notes-container {
                flex-direction: column;
                align-items: center;
            }
            .sticky-note {
                max-width: 100%;
            }
            .note-title {
                font-size: 1.4rem;
            }
            .note-text {
                font-size: 1.1rem;
            }
        }
'''

FONTS_LINK = '''
    <!-- 手写风格字体 -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Caveat:wght@400;500;600;700&family=Patrick+Hand&display=swap" rel="stylesheet">
'''

PARTICLES_DIV = '''
<!-- 增强粒子背景 -->
<div class="enhanced-particles"></div>

'''

STICKY_NOTES_HTML = '''
    <!-- 便签卡片总结 -->
    <section style="background: var(--bg-dark); padding: 3rem 0;">
        <div class="container">
            <div class="sticky-notes-container scroll-reveal">
                <!-- 便签1：注意力革命 -->
                <div class="sticky-note">
                    <div class="pin red"></div>
                    <div class="pin blue"></div>
                    <div class="note-paper orange" style="transform: rotate(-2deg);">
                        <div class="note-content">
                            <p class="note-title">注意力革命</p>
                            <p class="note-text">
                                RNN: 顺序处理<br>
                                Attention: <span class="wavy-underline">并行关注</span><br>
                                每个词都能"看到"所有词
                            </p>
                            <p class="note-signature">— 范式转换</p>
                        </div>
                    </div>
                </div>

                <!-- 便签2：Q, K, V 哲学 -->
                <div class="sticky-note">
                    <div class="pin red"></div>
                    <div class="pin blue"></div>
                    <div class="note-paper blue" style="transform: rotate(1.5deg);">
                        <div class="note-content">
                            <p class="note-title">Q, K, V 哲学</p>
                            <p class="note-text">
                                Query: 我要找什么？<br>
                                Key: 我提供什么？<br>
                                Value: 我的内容是什么？<br>
                                就像<span class="wavy-underline">数据库查询</span>！
                            </p>
                            <p class="note-signature">— 注意力本质</p>
                        </div>
                    </div>
                </div>

                <!-- 便签3：数学美学 -->
                <div class="sticky-note">
                    <div class="pin red"></div>
                    <div class="pin blue"></div>
                    <div class="note-paper pink" style="transform: rotate(-1deg);">
                        <div class="note-content">
                            <p class="note-title">数学美学</p>
                            <p class="note-text">
                                Attention(Q,K,V) = softmax(QK<sup>T</sup>/√d<sub>k</sub>)V<br>
                                点积 → 相似度<br>
                                softmax → 权重分配
                            </p>
                            <p class="note-signature">— 优雅的公式</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>
'''

JAVASCRIPT_CODE = '''
<script>
// ===== 粒子生成系统 =====
function createEnhancedParticles() {
    const container = document.querySelector('.enhanced-particles');
    if (!container) return;

    const colors = [
        'rgba(251, 146, 60, 0.6)',   // Orange (Attention)
        'rgba(236, 72, 153, 0.6)',   // Pink
        'rgba(59, 130, 246, 0.6)',   // Blue
        'rgba(139, 92, 246, 0.6)',   // Purple
        'rgba(34, 197, 94, 0.6)'     // Green
    ];

    for (let i = 0; i < 40; i++) {
        const particle = document.createElement('div');
        particle.className = 'particle';
        particle.style.left = Math.random() * 100 + '%';
        particle.style.background = colors[Math.floor(Math.random() * colors.length)];
        particle.style.animationDelay = Math.random() * 15 + 's';
        particle.style.animationDuration = (15 + Math.random() * 15) + 's';
        container.appendChild(particle);
    }

    console.log('✨ Attention粒子系统已启动');
}

// ===== 滚动显示动画 =====
function initScrollReveal() {
    const reveals = document.querySelectorAll('.scroll-reveal');

    function revealOnScroll() {
        reveals.forEach(element => {
            const elementTop = element.getBoundingClientRect().top;
            const elementVisible = 150;

            if (elementTop < window.innerHeight - elementVisible) {
                element.classList.add('revealed');
            }
        });
    }

    revealOnScroll();

    let scrollTimeout;
    window.addEventListener('scroll', function() {
        if (scrollTimeout) {
            window.cancelAnimationFrame(scrollTimeout);
        }
        scrollTimeout = window.requestAnimationFrame(revealOnScroll);
    }, { passive: true });

    console.log('👀 滚动显示动画已初始化');
}

// ===== 便签卡片交互效果 =====
function initStickyNoteInteractions() {
    const stickyNotes = document.querySelectorAll('.sticky-note');

    stickyNotes.forEach((note, index) => {
        note.style.animationDelay = (index * 0.1) + 's';

        note.addEventListener('mouseenter', function() {
            this.style.zIndex = '10';
        });

        note.addEventListener('mouseleave', function() {
            this.style.zIndex = '1';
        });
    });

    console.log('📝 便签卡片交互已启动');
}

// ===== 主初始化函数 =====
document.addEventListener('DOMContentLoaded', function() {
    setTimeout(function() {
        createEnhancedParticles();
        initScrollReveal();
        initStickyNoteInteractions();

        console.log('🎨 Attention章节所有增强效果已加载完成！');
    }, 100);
});
</script>
'''

def optimize_chapter9():
    """优化第9章"""
    file_path = '/Users/wangshi05/WebstormProjects/正则化/深度学习/chapter9.html'

    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. 在 </style> 前添加 CSS
    content = content.replace('    </style>', STICKY_NOTE_CSS + '\n    </style>')

    # 2. 在 </head> 前添加字体链接
    if 'fonts.googleapis.com' not in content:
        content = content.replace('</head>', FONTS_LINK + '\n</head>')

    # 3. 在 <body> 后添加粒子容器
    if 'enhanced-particles' not in content:
        content = re.sub(
            r'(<body>\s*)',
            r'\1\n' + PARTICLES_DIV,
            content
        )

    # 4. 在章节标题后添加便签卡片 (查找第一个 </section> 后的位置)
    if 'sticky-notes-container' not in content:
        # 在章节英雄区之后添加
        content = re.sub(
            r'(</section>\s*\n\s*<div class="container">)',
            STICKY_NOTES_HTML + r'\n\1',
            content,
            count=1
        )

    # 5. 在 </body> 前添加JavaScript
    if 'createEnhancedParticles' not in content:
        content = content.replace('</body>', JAVASCRIPT_CODE + '\n</body>')

    # 写回文件
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"✓ 第9章优化完成！")
    print("  ✓ 便签卡片总结")
    print("  ✓ 粒子动画背景")
    print("  ✓ 滚动显示动画")
    print("  ✓ 手写字体支持")

if __name__ == '__main__':
    optimize_chapter9()
