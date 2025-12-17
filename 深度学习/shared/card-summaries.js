/**
 * ========================================
 * 深度学习课程 - 卡片总结组件库
 * Card Summary Components for Deep Learning Course
 * ========================================
 *
 * 包含：卡片生成器、卡片动画、折叠展开、知识卡片
 * Version: 1.0.0
 * Last Updated: 2024-12-16
 */

// ========================================
// 1. 卡片生成器 (Card Generator)
// ========================================

class CardGenerator {
    /**
     * 创建信息卡片
     * @param {Object} options - 配置选项
     * @param {string} options.containerId - 容器ID
     * @param {string} options.title - 卡片标题
     * @param {string} options.content - 卡片内容
     * @param {string} options.type - 卡片类型 ('info', 'warning', 'success', 'error', 'tip')
     * @param {string} options.icon - 图标emoji
     * @param {boolean} options.collapsible - 是否可折叠
     * @param {boolean} options.expanded - 初始是否展开
     */
    constructor(options) {
        this.container = document.getElementById(options.containerId);
        this.title = options.title || '';
        this.content = options.content || '';
        this.type = options.type || 'info';
        this.icon = options.icon || this.getDefaultIcon(this.type);
        this.collapsible = options.collapsible !== false;
        this.expanded = options.expanded !== false;

        this.id = `card-${Date.now()}`;
        this.render();
    }

    getDefaultIcon(type) {
        const icons = {
            info: 'ℹ️',
            warning: '⚠️',
            success: '✅',
            error: '❌',
            tip: '💡'
        };
        return icons[type] || 'ℹ️';
    }

    render() {
        const expandedClass = this.expanded ? 'expanded' : 'collapsed';
        const collapsibleClass = this.collapsible ? 'collapsible' : '';

        const cardHtml = `
            <div class="info-card ${this.type} ${collapsibleClass} ${expandedClass}" id="${this.id}">
                <div class="card-header">
                    <div class="card-icon">${this.icon}</div>
                    <h3 class="card-title">${this.title}</h3>
                    ${this.collapsible ? '<button class="collapse-btn" aria-label="折叠/展开">▼</button>' : ''}
                </div>
                <div class="card-content">${this.content}</div>
            </div>
        `;

        this.container.innerHTML += cardHtml;
        this.element = document.getElementById(this.id);

        if (this.collapsible) {
            this.attachCollapseEvent();
        }
    }

    attachCollapseEvent() {
        const btn = this.element.querySelector('.collapse-btn');
        btn.addEventListener('click', () => this.toggle());
    }

    toggle() {
        this.expanded = !this.expanded;
        if (this.expanded) {
            this.expand();
        } else {
            this.collapse();
        }
    }

    expand() {
        this.element.classList.remove('collapsed');
        this.element.classList.add('expanded');
        const btn = this.element.querySelector('.collapse-btn');
        if (btn) btn.textContent = '▼';
    }

    collapse() {
        this.element.classList.remove('expanded');
        this.element.classList.add('collapsed');
        const btn = this.element.querySelector('.collapse-btn');
        if (btn) btn.textContent = '▶';
    }

    updateContent(newContent) {
        const contentElement = this.element.querySelector('.card-content');
        contentElement.innerHTML = newContent;
    }

    remove() {
        if (this.element) {
            this.element.remove();
        }
    }
}

// ========================================
// 2. 知识点卡片 (Knowledge Point Card)
// ========================================

class KnowledgeCard {
    /**
     * 创建知识点卡片
     * @param {Object} options - 配置选项
     * @param {string} options.containerId - 容器ID
     * @param {string} options.title - 标题
     * @param {string} options.summary - 一句话总结
     * @param {Array} options.keyPoints - 关键点数组
     * @param {string} options.example - 示例代码或文本
     * @param {string} options.difficulty - 难度 ('beginner', 'intermediate', 'advanced')
     */
    constructor(options) {
        this.container = document.getElementById(options.containerId);
        this.title = options.title || '';
        this.summary = options.summary || '';
        this.keyPoints = options.keyPoints || [];
        this.example = options.example || '';
        this.difficulty = options.difficulty || 'beginner';

        this.id = `knowledge-card-${Date.now()}`;
        this.render();
    }

    render() {
        const difficultyColors = {
            beginner: '#22c55e',
            intermediate: '#f59e0b',
            advanced: '#ef4444'
        };

        const difficultyLabels = {
            beginner: '入门',
            intermediate: '中级',
            advanced: '高级'
        };

        const keyPointsHtml = this.keyPoints.map(point => `
            <li class="key-point">
                <span class="key-point-bullet">✓</span>
                <span class="key-point-text">${point}</span>
            </li>
        `).join('');

        const exampleHtml = this.example ? `
            <div class="card-example">
                <div class="example-header">示例：</div>
                <pre><code>${this.escapeHtml(this.example)}</code></pre>
            </div>
        ` : '';

        const cardHtml = `
            <div class="knowledge-card" id="${this.id}">
                <div class="knowledge-card-header">
                    <h3 class="knowledge-card-title">${this.title}</h3>
                    <span class="difficulty-badge" style="background: ${difficultyColors[this.difficulty]}">
                        ${difficultyLabels[this.difficulty]}
                    </span>
                </div>
                <div class="knowledge-card-summary">
                    <strong>一句话：</strong>${this.summary}
                </div>
                <div class="knowledge-card-points">
                    <ul class="key-points-list">
                        ${keyPointsHtml}
                    </ul>
                </div>
                ${exampleHtml}
            </div>
        `;

        this.container.innerHTML += cardHtml;
        this.element = document.getElementById(this.id);
    }

    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    remove() {
        if (this.element) {
            this.element.remove();
        }
    }
}

// ========================================
// 3. 对比卡片 (Comparison Card)
// ========================================

class ComparisonCard {
    /**
     * 创建对比卡片
     * @param {Object} options - 配置选项
     * @param {string} options.containerId - 容器ID
     * @param {string} options.title - 标题
     * @param {Object} options.optionA - 选项A配置
     * @param {Object} options.optionB - 选项B配置
     */
    constructor(options) {
        this.container = document.getElementById(options.containerId);
        this.title = options.title || '对比';
        this.optionA = options.optionA || {};
        this.optionB = options.optionB || {};

        this.id = `comparison-card-${Date.now()}`;
        this.render();
    }

    render() {
        const renderOption = (option, side) => {
            const prosHtml = (option.pros || []).map(pro => `
                <li class="pro-item">✓ ${pro}</li>
            `).join('');

            const consHtml = (option.cons || []).map(con => `
                <li class="con-item">✗ ${con}</li>
            `).join('');

            return `
                <div class="comparison-option ${side}">
                    <div class="option-header">
                        <h4 class="option-title">${option.title || '选项'}</h4>
                        ${option.badge ? `<span class="option-badge">${option.badge}</span>` : ''}
                    </div>
                    <div class="option-description">${option.description || ''}</div>
                    ${prosHtml ? `
                        <div class="option-pros">
                            <strong class="pros-title">优点：</strong>
                            <ul class="pros-list">${prosHtml}</ul>
                        </div>
                    ` : ''}
                    ${consHtml ? `
                        <div class="option-cons">
                            <strong class="cons-title">缺点：</strong>
                            <ul class="cons-list">${consHtml}</ul>
                        </div>
                    ` : ''}
                </div>
            `;
        };

        const cardHtml = `
            <div class="comparison-card" id="${this.id}">
                <h3 class="comparison-card-title">${this.title}</h3>
                <div class="comparison-content">
                    ${renderOption(this.optionA, 'left')}
                    <div class="comparison-vs">
                        <span class="vs-text">VS</span>
                    </div>
                    ${renderOption(this.optionB, 'right')}
                </div>
            </div>
        `;

        this.container.innerHTML += cardHtml;
        this.element = document.getElementById(this.id);
    }

    remove() {
        if (this.element) {
            this.element.remove();
        }
    }
}

// ========================================
// 4. 时间线卡片 (Timeline Card)
// ========================================

class TimelineCard {
    /**
     * 创建时间线卡片
     * @param {Object} options - 配置选项
     * @param {string} options.containerId - 容器ID
     * @param {Array} options.events - 事件数组
     */
    constructor(options) {
        this.container = document.getElementById(options.containerId);
        this.events = options.events || [];

        this.id = `timeline-card-${Date.now()}`;
        this.render();
    }

    render() {
        const eventsHtml = this.events.map((event, index) => `
            <div class="timeline-event" style="animation-delay: ${index * 0.1}s">
                <div class="timeline-marker">
                    <div class="timeline-dot"></div>
                    ${index < this.events.length - 1 ? '<div class="timeline-line"></div>' : ''}
                </div>
                <div class="timeline-content">
                    <div class="timeline-date">${event.date}</div>
                    <h4 class="timeline-title">${event.title}</h4>
                    <p class="timeline-description">${event.description}</p>
                    ${event.details ? `<div class="timeline-details">${event.details}</div>` : ''}
                </div>
            </div>
        `).join('');

        const cardHtml = `
            <div class="timeline-card" id="${this.id}">
                <div class="timeline-container">
                    ${eventsHtml}
                </div>
            </div>
        `;

        this.container.innerHTML += cardHtml;
        this.element = document.getElementById(this.id);
    }

    addEvent(event) {
        this.events.push(event);
        this.render();
    }

    remove() {
        if (this.element) {
            this.element.remove();
        }
    }
}

// ========================================
// 5. 卡片动画库 (Card Animations)
// ========================================

const CardAnimations = {
    /**
     * 淡入动画
     */
    fadeIn(element) {
        element.style.opacity = '0';
        element.style.transform = 'translateY(20px)';
        setTimeout(() => {
            element.style.transition = 'all 0.5s ease';
            element.style.opacity = '1';
            element.style.transform = 'translateY(0)';
        }, 50);
    },

    /**
     * 缩放进入
     */
    scaleIn(element) {
        element.style.opacity = '0';
        element.style.transform = 'scale(0.8)';
        setTimeout(() => {
            element.style.transition = 'all 0.5s cubic-bezier(0.34, 1.56, 0.64, 1)';
            element.style.opacity = '1';
            element.style.transform = 'scale(1)';
        }, 50);
    },

    /**
     * 滑入动画
     */
    slideIn(element, direction = 'left') {
        const translations = {
            left: 'translateX(-100%)',
            right: 'translateX(100%)',
            top: 'translateY(-100%)',
            bottom: 'translateY(100%)'
        };

        element.style.opacity = '0';
        element.style.transform = translations[direction];
        setTimeout(() => {
            element.style.transition = 'all 0.6s cubic-bezier(0.25, 0.46, 0.45, 0.94)';
            element.style.opacity = '1';
            element.style.transform = 'translate(0, 0)';
        }, 50);
    },

    /**
     * 翻转进入
     */
    flipIn(element) {
        element.style.opacity = '0';
        element.style.transform = 'rotateY(-90deg)';
        element.style.transformStyle = 'preserve-3d';
        setTimeout(() => {
            element.style.transition = 'all 0.6s ease';
            element.style.opacity = '1';
            element.style.transform = 'rotateY(0deg)';
        }, 50);
    },

    /**
     * 高亮闪烁
     */
    highlight(element) {
        element.style.transition = 'box-shadow 0.3s ease';
        element.style.boxShadow = '0 0 30px rgba(139, 92, 246, 0.6)';
        setTimeout(() => {
            element.style.boxShadow = '';
        }, 1000);
    },

    /**
     * 抖动吸引注意
     */
    shake(element) {
        element.style.animation = 'shake 0.5s ease';
        setTimeout(() => {
            element.style.animation = '';
        }, 500);
    }
};

// ========================================
// 6. 卡片工具函数 (Card Utilities)
// ========================================

const CardUtils = {
    /**
     * 创建快速提示卡片
     */
    quickTip(tip, containerId) {
        return new CardGenerator({
            containerId,
            title: '💡 小提示',
            content: tip,
            type: 'tip',
            collapsible: false
        });
    },

    /**
     * 创建警告卡片
     */
    warning(message, containerId) {
        return new CardGenerator({
            containerId,
            title: '⚠️ 注意',
            content: message,
            type: 'warning',
            collapsible: false
        });
    },

    /**
     * 创建成功卡片
     */
    success(message, containerId) {
        return new CardGenerator({
            containerId,
            title: '✅ 成功',
            content: message,
            type: 'success',
            collapsible: false
        });
    },

    /**
     * 创建批量卡片
     */
    createBatch(cards, containerId) {
        cards.forEach((cardConfig, index) => {
            setTimeout(() => {
                const card = new CardGenerator({
                    containerId,
                    ...cardConfig
                });
                CardAnimations.fadeIn(card.element);
            }, index * 150);
        });
    },

    /**
     * 创建知识点卡片网格
     */
    createKnowledgeGrid(knowledgePoints, containerId) {
        const container = document.getElementById(containerId);
        container.innerHTML = '<div class="knowledge-grid"></div>';
        const grid = container.querySelector('.knowledge-grid');

        knowledgePoints.forEach((point, index) => {
            const cardContainer = document.createElement('div');
            cardContainer.id = `knowledge-grid-item-${index}`;
            grid.appendChild(cardContainer);

            setTimeout(() => {
                const card = new KnowledgeCard({
                    containerId: cardContainer.id,
                    ...point
                });
                CardAnimations.scaleIn(card.element);
            }, index * 100);
        });
    }
};

// ========================================
// 导出所有组件
// ========================================

if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        CardGenerator,
        KnowledgeCard,
        ComparisonCard,
        TimelineCard,
        CardAnimations,
        CardUtils
    };
}
