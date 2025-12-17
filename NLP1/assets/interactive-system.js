/**
 * Interactive System
 * For NLP Tutorial Project
 * Version: 2.0
 *
 * Features:
 * - Navigation with auto-hide
 * - Progress bar
 * - Sidebar table of contents
 * - Theme toggle (dark/light)
 * - Quick navigation modal (Ctrl+K)
 * - Keyboard navigation (arrow keys)
 * - Smooth scrolling
 * - Lazy loading
 * - Tooltips
 */

class InteractiveSystem {
    constructor(options = {}) {
        this.options = {
            navSelector: '.nav-header',
            progressSelector: '.progress-bar-fill',
            sidebarSelector: '.sidebar',
            themeToggleSelector: '#themeToggle',
            sidebarToggleSelector: '#sidebarToggle',
            tocLinksSelector: '.toc-link',
            sectionsSelector: '.section',
            ...options
        };

        this.lastScrollTop = 0;
        this.ticking = false;

        this.init();
    }

    init() {
        this.setupNavigation();
        this.setupProgressBar();
        this.setupSidebar();
        this.setupThemeToggle();
        this.setupQuickNav();
        this.setupKeyboardNav();
        this.setupLazyLoading();
        this.setupTooltips();
        this.setupScrollEffects();
    }

    /**
     * 设置导航栏
     */
    setupNavigation() {
        const nav = document.querySelector(this.options.navSelector);
        if (!nav) return;

        let lastScrollTop = 0;

        window.addEventListener('scroll', () => {
            if (!this.ticking) {
                window.requestAnimationFrame(() => {
                    const scrollTop = window.pageYOffset || document.documentElement.scrollTop;

                    // 自动隐藏/显示导航栏
                    if (scrollTop > lastScrollTop && scrollTop > 100) {
                        nav.classList.add('hidden');
                    } else {
                        nav.classList.remove('hidden');
                    }

                    // 滚动时添加阴影
                    if (scrollTop > 50) {
                        nav.classList.add('scrolled');
                    } else {
                        nav.classList.remove('scrolled');
                    }

                    lastScrollTop = scrollTop <= 0 ? 0 : scrollTop;
                    this.ticking = false;
                });

                this.ticking = true;
            }
        }, { passive: true });
    }

    /**
     * 设置进度条
     */
    setupProgressBar() {
        const progressBar = document.querySelector(this.options.progressSelector);
        if (!progressBar) return;

        window.addEventListener('scroll', () => {
            const scrollHeight = document.documentElement.scrollHeight - document.documentElement.clientHeight;
            const scrolled = (window.scrollY / scrollHeight) * 100;
            progressBar.style.width = scrolled + '%';
        }, { passive: true });
    }

    /**
     * 设置侧边栏目录
     */
    setupSidebar() {
        const sidebar = document.querySelector(this.options.sidebarSelector);
        const toggle = document.querySelector(this.options.sidebarToggleSelector);
        const tocLinks = document.querySelectorAll(this.options.tocLinksSelector);

        if (!sidebar) return;

        // 切换侧边栏
        if (toggle) {
            toggle.addEventListener('click', () => {
                sidebar.classList.toggle('visible');
            });
        }

        // 点击链接后关闭侧边栏（移动端）
        tocLinks.forEach(link => {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                const targetId = link.getAttribute('href');
                const targetElement = document.querySelector(targetId);

                if (targetElement) {
                    targetElement.scrollIntoView({ behavior: 'smooth', block: 'start' });
                }

                // 移动端关闭侧边栏
                if (window.innerWidth <= 768) {
                    sidebar.classList.remove('visible');
                }

                // 更新活动状态
                tocLinks.forEach(l => l.classList.remove('active'));
                link.classList.add('active');
            });
        });

        // 滚动时更新目录活动状态
        this.updateTocActive();
        window.addEventListener('scroll', () => this.updateTocActive(), { passive: true });

        // 鼠标悬停显示/隐藏侧边栏（桌面端）
        if (window.innerWidth > 768) {
            let timeout;

            document.addEventListener('mousemove', (e) => {
                const windowWidth = window.innerWidth;

                // 鼠标靠近右边缘时显示
                if (e.clientX > windowWidth - 50) {
                    clearTimeout(timeout);
                    sidebar.classList.add('visible');
                }
                // 鼠标离开侧边栏区域时隐藏
                else if (e.clientX < windowWidth - 300) {
                    timeout = setTimeout(() => {
                        if (!sidebar.matches(':hover')) {
                            sidebar.classList.remove('visible');
                        }
                    }, 300);
                }
            });
        }
    }

    /**
     * 更新目录活动状态
     */
    updateTocActive() {
        const sections = document.querySelectorAll(this.options.sectionsSelector);
        const tocLinks = document.querySelectorAll(this.options.tocLinksSelector);

        let currentSection = '';

        sections.forEach(section => {
            const sectionTop = section.offsetTop;
            const sectionHeight = section.clientHeight;

            if (window.scrollY >= sectionTop - 200) {
                currentSection = section.getAttribute('id');
            }
        });

        tocLinks.forEach(link => {
            link.classList.remove('active');
            if (link.getAttribute('href') === '#' + currentSection) {
                link.classList.add('active');
            }
        });
    }

    /**
     * 设置主题切换
     */
    setupThemeToggle() {
        const toggle = document.querySelector(this.options.themeToggleSelector);
        if (!toggle) return;

        // 从本地存储读取主题
        const savedTheme = localStorage.getItem('theme') || 'dark';
        document.documentElement.setAttribute('data-theme', savedTheme);

        toggle.addEventListener('click', () => {
            const currentTheme = document.documentElement.getAttribute('data-theme');
            const newTheme = currentTheme === 'dark' ? 'light' : 'dark';

            document.documentElement.setAttribute('data-theme', newTheme);
            localStorage.setItem('theme', newTheme);

            // 更新按钮图标
            const icon = toggle.querySelector('i, span');
            if (icon) {
                icon.textContent = newTheme === 'dark' ? '🌙' : '☀️';
            }
        });
    }

    /**
     * 设置快速导航模态框 (Ctrl+K)
     */
    setupQuickNav() {
        const modal = document.getElementById('quickNavModal');
        if (!modal) return;

        const closeModal = () => {
            modal.classList.remove('active');
            document.body.style.overflow = '';
        };

        const openModal = () => {
            modal.classList.add('active');
            document.body.style.overflow = 'hidden';
            const input = modal.querySelector('input');
            if (input) input.focus();
        };

        // Ctrl+K 或 Cmd+K 打开
        document.addEventListener('keydown', (e) => {
            if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
                e.preventDefault();
                openModal();
            }

            // ESC 关闭
            if (e.key === 'Escape') {
                closeModal();
            }
        });

        // 点击背景关闭
        modal.addEventListener('click', (e) => {
            if (e.target === modal) {
                closeModal();
            }
        });

        // 关闭按钮
        const closeBtn = modal.querySelector('.modal-close');
        if (closeBtn) {
            closeBtn.addEventListener('click', closeModal);
        }
    }

    /**
     * 设置键盘导航 (方向键)
     */
    setupKeyboardNav() {
        const sections = Array.from(document.querySelectorAll(this.options.sectionsSelector));
        if (sections.length === 0) return;

        let currentIndex = 0;

        document.addEventListener('keydown', (e) => {
            // 如果焦点在输入框，不处理
            if (document.activeElement.tagName === 'INPUT' ||
                document.activeElement.tagName === 'TEXTAREA') {
                return;
            }

            if (e.key === 'ArrowDown' || e.key === 'ArrowRight') {
                e.preventDefault();
                currentIndex = Math.min(currentIndex + 1, sections.length - 1);
                sections[currentIndex].scrollIntoView({ behavior: 'smooth', block: 'start' });
            } else if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') {
                e.preventDefault();
                currentIndex = Math.max(currentIndex - 1, 0);
                sections[currentIndex].scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    }

    /**
     * 设置懒加载
     */
    setupLazyLoading() {
        const images = document.querySelectorAll('img[data-src]');
        const svgs = document.querySelectorAll('.svg-container[data-lazy]');

        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const element = entry.target;

                    if (element.tagName === 'IMG') {
                        element.src = element.dataset.src;
                        element.removeAttribute('data-src');
                    } else {
                        element.classList.add('loaded');
                        element.removeAttribute('data-lazy');
                    }

                    observer.unobserve(element);
                }
            });
        }, {
            rootMargin: '50px'
        });

        images.forEach(img => observer.observe(img));
        svgs.forEach(svg => observer.observe(svg));
    }

    /**
     * 设置工具提示
     */
    setupTooltips() {
        const tooltips = document.querySelectorAll('.tooltip');

        tooltips.forEach(tooltip => {
            const text = tooltip.getAttribute('data-tooltip');
            if (text && !tooltip.querySelector('.tooltip-text')) {
                const tooltipText = document.createElement('span');
                tooltipText.className = 'tooltip-text';
                tooltipText.textContent = text;
                tooltip.appendChild(tooltipText);
            }
        });
    }

    /**
     * 设置滚动效果
     */
    setupScrollEffects() {
        const observerOptions = {
            threshold: 0.1,
            rootMargin: '0px 0px -100px 0px'
        };

        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.style.opacity = '1';
                    entry.target.style.transform = 'translateY(0)';
                }
            });
        }, observerOptions);

        const sections = document.querySelectorAll(this.options.sectionsSelector);
        sections.forEach(section => {
            section.style.opacity = '0';
            section.style.transform = 'translateY(30px)';
            section.style.transition = 'opacity 0.8s ease, transform 0.8s ease';
            observer.observe(section);
        });
    }

    /**
     * 工具方法：节流
     */
    static throttle(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }

    /**
     * 工具方法：防抖
     */
    static debounce(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }
}

// 代码复制功能
class CodeCopyHandler {
    constructor() {
        this.setupCopyButtons();
    }

    setupCopyButtons() {
        const codeBlocks = document.querySelectorAll('.code-block');

        codeBlocks.forEach(block => {
            const button = block.querySelector('.code-copy-btn');
            const code = block.querySelector('pre code, pre');

            if (button && code) {
                button.addEventListener('click', () => {
                    this.copyCode(code.textContent, button);
                });
            }
        });
    }

    async copyCode(text, button) {
        try {
            await navigator.clipboard.writeText(text);
            const originalText = button.textContent;
            button.textContent = '✓ Copied!';
            button.style.background = '#22c55e';

            setTimeout(() => {
                button.textContent = originalText;
                button.style.background = '';
            }, 2000);
        } catch (err) {
            console.error('Failed to copy:', err);
            button.textContent = '✗ Failed';
            button.style.background = '#ef4444';

            setTimeout(() => {
                button.textContent = 'Copy';
                button.style.background = '';
            }, 2000);
        }
    }
}

// 自动初始化
if (typeof window !== 'undefined') {
    window.InteractiveSystem = InteractiveSystem;
    window.CodeCopyHandler = CodeCopyHandler;

    window.addEventListener('DOMContentLoaded', () => {
        // 默认自动初始化
        new InteractiveSystem();
        new CodeCopyHandler();
    });
}
