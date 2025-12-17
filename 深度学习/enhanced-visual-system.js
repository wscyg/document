/**
 * 深度学习教程 - 增强交互系统
 * 功能：滚动动画、思考模块交互、便签卡片动画
 */

(function() {
    'use strict';

    // ===== 滚动动画观察器 =====
    const initScrollReveal = () => {
        const observerOptions = {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        };

        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('revealed');
                    // 给便签卡片添加随机倾斜角度
                    if (entry.target.classList.contains('sticky-note')) {
                        const paper = entry.target.querySelector('.note-paper');
                        if (paper) {
                            const randomRotate = (Math.random() - 0.5) * 4; // -2deg到2deg
                            paper.style.setProperty('--rotate', `${randomRotate}deg`);
                        }
                    }
                }
            });
        }, observerOptions);

        // 观察所有需要动画的元素
        document.querySelectorAll('.section-card, .sticky-note, .thinking-deep, .socratic-dialogue').forEach(el => {
            el.classList.add('scroll-reveal');
            observer.observe(el);
        });
    };

    // ===== 思考问题交互 =====
    const initThinkingQuestions = () => {
        document.querySelectorAll('.thinking-question').forEach(question => {
            question.addEventListener('click', function() {
                this.classList.toggle('expanded');

                // 为答案添加淡入动画
                const answer = this.nextElementSibling;
                if (answer && answer.classList.contains('thinking-answer')) {
                    if (this.classList.contains('expanded')) {
                        answer.style.display = 'block';
                        // 强制重排以触发过渡
                        void answer.offsetWidth;
                    }
                }
            });

            // 键盘无障碍支持
            question.setAttribute('role', 'button');
            question.setAttribute('tabindex', '0');
            question.setAttribute('aria-expanded', 'false');

            question.addEventListener('keydown', function(e) {
                if (e.key === 'Enter' || e.key === ' ') {
                    e.preventDefault();
                    this.click();
                    const isExpanded = this.classList.contains('expanded');
                    this.setAttribute('aria-expanded', isExpanded ? 'true' : 'false');
                }
            });
        });
    };

    // ===== 便签卡片hover效果增强 =====
    const initStickyNoteEffects = () => {
        document.querySelectorAll('.sticky-note').forEach(note => {
            const paper = note.querySelector('.note-paper');
            if (!paper) return;

            note.addEventListener('mouseenter', function() {
                // 鼠标悬停时轻微放大
                paper.style.transform = 'rotate(0deg) scale(1.02) translateY(-4px)';
            });

            note.addEventListener('mouseleave', function() {
                // 恢复原始倾斜角度
                const rotate = paper.style.getPropertyValue('--rotate') || '-1deg';
                paper.style.transform = `rotate(${rotate}) scale(1)`;
            });
        });
    };

    // ===== SVG节点交互动画 =====
    const initSVGInteractions = () => {
        // 如果页面有GSAP，使用GSAP动画
        if (typeof gsap !== 'undefined') {
            document.querySelectorAll('.ml-node').forEach(node => {
                node.addEventListener('mouseenter', function() {
                    gsap.to(this, {
                        scale: 1.15,
                        duration: 0.3,
                        ease: 'power2.out'
                    });
                });

                node.addEventListener('mouseleave', function() {
                    gsap.to(this, {
                        scale: 1,
                        duration: 0.3,
                        ease: 'power2.out'
                    });
                });
            });
        } else {
            // 否则使用CSS过渡
            document.querySelectorAll('.ml-node').forEach(node => {
                node.style.transition = 'transform 0.3s ease';

                node.addEventListener('mouseenter', function() {
                    this.style.transform = 'scale(1.15)';
                });

                node.addEventListener('mouseleave', function() {
                    this.style.transform = 'scale(1)';
                });
            });
        }
    };

    // ===== 代码块复制功能 =====
    const initCodeCopy = () => {
        document.querySelectorAll('pre code').forEach(codeBlock => {
            const pre = codeBlock.parentElement;

            // 创建复制按钮
            const copyButton = document.createElement('button');
            copyButton.className = 'copy-code-btn';
            copyButton.textContent = '复制';
            copyButton.style.cssText = `
                position: absolute;
                top: 0.5rem;
                right: 0.5rem;
                padding: 0.25rem 0.75rem;
                background: rgba(139, 92, 246, 0.8);
                color: white;
                border: none;
                border-radius: 4px;
                cursor: pointer;
                font-size: 0.75rem;
                opacity: 0;
                transition: opacity 0.3s ease, background 0.3s ease;
                z-index: 10;
            `;

            pre.style.position = 'relative';
            pre.appendChild(copyButton);

            // 显示/隐藏复制按钮
            pre.addEventListener('mouseenter', () => {
                copyButton.style.opacity = '1';
            });

            pre.addEventListener('mouseleave', () => {
                copyButton.style.opacity = '0';
            });

            // 复制功能
            copyButton.addEventListener('click', async () => {
                const code = codeBlock.textContent;
                try {
                    await navigator.clipboard.writeText(code);
                    copyButton.textContent = '已复制!';
                    copyButton.style.background = 'rgba(34, 197, 94, 0.8)';

                    setTimeout(() => {
                        copyButton.textContent = '复制';
                        copyButton.style.background = 'rgba(139, 92, 246, 0.8)';
                    }, 2000);
                } catch (err) {
                    console.error('复制失败:', err);
                    copyButton.textContent = '复制失败';
                }
            });
        });
    };

    // ===== 平滑滚动 =====
    const initSmoothScroll = () => {
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function(e) {
                const href = this.getAttribute('href');
                if (href === '#') return;

                const target = document.querySelector(href);
                if (target) {
                    e.preventDefault();
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            });
        });
    };

    // ===== 性能优化：延迟加载SVG动画 =====
    const initLazySVGAnimations = () => {
        const svgs = document.querySelectorAll('.ml-svg');
        const svgObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const svg = entry.target;
                    svg.querySelectorAll('.ml-flow').forEach(flow => {
                        // 重启动画
                        flow.style.animation = 'none';
                        void flow.offsetWidth; // 触发重排
                        flow.style.animation = '';
                    });
                    svgObserver.unobserve(svg);
                }
            });
        }, { threshold: 0.1 });

        svgs.forEach(svg => svgObserver.observe(svg));
    };

    // ===== 便签卡片淡入效果（根据位置）=====
    const initStickyNoteStagger = () => {
        const stickyNotes = document.querySelectorAll('.sticky-note');
        stickyNotes.forEach((note, index) => {
            note.style.animationDelay = `${index * 0.1}s`;
        });
    };

    // ===== 初始化所有功能 =====
    const init = () => {
        // DOM加载完成后执行
        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', () => {
                setTimeout(() => {
                    initScrollReveal();
                    initThinkingQuestions();
                    initStickyNoteEffects();
                    initSVGInteractions();
                    initCodeCopy();
                    initSmoothScroll();
                    initLazySVGAnimations();
                    initStickyNoteStagger();
                }, 100);
            });
        } else {
            setTimeout(() => {
                initScrollReveal();
                initThinkingQuestions();
                initStickyNoteEffects();
                initSVGInteractions();
                initCodeCopy();
                initSmoothScroll();
                initLazySVGAnimations();
                initStickyNoteStagger();
            }, 100);
        }
    };

    // ===== 导出（如果需要）=====
    if (typeof module !== 'undefined' && module.exports) {
        module.exports = { init };
    } else if (typeof window !== 'undefined') {
        window.EnhancedVisualSystem = { init };
    }

    // 自动初始化
    init();
})();
