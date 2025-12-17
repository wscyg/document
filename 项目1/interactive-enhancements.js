/**
 * ============================================================================
 * Interactive Enhancements Library for Educational Content
 * ============================================================================
 * Version: 1.0.0
 * Author: Agent4 交互体验官
 * Description: Comprehensive interactive features for chapter0-4 and quiz.html
 *
 * Features Implemented (26 total):
 *
 * P1 - Must Have (Critical UX):
 * - Code copy functionality (1, 2)
 * - Parameter sliders (7, 8)
 * - Before/After comparison (10)
 * - Theme toggle (16)
 *
 * P2 - Important (Enhanced Learning):
 * - Code line explanations (1)
 * - Chart animations (4, 5)
 * - Progress bars (13)
 * - Toast notifications (18)
 *
 * P3 - Nice to Have (Enhanced Experience):
 * - Learning badges (14)
 * - Font size adjustment (17)
 * - Responsive menu (22)
 * - Full accessibility support (24, 25, 26)
 * ============================================================================
 */

(function() {
    'use strict';

    // ============================================================================
    // CONFIGURATION & STATE
    // ============================================================================

    const CONFIG = {
        TOAST_DURATION: 2000,
        ANIMATION_DURATION: 600,
        DEBOUNCE_DELAY: 150,
        LOCAL_STORAGE_PREFIX: 'edu_interactive_',
        THEME_KEY: 'theme',
        FONT_SIZE_KEY: 'fontSize',
        PROGRESS_KEY: 'chapterProgress',
        BADGES_KEY: 'learningBadges'
    };

    const STATE = {
        theme: 'dark',
        fontSize: 16,
        currentChapter: null,
        chapterProgress: {},
        badges: [],
        activeTooltip: null,
        activeSlider: null
    };

    // ============================================================================
    // UTILITY FUNCTIONS
    // ============================================================================

    /**
     * Debounce function to limit function calls
     */
    function debounce(func, wait) {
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
     * Get data from localStorage with prefix
     */
    function getStoredData(key, defaultValue = null) {
        try {
            const data = localStorage.getItem(CONFIG.LOCAL_STORAGE_PREFIX + key);
            return data ? JSON.parse(data) : defaultValue;
        } catch (e) {
            console.warn('Failed to get stored data:', e);
            return defaultValue;
        }
    }

    /**
     * Set data to localStorage with prefix
     */
    function setStoredData(key, value) {
        try {
            localStorage.setItem(CONFIG.LOCAL_STORAGE_PREFIX + key, JSON.stringify(value));
            return true;
        } catch (e) {
            console.warn('Failed to set stored data:', e);
            return false;
        }
    }

    /**
     * Animate element using CSS classes
     */
    function animate(element, animationClass, duration = CONFIG.ANIMATION_DURATION) {
        return new Promise((resolve) => {
            element.classList.add(animationClass);
            setTimeout(() => {
                element.classList.remove(animationClass);
                resolve();
            }, duration);
        });
    }

    /**
     * Create element with classes and attributes
     */
    function createElement(tag, options = {}) {
        const element = document.createElement(tag);

        if (options.classes) {
            element.className = Array.isArray(options.classes)
                ? options.classes.join(' ')
                : options.classes;
        }

        if (options.attributes) {
            Object.entries(options.attributes).forEach(([key, value]) => {
                element.setAttribute(key, value);
            });
        }

        if (options.html) {
            element.innerHTML = options.html;
        }

        if (options.text) {
            element.textContent = options.text;
        }

        if (options.style) {
            Object.assign(element.style, options.style);
        }

        return element;
    }

    // ============================================================================
    // FEATURE 1-3: CODE BLOCK INTERACTIONS
    // ============================================================================

    /**
     * Feature 1: Code line explanation bubbles
     * Feature 2: Copy code button
     * Feature 3: Code highlight sync
     */
    class CodeBlockEnhancer {
        constructor() {
            this.codeBlocks = [];
            this.explanations = this.loadExplanations();
        }

        /**
         * Load code explanations from data attributes or config
         */
        loadExplanations() {
            return {
                'cmake_minimum_required': {
                    text: '设置CMake最低版本要求',
                    details: '确保构建系统兼容性',
                    warning: '版本过低可能导致某些功能不可用',
                    bestPractice: '使用项目实际需要的最低版本'
                },
                'set(CMAKE_CXX_STANDARD': {
                    text: '设置C++标准版本',
                    details: 'C++14提供了lambda、auto等现代特性',
                    warning: '确保编译器支持所选标准',
                    bestPractice: '使用项目需要的最新稳定标准'
                },
                'include_directories': {
                    text: '添加头文件搜索路径',
                    details: '让编译器知道在哪里查找头文件',
                    warning: '避免添加过多不必要的路径',
                    bestPractice: '使用target_include_directories更好'
                },
                'add_library': {
                    text: '创建库目标',
                    details: 'STATIC表示静态链接库',
                    warning: '注意库的依赖关系',
                    bestPractice: '合理组织库的粒度'
                },
                'target_link_libraries': {
                    text: '链接库依赖',
                    details: '指定目标需要链接的库',
                    warning: '注意链接顺序',
                    bestPractice: '使用PUBLIC/PRIVATE/INTERFACE关键字'
                }
            };
        }

        /**
         * Initialize all code blocks
         */
        init() {
            const codeBlocks = document.querySelectorAll('pre code');
            codeBlocks.forEach((block, index) => {
                this.enhanceCodeBlock(block, index);
            });
            this.addGlobalStyles();
        }

        /**
         * Enhance a single code block
         */
        enhanceCodeBlock(block, index) {
            const pre = block.parentElement;
            const codeId = `code-block-${index}`;
            pre.setAttribute('data-code-id', codeId);

            // Add copy button
            this.addCopyButton(pre, block);

            // Add line numbers and explanation buttons
            this.addLineInteractions(block, codeId);

            // Add hover effects
            this.addHoverEffects(block);
        }

        /**
         * Add copy button to code block
         */
        addCopyButton(pre, codeBlock) {
            const copyBtn = createElement('button', {
                classes: ['code-copy-btn'],
                attributes: {
                    'aria-label': '复制代码',
                    'title': '复制代码'
                },
                html: `
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor">
                        <rect x="9" y="9" width="13" height="13" rx="2" ry="2"></rect>
                        <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"></path>
                    </svg>
                `
            });

            copyBtn.addEventListener('click', async () => {
                await this.copyCode(codeBlock.textContent, copyBtn);
            });

            pre.style.position = 'relative';
            pre.appendChild(copyBtn);
        }

        /**
         * Copy code to clipboard
         */
        async copyCode(text, button) {
            try {
                await navigator.clipboard.writeText(text);

                // Show success state
                button.classList.add('copied');
                button.innerHTML = `
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor">
                        <polyline points="20 6 9 17 4 12"></polyline>
                    </svg>
                `;

                showToast('代码已复制到剪贴板', 'success');

                // Reset button after delay
                setTimeout(() => {
                    button.classList.remove('copied');
                    button.innerHTML = `
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor">
                            <rect x="9" y="9" width="13" height="13" rx="2" ry="2"></rect>
                            <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"></path>
                        </svg>
                    `;
                }, 2000);

                // Update progress
                updateProgress('code_copied', 1);
                checkBadges();

            } catch (err) {
                console.error('Failed to copy code:', err);
                showToast('复制失败，请重试', 'error');
            }
        }

        /**
         * Add line interactions (numbers, explanations)
         */
        addLineInteractions(codeBlock, codeId) {
            const lines = codeBlock.textContent.split('\n');
            const linesContainer = createElement('div', {
                classes: ['code-lines-container']
            });

            lines.forEach((line, lineNum) => {
                const lineWrapper = createElement('div', {
                    classes: ['code-line'],
                    attributes: {
                        'data-line': lineNum + 1
                    }
                });

                // Check if line has explanation
                const explanation = this.findExplanation(line);

                if (explanation) {
                    const helpBtn = createElement('button', {
                        classes: ['code-help-btn'],
                        attributes: {
                            'aria-label': '查看解释',
                            'title': '点击查看详细解释'
                        },
                        text: '?'
                    });

                    helpBtn.addEventListener('click', (e) => {
                        e.stopPropagation();
                        this.showExplanation(helpBtn, explanation, lineNum + 1);
                    });

                    lineWrapper.appendChild(helpBtn);
                }

                const lineContent = createElement('span', {
                    classes: ['code-line-content'],
                    html: this.highlightLine(line)
                });

                lineWrapper.appendChild(lineContent);
                linesContainer.appendChild(lineWrapper);
            });

            // Replace code block content
            codeBlock.innerHTML = '';
            codeBlock.appendChild(linesContainer);
        }

        /**
         * Find explanation for a code line
         */
        findExplanation(line) {
            for (const [key, explanation] of Object.entries(this.explanations)) {
                if (line.includes(key)) {
                    return explanation;
                }
            }
            return null;
        }

        /**
         * Show explanation tooltip
         */
        showExplanation(button, explanation, lineNum) {
            // Close existing tooltip
            if (STATE.activeTooltip) {
                STATE.activeTooltip.remove();
            }

            const tooltip = createElement('div', {
                classes: ['code-explanation-tooltip'],
                html: `
                    <div class="tooltip-header">
                        <strong>第 ${lineNum} 行</strong>
                        <button class="tooltip-close" aria-label="关闭">×</button>
                    </div>
                    <div class="tooltip-content">
                        <div class="tooltip-section">
                            <h5>核心作用</h5>
                            <p>${explanation.text}</p>
                        </div>
                        <div class="tooltip-section">
                            <h5>详细说明</h5>
                            <p>${explanation.details}</p>
                        </div>
                        ${explanation.warning ? `
                            <div class="tooltip-section warning">
                                <h5>注意事项</h5>
                                <p>${explanation.warning}</p>
                            </div>
                        ` : ''}
                        <div class="tooltip-section best-practice">
                            <h5>最佳实践</h5>
                            <p>${explanation.bestPractice}</p>
                        </div>
                    </div>
                `
            });

            // Position tooltip
            document.body.appendChild(tooltip);
            this.positionTooltip(tooltip, button);

            // Close button handler
            tooltip.querySelector('.tooltip-close').addEventListener('click', () => {
                tooltip.remove();
                STATE.activeTooltip = null;
            });

            // Close on outside click
            setTimeout(() => {
                document.addEventListener('click', function closeTooltip(e) {
                    if (!tooltip.contains(e.target) && e.target !== button) {
                        tooltip.remove();
                        STATE.activeTooltip = null;
                        document.removeEventListener('click', closeTooltip);
                    }
                });
            }, 0);

            STATE.activeTooltip = tooltip;
            animate(tooltip, 'fade-in-scale');
        }

        /**
         * Position tooltip near button
         */
        positionTooltip(tooltip, button) {
            const buttonRect = button.getBoundingClientRect();
            const tooltipRect = tooltip.getBoundingClientRect();

            let top = buttonRect.bottom + 10;
            let left = buttonRect.left;

            // Adjust if tooltip goes off-screen
            if (left + tooltipRect.width > window.innerWidth) {
                left = window.innerWidth - tooltipRect.width - 20;
            }

            if (top + tooltipRect.height > window.innerHeight) {
                top = buttonRect.top - tooltipRect.height - 10;
            }

            tooltip.style.top = `${top}px`;
            tooltip.style.left = `${left}px`;
        }

        /**
         * Highlight syntax in line
         */
        highlightLine(line) {
            // Simple syntax highlighting (can be enhanced with a real highlighter)
            return line
                .replace(/\b(class|public|private|protected|virtual|override|const|void|int|return|if|else|for|while|namespace|using|template|typename|static|inline|constexpr|enum)\b/g,
                    '<span class="keyword">$1</span>')
                .replace(/"([^"]*)"/g, '<span class="string">"$1"</span>')
                .replace(/\/\/(.*)/g, '<span class="comment">//$1</span>')
                .replace(/\b(\d+)\b/g, '<span class="number">$1</span>')
                .replace(/\b([A-Z][a-zA-Z0-9_]*)\b/g, '<span class="type">$1</span>');
        }

        /**
         * Add hover effects to code lines
         */
        addHoverEffects(codeBlock) {
            const container = codeBlock.querySelector('.code-lines-container');
            if (!container) return;

            container.addEventListener('mouseover', (e) => {
                const line = e.target.closest('.code-line');
                if (line) {
                    line.classList.add('highlight');
                    const helpBtn = line.querySelector('.code-help-btn');
                    if (helpBtn) {
                        helpBtn.classList.add('active');
                    }
                }
            });

            container.addEventListener('mouseout', (e) => {
                const line = e.target.closest('.code-line');
                if (line) {
                    line.classList.remove('highlight');
                    const helpBtn = line.querySelector('.code-help-btn');
                    if (helpBtn) {
                        helpBtn.classList.remove('active');
                    }
                }
            });
        }

        /**
         * Add global styles for code enhancements
         */
        addGlobalStyles() {
            const styles = `
                .code-copy-btn {
                    position: absolute;
                    top: 1rem;
                    right: 1rem;
                    background: rgba(79, 70, 229, 0.2);
                    border: 1px solid rgba(79, 70, 229, 0.3);
                    border-radius: 8px;
                    padding: 0.5rem;
                    cursor: pointer;
                    color: var(--clr-primary);
                    transition: all 0.3s ease;
                    z-index: 10;
                }

                .code-copy-btn:hover {
                    background: rgba(79, 70, 229, 0.3);
                    transform: scale(1.1);
                }

                .code-copy-btn.copied {
                    background: rgba(34, 197, 94, 0.2);
                    border-color: rgba(34, 197, 94, 0.3);
                    color: var(--clr-success);
                }

                .code-lines-container {
                    display: flex;
                    flex-direction: column;
                    gap: 2px;
                }

                .code-line {
                    position: relative;
                    display: flex;
                    align-items: center;
                    padding: 0.25rem 0;
                    border-radius: 4px;
                    transition: background-color 0.2s ease;
                }

                .code-line.highlight {
                    background: rgba(79, 70, 229, 0.1);
                }

                .code-help-btn {
                    width: 20px;
                    height: 20px;
                    border-radius: 50%;
                    background: rgba(245, 158, 11, 0.2);
                    border: 1px solid rgba(245, 158, 11, 0.3);
                    color: var(--clr-warning);
                    font-size: 12px;
                    font-weight: bold;
                    cursor: pointer;
                    margin-right: 0.5rem;
                    opacity: 0;
                    transition: all 0.3s ease;
                    flex-shrink: 0;
                }

                .code-line:hover .code-help-btn {
                    opacity: 1;
                }

                .code-help-btn.active,
                .code-help-btn:hover {
                    background: rgba(245, 158, 11, 0.3);
                    transform: scale(1.2);
                }

                .code-explanation-tooltip {
                    position: fixed;
                    max-width: 400px;
                    background: var(--clr-surface);
                    border: 2px solid var(--clr-warning);
                    border-radius: var(--radius-lg);
                    padding: 0;
                    z-index: 1000;
                    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.5);
                }

                .tooltip-header {
                    display: flex;
                    justify-content: space-between;
                    align-items: center;
                    padding: 1rem;
                    background: rgba(245, 158, 11, 0.2);
                    border-bottom: 1px solid var(--clr-border);
                }

                .tooltip-close {
                    background: none;
                    border: none;
                    color: var(--txt-main);
                    font-size: 24px;
                    cursor: pointer;
                    padding: 0;
                    width: 30px;
                    height: 30px;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    border-radius: 4px;
                    transition: background 0.2s;
                }

                .tooltip-close:hover {
                    background: rgba(255, 255, 255, 0.1);
                }

                .tooltip-content {
                    padding: 1rem;
                    max-height: 400px;
                    overflow-y: auto;
                }

                .tooltip-section {
                    margin-bottom: 1rem;
                }

                .tooltip-section:last-child {
                    margin-bottom: 0;
                }

                .tooltip-section h5 {
                    color: var(--clr-primary);
                    margin-bottom: 0.5rem;
                    font-size: 0.9rem;
                }

                .tooltip-section p {
                    margin: 0;
                    font-size: 0.9rem;
                    line-height: 1.5;
                }

                .tooltip-section.warning {
                    background: rgba(239, 68, 68, 0.1);
                    padding: 0.75rem;
                    border-radius: 8px;
                }

                .tooltip-section.warning h5 {
                    color: var(--clr-danger);
                }

                .tooltip-section.best-practice {
                    background: rgba(34, 197, 94, 0.1);
                    padding: 0.75rem;
                    border-radius: 8px;
                }

                .tooltip-section.best-practice h5 {
                    color: var(--clr-success);
                }

                @keyframes fade-in-scale {
                    from {
                        opacity: 0;
                        transform: scale(0.9);
                    }
                    to {
                        opacity: 1;
                        transform: scale(1);
                    }
                }

                .fade-in-scale {
                    animation: fade-in-scale 0.3s ease;
                }
            `;

            const styleSheet = createElement('style', { html: styles });
            document.head.appendChild(styleSheet);
        }
    }

    // ============================================================================
    // FEATURE 4-6: SVG CHART INTERACTIONS
    // ============================================================================

    /**
     * Feature 4: Performance comparison bar chart
     * Feature 5: Table row hover effects
     * Feature 6: Line/box plot animations
     */
    class ChartAnimator {
        constructor() {
            this.charts = [];
        }

        init() {
            this.animateBarCharts();
            this.enhanceTables();
            this.animateLineCharts();
            this.addStyles();
        }

        /**
         * Animate bar charts with values
         */
        animateBarCharts() {
            const barCharts = document.querySelectorAll('[data-chart="bar"]');

            barCharts.forEach(chart => {
                const bars = chart.querySelectorAll('.bar, rect[data-value]');

                const observer = new IntersectionObserver((entries) => {
                    entries.forEach(entry => {
                        if (entry.isIntersecting) {
                            this.animateBars(bars);
                            observer.unobserve(entry.target);
                        }
                    });
                }, { threshold: 0.2 });

                observer.observe(chart);
            });
        }

        /**
         * Animate individual bars
         */
        animateBars(bars) {
            bars.forEach((bar, index) => {
                const finalHeight = bar.getAttribute('data-value') || bar.getAttribute('height');
                const finalY = bar.getAttribute('data-y') || bar.getAttribute('y');

                // Start from zero
                if (bar.tagName === 'rect') {
                    bar.setAttribute('height', '0');
                    bar.setAttribute('y', parseFloat(finalY) + parseFloat(finalHeight));
                }

                // Animate to final value
                setTimeout(() => {
                    if (bar.tagName === 'rect') {
                        bar.style.transition = 'all 0.8s ease';
                        bar.setAttribute('height', finalHeight);
                        bar.setAttribute('y', finalY);
                    }

                    // Add value label
                    this.showValueLabel(bar);
                }, index * 100);
            });
        }

        /**
         * Show value label on hover
         */
        showValueLabel(bar) {
            bar.addEventListener('mouseenter', (e) => {
                const value = bar.getAttribute('data-value');
                const label = bar.getAttribute('data-label') || value;

                const tooltip = createElement('div', {
                    classes: ['chart-tooltip'],
                    html: `<strong>${label}</strong>`
                });

                document.body.appendChild(tooltip);

                const rect = bar.getBoundingClientRect();
                tooltip.style.top = `${rect.top - tooltip.offsetHeight - 10}px`;
                tooltip.style.left = `${rect.left + rect.width / 2 - tooltip.offsetWidth / 2}px`;

                bar._tooltip = tooltip;
            });

            bar.addEventListener('mouseleave', () => {
                if (bar._tooltip) {
                    bar._tooltip.remove();
                    delete bar._tooltip;
                }
            });
        }

        /**
         * Enhance table rows with hover effects
         */
        enhanceTables() {
            const tables = document.querySelectorAll('table');

            tables.forEach(table => {
                const rows = table.querySelectorAll('tbody tr');

                rows.forEach(row => {
                    row.addEventListener('mouseenter', () => {
                        row.classList.add('table-row-highlight');

                        // Highlight key data cells
                        const cells = row.querySelectorAll('td');
                        cells.forEach((cell, index) => {
                            if (index > 0) { // Skip first column (label)
                                cell.classList.add('cell-emphasis');
                            }
                        });
                    });

                    row.addEventListener('mouseleave', () => {
                        row.classList.remove('table-row-highlight');
                        row.querySelectorAll('.cell-emphasis').forEach(cell => {
                            cell.classList.remove('cell-emphasis');
                        });
                    });
                });
            });
        }

        /**
         * Animate line charts
         */
        animateLineCharts() {
            const lineCharts = document.querySelectorAll('[data-chart="line"]');

            lineCharts.forEach(chart => {
                const paths = chart.querySelectorAll('path[data-animate]');

                const observer = new IntersectionObserver((entries) => {
                    entries.forEach(entry => {
                        if (entry.isIntersecting) {
                            this.animatePath(paths);
                            observer.unobserve(entry.target);
                        }
                    });
                }, { threshold: 0.2 });

                observer.observe(chart);
            });
        }

        /**
         * Animate SVG path drawing
         */
        animatePath(paths) {
            paths.forEach((path, index) => {
                const length = path.getTotalLength();

                path.style.strokeDasharray = length;
                path.style.strokeDashoffset = length;

                setTimeout(() => {
                    path.style.transition = 'stroke-dashoffset 1.5s ease';
                    path.style.strokeDashoffset = '0';
                }, index * 200);
            });
        }

        /**
         * Add chart-specific styles
         */
        addStyles() {
            const styles = `
                .chart-tooltip {
                    position: fixed;
                    background: var(--clr-surface);
                    border: 2px solid var(--clr-primary);
                    border-radius: 8px;
                    padding: 0.5rem 1rem;
                    font-size: 0.9rem;
                    z-index: 1000;
                    pointer-events: none;
                    white-space: nowrap;
                    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
                }

                table {
                    border-collapse: collapse;
                    width: 100%;
                }

                .table-row-highlight {
                    background: rgba(79, 70, 229, 0.15) !important;
                    transform: scale(1.01);
                    box-shadow: 0 2px 8px rgba(79, 70, 229, 0.2);
                    transition: all 0.3s ease;
                }

                .cell-emphasis {
                    font-weight: bold;
                    color: var(--clr-primary) !important;
                    transition: all 0.3s ease;
                }

                [data-chart] rect,
                [data-chart] circle {
                    transition: all 0.3s ease;
                }

                [data-chart] rect:hover,
                [data-chart] circle:hover {
                    opacity: 0.8;
                    filter: brightness(1.2);
                }
            `;

            const styleSheet = createElement('style', { html: styles });
            document.head.appendChild(styleSheet);
        }
    }

    // ============================================================================
    // FEATURE 7-9: PARAMETER ADJUSTMENT INTERACTIONS
    // ============================================================================

    /**
     * Feature 7: Learning rate slider
     * Feature 8: Batch size slider
     * Feature 9: Index toggle switch
     */
    class ParameterController {
        constructor() {
            this.sliders = new Map();
            this.switches = new Map();
        }

        init() {
            this.createLearningRateSlider();
            this.createBatchSizeSlider();
            this.createIndexSwitch();
            this.addStyles();
        }

        /**
         * Create learning rate slider (Chapter 3)
         */
        createLearningRateSlider() {
            const containers = document.querySelectorAll('[data-param="learning-rate"]');

            containers.forEach(container => {
                const slider = this.createSlider({
                    min: 1e-5,
                    max: 5e-5,
                    step: 1e-6,
                    default: 2e-5,
                    format: (val) => val.toExponential(1),
                    onChange: (value) => {
                        this.updateLearningRatePreview(value, container);
                    }
                });

                container.appendChild(slider.element);
                this.sliders.set('learning-rate', slider);
            });
        }

        /**
         * Create batch size slider (Chapter 2&3)
         */
        createBatchSizeSlider() {
            const containers = document.querySelectorAll('[data-param="batch-size"]');

            containers.forEach(container => {
                const slider = this.createSlider({
                    min: 1,
                    max: 128,
                    step: 1,
                    default: 32,
                    format: (val) => val.toString(),
                    onChange: (value) => {
                        this.updateBatchSizePreview(value, container);
                    },
                    recommendations: [8, 16, 32, 64]
                });

                container.appendChild(slider.element);
                this.sliders.set('batch-size', slider);
            });
        }

        /**
         * Create generic slider
         */
        createSlider(options) {
            const {
                min,
                max,
                step,
                default: defaultValue,
                format,
                onChange,
                recommendations = []
            } = options;

            const sliderContainer = createElement('div', {
                classes: ['param-slider-container']
            });

            const header = createElement('div', {
                classes: ['slider-header'],
                html: `
                    <span class="slider-label">当前值:</span>
                    <span class="slider-value">${format(defaultValue)}</span>
                `
            });

            const sliderTrack = createElement('div', {
                classes: ['slider-track']
            });

            const sliderInput = createElement('input', {
                attributes: {
                    type: 'range',
                    min: min.toString(),
                    max: max.toString(),
                    step: step.toString(),
                    value: defaultValue.toString()
                },
                classes: ['slider-input']
            });

            // Add recommendation marks
            if (recommendations.length > 0) {
                const marks = createElement('div', {
                    classes: ['slider-marks']
                });

                recommendations.forEach(rec => {
                    const percent = ((rec - min) / (max - min)) * 100;
                    const mark = createElement('div', {
                        classes: ['slider-mark'],
                        attributes: {
                            'data-value': rec.toString(),
                            'title': `推荐值: ${format(rec)}`
                        },
                        style: {
                            left: `${percent}%`
                        }
                    });
                    marks.appendChild(mark);
                });

                sliderTrack.appendChild(marks);
            }

            sliderTrack.appendChild(sliderInput);

            const valueDisplay = sliderContainer.querySelector('.slider-value') ||
                createElement('span', { classes: ['slider-value'] });

            sliderInput.addEventListener('input', debounce((e) => {
                const value = parseFloat(e.target.value);
                valueDisplay.textContent = format(value);
                if (onChange) {
                    onChange(value);
                }
            }, CONFIG.DEBOUNCE_DELAY));

            sliderContainer.appendChild(header);
            sliderContainer.appendChild(sliderTrack);

            return {
                element: sliderContainer,
                getValue: () => parseFloat(sliderInput.value),
                setValue: (val) => {
                    sliderInput.value = val;
                    valueDisplay.textContent = format(val);
                    if (onChange) {
                        onChange(val);
                    }
                }
            };
        }

        /**
         * Update learning rate preview
         */
        updateLearningRatePreview(value, container) {
            let preview = container.querySelector('.param-preview');

            if (!preview) {
                preview = createElement('div', {
                    classes: ['param-preview']
                });
                container.appendChild(preview);
            }

            let message = '';
            let className = '';

            if (value < 1e-5) {
                message = '收敛速度: 非常慢 🐌';
                className = 'warning';
            } else if (value < 2e-5) {
                message = '收敛速度: 慢 ⏱️';
                className = 'info';
            } else if (value <= 3e-5) {
                message = '收敛速度: 适中 ✅ (推荐)';
                className = 'success';
            } else if (value <= 4e-5) {
                message = '收敛速度: 快 ⚡';
                className = 'info';
            } else {
                message = '收敛速度: 很快，但可能震荡 ⚠️';
                className = 'warning';
            }

            preview.className = `param-preview ${className}`;
            preview.textContent = message;
        }

        /**
         * Update batch size preview
         */
        updateBatchSizePreview(value, container) {
            let preview = container.querySelector('.param-preview');

            if (!preview) {
                preview = createElement('div', {
                    classes: ['param-preview']
                });
                container.appendChild(preview);
            }

            // Estimate memory and speed
            const memoryGB = (value * 0.05).toFixed(2); // Rough estimate
            const speedMultiplier = Math.log2(value / 8) + 1;

            let recommendation = '';
            if ([8, 16, 32, 64].includes(value)) {
                recommendation = ' ⭐ (推荐)';
            }

            preview.className = 'param-preview info';
            preview.innerHTML = `
                <div>显存占用: ~${memoryGB} GB</div>
                <div>推理速度: ${speedMultiplier.toFixed(1)}x${recommendation}</div>
            `;
        }

        /**
         * Create index toggle switch (Chapter 2)
         */
        createIndexSwitch() {
            const containers = document.querySelectorAll('[data-param="index-toggle"]');

            containers.forEach(container => {
                const switchEl = this.createToggleSwitch({
                    label: '使用索引',
                    defaultValue: false,
                    onChange: (enabled) => {
                        this.updateIndexPreview(enabled, container);
                    }
                });

                container.appendChild(switchEl.element);
                this.switches.set('index-toggle', switchEl);
            });
        }

        /**
         * Create toggle switch
         */
        createToggleSwitch(options) {
            const {
                label,
                defaultValue = false,
                onChange
            } = options;

            const switchContainer = createElement('div', {
                classes: ['toggle-switch-container']
            });

            const switchEl = createElement('label', {
                classes: ['toggle-switch'],
                html: `
                    <input type="checkbox" ${defaultValue ? 'checked' : ''}>
                    <span class="toggle-slider"></span>
                    <span class="toggle-label">${label}</span>
                `
            });

            const checkbox = switchEl.querySelector('input');

            checkbox.addEventListener('change', (e) => {
                if (onChange) {
                    onChange(e.target.checked);
                }
            });

            switchContainer.appendChild(switchEl);

            return {
                element: switchContainer,
                getValue: () => checkbox.checked,
                setValue: (val) => {
                    checkbox.checked = val;
                    if (onChange) {
                        onChange(val);
                    }
                }
            };
        }

        /**
         * Update index toggle preview
         */
        updateIndexPreview(enabled, container) {
            let preview = container.querySelector('.param-preview');

            if (!preview) {
                preview = createElement('div', {
                    classes: ['param-preview', 'comparison-preview']
                });
                container.appendChild(preview);
            }

            const withoutIndex = '查询时间: ~1000ms 🐌';
            const withIndex = '查询时间: ~10ms ⚡';

            preview.className = enabled
                ? 'param-preview success comparison-preview'
                : 'param-preview warning comparison-preview';

            preview.innerHTML = `
                <div class="comparison-before ${!enabled ? 'active' : ''}">
                    ${withoutIndex}
                </div>
                <div class="comparison-arrow">→</div>
                <div class="comparison-after ${enabled ? 'active' : ''}">
                    ${withIndex}
                </div>
            `;

            if (enabled) {
                showToast('索引已启用，查询速度提升100倍！', 'success');
            }
        }

        /**
         * Add parameter control styles
         */
        addStyles() {
            const styles = `
                .param-slider-container {
                    background: var(--clr-card);
                    border: 1px solid var(--clr-border);
                    border-radius: var(--radius-md);
                    padding: 1.5rem;
                    margin: 1rem 0;
                }

                .slider-header {
                    display: flex;
                    justify-content: space-between;
                    align-items: center;
                    margin-bottom: 1rem;
                }

                .slider-label {
                    font-weight: 600;
                    color: var(--txt-muted);
                }

                .slider-value {
                    font-weight: 700;
                    font-size: 1.2rem;
                    color: var(--clr-primary);
                }

                .slider-track {
                    position: relative;
                    padding: 1rem 0;
                }

                .slider-input {
                    width: 100%;
                    height: 8px;
                    border-radius: 4px;
                    background: linear-gradient(to right,
                        var(--clr-primary) 0%,
                        var(--clr-primary-light) 100%);
                    outline: none;
                    -webkit-appearance: none;
                    appearance: none;
                }

                .slider-input::-webkit-slider-thumb {
                    -webkit-appearance: none;
                    appearance: none;
                    width: 24px;
                    height: 24px;
                    border-radius: 50%;
                    background: var(--clr-primary);
                    cursor: pointer;
                    box-shadow: 0 2px 8px rgba(79, 70, 229, 0.4);
                    transition: all 0.3s ease;
                }

                .slider-input::-webkit-slider-thumb:hover {
                    transform: scale(1.2);
                    box-shadow: 0 4px 12px rgba(79, 70, 229, 0.6);
                }

                .slider-input::-moz-range-thumb {
                    width: 24px;
                    height: 24px;
                    border-radius: 50%;
                    background: var(--clr-primary);
                    cursor: pointer;
                    border: none;
                    box-shadow: 0 2px 8px rgba(79, 70, 229, 0.4);
                    transition: all 0.3s ease;
                }

                .slider-input::-moz-range-thumb:hover {
                    transform: scale(1.2);
                    box-shadow: 0 4px 12px rgba(79, 70, 229, 0.6);
                }

                .slider-marks {
                    position: absolute;
                    top: 0;
                    left: 0;
                    right: 0;
                    height: 100%;
                    pointer-events: none;
                }

                .slider-mark {
                    position: absolute;
                    top: 50%;
                    transform: translate(-50%, -50%);
                    width: 12px;
                    height: 12px;
                    border-radius: 50%;
                    background: var(--clr-warning);
                    border: 2px solid var(--clr-surface);
                    box-shadow: 0 0 0 2px var(--clr-warning);
                }

                .param-preview {
                    margin-top: 1rem;
                    padding: 1rem;
                    border-radius: 8px;
                    font-size: 0.9rem;
                    text-align: center;
                }

                .param-preview.success {
                    background: rgba(34, 197, 94, 0.1);
                    border: 1px solid rgba(34, 197, 94, 0.3);
                    color: var(--clr-success);
                }

                .param-preview.warning {
                    background: rgba(245, 158, 11, 0.1);
                    border: 1px solid rgba(245, 158, 11, 0.3);
                    color: var(--clr-warning);
                }

                .param-preview.info {
                    background: rgba(6, 182, 212, 0.1);
                    border: 1px solid rgba(6, 182, 212, 0.3);
                    color: var(--clr-secondary);
                }

                .toggle-switch-container {
                    margin: 1rem 0;
                    padding: 1rem;
                    background: var(--clr-card);
                    border: 1px solid var(--clr-border);
                    border-radius: var(--radius-md);
                }

                .toggle-switch {
                    display: flex;
                    align-items: center;
                    gap: 1rem;
                    cursor: pointer;
                    user-select: none;
                }

                .toggle-switch input {
                    display: none;
                }

                .toggle-slider {
                    position: relative;
                    width: 60px;
                    height: 30px;
                    background: var(--clr-surface);
                    border-radius: 15px;
                    border: 2px solid var(--clr-border);
                    transition: all 0.3s ease;
                }

                .toggle-slider::after {
                    content: '';
                    position: absolute;
                    top: 3px;
                    left: 3px;
                    width: 20px;
                    height: 20px;
                    background: var(--txt-muted);
                    border-radius: 50%;
                    transition: all 0.3s ease;
                }

                .toggle-switch input:checked + .toggle-slider {
                    background: var(--clr-primary);
                    border-color: var(--clr-primary);
                }

                .toggle-switch input:checked + .toggle-slider::after {
                    left: 33px;
                    background: white;
                }

                .toggle-label {
                    font-weight: 600;
                    font-size: 1rem;
                }

                .comparison-preview {
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    gap: 1rem;
                }

                .comparison-before,
                .comparison-after {
                    flex: 1;
                    padding: 0.75rem;
                    border-radius: 6px;
                    opacity: 0.5;
                    transition: all 0.3s ease;
                }

                .comparison-before.active,
                .comparison-after.active {
                    opacity: 1;
                    font-weight: bold;
                    transform: scale(1.05);
                }

                .comparison-arrow {
                    font-size: 1.5rem;
                    color: var(--clr-primary);
                }
            `;

            const styleSheet = createElement('style', { html: styles });
            document.head.appendChild(styleSheet);
        }
    }

    // ============================================================================
    // FEATURE 10-12: BEFORE/AFTER COMPARISONS
    // ============================================================================

    /**
     * Feature 10: Data cleaning before/after
     * Feature 11: Query optimization before/after
     * Feature 12: Fine-tuning effect comparison
     */
    class ComparisonController {
        constructor() {
            this.comparisons = new Map();
        }

        init() {
            this.setupComparisons();
            this.addStyles();
        }

        /**
         * Setup all comparison components
         */
        setupComparisons() {
            const comparisons = document.querySelectorAll('[data-comparison]');

            comparisons.forEach(container => {
                const type = container.getAttribute('data-comparison');
                this.createComparison(container, type);
            });
        }

        /**
         * Create comparison component
         */
        createComparison(container, type) {
            const button = createElement('button', {
                classes: ['comparison-toggle-btn'],
                text: '查看效果对比',
                attributes: {
                    'aria-label': '切换显示对比效果'
                }
            });

            const comparisonView = createElement('div', {
                classes: ['comparison-view', 'hidden']
            });

            // Different content based on type
            switch (type) {
                case 'data-cleaning':
                    this.setupDataCleaningComparison(comparisonView);
                    break;
                case 'query-optimization':
                    this.setupQueryOptimizationComparison(comparisonView);
                    break;
                case 'fine-tuning':
                    this.setupFineTuningComparison(comparisonView);
                    break;
            }

            let isVisible = false;

            button.addEventListener('click', () => {
                isVisible = !isVisible;

                if (isVisible) {
                    comparisonView.classList.remove('hidden');
                    animate(comparisonView, 'slide-down');
                    button.textContent = '隐藏对比';
                } else {
                    comparisonView.classList.add('hidden');
                    button.textContent = '查看效果对比';
                }
            });

            container.appendChild(button);
            container.appendChild(comparisonView);

            this.comparisons.set(type, { button, view: comparisonView });
        }

        /**
         * Setup data cleaning comparison
         */
        setupDataCleaningComparison(view) {
            view.innerHTML = `
                <div class="comparison-container">
                    <div class="comparison-side before">
                        <h4>清洗前 (脏数据)</h4>
                        <div class="data-sample">
                            <code>
                                user_id: "  123  "  // 多余空格<br>
                                email: "test@EXAMPLE.com"  // 大小写混乱<br>
                                age: "25岁"  // 非数字<br>
                                phone: "1381234567"  // 缺少数字<br>
                                address: null  // 空值<br>
                                duplicate_id: 123  // 重复记录
                            </code>
                        </div>
                        <div class="stats">
                            <div class="stat-item error">
                                <span class="stat-label">数据质量:</span>
                                <span class="stat-value">45%</span>
                            </div>
                            <div class="stat-item error">
                                <span class="stat-label">错误率:</span>
                                <span class="stat-value">55%</span>
                            </div>
                        </div>
                    </div>

                    <div class="comparison-divider">
                        <div class="arrow-animation">→</div>
                        <span class="divider-label">数据清洗</span>
                    </div>

                    <div class="comparison-side after">
                        <h4>清洗后 (干净数据)</h4>
                        <div class="data-sample">
                            <code>
                                user_id: "123"  // 已去除空格<br>
                                email: "test@example.com"  // 统一小写<br>
                                age: 25  // 转换为数字<br>
                                phone: "13812345678"  // 补全数字<br>
                                address: ""  // 填充空值<br>
                                // 已去除重复记录
                            </code>
                        </div>
                        <div class="stats">
                            <div class="stat-item success">
                                <span class="stat-label">数据质量:</span>
                                <span class="stat-value">98%</span>
                            </div>
                            <div class="stat-item success">
                                <span class="stat-label">错误率:</span>
                                <span class="stat-value">2%</span>
                            </div>
                        </div>
                    </div>
                </div>
            `;
        }

        /**
         * Setup query optimization comparison
         */
        setupQueryOptimizationComparison(view) {
            view.innerHTML = `
                <div class="comparison-container vertical">
                    <div class="comparison-side before">
                        <h4>❌ 未优化查询</h4>
                        <pre><code class="sql">
<span class="keyword">SELECT</span> * <span class="keyword">FROM</span> users
<span class="keyword">WHERE</span> <span class="function">YEAR</span>(created_at) = <span class="number">2024</span>
  <span class="keyword">AND</span> <span class="function">LOWER</span>(email) <span class="keyword">LIKE</span> <span class="string">'%@gmail.com'</span>
  <span class="keyword">AND</span> status <span class="keyword">IN</span> (<span class="string">'active'</span>, <span class="string">'pending'</span>)
<span class="keyword">ORDER BY</span> created_at <span class="keyword">DESC</span>;
                        </code></pre>
                        <div class="performance-metrics">
                            <div class="metric error">
                                <span class="metric-icon">⏱️</span>
                                <span class="metric-value">2.5s</span>
                                <span class="metric-label">执行时间</span>
                            </div>
                            <div class="metric error">
                                <span class="metric-icon">📊</span>
                                <span class="metric-value">全表扫描</span>
                                <span class="metric-label">执行计划</span>
                            </div>
                        </div>
                    </div>

                    <div class="comparison-divider horizontal">
                        <div class="arrow-animation">↓</div>
                        <span class="divider-label">优化后</span>
                    </div>

                    <div class="comparison-side after">
                        <h4>✅ 优化后查询</h4>
                        <pre><code class="sql">
<span class="keyword">SELECT</span> id, name, email, created_at
<span class="keyword">FROM</span> users
<span class="keyword">WHERE</span> created_at >= <span class="string">'2024-01-01'</span>
  <span class="keyword">AND</span> created_at < <span class="string">'2025-01-01'</span>
  <span class="keyword">AND</span> email <span class="keyword">LIKE</span> <span class="string">'%@gmail.com'</span>
  <span class="keyword">AND</span> status <span class="keyword">IN</span> (<span class="string">'active'</span>, <span class="string">'pending'</span>)
<span class="keyword">ORDER BY</span> created_at <span class="keyword">DESC</span>;

<span class="comment">-- 添加索引:</span>
<span class="keyword">CREATE INDEX</span> idx_created_status <span class="keyword">ON</span> users(created_at, status);
                        </code></pre>
                        <div class="performance-metrics">
                            <div class="metric success">
                                <span class="metric-icon">⚡</span>
                                <span class="metric-value">0.05s</span>
                                <span class="metric-label">执行时间</span>
                            </div>
                            <div class="metric success">
                                <span class="metric-icon">📈</span>
                                <span class="metric-value">索引扫描</span>
                                <span class="metric-label">执行计划</span>
                            </div>
                        </div>
                        <div class="improvement-badge">
                            性能提升 50x ⚡
                        </div>
                    </div>
                </div>
            `;
        }

        /**
         * Setup fine-tuning comparison
         */
        setupFineTuningComparison(view) {
            view.innerHTML = `
                <div class="comparison-container">
                    <div class="comparison-chart-container">
                        <h4>训练效果对比</h4>
                        <svg viewBox="0 0 500 300" class="comparison-chart">
                            <!-- Grid lines -->
                            <g class="grid" stroke="#334155" stroke-width="0.5">
                                <line x1="50" y1="250" x2="450" y2="250"/>
                                <line x1="50" y1="50" x2="50" y2="250"/>
                                <line x1="50" y1="200" x2="450" y2="200" stroke-dasharray="2,2"/>
                                <line x1="50" y1="150" x2="450" y2="150" stroke-dasharray="2,2"/>
                                <line x1="50" y1="100" x2="450" y2="100" stroke-dasharray="2,2"/>
                            </g>

                            <!-- Axis labels -->
                            <text x="250" y="280" text-anchor="middle" fill="#cbd5e1" font-size="12">训练轮次</text>
                            <text x="20" y="150" text-anchor="middle" fill="#cbd5e1" font-size="12" transform="rotate(-90 20 150)">准确率 (%)</text>

                            <!-- Y-axis values -->
                            <text x="40" y="254" text-anchor="end" fill="#cbd5e1" font-size="10">0</text>
                            <text x="40" y="204" text-anchor="end" fill="#cbd5e1" font-size="10">25</text>
                            <text x="40" y="154" text-anchor="end" fill="#cbd5e1" font-size="10">50</text>
                            <text x="40" y="104" text-anchor="end" fill="#cbd5e1" font-size="10">75</text>
                            <text x="40" y="54" text-anchor="end" fill="#cbd5e1" font-size="10">100</text>

                            <!-- Frozen layers line (faster convergence, lower final accuracy) -->
                            <path d="M 50 240 L 150 180 L 250 130 L 350 110 L 450 105"
                                  stroke="#f59e0b" stroke-width="3" fill="none"
                                  data-animate="true" class="chart-line"/>
                            <circle cx="450" cy="105" r="5" fill="#f59e0b"/>

                            <!-- Full fine-tuning line (slower convergence, higher final accuracy) -->
                            <path d="M 50 240 L 150 200 L 250 140 L 350 75 L 450 55"
                                  stroke="#22c55e" stroke-width="3" fill="none"
                                  data-animate="true" class="chart-line"/>
                            <circle cx="450" cy="55" r="5" fill="#22c55e"/>

                            <!-- Legend -->
                            <g transform="translate(300, 20)">
                                <line x1="0" y1="10" x2="30" y2="10" stroke="#f59e0b" stroke-width="3"/>
                                <text x="35" y="15" fill="#cbd5e1" font-size="12">冻结层微调 (快但准确率低)</text>
                            </g>
                            <g transform="translate(300, 40)">
                                <line x1="0" y1="10" x2="30" y2="10" stroke="#22c55e" stroke-width="3"/>
                                <text x="35" y="15" fill="#cbd5e1" font-size="12">全量微调 (慢但准确率高)</text>
                            </g>
                        </svg>

                        <div class="chart-insights">
                            <div class="insight-card">
                                <h5>冻结层微调</h5>
                                <ul>
                                    <li>训练速度: ⚡⚡⚡</li>
                                    <li>最终准确率: 81%</li>
                                    <li>训练时间: 2小时</li>
                                    <li>显存占用: 8GB</li>
                                </ul>
                            </div>
                            <div class="insight-card best">
                                <h5>全量微调 ⭐</h5>
                                <ul>
                                    <li>训练速度: ⚡</li>
                                    <li>最终准确率: 94%</li>
                                    <li>训练时间: 8小时</li>
                                    <li>显存占用: 24GB</li>
                                </ul>
                            </div>
                        </div>
                    </div>
                </div>
            `;

            // Animate chart lines
            setTimeout(() => {
                const chartAnimator = new ChartAnimator();
                chartAnimator.animateLineCharts();
            }, 300);
        }

        /**
         * Add comparison styles
         */
        addStyles() {
            const styles = `
                .comparison-toggle-btn {
                    background: linear-gradient(135deg, var(--clr-primary), var(--clr-primary-light));
                    color: white;
                    border: none;
                    border-radius: var(--radius-md);
                    padding: 1rem 2rem;
                    font-size: 1rem;
                    font-weight: 600;
                    cursor: pointer;
                    transition: all 0.3s ease;
                    box-shadow: 0 4px 12px rgba(79, 70, 229, 0.3);
                    margin: 1rem 0;
                }

                .comparison-toggle-btn:hover {
                    transform: translateY(-2px);
                    box-shadow: 0 6px 16px rgba(79, 70, 229, 0.4);
                }

                .comparison-view {
                    margin: 2rem 0;
                    transition: all 0.3s ease;
                }

                .comparison-view.hidden {
                    display: none;
                }

                .comparison-container {
                    display: grid;
                    grid-template-columns: 1fr auto 1fr;
                    gap: 2rem;
                    align-items: center;
                    background: var(--clr-card);
                    border: 2px solid var(--clr-border);
                    border-radius: var(--radius-lg);
                    padding: 2rem;
                }

                .comparison-container.vertical {
                    grid-template-columns: 1fr;
                    grid-template-rows: auto auto auto;
                }

                .comparison-side {
                    background: var(--clr-surface);
                    border-radius: var(--radius-md);
                    padding: 1.5rem;
                }

                .comparison-side h4 {
                    margin-bottom: 1rem;
                    color: var(--clr-primary);
                }

                .comparison-side.before h4 {
                    color: var(--clr-danger);
                }

                .comparison-side.after h4 {
                    color: var(--clr-success);
                }

                .data-sample {
                    background: #000;
                    border-radius: 8px;
                    padding: 1rem;
                    margin: 1rem 0;
                    font-family: 'Consolas', monospace;
                    font-size: 0.85rem;
                    line-height: 1.6;
                }

                .stats {
                    display: flex;
                    gap: 1rem;
                    margin-top: 1rem;
                }

                .stat-item {
                    flex: 1;
                    padding: 0.75rem;
                    border-radius: 8px;
                    text-align: center;
                }

                .stat-item.error {
                    background: rgba(239, 68, 68, 0.1);
                    border: 1px solid rgba(239, 68, 68, 0.3);
                }

                .stat-item.success {
                    background: rgba(34, 197, 94, 0.1);
                    border: 1px solid rgba(34, 197, 94, 0.3);
                }

                .stat-label {
                    display: block;
                    font-size: 0.8rem;
                    color: var(--txt-muted);
                    margin-bottom: 0.25rem;
                }

                .stat-value {
                    display: block;
                    font-size: 1.5rem;
                    font-weight: bold;
                }

                .stat-item.error .stat-value {
                    color: var(--clr-danger);
                }

                .stat-item.success .stat-value {
                    color: var(--clr-success);
                }

                .comparison-divider {
                    display: flex;
                    flex-direction: column;
                    align-items: center;
                    gap: 0.5rem;
                }

                .comparison-divider.horizontal {
                    flex-direction: row;
                    justify-content: center;
                }

                .arrow-animation {
                    font-size: 2rem;
                    color: var(--clr-primary);
                    animation: pulse 2s infinite;
                }

                @keyframes pulse {
                    0%, 100% {
                        opacity: 1;
                        transform: scale(1);
                    }
                    50% {
                        opacity: 0.7;
                        transform: scale(1.2);
                    }
                }

                .divider-label {
                    background: var(--clr-primary);
                    color: white;
                    padding: 0.5rem 1rem;
                    border-radius: 20px;
                    font-weight: 600;
                    font-size: 0.9rem;
                }

                .performance-metrics {
                    display: flex;
                    gap: 1rem;
                    margin-top: 1rem;
                }

                .metric {
                    flex: 1;
                    display: flex;
                    flex-direction: column;
                    align-items: center;
                    padding: 1rem;
                    border-radius: 8px;
                    gap: 0.5rem;
                }

                .metric.error {
                    background: rgba(239, 68, 68, 0.1);
                    border: 1px solid rgba(239, 68, 68, 0.3);
                }

                .metric.success {
                    background: rgba(34, 197, 94, 0.1);
                    border: 1px solid rgba(34, 197, 94, 0.3);
                }

                .metric-icon {
                    font-size: 1.5rem;
                }

                .metric-value {
                    font-size: 1.2rem;
                    font-weight: bold;
                }

                .metric.error .metric-value {
                    color: var(--clr-danger);
                }

                .metric.success .metric-value {
                    color: var(--clr-success);
                }

                .metric-label {
                    font-size: 0.8rem;
                    color: var(--txt-muted);
                }

                .improvement-badge {
                    margin-top: 1rem;
                    padding: 1rem;
                    background: linear-gradient(135deg, rgba(34, 197, 94, 0.2), rgba(16, 185, 129, 0.1));
                    border: 2px solid var(--clr-success);
                    border-radius: 12px;
                    text-align: center;
                    font-weight: bold;
                    font-size: 1.1rem;
                    color: var(--clr-success);
                }

                .comparison-chart-container {
                    width: 100%;
                }

                .comparison-chart {
                    width: 100%;
                    height: auto;
                    margin: 1rem 0;
                }

                .chart-insights {
                    display: grid;
                    grid-template-columns: 1fr 1fr;
                    gap: 1rem;
                    margin-top: 1rem;
                }

                .insight-card {
                    background: var(--clr-surface);
                    border: 1px solid var(--clr-border);
                    border-radius: var(--radius-md);
                    padding: 1rem;
                }

                .insight-card.best {
                    border-color: var(--clr-success);
                    box-shadow: 0 0 0 2px rgba(34, 197, 94, 0.2);
                }

                .insight-card h5 {
                    color: var(--clr-primary);
                    margin-bottom: 0.75rem;
                }

                .insight-card.best h5 {
                    color: var(--clr-success);
                }

                .insight-card ul {
                    list-style: none;
                    padding: 0;
                    margin: 0;
                }

                .insight-card li {
                    padding: 0.25rem 0;
                    font-size: 0.9rem;
                }

                @keyframes slide-down {
                    from {
                        opacity: 0;
                        transform: translateY(-20px);
                    }
                    to {
                        opacity: 1;
                        transform: translateY(0);
                    }
                }

                .slide-down {
                    animation: slide-down 0.4s ease;
                }

                @media (max-width: 768px) {
                    .comparison-container {
                        grid-template-columns: 1fr;
                        grid-template-rows: auto auto auto;
                    }

                    .comparison-divider {
                        flex-direction: row;
                    }

                    .arrow-animation {
                        transform: rotate(90deg);
                    }

                    .chart-insights {
                        grid-template-columns: 1fr;
                    }
                }
            `;

            const styleSheet = createElement('style', { html: styles });
            document.head.appendChild(styleSheet);
        }
    }

    // ============================================================================
    // FEATURE 13-15: PROGRESS TRACKING
    // ============================================================================

    /**
     * Feature 13: Chapter progress bar
     * Feature 14: Learning milestones/badges
     * Feature 15: Progress save notifications
     */

    /**
     * Update chapter progress
     */
    function updateProgress(action, value = 1) {
        if (!STATE.chapterProgress[STATE.currentChapter]) {
            STATE.chapterProgress[STATE.currentChapter] = {
                actions: {},
                percentage: 0,
                lastUpdated: Date.now()
            };
        }

        const chapterProgress = STATE.chapterProgress[STATE.currentChapter];
        chapterProgress.actions[action] = (chapterProgress.actions[action] || 0) + value;
        chapterProgress.lastUpdated = Date.now();

        // Calculate percentage
        const totalActions = Object.values(chapterProgress.actions).reduce((sum, val) => sum + val, 0);
        chapterProgress.percentage = Math.min(100, totalActions * 5); // 5% per action, max 100%

        // Save to localStorage
        setStoredData(CONFIG.PROGRESS_KEY, STATE.chapterProgress);

        // Update UI
        updateProgressUI();

        // Show save notification
        showSaveNotification();
    }

    /**
     * Update progress UI
     */
    function updateProgressUI() {
        let progressBar = document.querySelector('.chapter-progress-bar');

        if (!progressBar) {
            progressBar = createProgressBar();
            document.body.appendChild(progressBar);
        }

        const chapterProgress = STATE.chapterProgress[STATE.currentChapter] || { percentage: 0 };
        const fill = progressBar.querySelector('.progress-fill');
        const text = progressBar.querySelector('.progress-text');

        fill.style.width = `${chapterProgress.percentage}%`;
        text.textContent = `${Math.round(chapterProgress.percentage)}%`;

        // Add completion checkmarks
        updateCompletionChecks();
    }

    /**
     * Create progress bar
     */
    function createProgressBar() {
        const progressBar = createElement('div', {
            classes: ['chapter-progress-bar'],
            html: `
                <div class="progress-label">章节进度:</div>
                <div class="progress-track">
                    <div class="progress-fill"></div>
                    <span class="progress-text">0%</span>
                </div>
            `
        });

        // Add styles
        const styles = `
            .chapter-progress-bar {
                position: fixed;
                bottom: 20px;
                right: 20px;
                background: var(--clr-card);
                border: 2px solid var(--clr-border);
                border-radius: var(--radius-lg);
                padding: 1rem;
                min-width: 250px;
                z-index: 100;
                box-shadow: 0 4px 16px rgba(0, 0, 0, 0.3);
                backdrop-filter: blur(10px);
            }

            .progress-label {
                font-size: 0.9rem;
                font-weight: 600;
                margin-bottom: 0.5rem;
                color: var(--txt-muted);
            }

            .progress-track {
                position: relative;
                height: 30px;
                background: var(--clr-surface);
                border-radius: 15px;
                overflow: hidden;
            }

            .progress-fill {
                position: absolute;
                top: 0;
                left: 0;
                height: 100%;
                background: linear-gradient(90deg, var(--clr-primary), var(--clr-primary-light));
                border-radius: 15px;
                transition: width 0.5s ease;
                box-shadow: 0 0 10px rgba(79, 70, 229, 0.5);
            }

            .progress-text {
                position: absolute;
                top: 50%;
                left: 50%;
                transform: translate(-50%, -50%);
                font-weight: bold;
                font-size: 0.9rem;
                color: white;
                text-shadow: 0 1px 2px rgba(0, 0, 0, 0.5);
            }

            @media (max-width: 768px) {
                .chapter-progress-bar {
                    bottom: 10px;
                    right: 10px;
                    left: 10px;
                    min-width: auto;
                }
            }
        `;

        const styleSheet = createElement('style', { html: styles });
        document.head.appendChild(styleSheet);

        return progressBar;
    }

    /**
     * Update completion checkmarks
     */
    function updateCompletionChecks() {
        // Add checkmarks to completed items
        const chapterProgress = STATE.chapterProgress[STATE.currentChapter];
        if (!chapterProgress) return;

        // Example: mark code blocks as completed if copied
        if (chapterProgress.actions.code_copied) {
            document.querySelectorAll('pre').forEach((pre, index) => {
                if (index < chapterProgress.actions.code_copied) {
                    if (!pre.querySelector('.completion-check')) {
                        const check = createElement('span', {
                            classes: ['completion-check'],
                            text: '✓',
                            attributes: {
                                title: '已完成'
                            }
                        });
                        pre.appendChild(check);
                    }
                }
            });
        }
    }

    /**
     * Check and award badges
     */
    function checkBadges() {
        const badges = [
            {
                id: 'first_copy',
                name: '初学者',
                description: '完成第一次代码复制',
                icon: '📝',
                condition: () => {
                    const progress = STATE.chapterProgress[STATE.currentChapter];
                    return progress && progress.actions.code_copied >= 1;
                }
            },
            {
                id: 'code_master',
                name: '代码大师',
                description: '复制所有代码块',
                icon: '🏆',
                condition: () => {
                    const progress = STATE.chapterProgress[STATE.currentChapter];
                    const totalCodeBlocks = document.querySelectorAll('pre code').length;
                    return progress && progress.actions.code_copied >= totalCodeBlocks;
                }
            },
            {
                id: 'explorer',
                name: '探索者',
                description: '查看所有代码解释',
                icon: '🔍',
                condition: () => {
                    const progress = STATE.chapterProgress[STATE.currentChapter];
                    return progress && progress.actions.explanation_viewed >= 5;
                }
            },
            {
                id: 'chapter_complete',
                name: '章节完成',
                description: '完成当前章节',
                icon: '⭐',
                condition: () => {
                    const progress = STATE.chapterProgress[STATE.currentChapter];
                    return progress && progress.percentage >= 100;
                }
            }
        ];

        badges.forEach(badge => {
            if (!STATE.badges.includes(badge.id) && badge.condition()) {
                awardBadge(badge);
            }
        });
    }

    /**
     * Award a badge to the user
     */
    function awardBadge(badge) {
        STATE.badges.push(badge.id);
        setStoredData(CONFIG.BADGES_KEY, STATE.badges);

        // Show badge notification
        showBadgeNotification(badge);

        // Update badge display
        updateBadgeDisplay();
    }

    /**
     * Show badge notification
     */
    function showBadgeNotification(badge) {
        const notification = createElement('div', {
            classes: ['badge-notification'],
            html: `
                <div class="badge-icon">${badge.icon}</div>
                <div class="badge-info">
                    <h4>解锁成就！</h4>
                    <p><strong>${badge.name}</strong></p>
                    <p class="badge-desc">${badge.description}</p>
                </div>
            `
        });

        document.body.appendChild(notification);
        animate(notification, 'slide-in-right');

        setTimeout(() => {
            notification.style.animation = 'slide-out-right 0.5s ease forwards';
            setTimeout(() => notification.remove(), 500);
        }, 4000);

        // Add styles if not already added
        if (!document.querySelector('#badge-notification-styles')) {
            const styles = `
                .badge-notification {
                    position: fixed;
                    top: 80px;
                    right: 20px;
                    background: linear-gradient(135deg, rgba(79, 70, 229, 0.95), rgba(139, 92, 246, 0.95));
                    border: 2px solid var(--clr-primary-light);
                    border-radius: var(--radius-lg);
                    padding: 1.5rem;
                    min-width: 300px;
                    z-index: 1001;
                    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4);
                    display: flex;
                    align-items: center;
                    gap: 1rem;
                }

                .badge-icon {
                    font-size: 3rem;
                    animation: bounce 1s infinite;
                }

                @keyframes bounce {
                    0%, 100% { transform: translateY(0); }
                    50% { transform: translateY(-10px); }
                }

                .badge-info h4 {
                    margin: 0 0 0.5rem 0;
                    color: white;
                    font-size: 1.1rem;
                }

                .badge-info p {
                    margin: 0;
                    color: white;
                }

                .badge-desc {
                    font-size: 0.9rem;
                    opacity: 0.9;
                    margin-top: 0.25rem !important;
                }

                @keyframes slide-in-right {
                    from {
                        transform: translateX(400px);
                        opacity: 0;
                    }
                    to {
                        transform: translateX(0);
                        opacity: 1;
                    }
                }

                @keyframes slide-out-right {
                    from {
                        transform: translateX(0);
                        opacity: 1;
                    }
                    to {
                        transform: translateX(400px);
                        opacity: 0;
                    }
                }

                .slide-in-right {
                    animation: slide-in-right 0.5s ease;
                }
            `;

            const styleSheet = createElement('style', {
                html: styles,
                attributes: { id: 'badge-notification-styles' }
            });
            document.head.appendChild(styleSheet);
        }
    }

    /**
     * Update badge display in header
     */
    function updateBadgeDisplay() {
        let badgeContainer = document.querySelector('.badges-container');

        if (!badgeContainer) {
            badgeContainer = createElement('div', {
                classes: ['badges-container']
            });

            // Add to header or create new container
            const header = document.querySelector('header') || document.body;
            header.appendChild(badgeContainer);
        }

        badgeContainer.innerHTML = STATE.badges.map(badgeId => {
            const badgeData = getBadgeData(badgeId);
            return `
                <span class="badge-icon-display" title="${badgeData.name}: ${badgeData.description}">
                    ${badgeData.icon}
                </span>
            `;
        }).join('');

        // Add styles
        if (!document.querySelector('#badge-display-styles')) {
            const styles = `
                .badges-container {
                    display: flex;
                    gap: 0.5rem;
                    flex-wrap: wrap;
                    margin-top: 1rem;
                }

                .badge-icon-display {
                    font-size: 2rem;
                    cursor: help;
                    transition: transform 0.3s ease;
                }

                .badge-icon-display:hover {
                    transform: scale(1.2);
                }
            `;

            const styleSheet = createElement('style', {
                html: styles,
                attributes: { id: 'badge-display-styles' }
            });
            document.head.appendChild(styleSheet);
        }
    }

    /**
     * Get badge data by ID
     */
    function getBadgeData(badgeId) {
        const badges = {
            first_copy: { name: '初学者', icon: '📝', description: '完成第一次代码复制' },
            code_master: { name: '代码大师', icon: '🏆', description: '复制所有代码块' },
            explorer: { name: '探索者', icon: '🔍', description: '查看所有代码解释' },
            chapter_complete: { name: '章节完成', icon: '⭐', description: '完成当前章节' }
        };
        return badges[badgeId] || { name: '未知', icon: '❓', description: '' };
    }

    /**
     * Show save notification
     */
    function showSaveNotification() {
        // Throttle notifications
        if (showSaveNotification.lastShown && Date.now() - showSaveNotification.lastShown < 3000) {
            return;
        }
        showSaveNotification.lastShown = Date.now();

        showToast('进度已保存', 'success');
    }

    // ============================================================================
    // FEATURE 16-17: THEME AND APPEARANCE
    // ============================================================================

    /**
     * Feature 16: Dark/Light theme toggle
     * Feature 17: Font size adjustment
     */
    class ThemeController {
        constructor() {
            this.currentTheme = getStoredData(CONFIG.THEME_KEY, 'dark');
            this.currentFontSize = getStoredData(CONFIG.FONT_SIZE_KEY, 16);
        }

        init() {
            this.applyTheme(this.currentTheme);
            this.applyFontSize(this.currentFontSize);
            this.createThemeToggle();
            this.createFontSizeControl();
        }

        /**
         * Create theme toggle button
         */
        createThemeToggle() {
            const toggle = createElement('button', {
                classes: ['theme-toggle-btn'],
                attributes: {
                    'aria-label': '切换主题',
                    'title': '切换深色/浅色主题'
                },
                html: this.currentTheme === 'dark' ? '🌙' : '☀️'
            });

            toggle.addEventListener('click', () => {
                this.toggleTheme();
            });

            document.body.appendChild(toggle);
            this.themeToggle = toggle;
        }

        /**
         * Toggle theme
         */
        toggleTheme() {
            this.currentTheme = this.currentTheme === 'dark' ? 'light' : 'dark';
            this.applyTheme(this.currentTheme);
            setStoredData(CONFIG.THEME_KEY, this.currentTheme);

            // Update button icon
            this.themeToggle.innerHTML = this.currentTheme === 'dark' ? '🌙' : '☀️';

            showToast(`已切换到${this.currentTheme === 'dark' ? '深色' : '浅色'}模式`, 'success');
        }

        /**
         * Apply theme
         */
        applyTheme(theme) {
            if (theme === 'light') {
                document.documentElement.style.setProperty('--clr-bg', '#f8fafc');
                document.documentElement.style.setProperty('--clr-surface', '#ffffff');
                document.documentElement.style.setProperty('--clr-card', 'rgba(0,0,0,.02)');
                document.documentElement.style.setProperty('--clr-border', 'rgba(0,0,0,.12)');
                document.documentElement.style.setProperty('--txt-main', '#1e293b');
                document.documentElement.style.setProperty('--txt-muted', '#475569');
            } else {
                document.documentElement.style.setProperty('--clr-bg', '#0f172a');
                document.documentElement.style.setProperty('--clr-surface', '#1e293b');
                document.documentElement.style.setProperty('--clr-card', 'rgba(255,255,255,.08)');
                document.documentElement.style.setProperty('--clr-border', 'rgba(255,255,255,.12)');
                document.documentElement.style.setProperty('--txt-main', '#e2e8f0');
                document.documentElement.style.setProperty('--txt-muted', '#cbd5e1');
            }

            document.body.setAttribute('data-theme', theme);
        }

        /**
         * Create font size control
         */
        createFontSizeControl() {
            const control = createElement('div', {
                classes: ['font-size-control'],
                html: `
                    <button class="font-size-btn" data-action="decrease" aria-label="减小字体" title="减小字体">A-</button>
                    <span class="font-size-display">${this.currentFontSize}px</span>
                    <button class="font-size-btn" data-action="increase" aria-label="增大字体" title="增大字体">A+</button>
                `
            });

            control.querySelectorAll('.font-size-btn').forEach(btn => {
                btn.addEventListener('click', () => {
                    const action = btn.getAttribute('data-action');
                    this.adjustFontSize(action === 'increase' ? 2 : -2);
                });
            });

            document.body.appendChild(control);
            this.fontSizeControl = control;
        }

        /**
         * Adjust font size
         */
        adjustFontSize(delta) {
            this.currentFontSize = Math.max(12, Math.min(24, this.currentFontSize + delta));
            this.applyFontSize(this.currentFontSize);
            setStoredData(CONFIG.FONT_SIZE_KEY, this.currentFontSize);

            // Update display
            const display = this.fontSizeControl.querySelector('.font-size-display');
            display.textContent = `${this.currentFontSize}px`;
        }

        /**
         * Apply font size
         */
        applyFontSize(size) {
            document.documentElement.style.fontSize = `${size}px`;
        }
    }

    // Add theme control styles
    function addThemeControlStyles() {
        const styles = `
            .theme-toggle-btn {
                position: fixed;
                top: 70px;
                right: 20px;
                width: 50px;
                height: 50px;
                border-radius: 50%;
                background: var(--clr-card);
                border: 2px solid var(--clr-border);
                font-size: 1.5rem;
                cursor: pointer;
                z-index: 100;
                display: flex;
                align-items: center;
                justify-content: center;
                transition: all 0.3s ease;
                box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
            }

            .theme-toggle-btn:hover {
                transform: scale(1.1) rotate(15deg);
                box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
            }

            .font-size-control {
                position: fixed;
                top: 130px;
                right: 20px;
                background: var(--clr-card);
                border: 2px solid var(--clr-border);
                border-radius: 25px;
                padding: 0.5rem;
                display: flex;
                align-items: center;
                gap: 0.5rem;
                z-index: 100;
                box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
            }

            .font-size-btn {
                width: 30px;
                height: 30px;
                border-radius: 50%;
                background: var(--clr-surface);
                border: 1px solid var(--clr-border);
                color: var(--txt-main);
                font-size: 0.9rem;
                font-weight: bold;
                cursor: pointer;
                transition: all 0.3s ease;
            }

            .font-size-btn:hover {
                background: var(--clr-primary);
                color: white;
                transform: scale(1.1);
            }

            .font-size-display {
                min-width: 40px;
                text-align: center;
                font-size: 0.9rem;
                font-weight: 600;
                color: var(--txt-main);
            }

            @media (max-width: 768px) {
                .theme-toggle-btn,
                .font-size-control {
                    right: 10px;
                }
            }
        `;

        const styleSheet = createElement('style', { html: styles });
        document.head.appendChild(styleSheet);
    }

    // ============================================================================
    // FEATURE 18-20: FEEDBACK AND NOTIFICATIONS
    // ============================================================================

    /**
     * Feature 18: Toast notifications (success/error)
     * Feature 19: Hover tooltips
     * Feature 20: Loading indicators
     */

    /**
     * Show toast notification
     */
    function showToast(message, type = 'info') {
        const toast = createElement('div', {
            classes: ['toast', `toast-${type}`],
            html: `
                <span class="toast-icon">${getToastIcon(type)}</span>
                <span class="toast-message">${message}</span>
            `
        });

        const container = getToastContainer();
        container.appendChild(toast);

        animate(toast, 'slide-in-up');

        setTimeout(() => {
            toast.style.animation = 'slide-out-up 0.3s ease forwards';
            setTimeout(() => toast.remove(), 300);
        }, CONFIG.TOAST_DURATION);
    }

    /**
     * Get toast icon by type
     */
    function getToastIcon(type) {
        const icons = {
            success: '✓',
            error: '✗',
            warning: '⚠',
            info: 'ℹ'
        };
        return icons[type] || icons.info;
    }

    /**
     * Get or create toast container
     */
    function getToastContainer() {
        let container = document.querySelector('.toast-container');

        if (!container) {
            container = createElement('div', {
                classes: ['toast-container']
            });
            document.body.appendChild(container);
        }

        return container;
    }

    /**
     * Show loading indicator
     */
    function showLoading(message = '加载中...') {
        const loading = createElement('div', {
            classes: ['loading-overlay'],
            html: `
                <div class="loading-spinner"></div>
                <p class="loading-message">${message}</p>
            `
        });

        document.body.appendChild(loading);
        return loading;
    }

    /**
     * Hide loading indicator
     */
    function hideLoading(loadingElement) {
        if (loadingElement) {
            loadingElement.style.animation = 'fade-out 0.3s ease forwards';
            setTimeout(() => loadingElement.remove(), 300);
        }
    }

    // Add toast and loading styles
    function addFeedbackStyles() {
        const styles = `
            .toast-container {
                position: fixed;
                bottom: 100px;
                left: 50%;
                transform: translateX(-50%);
                z-index: 2000;
                display: flex;
                flex-direction: column;
                gap: 0.5rem;
                pointer-events: none;
            }

            .toast {
                background: var(--clr-surface);
                border: 2px solid var(--clr-border);
                border-radius: var(--radius-md);
                padding: 1rem 1.5rem;
                min-width: 200px;
                display: flex;
                align-items: center;
                gap: 0.75rem;
                box-shadow: 0 4px 16px rgba(0, 0, 0, 0.3);
                pointer-events: auto;
            }

            .toast-success {
                border-color: var(--clr-success);
                background: linear-gradient(135deg,
                    rgba(34, 197, 94, 0.1),
                    rgba(16, 185, 129, 0.05));
            }

            .toast-error {
                border-color: var(--clr-danger);
                background: linear-gradient(135deg,
                    rgba(239, 68, 68, 0.1),
                    rgba(220, 38, 38, 0.05));
            }

            .toast-warning {
                border-color: var(--clr-warning);
                background: linear-gradient(135deg,
                    rgba(245, 158, 11, 0.1),
                    rgba(217, 119, 6, 0.05));
            }

            .toast-info {
                border-color: var(--clr-secondary);
                background: linear-gradient(135deg,
                    rgba(6, 182, 212, 0.1),
                    rgba(14, 165, 233, 0.05));
            }

            .toast-icon {
                font-size: 1.5rem;
                font-weight: bold;
            }

            .toast-success .toast-icon {
                color: var(--clr-success);
            }

            .toast-error .toast-icon {
                color: var(--clr-danger);
            }

            .toast-warning .toast-icon {
                color: var(--clr-warning);
            }

            .toast-info .toast-icon {
                color: var(--clr-secondary);
            }

            .toast-message {
                font-size: 1rem;
                color: var(--txt-main);
            }

            @keyframes slide-in-up {
                from {
                    opacity: 0;
                    transform: translateY(20px);
                }
                to {
                    opacity: 1;
                    transform: translateY(0);
                }
            }

            @keyframes slide-out-up {
                from {
                    opacity: 1;
                    transform: translateY(0);
                }
                to {
                    opacity: 0;
                    transform: translateY(-20px);
                }
            }

            .slide-in-up {
                animation: slide-in-up 0.3s ease;
            }

            .loading-overlay {
                position: fixed;
                top: 0;
                left: 0;
                right: 0;
                bottom: 0;
                background: rgba(0, 0, 0, 0.7);
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
                z-index: 3000;
                backdrop-filter: blur(5px);
            }

            .loading-spinner {
                width: 60px;
                height: 60px;
                border: 4px solid var(--clr-border);
                border-top-color: var(--clr-primary);
                border-radius: 50%;
                animation: spin 1s linear infinite;
            }

            @keyframes spin {
                to {
                    transform: rotate(360deg);
                }
            }

            .loading-message {
                margin-top: 1rem;
                font-size: 1.1rem;
                color: white;
                font-weight: 600;
            }

            @keyframes fade-out {
                to {
                    opacity: 0;
                }
            }

            .completion-check {
                position: absolute;
                top: 1rem;
                right: 4rem;
                width: 30px;
                height: 30px;
                background: var(--clr-success);
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                color: white;
                font-weight: bold;
                font-size: 1.2rem;
                box-shadow: 0 2px 8px rgba(34, 197, 94, 0.4);
                animation: pop-in 0.3s ease;
            }

            @keyframes pop-in {
                from {
                    transform: scale(0);
                }
                to {
                    transform: scale(1);
                }
            }
        `;

        const styleSheet = createElement('style', { html: styles });
        document.head.appendChild(styleSheet);
    }

    // ============================================================================
    // FEATURE 21-23: RESPONSIVE INTERACTIONS
    // ============================================================================

    /**
     * Feature 21: Touch-friendly buttons
     * Feature 22: Mobile device menu
     * Feature 23: Portrait mode adaptation
     */
    class ResponsiveController {
        constructor() {
            this.isMobile = window.innerWidth <= 768;
            this.isTouch = 'ontouchstart' in window;
        }

        init() {
            this.enhanceButtons();
            this.createMobileMenu();
            this.handleOrientationChange();
            this.addResponsiveStyles();
        }

        /**
         * Enhance buttons for touch
         */
        enhanceButtons() {
            if (this.isTouch) {
                document.addEventListener('touchstart', (e) => {
                    const button = e.target.closest('button, .button, a[role="button"]');
                    if (button) {
                        button.classList.add('touch-active');
                    }
                });

                document.addEventListener('touchend', (e) => {
                    const button = e.target.closest('button, .button, a[role="button"]');
                    if (button) {
                        setTimeout(() => {
                            button.classList.remove('touch-active');
                        }, 150);
                    }
                });
            }
        }

        /**
         * Create mobile hamburger menu
         */
        createMobileMenu() {
            if (!this.isMobile) return;

            const nav = document.querySelector('nav');
            if (!nav) return;

            const hamburger = createElement('button', {
                classes: ['hamburger-menu'],
                attributes: {
                    'aria-label': '打开菜单',
                    'aria-expanded': 'false'
                },
                html: `
                    <span class="hamburger-line"></span>
                    <span class="hamburger-line"></span>
                    <span class="hamburger-line"></span>
                `
            });

            let isOpen = false;

            hamburger.addEventListener('click', () => {
                isOpen = !isOpen;
                nav.classList.toggle('mobile-open', isOpen);
                hamburger.classList.toggle('open', isOpen);
                hamburger.setAttribute('aria-expanded', isOpen);
                hamburger.setAttribute('aria-label', isOpen ? '关闭菜单' : '打开菜单');
            });

            // Close menu when clicking a link
            nav.querySelectorAll('a').forEach(link => {
                link.addEventListener('click', () => {
                    if (isOpen) {
                        isOpen = false;
                        nav.classList.remove('mobile-open');
                        hamburger.classList.remove('open');
                        hamburger.setAttribute('aria-expanded', 'false');
                        hamburger.setAttribute('aria-label', '打开菜单');
                    }
                });
            });

            nav.parentElement.insertBefore(hamburger, nav);
        }

        /**
         * Handle orientation changes
         */
        handleOrientationChange() {
            window.addEventListener('orientationchange', () => {
                // Recalculate layout
                this.isMobile = window.innerWidth <= 768;

                // Reload some features if needed
                showToast('屏幕方向已改变', 'info');
            });

            window.addEventListener('resize', debounce(() => {
                this.isMobile = window.innerWidth <= 768;
            }, CONFIG.DEBOUNCE_DELAY));
        }

        /**
         * Add responsive styles
         */
        addResponsiveStyles() {
            const styles = `
                /* Touch-friendly minimum sizes */
                button,
                .button,
                a[role="button"],
                input[type="checkbox"],
                input[type="radio"] {
                    min-width: 44px;
                    min-height: 44px;
                }

                .touch-active {
                    transform: scale(0.95);
                    opacity: 0.8;
                }

                /* Hamburger menu */
                .hamburger-menu {
                    display: none;
                    flex-direction: column;
                    justify-content: space-around;
                    width: 44px;
                    height: 44px;
                    background: var(--clr-card);
                    border: 2px solid var(--clr-border);
                    border-radius: 8px;
                    padding: 8px;
                    cursor: pointer;
                    z-index: 101;
                }

                .hamburger-line {
                    width: 100%;
                    height: 3px;
                    background: var(--txt-main);
                    border-radius: 2px;
                    transition: all 0.3s ease;
                }

                .hamburger-menu.open .hamburger-line:nth-child(1) {
                    transform: translateY(8px) rotate(45deg);
                }

                .hamburger-menu.open .hamburger-line:nth-child(2) {
                    opacity: 0;
                }

                .hamburger-menu.open .hamburger-line:nth-child(3) {
                    transform: translateY(-8px) rotate(-45deg);
                }

                @media (max-width: 768px) {
                    .hamburger-menu {
                        display: flex;
                        position: fixed;
                        top: 10px;
                        left: 10px;
                    }

                    nav {
                        position: fixed;
                        top: 0;
                        left: -100%;
                        width: 80%;
                        max-width: 300px;
                        height: 100vh;
                        background: var(--clr-surface);
                        border-right: 2px solid var(--clr-border);
                        padding: 70px 1rem 1rem;
                        transition: left 0.3s ease;
                        z-index: 100;
                        overflow-y: auto;
                        flex-direction: column !important;
                        justify-content: flex-start !important;
                        gap: 1rem !important;
                    }

                    nav.mobile-open {
                        left: 0;
                    }

                    nav a {
                        display: block;
                        padding: 1rem;
                        border-radius: 8px;
                        transition: background 0.3s ease;
                    }

                    nav a:hover,
                    nav a:focus {
                        background: var(--clr-card);
                    }

                    /* Tables scroll horizontally */
                    table {
                        display: block;
                        overflow-x: auto;
                        white-space: nowrap;
                    }

                    /* Code blocks scroll horizontally */
                    pre {
                        overflow-x: auto;
                    }

                    /* Grids become single column */
                    .grid-two,
                    .grid-three {
                        grid-template-columns: 1fr !important;
                    }

                    /* Adjust fixed elements */
                    .chapter-progress-bar {
                        bottom: 10px;
                        right: 10px;
                        left: 10px;
                        min-width: auto;
                    }

                    .theme-toggle-btn {
                        top: 10px;
                        right: 10px;
                        width: 44px;
                        height: 44px;
                    }

                    .font-size-control {
                        top: 64px;
                        right: 10px;
                    }

                    /* Toast container */
                    .toast-container {
                        left: 10px;
                        right: 10px;
                        transform: none;
                    }

                    .toast {
                        width: 100%;
                    }
                }

                /* Landscape mode optimizations */
                @media (orientation: landscape) and (max-height: 500px) {
                    .chapter-progress-bar {
                        display: none;
                    }

                    .theme-toggle-btn,
                    .font-size-control {
                        top: 5px;
                    }
                }
            `;

            const styleSheet = createElement('style', { html: styles });
            document.head.appendChild(styleSheet);
        }
    }

    // ============================================================================
    // FEATURE 24-26: ACCESSIBILITY
    // ============================================================================

    /**
     * Feature 24: Keyboard navigation
     * Feature 25: Screen reader support
     * Feature 26: Focus indicators
     */
    class AccessibilityController {
        constructor() {
            this.focusableElements = [];
        }

        init() {
            this.setupKeyboardNavigation();
            this.enhanceScreenReaderSupport();
            this.improveFocusIndicators();
            this.addA11yStyles();
        }

        /**
         * Setup keyboard navigation
         */
        setupKeyboardNavigation() {
            // Tab navigation
            document.addEventListener('keydown', (e) => {
                // Escape key closes modals/tooltips
                if (e.key === 'Escape') {
                    this.closeActiveModals();
                }

                // Enter/Space on buttons
                if (e.key === 'Enter' || e.key === ' ') {
                    const button = e.target.closest('button, [role="button"]');
                    if (button && e.key === ' ') {
                        e.preventDefault();
                        button.click();
                    }
                }

                // Arrow keys for sliders
                if (e.target.matches('input[type="range"]')) {
                    if (e.key === 'ArrowLeft' || e.key === 'ArrowDown') {
                        e.preventDefault();
                        e.target.stepDown();
                        e.target.dispatchEvent(new Event('input', { bubbles: true }));
                    } else if (e.key === 'ArrowRight' || e.key === 'ArrowUp') {
                        e.preventDefault();
                        e.target.stepUp();
                        e.target.dispatchEvent(new Event('input', { bubbles: true }));
                    }
                }
            });

            // Skip to main content link
            this.createSkipLink();
        }

        /**
         * Create skip to main content link
         */
        createSkipLink() {
            const skipLink = createElement('a', {
                classes: ['skip-link'],
                attributes: {
                    href: '#main-content'
                },
                text: '跳转到主要内容'
            });

            skipLink.addEventListener('click', (e) => {
                e.preventDefault();
                const main = document.querySelector('main, #main-content, [role="main"]');
                if (main) {
                    main.setAttribute('tabindex', '-1');
                    main.focus();
                    main.scrollIntoView({ behavior: 'smooth' });
                }
            });

            document.body.insertBefore(skipLink, document.body.firstChild);
        }

        /**
         * Close active modals and tooltips
         */
        closeActiveModals() {
            // Close tooltips
            if (STATE.activeTooltip) {
                STATE.activeTooltip.remove();
                STATE.activeTooltip = null;
            }

            // Close comparison views
            document.querySelectorAll('.comparison-view:not(.hidden)').forEach(view => {
                view.classList.add('hidden');
                const button = view.previousElementSibling;
                if (button) {
                    button.textContent = '查看效果对比';
                }
            });
        }

        /**
         * Enhance screen reader support
         */
        enhanceScreenReaderSupport() {
            // Add ARIA labels to code blocks
            document.querySelectorAll('pre code').forEach((code, index) => {
                const pre = code.parentElement;
                pre.setAttribute('role', 'region');
                pre.setAttribute('aria-label', `代码示例 ${index + 1}`);
            });

            // Add ARIA labels to tables
            document.querySelectorAll('table').forEach((table, index) => {
                if (!table.hasAttribute('aria-label')) {
                    table.setAttribute('aria-label', `数据表格 ${index + 1}`);
                }
            });

            // Add ARIA labels to charts
            document.querySelectorAll('[data-chart]').forEach((chart, index) => {
                const type = chart.getAttribute('data-chart');
                chart.setAttribute('role', 'img');
                chart.setAttribute('aria-label', `${type}图表 ${index + 1}`);
            });

            // Live regions for progress updates
            const liveRegion = createElement('div', {
                attributes: {
                    'aria-live': 'polite',
                    'aria-atomic': 'true',
                    'class': 'sr-only'
                }
            });
            document.body.appendChild(liveRegion);
            this.liveRegion = liveRegion;

            // Announce progress updates
            const originalUpdateProgress = updateProgress;
            window.updateProgress = (action, value) => {
                originalUpdateProgress(action, value);
                const progress = STATE.chapterProgress[STATE.currentChapter];
                if (progress) {
                    this.liveRegion.textContent = `进度更新: ${Math.round(progress.percentage)}%完成`;
                }
            };
        }

        /**
         * Improve focus indicators
         */
        improveFocusIndicators() {
            // Enhanced focus styles are in CSS

            // Track focus for keyboard users
            let isKeyboardUser = false;

            document.addEventListener('keydown', (e) => {
                if (e.key === 'Tab') {
                    isKeyboardUser = true;
                    document.body.classList.add('keyboard-user');
                }
            });

            document.addEventListener('mousedown', () => {
                isKeyboardUser = false;
                document.body.classList.remove('keyboard-user');
            });
        }

        /**
         * Add accessibility styles
         */
        addA11yStyles() {
            const styles = `
                /* Screen reader only */
                .sr-only {
                    position: absolute;
                    width: 1px;
                    height: 1px;
                    padding: 0;
                    margin: -1px;
                    overflow: hidden;
                    clip: rect(0, 0, 0, 0);
                    white-space: nowrap;
                    border: 0;
                }

                /* Skip link */
                .skip-link {
                    position: absolute;
                    top: -40px;
                    left: 0;
                    background: var(--clr-primary);
                    color: white;
                    padding: 8px 16px;
                    text-decoration: none;
                    font-weight: bold;
                    z-index: 10000;
                    border-radius: 0 0 4px 0;
                }

                .skip-link:focus {
                    top: 0;
                }

                /* Enhanced focus indicators */
                body.keyboard-user *:focus {
                    outline: 3px solid var(--clr-primary);
                    outline-offset: 2px;
                }

                body:not(.keyboard-user) *:focus {
                    outline: none;
                }

                /* High contrast focus for interactive elements */
                button:focus-visible,
                a:focus-visible,
                input:focus-visible,
                select:focus-visible,
                textarea:focus-visible,
                [role="button"]:focus-visible {
                    outline: 3px solid var(--clr-primary);
                    outline-offset: 2px;
                    box-shadow: 0 0 0 5px rgba(79, 70, 229, 0.2);
                }

                /* Ensure sufficient color contrast */
                @media (prefers-contrast: high) {
                    :root {
                        --clr-primary: #5856d6;
                        --clr-success: #28cd41;
                        --clr-danger: #ff3b30;
                        --clr-warning: #ffcc00;
                        --txt-main: #000000;
                        --txt-muted: #333333;
                    }

                    [data-theme="dark"] {
                        --txt-main: #ffffff;
                        --txt-muted: #cccccc;
                    }
                }

                /* Respect reduced motion preferences */
                @media (prefers-reduced-motion: reduce) {
                    *,
                    *::before,
                    *::after {
                        animation-duration: 0.01ms !important;
                        animation-iteration-count: 1 !important;
                        transition-duration: 0.01ms !important;
                    }
                }

                /* Better focus for comparison toggle */
                .comparison-toggle-btn:focus-visible {
                    transform: translateY(-4px);
                    box-shadow: 0 0 0 4px rgba(79, 70, 229, 0.3),
                                0 6px 16px rgba(79, 70, 229, 0.4);
                }

                /* Accessible tooltips */
                [title] {
                    cursor: help;
                }

                /* Larger touch targets on mobile */
                @media (max-width: 768px) {
                    button,
                    a[role="button"],
                    .button {
                        min-height: 48px;
                        padding: 12px 16px;
                    }
                }
            `;

            const styleSheet = createElement('style', { html: styles });
            document.head.appendChild(styleSheet);
        }
    }

    // ============================================================================
    // INITIALIZATION
    // ============================================================================

    /**
     * Initialize all features
     */
    function init() {
        // Load saved state
        STATE.theme = getStoredData(CONFIG.THEME_KEY, 'dark');
        STATE.fontSize = getStoredData(CONFIG.FONT_SIZE_KEY, 16);
        STATE.chapterProgress = getStoredData(CONFIG.PROGRESS_KEY, {});
        STATE.badges = getStoredData(CONFIG.BADGES_KEY, []);

        // Detect current chapter
        STATE.currentChapter = detectChapter();

        // Initialize all controllers
        const codeBlockEnhancer = new CodeBlockEnhancer();
        codeBlockEnhancer.init();

        const chartAnimator = new ChartAnimator();
        chartAnimator.init();

        const parameterController = new ParameterController();
        parameterController.init();

        const comparisonController = new ComparisonController();
        comparisonController.init();

        const themeController = new ThemeController();
        themeController.init();

        const responsiveController = new ResponsiveController();
        responsiveController.init();

        const accessibilityController = new AccessibilityController();
        accessibilityController.init();

        // Add global styles
        addThemeControlStyles();
        addFeedbackStyles();

        // Initialize progress tracking
        updateProgressUI();
        updateBadgeDisplay();

        // Show welcome message
        setTimeout(() => {
            showToast('交互增强功能已启用', 'success');
        }, 500);

        console.log('Interactive Enhancements Library v1.0.0 initialized');
    }

    /**
     * Detect current chapter from URL or title
     */
    function detectChapter() {
        const path = window.location.pathname;
        const match = path.match(/chapter(\d+)/i) || path.match(/quiz/i);

        if (match) {
            return match[0].toLowerCase();
        }

        const title = document.title;
        const titleMatch = title.match(/第\s*(\d+)\s*章/);
        if (titleMatch) {
            return `chapter${titleMatch[1]}`;
        }

        if (title.includes('quiz') || title.includes('测验')) {
            return 'quiz';
        }

        return 'unknown';
    }

    // ============================================================================
    // PUBLIC API
    // ============================================================================

    // Expose public methods
    window.InteractiveEnhancements = {
        init,
        showToast,
        showLoading,
        hideLoading,
        updateProgress,
        checkBadges,
        getState: () => ({ ...STATE }),
        getConfig: () => ({ ...CONFIG })
    };

    // Auto-initialize when DOM is ready
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }

})();
