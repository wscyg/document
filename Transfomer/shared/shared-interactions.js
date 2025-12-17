/**
 * Transformer 教程 - 统一交互脚本
 * 版本: 1.0
 */

// ===========================
// 1. 导航栏交互
// ===========================

class NavigationController {
  constructor() {
    this.nav = document.querySelector('.nav-header');
    this.sidebar = document.querySelector('.sidebar');
    this.toggleBtn = document.querySelector('.nav-button[data-action="toggle-sidebar"]');
    this.progressBar = document.querySelector('.progress-bar');
    this.lastScrollTop = 0;

    this.init();
  }

  init() {
    // 侧边栏切换
    if (this.toggleBtn && this.sidebar) {
      this.toggleBtn.addEventListener('click', () => this.toggleSidebar());
    }

    // 导航栏自动隐藏
    window.addEventListener('scroll', () => this.handleScroll());

    // 进度条更新
    if (this.progressBar) {
      window.addEventListener('scroll', () => this.updateProgress());
    }

    // 侧边栏目录高亮
    this.initTocHighlight();
  }

  toggleSidebar() {
    this.sidebar.classList.toggle('hidden');
  }

  handleScroll() {
    const scrollTop = window.pageYOffset || document.documentElement.scrollTop;

    if (scrollTop > this.lastScrollTop && scrollTop > 100) {
      // 向下滚动 - 隐藏导航栏
      this.nav?.classList.add('hidden');
    } else {
      // 向上滚动 - 显示导航栏
      this.nav?.classList.remove('hidden');
    }

    this.lastScrollTop = scrollTop;
  }

  updateProgress() {
    const windowHeight = window.innerHeight;
    const documentHeight = document.documentElement.scrollHeight;
    const scrollTop = window.pageYOffset || document.documentElement.scrollTop;

    const progress = (scrollTop / (documentHeight - windowHeight)) * 100;

    if (this.progressBar) {
      this.progressBar.style.width = `${progress}%`;
    }
  }

  initTocHighlight() {
    const tocItems = document.querySelectorAll('.toc-item');
    const sections = document.querySelectorAll('[id]');

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            const id = entry.target.getAttribute('id');
            tocItems.forEach((item) => {
              item.classList.remove('active');
              if (item.getAttribute('href') === `#${id}`) {
                item.classList.add('active');
              }
            });
          }
        });
      },
      { threshold: 0.5 }
    );

    sections.forEach((section) => observer.observe(section));
  }
}

// ===========================
// 2. 代码块交互
// ===========================

class CodeBlockController {
  constructor() {
    this.init();
  }

  init() {
    // 初始化所有代码块的复制按钮
    const copyButtons = document.querySelectorAll('.copy-button');
    copyButtons.forEach((button) => {
      button.addEventListener('click', () => this.copyCode(button));
    });

    // 代码标签页切换
    const codeTabs = document.querySelectorAll('.code-tab');
    codeTabs.forEach((tab) => {
      tab.addEventListener('click', () => this.switchTab(tab));
    });
  }

  async copyCode(button) {
    const codeContainer = button.closest('.code-container');
    const codeContent = codeContainer.querySelector('.code-content code');

    if (!codeContent) return;

    try {
      await navigator.clipboard.writeText(codeContent.textContent);

      // 视觉反馈
      button.textContent = '✓ Copied!';
      button.classList.add('copied');

      setTimeout(() => {
        button.textContent = 'Copy';
        button.classList.remove('copied');
      }, 2000);
    } catch (err) {
      console.error('Failed to copy code:', err);
      button.textContent = '✗ Failed';

      setTimeout(() => {
        button.textContent = 'Copy';
      }, 2000);
    }
  }

  switchTab(clickedTab) {
    const container = clickedTab.closest('.code-header');
    const tabs = container.querySelectorAll('.code-tab');

    // 移除所有活动状态
    tabs.forEach((tab) => tab.classList.remove('active'));

    // 添加活动状态到点击的标签
    clickedTab.classList.add('active');

    // 这里可以添加切换代码内容的逻辑
    // 根据 data-lang 属性显示不同的代码
  }
}

// ===========================
// 3. 揭示答案交互
// ===========================

class RevealAnswerController {
  constructor() {
    this.init();
  }

  init() {
    const revealButtons = document.querySelectorAll('.reveal-button');
    revealButtons.forEach((button) => {
      button.addEventListener('click', () => this.toggleAnswer(button));
    });
  }

  toggleAnswer(button) {
    const container = button.closest('.reveal-answer');
    const answerContent = container.querySelector('.answer-content');

    if (!answerContent) return;

    const isOpen = answerContent.classList.contains('show');

    if (isOpen) {
      answerContent.classList.remove('show');
      button.classList.remove('active');
      button.innerHTML = '<span class="arrow">▶</span> Show Answer';
    } else {
      answerContent.classList.add('show');
      button.classList.add('active');
      button.innerHTML = '<span class="arrow">▼</span> Hide Answer';
    }
  }
}

// ===========================
// 4. 学习旅程追踪
// ===========================

class LearningJourneyController {
  constructor() {
    this.checkpoints = [];
    this.completedCount = 0;
    this.init();
  }

  init() {
    const checkpointElements = document.querySelectorAll('.checkpoint');

    checkpointElements.forEach((element, index) => {
      this.checkpoints.push({
        element,
        completed: element.classList.contains('completed'),
        index
      });

      element.addEventListener('click', () => this.toggleCheckpoint(index));
    });

    this.updateProgress();
  }

  toggleCheckpoint(index) {
    const checkpoint = this.checkpoints[index];

    if (checkpoint) {
      checkpoint.completed = !checkpoint.completed;
      checkpoint.element.classList.toggle('completed');
      this.updateProgress();

      // 保存到 localStorage
      this.saveProgress();
    }
  }

  updateProgress() {
    this.completedCount = this.checkpoints.filter((cp) => cp.completed).length;
    const totalCount = this.checkpoints.length;
    const percentage = totalCount > 0 ? (this.completedCount / totalCount) * 100 : 0;

    // 更新进度条
    const progressFill = document.querySelector('.journey-progress-fill');
    if (progressFill) {
      progressFill.style.width = `${percentage}%`;
    }

    // 更新文本
    const progressText = document.querySelector('.journey-progress-text');
    if (progressText) {
      progressText.textContent = `${this.completedCount} / ${totalCount} completed`;
    }
  }

  saveProgress() {
    const progress = this.checkpoints.map((cp) => cp.completed);
    const chapterKey = `learning-progress-${window.location.pathname}`;
    localStorage.setItem(chapterKey, JSON.stringify(progress));
  }

  loadProgress() {
    const chapterKey = `learning-progress-${window.location.pathname}`;
    const saved = localStorage.getItem(chapterKey);

    if (saved) {
      const progress = JSON.parse(saved);
      progress.forEach((completed, index) => {
        if (this.checkpoints[index]) {
          this.checkpoints[index].completed = completed;
          if (completed) {
            this.checkpoints[index].element.classList.add('completed');
          }
        }
      });
      this.updateProgress();
    }
  }
}

// ===========================
// 5. Scroll 触发动画
// ===========================

class ScrollAnimationController {
  constructor() {
    this.init();
  }

  init() {
    const elements = document.querySelectorAll(
      '.reveal-on-scroll, .reveal-from-left, .reveal-from-right, .reveal-scale'
    );

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            // 可选: 动画完成后停止观察
            // observer.unobserve(entry.target);
          }
        });
      },
      {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
      }
    );

    elements.forEach((el) => observer.observe(el));
  }
}

// ===========================
// 6. 字符逐个显现动画
// ===========================

class CharAnimationController {
  constructor() {
    this.init();
  }

  init() {
    const elements = document.querySelectorAll('[data-char-animate]');

    elements.forEach((element) => {
      this.prepareElement(element);
    });

    this.observeElements(elements);
  }

  prepareElement(element) {
    const text = element.textContent;
    const chars = text.split('');

    element.textContent = '';

    chars.forEach((char) => {
      const span = document.createElement('span');
      span.className = 'char';
      span.textContent = char === ' ' ? '\u00A0' : char;
      element.appendChild(span);
    });
  }

  animateChars(element) {
    const chars = element.querySelectorAll('.char');

    chars.forEach((char, index) => {
      setTimeout(() => {
        char.classList.add('visible');
      }, index * 25); // 每个字符间隔 25ms
    });
  }

  observeElements(elements) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            this.animateChars(entry.target);
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.5 }
    );

    elements.forEach((el) => observer.observe(el));
  }
}

// ===========================
// 7. SVG 图表交互
// ===========================

class DiagramController {
  constructor() {
    this.init();
  }

  init() {
    const diagrams = document.querySelectorAll('.diagram-wrapper');

    diagrams.forEach((diagram) => {
      // 双击缩放
      diagram.addEventListener('dblclick', () => {
        diagram.classList.toggle('zoomed');
      });

      // 添加缩放按钮
      this.addZoomButton(diagram);
    });
  }

  addZoomButton(diagram) {
    const button = document.createElement('button');
    button.className = 'diagram-zoom-btn';
    button.textContent = '🔍';
    button.style.cssText = `
      position: absolute;
      top: 10px;
      right: 10px;
      background: var(--accent-primary);
      color: var(--bg-primary);
      border: none;
      border-radius: var(--radius-full);
      width: 32px;
      height: 32px;
      cursor: pointer;
      font-size: 1rem;
      transition: all var(--duration-fast) var(--ease-out);
    `;

    button.addEventListener('click', () => {
      diagram.classList.toggle('zoomed');
    });

    // 确保 diagram 是相对定位
    if (getComputedStyle(diagram).position === 'static') {
      diagram.style.position = 'relative';
    }

    diagram.appendChild(button);
  }
}

// ===========================
// 8. 主题切换 (可选)
// ===========================

class ThemeController {
  constructor() {
    this.currentTheme = localStorage.getItem('theme') || 'dark';
    this.init();
  }

  init() {
    const themeToggle = document.querySelector('[data-action="toggle-theme"]');

    if (themeToggle) {
      themeToggle.addEventListener('click', () => this.toggleTheme());
    }

    this.applyTheme();
  }

  toggleTheme() {
    this.currentTheme = this.currentTheme === 'dark' ? 'light' : 'dark';
    this.applyTheme();
    localStorage.setItem('theme', this.currentTheme);
  }

  applyTheme() {
    document.documentElement.setAttribute('data-theme', this.currentTheme);
  }
}

// ===========================
// 9. 初始化所有控制器
// ===========================

document.addEventListener('DOMContentLoaded', () => {
  // 初始化所有功能
  new NavigationController();
  new CodeBlockController();
  new RevealAnswerController();

  const journeyController = new LearningJourneyController();
  journeyController.loadProgress();

  new ScrollAnimationController();
  new CharAnimationController();
  new DiagramController();
  new ThemeController();

  console.log('✨ All interactions initialized');
});

// ===========================
// 10. 工具函数
// ===========================

// 平滑滚动到元素
function smoothScrollTo(elementId) {
  const element = document.getElementById(elementId);
  if (element) {
    element.scrollIntoView({
      behavior: 'smooth',
      block: 'start'
    });
  }
}

// 添加到全局作用域
window.smoothScrollTo = smoothScrollTo;

// 检测浏览器支持
function checkBrowserSupport() {
  const features = {
    intersectionObserver: 'IntersectionObserver' in window,
    clipboard: navigator.clipboard !== undefined,
    backdropFilter: CSS.supports('backdrop-filter', 'blur(10px)')
  };

  if (!features.intersectionObserver) {
    console.warn('IntersectionObserver not supported. Some animations may not work.');
  }

  if (!features.clipboard) {
    console.warn('Clipboard API not supported. Code copying may not work.');
  }

  if (!features.backdropFilter) {
    console.warn('Backdrop filter not supported. Some visual effects may differ.');
  }

  return features;
}

checkBrowserSupport();
