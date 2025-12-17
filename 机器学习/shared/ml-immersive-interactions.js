/* ================================================================
   机器学习课程 - 沉浸式交互系统 V2.0
   Immersive Interaction System for ML Course
   ================================================================ */

(function() {
    'use strict';

    // ===== 配置参数 =====
    const CONFIG = {
        // 滚动触发动画阈值
        intersectionThreshold: 0.15,
        // 进度条更新频率
        progressThrottle: 16,
        // 章节完成阈值
        sectionCompleteThreshold: 0.8,
        // 本地存储键
        storageKey: 'ml-course-progress',
    };

    // ===== 全局状态 =====
    const state = {
        progress: 0,
        completedSections: new Set(),
        currentSection: null,
        initialized: false,
    };

    // ===== 初始化 =====
    function init() {
        if (state.initialized) return;

        console.log('🚀 Initializing ML Immersive System...');

        // 加载保存的进度
        loadProgress();

        // 初始化各模块
        initProgressBar();
        initScrollAnimations();
        initSideNavigation();
        initStickyNotes();
        initThinkingPrompts();
        initSummaryCards();
        initCodeBlocks();
        initAmbientBackground();

        state.initialized = true;
        console.log('✅ ML Immersive System Initialized');
    }

    // ===== 进度条系统 =====
    function initProgressBar() {
        // 创建进度条元素
        let progressContainer = document.querySelector('.progress-bar-container');
        if (!progressContainer) {
            progressContainer = document.createElement('div');
            progressContainer.className = 'progress-bar-container';
            progressContainer.innerHTML = '<div class="progress-bar"></div>';
            document.body.prepend(progressContainer);
        }

        const progressBar = progressContainer.querySelector('.progress-bar');

        // 监听滚动事件（节流）
        let ticking = false;
        window.addEventListener('scroll', () => {
            if (!ticking) {
                window.requestAnimationFrame(() => {
                    updateProgress(progressBar);
                    ticking = false;
                });
                ticking = true;
            }
        });

        // 初始更新
        updateProgress(progressBar);
    }

    function updateProgress(progressBar) {
        const winScroll = document.documentElement.scrollTop || document.body.scrollTop;
        const height = document.documentElement.scrollHeight - document.documentElement.clientHeight;
        const scrolled = (winScroll / height) * 100;

        state.progress = scrolled;
        progressBar.style.width = scrolled + '%';

        // 保存进度
        saveProgress();
    }

    // ===== 滚动触发动画 =====
    function initScrollAnimations() {
        // 使用 Intersection Observer API
        const observer = new IntersectionObserver(
            (entries) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) {
                        const element = entry.target;

                        // 根据元素类型添加动画
                        if (element.classList.contains('fade-in-trigger')) {
                            element.classList.add('fade-in');
                        } else if (element.classList.contains('slide-up-trigger')) {
                            element.classList.add('slide-up');
                        } else if (element.classList.contains('scale-in-trigger')) {
                            element.classList.add('scale-in');
                        }

                        // 标记为已观察
                        element.classList.add('animated');
                        observer.unobserve(element);
                    }
                });
            },
            {
                threshold: CONFIG.intersectionThreshold,
                rootMargin: '0px 0px -50px 0px',
            }
        );

        // 观察所有需要动画的元素
        const animatedElements = document.querySelectorAll(
            '.fade-in-trigger, .slide-up-trigger, .scale-in-trigger, ' +
            '.summary-card, .thinking-prompt, .sticky-note-container, ' +
            '.timeline-item, .quote-block'
        );

        animatedElements.forEach((el) => {
            if (!el.classList.contains('animated')) {
                observer.observe(el);
            }
        });
    }

    // ===== 侧边导航系统 =====
    function initSideNavigation() {
        // 查找或创建侧边导航
        let sideNav = document.querySelector('.side-nav');
        if (!sideNav) {
            // 自动查找所有章节
            const sections = document.querySelectorAll('section[id], .chapter-section');
            if (sections.length === 0) return;

            sideNav = document.createElement('nav');
            sideNav.className = 'side-nav';
            sideNav.setAttribute('aria-label', '章节导航');

            sections.forEach((section, index) => {
                const dot = document.createElement('button');
                dot.className = 'side-nav-dot';
                dot.setAttribute('data-title', section.getAttribute('data-title') || `章节 ${index + 1}`);
                dot.setAttribute('aria-label', dot.getAttribute('data-title'));
                dot.addEventListener('click', () => {
                    section.scrollIntoView({ behavior: 'smooth', block: 'start' });
                });
                sideNav.appendChild(dot);
            });

            document.body.appendChild(sideNav);
        }

        // 监听滚动更新导航状态
        const sections = document.querySelectorAll('section[id], .chapter-section');
        const dots = sideNav.querySelectorAll('.side-nav-dot');

        window.addEventListener('scroll', () => {
            let currentIndex = 0;
            const scrollPos = window.scrollY + window.innerHeight / 3;

            sections.forEach((section, index) => {
                const sectionTop = section.offsetTop;
                const sectionBottom = sectionTop + section.offsetHeight;

                if (scrollPos >= sectionTop && scrollPos < sectionBottom) {
                    currentIndex = index;
                }

                // 检查章节是否完成
                const sectionScroll = (scrollPos - sectionTop) / section.offsetHeight;
                if (sectionScroll >= CONFIG.sectionCompleteThreshold) {
                    dots[index]?.classList.add('completed');
                    state.completedSections.add(index);
                }
            });

            // 更新活动状态
            dots.forEach((dot, index) => {
                dot.classList.toggle('active', index === currentIndex);
            });

            state.currentSection = currentIndex;
        });
    }

    // ===== 便签交互 =====
    function initStickyNotes() {
        const stickyNotes = document.querySelectorAll('.sticky-note');

        stickyNotes.forEach((note) => {
            // 添加点击放大效果
            note.addEventListener('click', function() {
                this.classList.toggle('expanded');
            });

            // 随机旋转角度
            if (!note.style.transform.includes('rotate')) {
                const randomRotate = (Math.random() - 0.5) * 4; // -2deg ~ 2deg
                note.style.transform = `rotate(${randomRotate}deg)`;
            }
        });
    }

    // ===== 引导思考交互 =====
    function initThinkingPrompts() {
        const prompts = document.querySelectorAll('.thinking-prompt');

        prompts.forEach((prompt) => {
            // 添加展开/折叠功能
            const hints = prompt.querySelector('.thinking-prompt-hints');
            if (hints) {
                hints.style.maxHeight = '0';
                hints.style.overflow = 'hidden';
                hints.style.transition = 'max-height 0.3s ease';

                const toggleBtn = document.createElement('button');
                toggleBtn.className = 'thinking-toggle-btn';
                toggleBtn.textContent = '💡 查看提示';
                toggleBtn.style.cssText = `
                    margin-top: 1rem;
                    padding: 0.5rem 1rem;
                    background: transparent;
                    border: 1px solid var(--accent-primary);
                    color: var(--accent-primary);
                    border-radius: 0.5rem;
                    cursor: pointer;
                    transition: all 0.3s ease;
                `;

                toggleBtn.addEventListener('click', () => {
                    const isExpanded = hints.style.maxHeight !== '0px';
                    hints.style.maxHeight = isExpanded ? '0' : hints.scrollHeight + 'px';
                    toggleBtn.textContent = isExpanded ? '💡 查看提示' : '🔒 隐藏提示';
                });

                toggleBtn.addEventListener('mouseenter', function() {
                    this.style.background = 'var(--accent-primary)';
                    this.style.color = 'white';
                });

                toggleBtn.addEventListener('mouseleave', function() {
                    this.style.background = 'transparent';
                    this.style.color = 'var(--accent-primary)';
                });

                prompt.appendChild(toggleBtn);
            }
        });
    }

    // ===== 卡片式总结交互 =====
    function initSummaryCards() {
        const cards = document.querySelectorAll('.summary-card');

        cards.forEach((card, index) => {
            // 添加延迟动画
            card.style.animationDelay = `${index * 0.1}s`;

            // 添加点击复制功能（如果有标题）
            const title = card.querySelector('.summary-card-title');
            if (title) {
                card.style.cursor = 'pointer';
                card.addEventListener('click', () => {
                    const text = card.textContent.trim();
                    copyToClipboard(text);
                    showToast('已复制卡片内容 📋');
                });
            }
        });
    }

    // ===== 代码块交互 =====
    function initCodeBlocks() {
        const codeBlocks = document.querySelectorAll('.code-block');

        codeBlocks.forEach((block) => {
            // 添加复制按钮
            const copyBtn = block.querySelector('.code-copy-btn');
            if (copyBtn) {
                copyBtn.addEventListener('click', () => {
                    const codeContent = block.querySelector('.code-content, code, pre');
                    if (codeContent) {
                        copyToClipboard(codeContent.textContent);
                        copyBtn.textContent = '✓ 已复制';
                        setTimeout(() => {
                            copyBtn.textContent = '复制';
                        }, 2000);
                    }
                });
            }
        });
    }

    // ===== 氛围背景动画 =====
    function initAmbientBackground() {
        // 如果没有氛围背景，创建一个
        let ambientBg = document.querySelector('.ambient-bg');
        if (!ambientBg) {
            ambientBg = document.createElement('div');
            ambientBg.className = 'ambient-bg';
            ambientBg.innerHTML = `
                <div class="ambient-light ambient-light-1"></div>
                <div class="ambient-light ambient-light-2"></div>
                <div class="ambient-light ambient-light-3"></div>
            `;
            document.body.prepend(ambientBg);
        }

        // 根据滚动位置调整氛围光
        window.addEventListener('scroll', () => {
            const scrollPercent = state.progress;
            const lights = ambientBg.querySelectorAll('.ambient-light');

            lights.forEach((light, index) => {
                const offset = (scrollPercent + index * 30) % 100;
                light.style.transform = `translate(${offset}%, ${offset * 0.5}%)`;
            });
        });
    }

    // ===== 工具函数 =====
    function copyToClipboard(text) {
        if (navigator.clipboard && navigator.clipboard.writeText) {
            navigator.clipboard.writeText(text);
        } else {
            // 降级方案
            const textarea = document.createElement('textarea');
            textarea.value = text;
            textarea.style.position = 'fixed';
            textarea.style.opacity = '0';
            document.body.appendChild(textarea);
            textarea.select();
            document.execCommand('copy');
            document.body.removeChild(textarea);
        }
    }

    function showToast(message, duration = 2000) {
        // 创建 toast 元素
        const toast = document.createElement('div');
        toast.className = 'toast-message';
        toast.textContent = message;
        toast.style.cssText = `
            position: fixed;
            bottom: 2rem;
            left: 50%;
            transform: translateX(-50%) translateY(100px);
            background: var(--bg-secondary);
            color: var(--text-primary);
            padding: 1rem 2rem;
            border-radius: 0.5rem;
            box-shadow: var(--shadow-lg);
            z-index: 10000;
            opacity: 0;
            transition: all 0.3s ease;
        `;

        document.body.appendChild(toast);

        // 显示动画
        setTimeout(() => {
            toast.style.transform = 'translateX(-50%) translateY(0)';
            toast.style.opacity = '1';
        }, 10);

        // 自动隐藏
        setTimeout(() => {
            toast.style.transform = 'translateX(-50%) translateY(100px)';
            toast.style.opacity = '0';
            setTimeout(() => {
                document.body.removeChild(toast);
            }, 300);
        }, duration);
    }

    function saveProgress() {
        const progressData = {
            progress: state.progress,
            completedSections: Array.from(state.completedSections),
            currentSection: state.currentSection,
            timestamp: Date.now(),
        };

        try {
            localStorage.setItem(CONFIG.storageKey, JSON.stringify(progressData));
        } catch (e) {
            console.warn('无法保存进度:', e);
        }
    }

    function loadProgress() {
        try {
            const savedData = localStorage.getItem(CONFIG.storageKey);
            if (savedData) {
                const data = JSON.parse(savedData);
                state.progress = data.progress || 0;
                state.completedSections = new Set(data.completedSections || []);
                state.currentSection = data.currentSection || null;
            }
        } catch (e) {
            console.warn('无法加载进度:', e);
        }
    }

    // ===== 键盘快捷键 =====
    function initKeyboardShortcuts() {
        document.addEventListener('keydown', (e) => {
            // 按 'N' 键跳转到下一章节
            if (e.key === 'n' || e.key === 'N') {
                const sections = document.querySelectorAll('section[id], .chapter-section');
                const currentIndex = state.currentSection || 0;
                const nextSection = sections[currentIndex + 1];
                if (nextSection) {
                    nextSection.scrollIntoView({ behavior: 'smooth' });
                }
            }

            // 按 'P' 键跳转到上一章节
            if (e.key === 'p' || e.key === 'P') {
                const sections = document.querySelectorAll('section[id], .chapter-section');
                const currentIndex = state.currentSection || 0;
                const prevSection = sections[currentIndex - 1];
                if (prevSection) {
                    prevSection.scrollIntoView({ behavior: 'smooth' });
                }
            }

            // 按 'T' 键回到顶部
            if (e.key === 't' || e.key === 'T') {
                window.scrollTo({ top: 0, behavior: 'smooth' });
            }
        });
    }

    // ===== 性能监控 =====
    function monitorPerformance() {
        if ('PerformanceObserver' in window) {
            const observer = new PerformanceObserver((list) => {
                for (const entry of list.getEntries()) {
                    if (entry.duration > 50) {
                        console.warn('⚠️ 长任务检测:', entry.name, entry.duration + 'ms');
                    }
                }
            });

            observer.observe({ entryTypes: ['measure', 'longtask'] });
        }
    }

    // ===== 页面可见性 API =====
    function initVisibilityAPI() {
        document.addEventListener('visibilitychange', () => {
            if (document.hidden) {
                console.log('📴 页面隐藏，暂停动画');
                // 可以在这里暂停动画以节省资源
            } else {
                console.log('👀 页面可见，恢复动画');
            }
        });
    }

    // ===== 自动初始化 =====
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }

    // 初始化键盘快捷键
    initKeyboardShortcuts();

    // 初始化性能监控（开发模式）
    if (window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1') {
        monitorPerformance();
    }

    // 初始化页面可见性 API
    initVisibilityAPI();

    // ===== 导出 API =====
    window.MLImmersive = {
        getProgress: () => state.progress,
        getCompletedSections: () => Array.from(state.completedSections),
        showToast: showToast,
        saveProgress: saveProgress,
        loadProgress: loadProgress,
    };

    console.log('🎨 ML Immersive API 已就绪');
})();
