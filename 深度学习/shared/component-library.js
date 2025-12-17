/**
 * ===================================================================
 * 深度学习教程组件库 v1.0
 * Component Library for Deep Learning Tutorials
 * ===================================================================
 *
 * 设计理念：
 * - 轻量级：最小化依赖，纯原生JavaScript
 * - 渐进式：功能可选，不影响基础阅读
 * - 性能优先：使用Intersection Observer等现代API
 * - 无障碍：完整键盘支持和ARIA标签
 *
 * 使用方法：
 * <script src="shared/component-library.js"></script>
 */

(function(window, document) {
    'use strict';

    // ===================================================================
    // 1. 便签卡片生成器 - Sticky Note Generator
    // ===================================================================

    const StickyNote = {
        /**
         * 创建便签卡片
         * @param {Object} options 配置选项
         * @returns {HTMLElement} 便签DOM元素
         */
        create(options = {}) {
            const {
                text = '',
                signature = '',
                color = 'beige',
                rotation = -1,
                pins = ['red', 'blue'],
                size = 'medium',
                tape = false,
                folded = false,
                wavy = null
            } = options;

            // 创建容器
            const container = document.createElement('div');
            container.className = 'sticky-note';

            // 添加图钉
            pins.forEach(pinColor => {
                const pin = document.createElement('div');
                pin.className = `pin ${pinColor}`;
                container.appendChild(pin);
            });

            // 添加胶带
            if (tape) {
                const positions = Array.isArray(tape) ? tape : ['top-left', 'top-right'];
                positions.forEach(pos => {
                    const tapeEl = document.createElement('div');
                    tapeEl.className = `tape ${pos}`;
                    container.appendChild(tapeEl);
                });
            }

            // 创建便签纸
            const paper = document.createElement('div');
            paper.className = `note-paper ${color}`;
            if (folded) paper.classList.add('folded');
            paper.style.transform = `rotate(${rotation}deg)`;

            // 创建内容
            const content = document.createElement('div');
            content.className = 'note-content';

            const noteText = document.createElement('p');
            noteText.className = `note-text ${size}`;

            // 处理波浪下划线
            if (wavy) {
                const parts = text.split(wavy.text);
                noteText.innerHTML = parts[0] +
                    `<span class="wavy-underline ${wavy.color || ''}">${wavy.text}</span>` +
                    (parts[1] || '');
            } else {
                noteText.innerHTML = text;
            }

            content.appendChild(noteText);

            // 添加署名
            if (signature) {
                const sig = document.createElement('p');
                sig.className = 'note-signature';
                sig.textContent = signature;
                content.appendChild(sig);
            }

            paper.appendChild(content);
            container.appendChild(paper);

            return container;
        },

        /**
         * 从DOM元素批量初始化便签
         */
        initFromDOM() {
            document.querySelectorAll('[data-sticky-note]').forEach(el => {
                try {
                    const options = JSON.parse(el.dataset.stickyNote || '{}');
                    const note = this.create(options);
                    el.replaceWith(note);
                } catch (error) {
                    console.error('Failed to initialize sticky note:', error);
                }
            });
        }
    };

    // ===================================================================
    // 2. 引导思考对话框 - Guided Thinking Dialog
    // ===================================================================

    const ThinkingDialog = {
        /**
         * 创建思考对话框
         * @param {Object} options 配置选项
         */
        create(options = {}) {
            const {
                question = '',
                hint = '',
                answer = '',
                type = 'thinking'
            } = options;

            const dialog = document.createElement('div');
            dialog.className = type === 'thinking' ? 'thinking-box' : 'guiding-question';

            if (type === 'thinking') {
                const title = document.createElement('div');
                title.className = 'thinking-box-title';
                title.textContent = '🤔 思考时刻';
                dialog.appendChild(title);

                const content = document.createElement('div');
                content.className = 'thinking-box-content';
                content.innerHTML = question;
                dialog.appendChild(content);

                // 添加交互：点击显示提示
                if (hint || answer) {
                    const hintBtn = document.createElement('button');
                    hintBtn.className = 'code-action-btn mt-md';
                    hintBtn.textContent = '💡 查看提示';
                    hintBtn.style.cssText = 'margin-top: 1rem; display: block;';

                    hintBtn.addEventListener('click', () => {
                        const hintDiv = document.createElement('div');
                        hintDiv.className = 'info-card tip mt-md animate-fade-in';
                        hintDiv.innerHTML = `<div class="card-content">${hint || answer}</div>`;
                        hintBtn.replaceWith(hintDiv);
                    });

                    dialog.appendChild(hintBtn);
                }
            } else {
                dialog.innerHTML = question;
            }

            return dialog;
        },

        /**
         * 创建苏格拉底对话
         * @param {Array} turns 对话回合数组
         */
        createSocraticDialogue(turns = []) {
            const dialogue = document.createElement('div');
            dialogue.className = 'socratic-dialogue';

            turns.forEach((turn, index) => {
                const turnEl = document.createElement('div');
                turnEl.className = `dialogue-turn ${turn.type}`;

                const label = document.createElement('div');
                label.className = 'dialogue-label';
                label.textContent = turn.type === 'question' ? '问：' : '答：';

                const content = document.createElement('div');
                content.className = 'dialogue-content';
                content.innerHTML = turn.text;

                turnEl.appendChild(label);
                turnEl.appendChild(content);

                // 添加延迟动画
                turnEl.style.opacity = '0';
                setTimeout(() => {
                    turnEl.classList.add('animate-fade-in');
                    turnEl.style.opacity = '1';
                }, index * 200);

                dialogue.appendChild(turnEl);
            });

            return dialogue;
        }
    };

    // ===================================================================
    // 3. 滚动动画控制器 - Scroll Animation Controller
    // ===================================================================

    const ScrollAnimations = {
        observer: null,

        /**
         * 初始化滚动动画
         */
        init() {
            if ('IntersectionObserver' in window) {
                this.observer = new IntersectionObserver(
                    (entries) => {
                        entries.forEach(entry => {
                            if (entry.isIntersecting) {
                                entry.target.classList.add('revealed');
                                // 单次动画后取消观察
                                this.observer.unobserve(entry.target);
                            }
                        });
                    },
                    {
                        threshold: 0.1,
                        rootMargin: '0px 0px -50px 0px'
                    }
                );

                // 观察所有标记的元素
                document.querySelectorAll('.scroll-reveal').forEach(el => {
                    this.observer.observe(el);
                });
            } else {
                // 降级方案：直接显示所有元素
                document.querySelectorAll('.scroll-reveal').forEach(el => {
                    el.classList.add('revealed');
                });
            }
        },

        /**
         * 为元素添加滚动动画
         * @param {string} selector CSS选择器
         */
        addAnimation(selector) {
            document.querySelectorAll(selector).forEach(el => {
                el.classList.add('scroll-reveal');
                if (this.observer) {
                    this.observer.observe(el);
                }
            });
        }
    };

    // ===================================================================
    // 4. 代码高亮增强 - Code Highlighting Enhancement
    // ===================================================================

    const CodeEnhancer = {
        /**
         * 增强所有代码块
         */
        enhanceAll() {
            document.querySelectorAll('pre code').forEach(block => {
                this.enhance(block);
            });
        },

        /**
         * 增强单个代码块
         * @param {HTMLElement} codeBlock 代码块元素
         */
        enhance(codeBlock) {
            const pre = codeBlock.parentElement;
            if (!pre || pre.classList.contains('code-enhanced')) return;

            // 创建容器
            const container = document.createElement('div');
            container.className = 'code-container';

            // 创建头部
            const header = document.createElement('div');
            header.className = 'code-header';

            // 语言标签
            const language = this.detectLanguage(codeBlock);
            const title = document.createElement('div');
            title.className = 'code-title';
            title.innerHTML = `
                <span class="code-language">${language}</span>
                <span>${this.getFileName(codeBlock) || 'Code'}</span>
            `;

            // 操作按钮
            const actions = document.createElement('div');
            actions.className = 'code-actions';

            // 复制按钮
            const copyBtn = document.createElement('button');
            copyBtn.className = 'code-action-btn';
            copyBtn.innerHTML = '📋 复制';
            copyBtn.setAttribute('aria-label', '复制代码');
            copyBtn.addEventListener('click', () => this.copyCode(codeBlock, copyBtn));

            actions.appendChild(copyBtn);
            header.appendChild(title);
            header.appendChild(actions);

            // 包装代码块
            const wrapper = document.createElement('div');
            wrapper.className = 'code-block';
            wrapper.appendChild(pre.cloneNode(true));

            container.appendChild(header);
            container.appendChild(wrapper);

            pre.replaceWith(container);
            pre.classList.add('code-enhanced');
        },

        /**
         * 检测代码语言
         */
        detectLanguage(codeBlock) {
            const classes = codeBlock.className;
            const match = classes.match(/language-(\w+)/);
            return match ? match[1].toUpperCase() : 'CODE';
        },

        /**
         * 获取文件名
         */
        getFileName(codeBlock) {
            return codeBlock.dataset.filename || '';
        },

        /**
         * 复制代码
         */
        async copyCode(codeBlock, button) {
            const code = codeBlock.textContent;

            try {
                await navigator.clipboard.writeText(code);
                const originalText = button.innerHTML;
                button.innerHTML = '✅ 已复制';
                button.style.color = 'var(--accent-green)';

                setTimeout(() => {
                    button.innerHTML = originalText;
                    button.style.color = '';
                }, 2000);
            } catch (err) {
                console.error('Failed to copy code:', err);
                button.innerHTML = '❌ 失败';
                setTimeout(() => {
                    button.innerHTML = '📋 复制';
                }, 2000);
            }
        }
    };

    // ===================================================================
    // 5. 难度级别切换 - Difficulty Level Switcher
    // ===================================================================

    const DifficultyManager = {
        currentLevel: 'intermediate',

        /**
         * 初始化难度管理器
         */
        init() {
            // 从localStorage读取设置
            const saved = localStorage.getItem('difficulty-level');
            if (saved) {
                this.setLevel(saved);
            }

            // 监听切换按钮
            document.querySelectorAll('[data-difficulty-level]').forEach(btn => {
                btn.addEventListener('click', (e) => {
                    const level = e.target.dataset.difficultyLevel;
                    this.setLevel(level);
                });
            });
        },

        /**
         * 设置难度级别
         * @param {string} level 难度级别
         */
        setLevel(level) {
            this.currentLevel = level;
            document.body.dataset.difficulty = level;
            localStorage.setItem('difficulty-level', level);

            // 更新按钮状态
            document.querySelectorAll('[data-difficulty-level]').forEach(btn => {
                btn.classList.toggle('active', btn.dataset.difficultyLevel === level);
            });

            // 触发自定义事件
            window.dispatchEvent(new CustomEvent('difficultyChanged', { detail: { level } }));
        },

        /**
         * 获取当前级别
         */
        getLevel() {
            return this.currentLevel;
        }
    };

    // ===================================================================
    // 6. 阅读进度追踪 - Reading Progress Tracker
    // ===================================================================

    const ProgressTracker = {
        /**
         * 初始化进度追踪
         */
        init() {
            const progressBar = document.querySelector('.progress-bar');
            if (!progressBar) return;

            let ticking = false;

            const updateProgress = () => {
                const scrollHeight = document.documentElement.scrollHeight - window.innerHeight;
                const scrolled = window.scrollY;
                const progress = (scrolled / scrollHeight) * 100;

                progressBar.style.width = `${Math.min(progress, 100)}%`;
                ticking = false;
            };

            window.addEventListener('scroll', () => {
                if (!ticking) {
                    requestAnimationFrame(updateProgress);
                    ticking = true;
                }
            });

            // 初始更新
            updateProgress();
        }
    };

    // ===================================================================
    // 7. 键盘导航增强 - Keyboard Navigation Enhancement
    // ===================================================================

    const KeyboardNav = {
        /**
         * 初始化键盘导航
         */
        init() {
            document.addEventListener('keydown', (e) => {
                // Alt + N: 下一节
                if (e.altKey && e.key === 'n') {
                    e.preventDefault();
                    this.navigateToNext();
                }

                // Alt + P: 上一节
                if (e.altKey && e.key === 'p') {
                    e.preventDefault();
                    this.navigateToPrevious();
                }

                // Alt + T: 切换目录
                if (e.altKey && e.key === 't') {
                    e.preventDefault();
                    this.toggleTOC();
                }

                // Esc: 关闭所有弹窗
                if (e.key === 'Escape') {
                    this.closeAllModals();
                }
            });
        },

        navigateToNext() {
            const sections = document.querySelectorAll('section[id]');
            const current = this.getCurrentSection(sections);
            if (current < sections.length - 1) {
                sections[current + 1].scrollIntoView({ behavior: 'smooth' });
            }
        },

        navigateToPrevious() {
            const sections = document.querySelectorAll('section[id]');
            const current = this.getCurrentSection(sections);
            if (current > 0) {
                sections[current - 1].scrollIntoView({ behavior: 'smooth' });
            }
        },

        getCurrentSection(sections) {
            const scrollPos = window.scrollY + 100;
            for (let i = sections.length - 1; i >= 0; i--) {
                if (sections[i].offsetTop <= scrollPos) {
                    return i;
                }
            }
            return 0;
        },

        toggleTOC() {
            const sidebar = document.querySelector('.sidebar');
            const overlay = document.querySelector('.sidebar-overlay');
            if (sidebar && overlay) {
                sidebar.classList.toggle('open');
                overlay.classList.toggle('active');
            }
        },

        closeAllModals() {
            document.querySelectorAll('.sidebar, .sidebar-overlay, .learning-buddy').forEach(el => {
                el.classList.remove('open', 'active');
            });
        }
    };

    // ===================================================================
    // 8. 性能优化工具 - Performance Optimization Utils
    // ===================================================================

    const PerfUtils = {
        /**
         * 防抖函数
         */
        debounce(func, wait) {
            let timeout;
            return function executedFunction(...args) {
                const later = () => {
                    clearTimeout(timeout);
                    func(...args);
                };
                clearTimeout(timeout);
                timeout = setTimeout(later, wait);
            };
        },

        /**
         * 节流函数
         */
        throttle(func, limit) {
            let inThrottle;
            return function(...args) {
                if (!inThrottle) {
                    func.apply(this, args);
                    inThrottle = true;
                    setTimeout(() => inThrottle = false, limit);
                }
            };
        },

        /**
         * 懒加载图片
         */
        lazyLoadImages() {
            if ('IntersectionObserver' in window) {
                const imageObserver = new IntersectionObserver((entries) => {
                    entries.forEach(entry => {
                        if (entry.isIntersecting) {
                            const img = entry.target;
                            img.src = img.dataset.src;
                            img.classList.remove('lazy');
                            imageObserver.unobserve(img);
                        }
                    });
                });

                document.querySelectorAll('img.lazy').forEach(img => {
                    imageObserver.observe(img);
                });
            }
        }
    };

    // ===================================================================
    // 9. 主初始化函数 - Main Initialization
    // ===================================================================

    const ComponentLibrary = {
        version: '1.0.0',

        /**
         * 初始化所有组件
         */
        init(options = {}) {
            const defaults = {
                stickyNotes: true,
                scrollAnimations: true,
                codeEnhancer: true,
                difficultyManager: true,
                progressTracker: true,
                keyboardNav: true,
                lazyLoad: true
            };

            const config = { ...defaults, ...options };

            // DOM加载完成后执行
            if (document.readyState === 'loading') {
                document.addEventListener('DOMContentLoaded', () => this.initComponents(config));
            } else {
                this.initComponents(config);
            }
        },

        /**
         * 初始化各个组件
         */
        initComponents(config) {
            console.log('🚀 Initializing Component Library v' + this.version);

            try {
                if (config.stickyNotes) {
                    StickyNote.initFromDOM();
                }

                if (config.scrollAnimations) {
                    ScrollAnimations.init();
                }

                if (config.codeEnhancer) {
                    CodeEnhancer.enhanceAll();
                }

                if (config.difficultyManager) {
                    DifficultyManager.init();
                }

                if (config.progressTracker) {
                    ProgressTracker.init();
                }

                if (config.keyboardNav) {
                    KeyboardNav.init();
                }

                if (config.lazyLoad) {
                    PerfUtils.lazyLoadImages();
                }

                console.log('✅ Component Library initialized successfully');
            } catch (error) {
                console.error('❌ Component Library initialization failed:', error);
            }
        }
    };

    // ===================================================================
    // 10. 导出到全局 - Export to Global
    // ===================================================================

    window.ComponentLibrary = ComponentLibrary;
    window.StickyNote = StickyNote;
    window.ThinkingDialog = ThinkingDialog;
    window.ScrollAnimations = ScrollAnimations;
    window.CodeEnhancer = CodeEnhancer;
    window.DifficultyManager = DifficultyManager;
    window.ProgressTracker = ProgressTracker;
    window.KeyboardNav = KeyboardNav;
    window.PerfUtils = PerfUtils;

    // 自动初始化（可通过data-no-auto-init禁用）
    if (!document.documentElement.hasAttribute('data-no-auto-init')) {
        ComponentLibrary.init();
    }

})(window, document);
