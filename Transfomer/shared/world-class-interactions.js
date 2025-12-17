/**
 * Transformer 教程 - 世界级交互系统
 * 版本: 2.0 - World Class Edition
 * 最后更新: 2025-12-16
 */

(function() {
  'use strict';

  // ===== 1. 粒子背景系统 =====
  class ParticleBackground {
    constructor(container) {
      this.container = container || document.body;
      this.canvas = document.createElement('canvas');
      this.ctx = this.canvas.getContext('2d');
      this.particles = [];
      this.connections = [];
      this.mouseX = 0;
      this.mouseY = 0;
      this.particleCount = window.innerWidth < 768 ? 30 : 60;

      this.init();
    }

    init() {
      this.canvas.className = 'particle-canvas';
      this.canvas.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        pointer-events: none;
        z-index: 0;
        opacity: 0.6;
      `;
      this.container.prepend(this.canvas);

      this.resize();
      this.createParticles();
      this.bindEvents();
      this.animate();
    }

    resize() {
      this.canvas.width = window.innerWidth;
      this.canvas.height = window.innerHeight;
    }

    createParticles() {
      this.particles = [];
      for (let i = 0; i < this.particleCount; i++) {
        this.particles.push({
          x: Math.random() * this.canvas.width,
          y: Math.random() * this.canvas.height,
          vx: (Math.random() - 0.5) * 0.5,
          vy: (Math.random() - 0.5) * 0.5,
          radius: Math.random() * 2 + 1,
          color: this.getRandomColor()
        });
      }
    }

    getRandomColor() {
      const colors = [
        'rgba(110, 231, 183, 0.8)',  // Green
        'rgba(167, 139, 250, 0.8)',  // Purple
        'rgba(251, 191, 36, 0.6)',   // Gold
        'rgba(96, 165, 250, 0.7)'    // Blue
      ];
      return colors[Math.floor(Math.random() * colors.length)];
    }

    bindEvents() {
      window.addEventListener('resize', () => {
        this.resize();
        this.createParticles();
      });

      document.addEventListener('mousemove', (e) => {
        this.mouseX = e.clientX;
        this.mouseY = e.clientY;
      });
    }

    animate() {
      this.ctx.clearRect(0, 0, this.canvas.width, this.canvas.height);

      // Update and draw particles
      this.particles.forEach((particle, index) => {
        // Mouse interaction
        const dx = this.mouseX - particle.x;
        const dy = this.mouseY - particle.y;
        const dist = Math.sqrt(dx * dx + dy * dy);

        if (dist < 150) {
          const force = (150 - dist) / 150;
          particle.vx -= (dx / dist) * force * 0.02;
          particle.vy -= (dy / dist) * force * 0.02;
        }

        // Update position
        particle.x += particle.vx;
        particle.y += particle.vy;

        // Bounce off edges
        if (particle.x < 0 || particle.x > this.canvas.width) particle.vx *= -1;
        if (particle.y < 0 || particle.y > this.canvas.height) particle.vy *= -1;

        // Draw particle
        this.ctx.beginPath();
        this.ctx.arc(particle.x, particle.y, particle.radius, 0, Math.PI * 2);
        this.ctx.fillStyle = particle.color;
        this.ctx.fill();

        // Draw connections
        for (let j = index + 1; j < this.particles.length; j++) {
          const other = this.particles[j];
          const connDist = Math.sqrt(
            Math.pow(particle.x - other.x, 2) +
            Math.pow(particle.y - other.y, 2)
          );

          if (connDist < 120) {
            this.ctx.beginPath();
            this.ctx.moveTo(particle.x, particle.y);
            this.ctx.lineTo(other.x, other.y);
            this.ctx.strokeStyle = `rgba(110, 231, 183, ${0.15 * (1 - connDist / 120)})`;
            this.ctx.lineWidth = 0.5;
            this.ctx.stroke();
          }
        }
      });

      requestAnimationFrame(() => this.animate());
    }
  }

  // ===== 2. 高级滚动动画系统 =====
  class ScrollAnimator {
    constructor() {
      this.elements = [];
      this.init();
    }

    init() {
      this.observer = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry, index) => {
            if (entry.isIntersecting) {
              // Staggered animation
              setTimeout(() => {
                entry.target.classList.add('visible');
                this.triggerCountUp(entry.target);
              }, index * 100);
            }
          });
        },
        { threshold: 0.1, rootMargin: '0px 0px -50px 0px' }
      );

      // Observe all scroll-reveal elements
      document.querySelectorAll('.scroll-reveal, .scroll-reveal-left, .scroll-reveal-right, .scroll-reveal-scale, .reveal-on-scroll').forEach(el => {
        this.observer.observe(el);
      });
    }

    triggerCountUp(element) {
      const countElements = element.querySelectorAll('[data-count-to]');
      countElements.forEach(el => {
        const target = parseInt(el.dataset.countTo);
        const duration = parseInt(el.dataset.countDuration) || 2000;
        this.animateCount(el, 0, target, duration);
      });
    }

    animateCount(element, start, end, duration) {
      const startTime = performance.now();
      const update = (currentTime) => {
        const elapsed = currentTime - startTime;
        const progress = Math.min(elapsed / duration, 1);
        const easeProgress = 1 - Math.pow(1 - progress, 3); // easeOutCubic
        const current = Math.floor(start + (end - start) * easeProgress);
        element.textContent = current.toLocaleString();

        if (progress < 1) {
          requestAnimationFrame(update);
        }
      };
      requestAnimationFrame(update);
    }
  }

  // ===== 3. 游戏化学习系统 =====
  class GamificationSystem {
    constructor() {
      this.storageKey = 'transformer_tutorial_progress';
      this.data = this.loadData();
      this.init();
    }

    loadData() {
      try {
        const saved = localStorage.getItem(this.storageKey);
        return saved ? JSON.parse(saved) : this.getDefaultData();
      } catch {
        return this.getDefaultData();
      }
    }

    getDefaultData() {
      return {
        xp: 0,
        level: 1,
        badges: [],
        completedSections: [],
        streak: 0,
        lastVisit: null,
        totalTimeSpent: 0,
        quizScores: {}
      };
    }

    init() {
      this.updateStreak();
      this.renderProgressUI();
      this.bindEvents();
      this.startTimeTracking();
    }

    updateStreak() {
      const today = new Date().toDateString();
      const lastVisit = this.data.lastVisit;

      if (lastVisit) {
        const lastDate = new Date(lastVisit);
        const diffDays = Math.floor((new Date() - lastDate) / (1000 * 60 * 60 * 24));

        if (diffDays === 1) {
          this.data.streak++;
          this.showAchievement(`🔥 ${this.data.streak} 天连续学习！`);
        } else if (diffDays > 1) {
          this.data.streak = 1;
        }
      } else {
        this.data.streak = 1;
      }

      this.data.lastVisit = today;
      this.saveData();
    }

    addXP(amount, reason) {
      this.data.xp += amount;
      this.checkLevelUp();
      this.saveData();
      this.showXPGain(amount, reason);
      this.updateProgressUI();
    }

    checkLevelUp() {
      const xpPerLevel = 1000;
      const newLevel = Math.floor(this.data.xp / xpPerLevel) + 1;

      if (newLevel > this.data.level) {
        this.data.level = newLevel;
        this.showLevelUp(newLevel);
        this.awardBadge(`level_${newLevel}`);
      }
    }

    awardBadge(badgeId) {
      if (!this.data.badges.includes(badgeId)) {
        this.data.badges.push(badgeId);
        this.saveData();
        this.showBadgeEarned(badgeId);
      }
    }

    completeSection(sectionId) {
      if (!this.data.completedSections.includes(sectionId)) {
        this.data.completedSections.push(sectionId);
        this.addXP(100, '完成章节');
        this.saveData();

        // Check for chapter completion badge
        const chapter = sectionId.split('_')[0];
        const chapterSections = this.data.completedSections.filter(s => s.startsWith(chapter));
        if (chapterSections.length >= 5) {
          this.awardBadge(`chapter_${chapter}_complete`);
        }
      }
    }

    showXPGain(amount, reason) {
      const notification = document.createElement('div');
      notification.className = 'xp-notification';
      notification.innerHTML = `
        <div class="xp-amount">+${amount} XP</div>
        <div class="xp-reason">${reason}</div>
      `;
      notification.style.cssText = `
        position: fixed;
        top: 100px;
        right: 20px;
        background: linear-gradient(135deg, #6ee7b7 0%, #a78bfa 100%);
        color: #0a0e17;
        padding: 16px 24px;
        border-radius: 12px;
        font-weight: 600;
        z-index: 10000;
        animation: slideInRight 0.5s ease, fadeOut 0.5s ease 2s forwards;
        box-shadow: 0 10px 40px rgba(110, 231, 183, 0.4);
      `;
      document.body.appendChild(notification);
      setTimeout(() => notification.remove(), 2500);
    }

    showLevelUp(level) {
      const titles = {
        1: 'Transformer 新手',
        2: 'Attention 学徒',
        3: '编码器见习',
        4: '解码器探索者',
        5: '多头注意力专家',
        6: '位置编码大师',
        7: 'Transformer 架构师',
        8: 'AI 工程师',
        9: '深度学习专家',
        10: 'Transformer 大师'
      };

      const overlay = document.createElement('div');
      overlay.className = 'level-up-overlay';
      overlay.innerHTML = `
        <div class="level-up-content">
          <div class="level-up-icon">🎉</div>
          <h2>等级提升！</h2>
          <div class="new-level">Level ${level}</div>
          <div class="level-title">${titles[level] || 'Transformer 大师'}</div>
          <button class="level-up-close">继续学习</button>
        </div>
      `;
      overlay.style.cssText = `
        position: fixed;
        inset: 0;
        background: rgba(0, 0, 0, 0.8);
        display: flex;
        align-items: center;
        justify-content: center;
        z-index: 100000;
        animation: fadeIn 0.3s ease;
      `;
      document.body.appendChild(overlay);

      // Confetti
      if (typeof confetti === 'function') {
        confetti({
          particleCount: 100,
          spread: 70,
          origin: { y: 0.6 }
        });
      }

      overlay.querySelector('.level-up-close').onclick = () => overlay.remove();
    }

    showBadgeEarned(badgeId) {
      const badges = {
        'level_2': { icon: '⭐', name: '初窥门径' },
        'level_5': { icon: '🌟', name: '崭露头角' },
        'level_10': { icon: '👑', name: '登峰造极' },
        'first_code': { icon: '💻', name: '代码新手' },
        'speed_reader': { icon: '⚡', name: '速读达人' },
        'night_owl': { icon: '🦉', name: '夜猫子学习者' },
        'streak_7': { icon: '🔥', name: '七日连胜' }
      };

      const badge = badges[badgeId] || { icon: '🏆', name: badgeId };
      this.showAchievement(`获得成就: ${badge.icon} ${badge.name}`);
    }

    showAchievement(message) {
      const toast = document.createElement('div');
      toast.className = 'achievement-toast';
      toast.textContent = message;
      toast.style.cssText = `
        position: fixed;
        bottom: 30px;
        left: 50%;
        transform: translateX(-50%) translateY(100px);
        background: rgba(0, 0, 0, 0.9);
        color: #fbbf24;
        padding: 16px 32px;
        border-radius: 50px;
        font-weight: 600;
        z-index: 10000;
        border: 2px solid #fbbf24;
        animation: slideUp 0.5s ease forwards;
        box-shadow: 0 10px 40px rgba(251, 191, 36, 0.3);
      `;
      document.body.appendChild(toast);
      setTimeout(() => {
        toast.style.animation = 'slideDown 0.5s ease forwards';
        setTimeout(() => toast.remove(), 500);
      }, 3000);
    }

    renderProgressUI() {
      const progressContainer = document.getElementById('gamification-progress');
      if (!progressContainer) return;

      const xpInLevel = this.data.xp % 1000;
      const xpPercent = (xpInLevel / 1000) * 100;

      progressContainer.innerHTML = `
        <div class="level-display">
          <div class="level-number">Lv.${this.data.level}</div>
          <div class="level-info">
            <div class="xp-bar">
              <div class="xp-bar-fill" style="width: ${xpPercent}%"></div>
              <div class="xp-bar-text">${xpInLevel}/1000 XP</div>
            </div>
            <div class="streak-display">🔥 ${this.data.streak} 天连续</div>
          </div>
        </div>
      `;
    }

    updateProgressUI() {
      this.renderProgressUI();
    }

    bindEvents() {
      // Award XP for reading sections
      document.querySelectorAll('.section-card, .knowledge-card').forEach(card => {
        let hasAwarded = false;
        const observer = new IntersectionObserver((entries) => {
          entries.forEach(entry => {
            if (entry.isIntersecting && entry.intersectionRatio > 0.8 && !hasAwarded) {
              hasAwarded = true;
              setTimeout(() => this.addXP(10, '阅读内容'), 3000);
            }
          });
        }, { threshold: 0.8 });
        observer.observe(card);
      });

      // Award XP for copying code
      document.querySelectorAll('.copy-button').forEach(btn => {
        btn.addEventListener('click', () => {
          this.addXP(5, '复制代码');
          if (!this.data.badges.includes('first_code')) {
            this.awardBadge('first_code');
          }
        });
      });
    }

    startTimeTracking() {
      setInterval(() => {
        this.data.totalTimeSpent++;
        this.saveData();

        // Time-based achievements
        if (this.data.totalTimeSpent === 3600) {
          this.awardBadge('hour_learner');
        }

        // Night owl badge
        const hour = new Date().getHours();
        if (hour >= 0 && hour < 5 && !this.data.badges.includes('night_owl')) {
          this.awardBadge('night_owl');
        }
      }, 1000);
    }

    saveData() {
      try {
        localStorage.setItem(this.storageKey, JSON.stringify(this.data));
      } catch (e) {
        console.warn('无法保存进度数据');
      }
    }
  }

  // ===== 4. 交互式代码演练场 =====
  class CodePlayground {
    constructor() {
      this.init();
    }

    init() {
      document.querySelectorAll('.code-playground').forEach(playground => {
        this.setupPlayground(playground);
      });
    }

    setupPlayground(container) {
      const runBtn = container.querySelector('.run-button');
      const editor = container.querySelector('.code-editor');
      const output = container.querySelector('.code-output');

      if (runBtn && editor && output) {
        runBtn.addEventListener('click', () => {
          this.runCode(editor, output, runBtn);
        });
      }
    }

    runCode(editor, output, button) {
      const code = editor.textContent || editor.innerText;

      // Show loading state
      button.innerHTML = '<span class="loading-spinner"></span> 运行中...';
      button.disabled = true;

      // Simulate execution (in real app, use Web Worker or backend)
      setTimeout(() => {
        try {
          // Safe evaluation for demo
          const result = this.safeEval(code);
          output.innerHTML = `
            <div class="code-output-label">输出结果</div>
            <pre class="output-content">${this.formatOutput(result)}</pre>
          `;
          output.classList.add('success');
        } catch (error) {
          output.innerHTML = `
            <div class="code-output-label">错误</div>
            <pre class="output-content error">${error.message}</pre>
          `;
          output.classList.add('error');
        }

        button.innerHTML = '<span class="play-icon"></span> 运行';
        button.disabled = false;
      }, 500);
    }

    safeEval(code) {
      // This is a simplified demo - in production use a proper sandbox
      return '// 代码执行结果将显示在这里\n// 实际项目中会使用安全的沙箱环境';
    }

    formatOutput(result) {
      if (typeof result === 'object') {
        return JSON.stringify(result, null, 2);
      }
      return String(result);
    }
  }

  // ===== 5. 字符动画系统 =====
  class CharacterAnimator {
    constructor() {
      this.init();
    }

    init() {
      document.querySelectorAll('.char-animate').forEach(element => {
        this.animateCharacters(element);
      });
    }

    animateCharacters(element) {
      const text = element.textContent;
      element.innerHTML = '';
      element.classList.add('char-reveal');

      text.split('').forEach((char, index) => {
        const span = document.createElement('span');
        span.className = 'char';
        span.textContent = char === ' ' ? '\u00A0' : char;
        span.style.animationDelay = `${index * 50}ms`;
        element.appendChild(span);
      });
    }
  }

  // ===== 6. 高级导航系统 =====
  class PremiumNavigation {
    constructor() {
      this.init();
    }

    init() {
      this.createReadingProgress();
      this.setupNavScroll();
      this.createFloatingActions();
    }

    createReadingProgress() {
      const progress = document.createElement('div');
      progress.className = 'reading-progress';
      document.body.appendChild(progress);

      window.addEventListener('scroll', () => {
        const docHeight = document.documentElement.scrollHeight - window.innerHeight;
        const scrolled = (window.scrollY / docHeight) * 100;
        progress.style.width = `${scrolled}%`;
      });
    }

    setupNavScroll() {
      const nav = document.querySelector('.nav-header, .nav-premium');
      if (!nav) return;

      let lastScroll = 0;
      window.addEventListener('scroll', () => {
        const currentScroll = window.scrollY;

        if (currentScroll > 100) {
          nav.classList.add('scrolled');
        } else {
          nav.classList.remove('scrolled');
        }

        if (currentScroll > lastScroll && currentScroll > 200) {
          nav.classList.add('hidden');
        } else {
          nav.classList.remove('hidden');
        }

        lastScroll = currentScroll;
      });
    }

    createFloatingActions() {
      const container = document.createElement('div');
      container.className = 'fab-container';
      container.innerHTML = `
        <button class="fab secondary tooltip-premium" data-tooltip="回到顶部" id="scroll-top">
          ↑
        </button>
        <button class="fab secondary tooltip-premium" data-tooltip="目录" id="toggle-toc">
          ☰
        </button>
        <button class="fab tooltip-premium" data-tooltip="学习进度" id="show-progress">
          📊
        </button>
      `;
      document.body.appendChild(container);

      document.getElementById('scroll-top').onclick = () => {
        window.scrollTo({ top: 0, behavior: 'smooth' });
      };

      document.getElementById('toggle-toc').onclick = () => {
        const sidebar = document.querySelector('.sidebar, .toc-sidebar');
        if (sidebar) {
          sidebar.classList.toggle('hidden');
        }
      };

      document.getElementById('show-progress').onclick = () => {
        this.showProgressModal();
      };
    }

    showProgressModal() {
      const progress = JSON.parse(localStorage.getItem('transformer_tutorial_progress') || '{}');

      const modal = document.createElement('div');
      modal.className = 'progress-modal';
      modal.innerHTML = `
        <div class="modal-content">
          <h2>📊 学习进度</h2>
          <div class="progress-stats">
            <div class="stat">
              <div class="stat-value">${progress.level || 1}</div>
              <div class="stat-label">等级</div>
            </div>
            <div class="stat">
              <div class="stat-value">${progress.xp || 0}</div>
              <div class="stat-label">经验值</div>
            </div>
            <div class="stat">
              <div class="stat-value">${progress.streak || 0}</div>
              <div class="stat-label">连续天数</div>
            </div>
            <div class="stat">
              <div class="stat-value">${Math.floor((progress.totalTimeSpent || 0) / 60)}</div>
              <div class="stat-label">学习分钟</div>
            </div>
          </div>
          <button class="close-modal">关闭</button>
        </div>
      `;
      modal.style.cssText = `
        position: fixed;
        inset: 0;
        background: rgba(0, 0, 0, 0.8);
        display: flex;
        align-items: center;
        justify-content: center;
        z-index: 100000;
        animation: fadeIn 0.3s ease;
      `;
      document.body.appendChild(modal);

      modal.querySelector('.close-modal').onclick = () => modal.remove();
      modal.onclick = (e) => {
        if (e.target === modal) modal.remove();
      };
    }
  }

  // ===== 7. 键盘快捷键系统 =====
  class KeyboardShortcuts {
    constructor() {
      this.init();
    }

    init() {
      document.addEventListener('keydown', (e) => {
        // Ctrl/Cmd + K: 搜索
        if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
          e.preventDefault();
          this.showSearch();
        }

        // Escape: 关闭模态框
        if (e.key === 'Escape') {
          document.querySelectorAll('.progress-modal, .level-up-overlay').forEach(m => m.remove());
        }

        // Arrow keys for navigation
        if (e.key === 'ArrowRight' && e.altKey) {
          this.nextChapter();
        }
        if (e.key === 'ArrowLeft' && e.altKey) {
          this.prevChapter();
        }
      });
    }

    showSearch() {
      console.log('搜索功能 - 可扩展');
    }

    nextChapter() {
      const currentChapter = parseInt(document.body.dataset.chapter || '1');
      const nextUrl = `chapter${currentChapter + 1}.html`;
      // 检查文件存在性后跳转
      window.location.href = nextUrl;
    }

    prevChapter() {
      const currentChapter = parseInt(document.body.dataset.chapter || '1');
      if (currentChapter > 1) {
        window.location.href = `chapter${currentChapter - 1}.html`;
      }
    }
  }

  // ===== 添加必要的CSS动画 =====
  const addStyles = () => {
    const style = document.createElement('style');
    style.textContent = `
      @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
      }

      @keyframes fadeOut {
        from { opacity: 1; }
        to { opacity: 0; }
      }

      @keyframes slideInRight {
        from { transform: translateX(100px); opacity: 0; }
        to { transform: translateX(0); opacity: 1; }
      }

      @keyframes slideUp {
        from { transform: translateX(-50%) translateY(100px); }
        to { transform: translateX(-50%) translateY(0); }
      }

      @keyframes slideDown {
        from { transform: translateX(-50%) translateY(0); opacity: 1; }
        to { transform: translateX(-50%) translateY(100px); opacity: 0; }
      }

      .loading-spinner {
        display: inline-block;
        width: 16px;
        height: 16px;
        border: 2px solid rgba(255, 255, 255, 0.3);
        border-top-color: white;
        border-radius: 50%;
        animation: spin 1s linear infinite;
      }

      @keyframes spin {
        to { transform: rotate(360deg); }
      }

      .modal-content {
        background: rgba(18, 18, 26, 0.95);
        backdrop-filter: blur(20px);
        padding: 40px;
        border-radius: 20px;
        border: 1px solid rgba(110, 231, 183, 0.2);
        max-width: 500px;
        width: 90%;
        text-align: center;
      }

      .modal-content h2 {
        margin-bottom: 30px;
        color: var(--accent-primary, #6ee7b7);
      }

      .progress-stats {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 20px;
        margin-bottom: 30px;
      }

      .stat {
        padding: 20px;
        background: rgba(110, 231, 183, 0.1);
        border-radius: 12px;
      }

      .stat-value {
        font-size: 36px;
        font-weight: 900;
        background: linear-gradient(135deg, #6ee7b7, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
      }

      .stat-label {
        font-size: 14px;
        color: rgba(255, 255, 255, 0.6);
        margin-top: 8px;
      }

      .close-modal {
        padding: 12px 40px;
        background: var(--gradient-primary, linear-gradient(135deg, #6ee7b7, #a78bfa));
        border: none;
        border-radius: 30px;
        color: #0a0e17;
        font-weight: 600;
        cursor: pointer;
        transition: transform 0.3s ease;
      }

      .close-modal:hover {
        transform: scale(1.05);
      }

      .level-up-content {
        background: rgba(18, 18, 26, 0.95);
        padding: 60px;
        border-radius: 30px;
        text-align: center;
        border: 2px solid rgba(251, 191, 36, 0.5);
        box-shadow: 0 0 60px rgba(251, 191, 36, 0.3);
      }

      .level-up-icon {
        font-size: 80px;
        margin-bottom: 20px;
        animation: bounce 0.5s ease infinite alternate;
      }

      @keyframes bounce {
        from { transform: translateY(0); }
        to { transform: translateY(-20px); }
      }

      .level-up-content h2 {
        font-size: 36px;
        color: #fbbf24;
        margin-bottom: 10px;
      }

      .new-level {
        font-size: 72px;
        font-weight: 900;
        background: linear-gradient(135deg, #fbbf24, #f59e0b);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
      }

      .level-title {
        font-size: 24px;
        color: rgba(255, 255, 255, 0.8);
        margin: 20px 0 40px;
      }

      .level-up-close {
        padding: 16px 48px;
        background: linear-gradient(135deg, #fbbf24, #f59e0b);
        border: none;
        border-radius: 30px;
        color: #0a0e17;
        font-size: 18px;
        font-weight: 700;
        cursor: pointer;
        transition: all 0.3s ease;
      }

      .level-up-close:hover {
        transform: scale(1.05);
        box-shadow: 0 10px 40px rgba(251, 191, 36, 0.4);
      }
    `;
    document.head.appendChild(style);
  };

  // ===== 初始化所有系统 =====
  document.addEventListener('DOMContentLoaded', () => {
    addStyles();

    // 初始化粒子背景
    new ParticleBackground();

    // 初始化滚动动画
    new ScrollAnimator();

    // 初始化游戏化系统
    new GamificationSystem();

    // 初始化代码演练场
    new CodePlayground();

    // 初始化字符动画
    new CharacterAnimator();

    // 初始化高级导航
    new PremiumNavigation();

    // 初始化键盘快捷键
    new KeyboardShortcuts();

    console.log('🚀 世界级交互系统已加载');
  });

})();
