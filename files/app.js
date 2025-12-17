// ==================== AI智教项目 - 优化版JavaScript ====================
// 作者: AI智教团队
// 版本: 2.0
// 最后更新: 2025-01-07

// ==================== 全局配置和常量 ====================
const CONFIG = {
    STORAGE_KEY: 'ai-zhijiao-progress',
    THEME_KEY: 'ai-zhijiao-theme',
    TOTAL_CHAPTERS: 12,
    TOAST_DURATION: 3000,
    CHATBOT_RESPONSE_DELAY: 1000,
    SEARCH_DEBOUNCE_DELAY: 300
};

// ==================== 工具函数 ====================

/**
 * 防抖函数 - 优化搜索性能
 * @param {Function} func - 要执行的函数
 * @param {number} wait - 等待时间(ms)
 * @returns {Function} 防抖后的函数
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
 * 节流函数 - 优化滚动性能
 * @param {Function} func - 要执行的函数
 * @param {number} limit - 限制时间(ms)
 * @returns {Function} 节流后的函数
 */
function throttle(func, limit) {
    let inThrottle;
    return function(...args) {
        if (!inThrottle) {
            func.apply(this, args);
            inThrottle = true;
            setTimeout(() => inThrottle = false, limit);
        }
    };
}

/**
 * 安全的本地存储操作
 */
const SafeStorage = {
    get(key) {
        try {
            const item = localStorage.getItem(key);
            return item ? JSON.parse(item) : null;
        } catch (e) {
            console.error(`❌ 读取存储失败 (${key}):`, e);
            return null;
        }
    },
    
    set(key, value) {
        try {
            localStorage.setItem(key, JSON.stringify(value));
            return true;
        } catch (e) {
            console.error(`❌ 写入存储失败 (${key}):`, e);
            if (e.name === 'QuotaExceededError') {
                showToast('存储空间已满，请清理浏览器数据', 'error', 4000);
            }
            return false;
        }
    },
    
    remove(key) {
        try {
            localStorage.removeItem(key);
            return true;
        } catch (e) {
            console.error(`❌ 删除存储失败 (${key}):`, e);
            return false;
        }
    }
};

// ==================== Toast通知系统 ====================
function showToast(message, type = 'info', duration = CONFIG.TOAST_DURATION) {
    const container = document.getElementById('toast-container');
    if (!container) {
        console.error('❌ Toast容器未找到');
        return;
    }

    const icons = {
        success: '✅',
        info: '💡',
        warning: '⚠️',
        error: '❌'
    };

    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;
    toast.innerHTML = `
        <span class="toast-icon">${icons[type]}</span>
        <span class="toast-message">${message}</span>
        <span class="toast-close" onclick="this.parentElement.remove()">×</span>
        <div class="toast-progress"></div>
    `;

    container.appendChild(toast);

    // 触发显示动画
    requestAnimationFrame(() => {
        toast.classList.add('show');
    });

    // 自动消失
    const autoHide = setTimeout(() => {
        toast.classList.remove('show');
        setTimeout(() => toast.remove(), 300);
    }, duration);

    // 点击关闭
    toast.addEventListener('click', () => {
        clearTimeout(autoHide);
        toast.classList.remove('show');
        setTimeout(() => toast.remove(), 300);
    });
}

// ==================== 主题切换系统 ====================
function initTheme() {
    const savedTheme = SafeStorage.get(CONFIG.THEME_KEY) || 'dark';
    document.documentElement.setAttribute('data-theme', savedTheme);
    updateThemeIcon(savedTheme);
}

function toggleTheme() {
    const currentTheme = document.documentElement.getAttribute('data-theme');
    const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
    
    document.documentElement.setAttribute('data-theme', newTheme);
    SafeStorage.set(CONFIG.THEME_KEY, newTheme);
    updateThemeIcon(newTheme);
    
    showToast(`已切换到${newTheme === 'dark' ? '暗色' : '亮色'}主题`, 'success', 2000);
}

function updateThemeIcon(theme) {
    const icon = document.getElementById('theme-icon');
    if (icon) {
        icon.className = theme === 'dark' ? 'fas fa-sun' : 'fas fa-moon';
    }
}

// ==================== 进度跟踪系统 ====================
function loadProgress() {
    const progress = SafeStorage.get(CONFIG.STORAGE_KEY);
    return Array.isArray(progress) ? progress : [];
}

function saveProgress(completed) {
    return SafeStorage.set(CONFIG.STORAGE_KEY, completed);
}

function updateProgressUI() {
    try {
        const completed = loadProgress();
        const progressPercentage = Math.round((completed.length / CONFIG.TOTAL_CHAPTERS) * 100);

        // 更新进度文本
        const progressText = document.getElementById('progress-text');
        const progressPercent = document.getElementById('progress-percentage');
        const progressBar = document.getElementById('progress-bar');

        if (progressText) {
            progressText.textContent = `已完成 ${completed.length} / ${CONFIG.TOTAL_CHAPTERS} 章节`;
        }
        if (progressPercent) {
            progressPercent.textContent = `${progressPercentage}%`;
        }
        if (progressBar) {
            progressBar.style.width = `${progressPercentage}%`;
        }

        // 更新章节卡片状态
        document.querySelectorAll('.chapter-card').forEach(card => {
            const chapterNum = parseInt(card.dataset.chapter);
            if (completed.includes(chapterNum)) {
                card.classList.add('completed');
            } else {
                card.classList.remove('completed');
            }
        });

        // 更新学习地图
        updateJourneyMap();
        
        // 更新徽章
        updateBadges();
    } catch (e) {
        console.error('❌ 更新进度UI失败:', e);
    }
}

// ==================== 学习旅程地图 ====================
function navigateToChapter(chapterUrl) {
    const chapterMatch = chapterUrl.match(/chapter(\d+)/);
    if (chapterMatch) {
        const chapterNum = parseInt(chapterMatch[1]);
        const completed = loadProgress();

        // 检查是否解锁
        if (chapterNum > 0 && !completed.includes(chapterNum) &&
            (completed.length === 0 || chapterNum > Math.max(...completed) + 1)) {
            showToast('🔒 请先完成前置章节才能解锁此章节哦', 'warning', 3000);
            return;
        }

        showToast(`正在前往 Chapter ${chapterNum}...`, 'info', 2000);
    }
    window.location.href = chapterUrl;
}

function updateJourneyMap() {
    try {
        const completed = loadProgress();
        const milestones = document.querySelectorAll('.milestone');

        milestones.forEach(milestone => {
            const chapterNum = parseInt(milestone.dataset.chapter);
            const circle = milestone.querySelector('circle:first-child');
            const currentIndicator = milestone.querySelector('.current-indicator');

            if (!circle) return;

            // 移除旧的标记
            const oldCheckmark = milestone.querySelector('.checkmark');
            const oldLock = milestone.querySelector('.lock-icon');
            if (oldCheckmark) oldCheckmark.remove();
            if (oldLock) oldLock.remove();

            if (completed.includes(chapterNum)) {
                // 已完成
                circle.setAttribute('fill', 'rgba(95,158,95,0.3)');
                circle.setAttribute('stroke', '#5f9e5f');
                circle.setAttribute('filter', 'url(#glow)');

                // 添加完成标记
                const checkmark = document.createElementNS('http://www.w3.org/2000/svg', 'text');
                checkmark.classList.add('checkmark');
                checkmark.setAttribute('text-anchor', 'middle');
                checkmark.setAttribute('font-size', '20');
                checkmark.setAttribute('fill', '#5f9e5f');
                checkmark.textContent = '✓';
                const cx = circle.getAttribute('cx');
                const cy = parseInt(circle.getAttribute('cy')) - 60;
                checkmark.setAttribute('x', cx);
                checkmark.setAttribute('y', cy);
                milestone.appendChild(checkmark);

                if (currentIndicator) {
                    currentIndicator.setAttribute('opacity', '0');
                }
            } else if (completed.length > 0 && chapterNum === Math.max(...completed) + 1) {
                // 当前正在学习
                circle.setAttribute('fill', 'url(#node-gradient)');
                circle.setAttribute('stroke', '#00e5ff');
                circle.removeAttribute('filter');
                if (currentIndicator) {
                    currentIndicator.style.display = 'block';
                }
            } else if (chapterNum > (completed.length > 0 ? Math.max(...completed) + 1 : 0)) {
                // 未解锁
                circle.setAttribute('fill', 'rgba(255,255,255,0.05)');
                circle.setAttribute('stroke', 'rgba(255,255,255,0.2)');
                circle.removeAttribute('filter');
                milestone.style.cursor = 'not-allowed';

                // 添加锁图标
                const lockIcon = document.createElementNS('http://www.w3.org/2000/svg', 'text');
                lockIcon.classList.add('lock-icon');
                lockIcon.setAttribute('text-anchor', 'middle');
                lockIcon.setAttribute('font-size', '20');
                lockIcon.setAttribute('fill', 'rgba(255,255,255,0.3)');
                lockIcon.textContent = '🔒';
                const cx = circle.getAttribute('cx');
                const cy = parseInt(circle.getAttribute('cy')) - 60;
                lockIcon.setAttribute('x', cx);
                lockIcon.setAttribute('y', cy);
                milestone.appendChild(lockIcon);

                if (currentIndicator) {
                    currentIndicator.setAttribute('opacity', '0');
                }
            }
        });
    } catch (e) {
        console.error('❌ 更新学习地图失败:', e);
    }
}

// ==================== 搜索功能 ====================
const searchData = [];

function initSearch() {
    // 构建搜索索引
    document.querySelectorAll('.chapter-card').forEach(card => {
        const chapterNum = card.dataset.chapter;
        const title = card.querySelector('.chapter-title')?.textContent || '';
        const subtitle = card.querySelector('.chapter-subtitle')?.textContent || '';
        const description = card.querySelector('p')?.textContent || '';
        const keywords = card.dataset.keywords || '';
        const topics = Array.from(card.querySelectorAll('.topic-tag')).map(tag => tag.textContent).join(' ');

        searchData.push({
            chapter: chapterNum,
            title,
            subtitle,
            description,
            keywords: `${title} ${subtitle} ${description} ${keywords} ${topics}`.toLowerCase(),
            url: `chapter${chapterNum}.html`
        });
    });

    // 绑定搜索事件
    const searchInput = document.getElementById('searchInput');
    if (searchInput) {
        searchInput.addEventListener('input', debounce(handleSearch, CONFIG.SEARCH_DEBOUNCE_DELAY));
        searchInput.addEventListener('focus', () => {
            if (searchInput.value.trim()) {
                handleSearch({ target: searchInput });
            }
        });
        
        // 点击外部关闭搜索结果
        document.addEventListener('click', (e) => {
            const searchContainer = document.querySelector('.search-container');
            if (searchContainer && !searchContainer.contains(e.target)) {
                hideSearchResults();
            }
        });
    }
}

function handleSearch(e) {
    const query = e.target.value.trim().toLowerCase();
    const resultsContainer = document.getElementById('searchResults');

    if (!query) {
        hideSearchResults();
        return;
    }

    // 搜索匹配
    const results = searchData.filter(item => 
        item.keywords.includes(query)
    ).slice(0, 5); // 限制显示5个结果

    if (results.length === 0) {
        showSearchResults([{
            title: '未找到匹配结果',
            description: '试试其他关键词吧',
            noResult: true
        }]);
        return;
    }

    showSearchResults(results);
}

function showSearchResults(results) {
    const resultsContainer = document.getElementById('searchResults');
    if (!resultsContainer) return;

    resultsContainer.innerHTML = results.map(result => {
        if (result.noResult) {
            return `
                <div class="search-result-item" style="cursor: default;">
                    <div class="search-result-title">${result.title}</div>
                    <div class="search-result-desc">${result.description}</div>
                </div>
            `;
        }
        return `
            <div class="search-result-item" onclick="navigateToChapter('${result.url}')">
                <div class="search-result-title">Chapter ${result.chapter}: ${result.title}</div>
                <div class="search-result-desc">${result.subtitle}</div>
            </div>
        `;
    }).join('');

    resultsContainer.classList.add('show');
}

function hideSearchResults() {
    const resultsContainer = document.getElementById('searchResults');
    if (resultsContainer) {
        resultsContainer.classList.remove('show');
    }
}

// ==================== FAQ手风琴 ====================
function initFAQ() {
    const faqItems = document.querySelectorAll('.faq-item');

    faqItems.forEach(item => {
        const question = item.querySelector('.faq-question');

        question.addEventListener('click', () => {
            const isActive = item.classList.contains('active');

            // 关闭所有其他FAQ
            faqItems.forEach(otherItem => {
                otherItem.classList.remove('active');
                otherItem.setAttribute('aria-expanded', 'false');
            });

            // 切换当前FAQ
            if (!isActive) {
                item.classList.add('active');
                item.setAttribute('aria-expanded', 'true');
            }
        });

        // 键盘支持
        question.addEventListener('keypress', (e) => {
            if (e.key === 'Enter' || e.key === ' ') {
                e.preventDefault();
                question.click();
            }
        });
    });
}

// ==================== 徽章系统 ====================
function updateBadges() {
    const completed = loadProgress();
    const badgeItems = document.querySelectorAll('.badge-item');

    badgeItems.forEach(badge => {
        const chapterNum = parseInt(badge.dataset.chapter);

        // Chapter 0-11: 单个章节徽章
        if (chapterNum >= 0 && chapterNum <= 11) {
            if (completed.includes(chapterNum)) {
                badge.classList.add('unlocked');
                badge.classList.remove('locked');
            } else {
                badge.classList.add('locked');
                badge.classList.remove('unlocked');
            }
        }

        // Chapter 12: 终极徽章（完成所有12章）
        if (chapterNum === 12) {
            if (completed.length === 12 && completed.every(num => num >= 0 && num <= 11)) {
                badge.classList.add('unlocked');
                badge.classList.remove('locked');
            } else {
                badge.classList.add('locked');
                badge.classList.remove('unlocked');
            }
        }
    });

    updateBadgeStats();
}

function unlockBadge(chapterNum) {
    const badge = document.querySelector(`.badge-item[data-chapter="${chapterNum}"]`);
    if (!badge || badge.classList.contains('unlocked')) return;

    // 添加解锁动画
    badge.classList.add('just-unlocked');
    badge.classList.add('unlocked');
    badge.classList.remove('locked');

    // 显示祝贺Toast
    const badgeName = badge.querySelector('.badge-name')?.textContent || '徽章';
    showToast(`🎉 恭喜解锁徽章：${badgeName}！`, 'success', 4000);

    // 移除动画类
    setTimeout(() => {
        badge.classList.remove('just-unlocked');
    }, 600);

    // 检查是否解锁终极徽章
    const completed = loadProgress();
    if (completed.length === 12) {
        setTimeout(() => {
            unlockUltimateBadge();
        }, 1000);
    }

    updateBadgeStats();
}

function unlockUltimateBadge() {
    const ultimateBadge = document.querySelector('.badge-ultimate');
    if (!ultimateBadge || ultimateBadge.classList.contains('unlocked')) return;

    ultimateBadge.classList.add('just-unlocked');
    ultimateBadge.classList.add('unlocked');
    ultimateBadge.classList.remove('locked');

    showToast('🏆 太棒了！你已完成全部课程，获得毕业证书徽章！', 'success', 5000);

    // GSAP庆祝动画
    if (typeof gsap !== 'undefined') {
        try {
            gsap.from(ultimateBadge, {
                scale: 0.5,
                rotation: -180,
                opacity: 0,
                duration: 1,
                ease: 'elastic.out(1, 0.5)',
                onComplete: () => {
                    gsap.to(ultimateBadge, {
                        boxShadow: '0 0 50px rgba(251,191,36,0.6)',
                        duration: 1,
                        repeat: 3,
                        yoyo: true
                    });
                }
            });
        } catch (e) {
            console.error('❌ 终极徽章动画失败:', e);
        }
    }

    setTimeout(() => {
        ultimateBadge.classList.remove('just-unlocked');
    }, 1000);
}

function updateBadgeStats() {
    const completed = loadProgress();
    const totalBadges = 13;
    let earnedBadges = completed.length;

    if (completed.length === 12 && completed.every(num => num >= 0 && num <= 11)) {
        earnedBadges = 13;
    }

    const percentage = Math.round((earnedBadges / totalBadges) * 100);

    const earnedElement = document.getElementById('badges-earned');
    const percentElement = document.getElementById('badges-percent');

    if (earnedElement) earnedElement.textContent = earnedBadges;
    if (percentElement) percentElement.textContent = percentage + '%';

    // 数字变化动画
    if (typeof gsap !== 'undefined' && earnedElement) {
        try {
            gsap.from('#badges-earned', {
                textContent: 0,
                duration: 0.5,
                ease: 'power1.out',
                snap: { textContent: 1 },
                onUpdate: function() {
                    if (earnedElement) {
                        earnedElement.textContent = Math.round(this.targets()[0].textContent);
                    }
                }
            });
        } catch (e) {
            console.error('❌ 徽章统计动画失败:', e);
        }
    }
}

// ==================== 聊天机器人 ====================
let chatbotOpen = false;

function toggleChatbot() {
    const window = document.getElementById('chatbot-window');
    const button = document.getElementById('chatbot-button');

    if (!window || !button) {
        console.error('❌ Chatbot元素未找到');
        return;
    }

    chatbotOpen = !chatbotOpen;

    if (chatbotOpen) {
        window.classList.add('show');
        button.classList.add('active');
    } else {
        window.classList.remove('show');
        button.classList.remove('active');
    }
}

function sendMessage() {
    const input = document.getElementById('chatbot-input');
    if (!input) return;

    const message = input.value.trim();
    if (!message) return;

    displayMessage(message, 'user');
    input.value = '';

    showTypingIndicator();

    setTimeout(() => {
        hideTypingIndicator();
        const response = getBotResponse(message);
        displayMessage(response, 'bot');
    }, CONFIG.CHATBOT_RESPONSE_DELAY + Math.random() * 1000);
}

function askQuickQuestion(question) {
    if (!chatbotOpen) {
        toggleChatbot();
    }

    setTimeout(() => {
        const input = document.getElementById('chatbot-input');
        if (input) {
            input.value = question;
            sendMessage();
        }
    }, 300);
}

function displayMessage(message, type) {
    const messagesContainer = document.getElementById('chatbot-messages');
    if (!messagesContainer) return;

    const messageDiv = document.createElement('div');
    messageDiv.className = `chat-message ${type}`;

    const avatar = document.createElement('div');
    avatar.className = `message-avatar ${type}`;
    avatar.textContent = type === 'bot' ? '🤖' : '👤';

    const content = document.createElement('div');
    content.className = 'message-content';
    content.innerHTML = message;

    messageDiv.appendChild(avatar);
    messageDiv.appendChild(content);
    messagesContainer.appendChild(messageDiv);

    messagesContainer.scrollTo({
        top: messagesContainer.scrollHeight,
        behavior: 'smooth'
    });
}

function showTypingIndicator() {
    const messagesContainer = document.getElementById('chatbot-messages');
    if (!messagesContainer) return;

    const indicator = document.createElement('div');
    indicator.className = 'chat-message bot';
    indicator.id = 'typing-indicator-message';
    indicator.innerHTML = `
        <div class="message-avatar bot">🤖</div>
        <div class="typing-indicator">
            <div class="typing-dot"></div>
            <div class="typing-dot"></div>
            <div class="typing-dot"></div>
        </div>
    `;
    messagesContainer.appendChild(indicator);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function hideTypingIndicator() {
    const indicator = document.getElementById('typing-indicator-message');
    if (!indicator) return;

    if (typeof gsap !== 'undefined') {
        gsap.to(indicator, {
            opacity: 0,
            duration: 0.3,
            onComplete: () => indicator.remove()
        });
    } else {
        indicator.remove();
    }
}

// 知识库
const knowledgeBase = {
    '从零基础开始': {
        response: `太好了！你来对地方了 🎉<br><br>
            <strong>推荐学习路径：</strong><br>
            1️⃣ <a href="chapter0.html" style="color: var(--primary-glow);">Chapter 0 环境搭建</a> - 30分钟<br>
            2️⃣ <a href="chapter1.html" style="color: var(--primary-glow);">Chapter 1 需求分析</a> - 20分钟<br>
            3️⃣ <a href="chapter2.html" style="color: var(--primary-glow);">Chapter 2 知识图谱</a> - 40分钟<br><br>
            每章都有<strong>互动游戏和动画演示</strong>，不用写代码也能学懂！💪`,
        keywords: ['零基础', '开始', '新手', '入门', '怎么学']
    },
    'UIE是什么': {
        response: `UIE就像一个<strong>智能荧光笔</strong> 📝<br><br>
            你看书时会用荧光笔标记重点对吧？UIE也是这样工作的：<br>
            • <strong>输入</strong>："请问人工智能课程的第3章讲什么？"<br>
            • <strong>UIE识别</strong>：课程名="人工智能"，章节号="3"<br>
            • <strong>系统查询</strong>：去数据库找答案<br><br>
            想看实际演示？去 <a href="chapter1.html#uie-demo" style="color: var(--primary-glow);">Chapter 1</a> 玩玩动画吧！`,
        keywords: ['UIE', 'uie', '信息抽取', '是什么', '干什么']
    },
    '需要什么基础': {
        response: `不用担心！我们设计得很友好 😊<br><br>
            <strong>必备（最低要求）：</strong><br>
            ✅ 会用电脑和浏览器<br>
            ✅ 对AI感兴趣<br><br>
            <strong>加分项（有更好）：</strong><br>
            📚 Python基础<br>
            🧠 深度学习概念<br>
            📊 数据库基础<br><br>
            <strong>没有这些也没关系！</strong>我们用生活化比喻和动画演示，小白也能懂 💡`,
        keywords: ['基础知识', '需要', '前置', '要求', '会什么']
    },
    '学习进度': {
        response: function() {
            const completed = loadProgress();
            const percentage = Math.round((completed.length / 12) * 100);

            let progressHTML = `你的学习进度：<br><br>`;
            progressHTML += `<div style="display: flex; align-items: center; gap: 1rem; margin: 1rem 0;">`;
            progressHTML += `<div style="position: relative; width: 80px; height: 80px;">`;
            progressHTML += `<svg viewBox="0 0 100 100">`;
            progressHTML += `<circle cx="50" cy="50" r="45" fill="none" stroke="rgba(255,255,255,0.1)" stroke-width="10"/>`;
            progressHTML += `<circle cx="50" cy="50" r="45" fill="none" stroke="var(--primary-glow)" stroke-width="10"
                             stroke-dasharray="${2 * Math.PI * 45}" stroke-dashoffset="${2 * Math.PI * 45 * (1 - percentage/100)}"
                             transform="rotate(-90 50 50)" stroke-linecap="round"/>`;
            progressHTML += `<text x="50" y="55" text-anchor="middle" font-size="20" fill="#fff">${percentage}%</text>`;
            progressHTML += `</svg></div>`;
            progressHTML += `<div><strong style="font-size: 1.2rem;">${completed.length} / 12 章节</strong><br>`;

            if (percentage === 0) {
                progressHTML += `<span style="color: var(--accent-glow);">🚀 开始你的学习之旅吧！</span>`;
            } else if (percentage < 50) {
                progressHTML += `<span style="color: var(--primary-glow);">💪 继续加油，学得不错！</span>`;
            } else if (percentage < 100) {
                progressHTML += `<span style="color: var(--soft-green);">🎯 快完成了，坚持住！</span>`;
            } else {
                progressHTML += `<span style="color: var(--accent-glow);">🎉 恭喜毕业！你真棒！</span>`;
            }

            progressHTML += `</div></div>`;

            if (completed.length < 12) {
                const nextChapter = completed.length;
                progressHTML += `<br>👉 <strong>下一章：</strong><a href="chapter${nextChapter}.html" style="color: var(--primary-glow);">Chapter ${nextChapter}</a>`;
            }

            return progressHTML;
        },
        keywords: ['进度', '学到', '完成', '多少章']
    },
    '章节内容': {
        response: `📚 <strong>12章完整内容：</strong><br><br>
            <strong>基础篇（1-4章）：</strong><br>
            • Chapter 1: 为什么需要AI？💡<br>
            • Chapter 2: 数据库设计 🗄️<br>
            • Chapter 3: 信息抽取 📊<br>
            • Chapter 4: UIE模型架构 🧠<br><br>
            <strong>实战篇（5-8章）：</strong><br>
            • Chapter 5: 数据标注 📝<br>
            • Chapter 6: 模型训练 🚀<br>
            • Chapter 7: 多阶段预测 🎯<br>
            • Chapter 8: 长文本处理 📄<br><br>
            <strong>进阶篇（9-12章）：</strong><br>
            • Chapter 9: 模型优化 ⚙️<br>
            • Chapter 10: Web集成 🌐<br>
            • Chapter 11: 完整项目 🏆<br>
            • Chapter 12: 扩展优化 🎓`,
        keywords: ['章节', '内容', '讲什么', '有什么']
    },
    '遇到困难': {
        response: `别担心！学习过程中遇到困难很正常 💪<br><br>
            <strong>我的建议：</strong><br>
            1️⃣ <strong>重新看动画</strong>：每章都有可视化演示<br>
            2️⃣ <strong>玩交互游戏</strong>：动手操作加深理解<br>
            3️⃣ <strong>调慢速度</strong>：动画控制面板可以0.5x播放<br>
            4️⃣ <strong>查看比喻</strong>：每个概念都有生活化类比<br><br>
            记住：<strong>理解比速度重要</strong>！慢慢来，多看几遍 🌟`,
        keywords: ['困难', '不懂', '难', '看不懂', '理解不了']
    }
};

function getBotResponse(userMessage) {
    const lowerMessage = userMessage.toLowerCase();

    for (const [key, data] of Object.entries(knowledgeBase)) {
        if (data.keywords.some(keyword => lowerMessage.includes(keyword))) {
            if (typeof data.response === 'function') {
                return data.response();
            }
            return data.response;
        }
    }

    return `这是个很好的问题！🤔<br><br>
        我目前的知识库还在成长中。你可以：<br>
        • 点击上方的<strong>快捷问题</strong>按钮<br>
        • 浏览<strong>章节内容</strong>寻找答案<br>
        • 或者换个方式问我<br><br>
        我会一直在这里帮助你！💙`;
}

// ==================== 返回顶部按钮 ====================
function initBackToTop() {
    const backToTop = document.getElementById('backToTop');
    if (!backToTop) return;

    const handleScroll = throttle(() => {
        if (window.pageYOffset > 300) {
            backToTop.classList.add('show');
        } else {
            backToTop.classList.remove('show');
        }
    }, 100);

    window.addEventListener('scroll', handleScroll);
}

function scrollToTop() {
    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
}

// ==================== GSAP动画初始化 ====================
function initAnimations() {
    if (typeof gsap === 'undefined' || window.gsapLoadFailed) {
        console.warn('⚠️ GSAP未加载，使用CSS降级动画');
        document.documentElement.classList.add('no-gsap');
        return;
    }

    try {
        gsap.registerPlugin(ScrollTrigger);

        // 章节卡片动画
        gsap.from('.chapter-card', {
            scrollTrigger: {
                trigger: '.chapter-grid',
                start: 'top 80%',
            },
            y: 60,
            opacity: 0,
            duration: 0.8,
            stagger: 0.1
        });

        // 玻璃卡片动画
        gsap.from('.glass-card', {
            scrollTrigger: {
                trigger: '.container',
                start: 'top 80%',
            },
            scale: 0.95,
            opacity: 0,
            duration: 1,
            stagger: 0.2
        });

        console.log('✅ GSAP动画初始化成功');
    } catch (e) {
        console.error('❌ GSAP动画初始化失败:', e);
        document.documentElement.classList.add('no-gsap');
    }
}

// ==================== 页面加载完成后初始化 ====================
document.addEventListener('DOMContentLoaded', () => {
    console.log('%c🚀 AI智教教程初始化开始', 'color: #00e5ff; font-size: 16px; font-weight: bold');

    // 隐藏加载动画
    const loader = document.getElementById('loader');
    if (loader) {
        setTimeout(() => {
            loader.classList.add('hidden');
        }, 500);
    }

    // 初始化各个模块
    initTheme();
    initSearch();
    initFAQ();
    initBackToTop();
    updateProgressUI();
    initAnimations();

    // 显示欢迎提示
    setTimeout(() => {
        showToast('欢迎来到AI智教学习之旅！点击学习地图开始探索 🚀', 'info', 4000);
    }, 1000);

    // Chatbot主动问候
    setTimeout(() => {
        if (!chatbotOpen && document.querySelectorAll('.chat-message').length <= 1) {
            toggleChatbot();
            setTimeout(() => {
                displayMessage('👋 我注意到你在这里学习了一会儿，需要我的帮助吗？随时问我问题哦！', 'bot');
            }, 500);
        }
    }, 30000);

    console.log('%c✨ 初始化完成！', 'color: #5f9e5f; font-size: 14px; font-weight: bold');
});

// ==================== 全局错误处理 ====================
window.addEventListener('error', (e) => {
    console.error('❌ 全局错误:', e.message, e.filename, e.lineno);
});

window.addEventListener('unhandledrejection', (e) => {
    console.error('❌ 未处理的Promise拒绝:', e.reason);
});

// 导出全局函数供HTML调用
window.toggleTheme = toggleTheme;
window.toggleChatbot = toggleChatbot;
window.sendMessage = sendMessage;
window.askQuickQuestion = askQuickQuestion;
window.navigateToChapter = navigateToChapter;
window.scrollToTop = scrollToTop;
window.showToast = showToast;
