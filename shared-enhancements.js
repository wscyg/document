/**
 * =====================================================
 * 深度学习 & NLP 教学系统 - 增强工具库
 * World-Class Learning Enhancement Framework
 * =====================================================
 *
 * 核心功能:
 * 1. 世界级"为什么"讲解框架
 * 2. 引导思考的交互组件
 * 3. 安全的事件处理系统
 * 4. 渐进式学习路径
 * =====================================================
 */

// ============ 1. 事件处理系统 (解决腾讯云onclick失效) ============

/**
 * 安全的事件绑定函数 - 替代onclick
 * @param {string} selector - CSS选择器
 * @param {string} eventType - 事件类型
 * @param {Function} handler - 事件处理函数
 * @param {Object} options - 选项 (once, capture等)
 */
function safeAddEvent(selector, eventType, handler, options = {}) {
    // 支持延迟绑定 (DOM还未加载时)
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', () => {
            bindEvents(selector, eventType, handler, options);
        });
    } else {
        bindEvents(selector, eventType, handler, options);
    }
}

function bindEvents(selector, eventType, handler, options) {
    const elements = document.querySelectorAll(selector);
    elements.forEach(el => {
        el.addEventListener(eventType, handler, options);
    });
}

/**
 * 委托事件 - 更高效的事件处理
 */
function delegateEvent(parentSelector, targetSelector, eventType, handler) {
    document.addEventListener(eventType, (e) => {
        const target = e.target.closest(targetSelector);
        if (target && document.querySelector(parentSelector).contains(target)) {
            handler.call(target, e);
        }
    });
}

// ============ 2. "为什么"讲解框架 ============

/**
 * 创建"为什么"讲解组件
 * @param {Object} config - 配置对象
 * @returns {string} HTML字符串
 */
function createWhyExplanation(config) {
    const {
        question,      // 核心问题
        problem,       // 要解决的问题
        solution,      // 解决方案
        insight,       // 深层洞察
        analogy,       // 类比说明
        visualization, // 可视化内容
        thinkingPath   // 思考路径
    } = config;

    return `
        <div class="why-framework">
            <!-- 核心问题 -->
            <div class="why-question">
                <div class="why-icon">🤔</div>
                <h3>${question}</h3>
            </div>

            <!-- 思维路径 -->
            ${thinkingPath ? `
                <div class="thinking-path">
                    <div class="path-title">💭 让我们一步步思考</div>
                    ${thinkingPath.map((step, i) => `
                        <div class="thinking-step">
                            <div class="step-number">${i + 1}</div>
                            <div class="step-content">
                                <div class="step-title">${step.title}</div>
                                <div class="step-desc">${step.description}</div>
                                ${step.example ? `<div class="step-example">例: ${step.example}</div>` : ''}
                            </div>
                        </div>
                    `).join('')}
                </div>
            ` : ''}

            <!-- 问题 → 解决方案 -->
            <div class="why-flow">
                <div class="why-problem">
                    <div class="flow-label">❌ 问题</div>
                    <div class="flow-content">${problem}</div>
                </div>
                <div class="flow-arrow">→</div>
                <div class="why-solution">
                    <div class="flow-label">✅ 解决方案</div>
                    <div class="flow-content">${solution}</div>
                </div>
            </div>

            <!-- 类比说明 -->
            ${analogy ? `
                <div class="why-analogy">
                    <div class="analogy-icon">💡</div>
                    <div class="analogy-title">通俗理解</div>
                    <div class="analogy-content">${analogy}</div>
                </div>
            ` : ''}

            <!-- 可视化 -->
            ${visualization ? `
                <div class="why-visualization">
                    ${visualization}
                </div>
            ` : ''}

            <!-- 深层洞察 -->
            <div class="why-insight">
                <div class="insight-icon">🎯</div>
                <div class="insight-title">核心洞察</div>
                <div class="insight-content">${insight}</div>
            </div>
        </div>
    `;
}

// ============ 3. 交互式思考组件 ============

/**
 * 创建交互式思考题
 */
function createThinkingChallenge(config) {
    const { question, hints, answer, explanation } = config;
    const id = `thinking-${Math.random().toString(36).substr(2, 9)}`;

    return `
        <div class="thinking-challenge" data-id="${id}">
            <div class="challenge-header">
                <span class="challenge-icon">🧠</span>
                <span class="challenge-label">思考挑战</span>
            </div>
            <div class="challenge-question">${question}</div>

            <!-- 提示系统 -->
            ${hints && hints.length > 0 ? `
                <div class="hint-system">
                    <button class="hint-btn" data-challenge-id="${id}">
                        💡 需要提示？(${hints.length}个)
                    </button>
                    <div class="hints-container hidden">
                        ${hints.map((hint, i) => `
                            <div class="hint hint-${i + 1}">
                                <span class="hint-label">提示 ${i + 1}:</span>
                                <span class="hint-text">${hint}</span>
                            </div>
                        `).join('')}
                    </div>
                </div>
            ` : ''}

            <!-- 答案区域 -->
            <div class="answer-section">
                <button class="reveal-answer-btn" data-challenge-id="${id}">
                    🔍 查看答案
                </button>
                <div class="answer-content hidden">
                    <div class="answer-label">✅ 答案:</div>
                    <div class="answer-text">${answer}</div>
                    ${explanation ? `
                        <div class="answer-explanation">
                            <div class="explanation-label">💡 详细解释:</div>
                            <div class="explanation-text">${explanation}</div>
                        </div>
                    ` : ''}
                </div>
            </div>
        </div>
    `;
}

/**
 * 初始化思考挑战交互
 */
function initThinkingChallenges() {
    // 提示按钮
    delegateEvent('body', '.hint-btn', 'click', function() {
        const container = this.nextElementSibling;
        container.classList.toggle('hidden');
        this.textContent = container.classList.contains('hidden')
            ? this.textContent.replace('隐藏', '需要')
            : this.textContent.replace('需要', '隐藏');
    });

    // 答案按钮
    delegateEvent('body', '.reveal-answer-btn', 'click', function() {
        const answerContent = this.nextElementSibling;
        answerContent.classList.toggle('hidden');
        this.textContent = answerContent.classList.contains('hidden')
            ? '🔍 查看答案'
            : '🙈 隐藏答案';
    });
}

// ============ 4. 渐进式概念展开 ============

/**
 * 创建可展开的概念卡片
 */
function createExpandableConcept(config) {
    const { title, summary, details, examples, why } = config;
    const id = `concept-${Math.random().toString(36).substr(2, 9)}`;

    return `
        <div class="expandable-concept" data-id="${id}">
            <div class="concept-header">
                <div class="concept-title">
                    <span class="expand-icon">▶</span>
                    <h4>${title}</h4>
                </div>
                <div class="concept-summary">${summary}</div>
            </div>

            <div class="concept-details hidden">
                <!-- 详细说明 -->
                <div class="concept-explanation">${details}</div>

                <!-- 为什么重要 -->
                ${why ? `
                    <div class="concept-why">
                        <div class="why-label">🎯 为什么这个概念重要?</div>
                        <div class="why-text">${why}</div>
                    </div>
                ` : ''}

                <!-- 示例 -->
                ${examples && examples.length > 0 ? `
                    <div class="concept-examples">
                        <div class="examples-label">📝 示例</div>
                        ${examples.map(example => `
                            <div class="example-item">
                                <div class="example-title">${example.title}</div>
                                <div class="example-content">${example.content}</div>
                            </div>
                        `).join('')}
                    </div>
                ` : ''}
            </div>
        </div>
    `;
}

/**
 * 初始化可展开概念
 */
function initExpandableConcepts() {
    delegateEvent('body', '.concept-header', 'click', function() {
        const concept = this.closest('.expandable-concept');
        const details = concept.querySelector('.concept-details');
        const icon = concept.querySelector('.expand-icon');

        details.classList.toggle('hidden');
        icon.textContent = details.classList.contains('hidden') ? '▶' : '▼';

        // 平滑滚动
        if (!details.classList.contains('hidden')) {
            setTimeout(() => {
                details.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
            }, 100);
        }
    });
}

// ============ 5. 进度追踪系统 ============

/**
 * 学习进度追踪
 */
class LearningProgress {
    constructor(chapterKey) {
        this.key = `learning_progress_${chapterKey}`;
        this.progress = this.load();
    }

    load() {
        try {
            return JSON.parse(localStorage.getItem(this.key)) || {
                completedSections: [],
                thinkingAnswered: [],
                lastVisit: Date.now()
            };
        } catch {
            return { completedSections: [], thinkingAnswered: [], lastVisit: Date.now() };
        }
    }

    save() {
        this.progress.lastVisit = Date.now();
        localStorage.setItem(this.key, JSON.stringify(this.progress));
    }

    markSectionComplete(sectionId) {
        if (!this.progress.completedSections.includes(sectionId)) {
            this.progress.completedSections.push(sectionId);
            this.save();
            this.showCompletionBadge(sectionId);
        }
    }

    markThinkingAnswered(questionId) {
        if (!this.progress.thinkingAnswered.includes(questionId)) {
            this.progress.thinkingAnswered.push(questionId);
            this.save();
        }
    }

    getProgress() {
        return {
            completion: this.progress.completedSections.length,
            thinkingScore: this.progress.thinkingAnswered.length
        };
    }

    showCompletionBadge(sectionId) {
        const badge = document.createElement('div');
        badge.className = 'completion-badge';
        badge.innerHTML = '✅ 已完成';
        badge.style.cssText = `
            position: fixed;
            top: 100px;
            right: 20px;
            background: linear-gradient(135deg, #22c55e, #16a34a);
            color: white;
            padding: 1rem 1.5rem;
            border-radius: 0.5rem;
            box-shadow: 0 10px 30px rgba(34, 197, 94, 0.3);
            z-index: 9999;
            animation: slideInRight 0.5s ease, fadeOut 0.5s ease 2.5s;
        `;
        document.body.appendChild(badge);
        setTimeout(() => badge.remove(), 3000);
    }
}

// ============ 6. 初始化系统 ============

/**
 * 初始化所有增强功能
 */
function initEnhancements(chapterKey) {
    // 初始化交互组件
    initThinkingChallenges();
    initExpandableConcepts();

    // 初始化进度追踪
    const progress = new LearningProgress(chapterKey);

    // 监听滚动,自动标记完成
    initScrollTracking(progress);

    // 添加返回顶部按钮
    addBackToTop();

    console.log('✨ 学习增强系统已启动');
    console.log('📊 学习进度:', progress.getProgress());
}

/**
 * 滚动追踪
 */
function initScrollTracking(progress) {
    const sections = document.querySelectorAll('[data-section-id]');
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting && entry.intersectionRatio > 0.7) {
                const sectionId = entry.target.dataset.sectionId;
                progress.markSectionComplete(sectionId);
            }
        });
    }, { threshold: 0.7 });

    sections.forEach(section => observer.observe(section));
}

/**
 * 返回顶部按钮
 */
function addBackToTop() {
    const button = document.createElement('button');
    button.className = 'back-to-top hidden';
    button.innerHTML = '↑';
    button.setAttribute('aria-label', '返回顶部');
    document.body.appendChild(button);

    window.addEventListener('scroll', () => {
        if (window.scrollY > 300) {
            button.classList.remove('hidden');
        } else {
            button.classList.add('hidden');
        }
    });

    button.addEventListener('click', () => {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    });
}

// ============ 7. 导出 ============

window.EnhancedLearning = {
    safeAddEvent,
    delegateEvent,
    createWhyExplanation,
    createThinkingChallenge,
    createExpandableConcept,
    initEnhancements,
    LearningProgress
};

// 自动初始化(如果页面指定了章节key)
if (document.body.dataset.chapterKey) {
    initEnhancements(document.body.dataset.chapterKey);
}