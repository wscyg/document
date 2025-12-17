/**
 * 大模型推理优化教程 - 动画效果库
 * Agent 3 可视化优化 - 交互动画系统
 *
 * 功能：
 * - 滚动触发动画
 * - SVG动画效果
 * - 页面交互
 * - 进度跟踪
 */

/**
 * 初始化动画系统
 */
class AnimationSystem {
  constructor() {
    this.observers = [];
    this.scrollProgress = 0;
    this.init();
  }

  init() {
    this.setupScrollObserver();
    this.setupProgressBar();
    this.setupBackToTop();
    this.setupCodeCopy();
    this.setupSVGInteractions();
    this.setupSmoothScroll();
  }

  /**
   * 滚动观察器 - 元素进入视口时触发动画
   */
  setupScrollObserver() {
    const observerOptions = {
      threshold: 0.1,
      rootMargin: '0px 0px -10% 0px'
    };

    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('animate-in');
          // 对于SVG元素，触发特殊动画
          if (entry.target.tagName === 'svg' || entry.target.querySelector('svg')) {
            this.animateSVG(entry.target);
          }
        }
      });
    }, observerOptions);

    // 观察所有需要动画的元素
    document.addEventListener('DOMContentLoaded', () => {
      const animateElements = document.querySelectorAll('.card, .svg-container, section, .code-block');
      animateElements.forEach(el => {
        observer.observe(el);
      });
    });

    this.observers.push(observer);
  }

  /**
   * SVG动画
   */
  animateSVG(container) {
    const svg = container.tagName === 'svg' ? container : container.querySelector('svg');
    if (!svg) return;

    // 获取SVG中的所有图形元素
    const elements = svg.querySelectorAll('rect, circle, line, path, polygon, text');

    elements.forEach((el, index) => {
      // 延迟动画以创建级联效果
      setTimeout(() => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(20px)';

        // 使用GSAP或CSS过渡
        if (typeof gsap !== 'undefined') {
          gsap.to(el, {
            opacity: 1,
            y: 0,
            duration: 0.6,
            ease: 'power2.out'
          });
        } else {
          el.style.transition = 'all 0.6s ease-out';
          requestAnimationFrame(() => {
            el.style.opacity = '1';
            el.style.transform = 'translateY(0)';
          });
        }
      }, index * 50);
    });
  }

  /**
   * 阅读进度条
   */
  setupProgressBar() {
    const progressBar = document.createElement('div');
    progressBar.className = 'progress-bar';
    progressBar.style.cssText = `
      position: fixed;
      top: 0;
      left: 0;
      height: 3px;
      background: linear-gradient(90deg, #00e5ff, #d946ef);
      z-index: 9999;
      width: 0%;
      transition: width 0.1s ease;
    `;
    document.body.appendChild(progressBar);

    window.addEventListener('scroll', () => {
      const windowHeight = document.documentElement.scrollHeight - window.innerHeight;
      const scrolled = (window.scrollY / windowHeight) * 100;
      this.scrollProgress = scrolled;
      progressBar.style.width = scrolled + '%';
    });
  }

  /**
   * 返回顶部按钮
   */
  setupBackToTop() {
    const backToTop = document.createElement('button');
    backToTop.className = 'back-to-top';
    backToTop.innerHTML = '↑';
    backToTop.setAttribute('aria-label', 'Back to top');
    document.body.appendChild(backToTop);

    window.addEventListener('scroll', () => {
      if (window.scrollY > 300) {
        backToTop.classList.add('visible');
      } else {
        backToTop.classList.remove('visible');
      }
    });

    backToTop.addEventListener('click', () => {
      window.scrollTo({
        top: 0,
        behavior: 'smooth'
      });
    });
  }

  /**
   * 代码复制功能
   */
  setupCodeCopy() {
    document.addEventListener('DOMContentLoaded', () => {
      const codeBlocks = document.querySelectorAll('.code-block, pre');

      codeBlocks.forEach(block => {
        // 创建复制按钮
        const copyBtn = document.createElement('button');
        copyBtn.className = 'code-copy-btn';
        copyBtn.textContent = '复制代码';
        copyBtn.style.cssText = `
          position: absolute;
          top: 10px;
          right: 10px;
          padding: 0.5rem 1rem;
          background: rgba(0, 229, 255, 0.1);
          border: 1px solid #00e5ff;
          border-radius: 6px;
          color: #00e5ff;
          cursor: pointer;
          font-size: 0.875rem;
          transition: all 0.3s ease;
        `;

        // 确保代码块是相对定位的
        if (block.style.position !== 'relative') {
          block.style.position = 'relative';
        }

        block.appendChild(copyBtn);

        copyBtn.addEventListener('click', async () => {
          const code = block.querySelector('code')?.textContent || block.textContent;

          try {
            await navigator.clipboard.writeText(code);
            copyBtn.textContent = '已复制!';
            copyBtn.style.background = '#22c55e';
            copyBtn.style.borderColor = '#22c55e';

            setTimeout(() => {
              copyBtn.textContent = '复制代码';
              copyBtn.style.background = 'rgba(0, 229, 255, 0.1)';
              copyBtn.style.borderColor = '#00e5ff';
            }, 2000);
          } catch (err) {
            copyBtn.textContent = '复制失败';
            setTimeout(() => {
              copyBtn.textContent = '复制代码';
            }, 2000);
          }
        });

        // Hover效果
        copyBtn.addEventListener('mouseenter', () => {
          copyBtn.style.background = '#00e5ff';
          copyBtn.style.color = '#0a0e27';
        });

        copyBtn.addEventListener('mouseleave', () => {
          if (copyBtn.textContent === '复制代码') {
            copyBtn.style.background = 'rgba(0, 229, 255, 0.1)';
            copyBtn.style.color = '#00e5ff';
          }
        });
      });
    });
  }

  /**
   * SVG交互效果
   */
  setupSVGInteractions() {
    document.addEventListener('DOMContentLoaded', () => {
      const svgs = document.querySelectorAll('svg');

      svgs.forEach(svg => {
        // 添加hover提示
        const interactiveElements = svg.querySelectorAll('rect, circle, path[data-tooltip]');

        interactiveElements.forEach(el => {
          const tooltip = el.getAttribute('data-tooltip');
          if (!tooltip) return;

          el.style.cursor = 'pointer';

          // 创建提示框
          const tooltipDiv = document.createElement('div');
          tooltipDiv.className = 'svg-tooltip';
          tooltipDiv.textContent = tooltip;
          tooltipDiv.style.cssText = `
            position: absolute;
            background: rgba(30, 33, 57, 0.95);
            color: white;
            padding: 0.5rem 1rem;
            border-radius: 6px;
            font-size: 0.875rem;
            pointer-events: none;
            opacity: 0;
            transition: opacity 0.3s ease;
            border: 1px solid rgba(0, 229, 255, 0.3);
            z-index: 1000;
          `;
          document.body.appendChild(tooltipDiv);

          el.addEventListener('mouseenter', (e) => {
            tooltipDiv.style.opacity = '1';
            // 添加发光效果
            el.style.filter = 'drop-shadow(0 0 10px #00e5ff)';
          });

          el.addEventListener('mousemove', (e) => {
            tooltipDiv.style.left = (e.pageX + 10) + 'px';
            tooltipDiv.style.top = (e.pageY + 10) + 'px';
          });

          el.addEventListener('mouseleave', () => {
            tooltipDiv.style.opacity = '0';
            el.style.filter = '';
          });
        });
      });
    });
  }

  /**
   * 平滑滚动
   */
  setupSmoothScroll() {
    document.addEventListener('DOMContentLoaded', () => {
      const links = document.querySelectorAll('a[href^="#"]');

      links.forEach(link => {
        link.addEventListener('click', (e) => {
          const href = link.getAttribute('href');
          if (href === '#') return;

          e.preventDefault();
          const target = document.querySelector(href);

          if (target) {
            const offsetTop = target.offsetTop - 80; // 考虑固定导航栏
            window.scrollTo({
              top: offsetTop,
              behavior: 'smooth'
            });
          }
        });
      });
    });
  }

  /**
   * 创建目录导航
   */
  createTableOfContents() {
    const headings = document.querySelectorAll('h2, h3');
    if (headings.length === 0) return;

    const toc = document.createElement('nav');
    toc.className = 'toc';
    toc.innerHTML = '<div class="toc-title">目录</div><ul class="toc-list"></ul>';

    const tocList = toc.querySelector('.toc-list');

    headings.forEach((heading, index) => {
      // 为标题添加ID
      if (!heading.id) {
        heading.id = `heading-${index}`;
      }

      const li = document.createElement('li');
      li.className = 'toc-item';
      if (heading.tagName === 'H3') {
        li.style.paddingLeft = '1rem';
      }

      const link = document.createElement('a');
      link.className = 'toc-link';
      link.href = `#${heading.id}`;
      link.textContent = heading.textContent.replace(/[📚🎯⚠️📈🔢💾⚙️📊🖥️🏗️🚀✨]/g, '').trim();

      li.appendChild(link);
      tocList.appendChild(li);
    });

    // 插入到页面
    const mainContent = document.querySelector('main, .container, body');
    if (mainContent) {
      mainContent.insertBefore(toc, mainContent.firstChild);
    }

    // 高亮当前章节
    this.highlightActiveSection(headings);
  }

  /**
   * 高亮当前阅读章节
   */
  highlightActiveSection(headings) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          const id = entry.target.id;
          const activeLink = document.querySelector(`.toc-link[href="#${id}"]`);

          // 移除所有active类
          document.querySelectorAll('.toc-item').forEach(item => {
            item.classList.remove('active');
          });

          // 添加active类到当前项
          if (activeLink) {
            activeLink.parentElement.classList.add('active');
          }
        }
      });
    }, {
      rootMargin: '-100px 0px -80% 0px'
    });

    headings.forEach(heading => {
      observer.observe(heading);
    });
  }

  /**
   * 键盘导航
   */
  setupKeyboardNavigation() {
    document.addEventListener('keydown', (e) => {
      // 左箭头 - 上一章
      if (e.key === 'ArrowLeft') {
        const prevLink = document.querySelector('a[href*="chapter"][rel="prev"]');
        if (prevLink) prevLink.click();
      }

      // 右箭头 - 下一章
      if (e.key === 'ArrowRight') {
        const nextLink = document.querySelector('a[href*="chapter"][rel="next"]');
        if (nextLink) nextLink.click();
      }

      // H键 - 返回首页
      if (e.key === 'h' || e.key === 'H') {
        window.location.href = 'index.html';
      }
    });
  }

  /**
   * 性能监控
   */
  monitorPerformance() {
    if ('PerformanceObserver' in window) {
      const observer = new PerformanceObserver((list) => {
        for (const entry of list.getEntries()) {
          console.log('Performance:', entry.name, entry.duration + 'ms');
        }
      });
      observer.observe({ entryTypes: ['measure', 'navigation'] });
    }
  }
}

/**
 * 专用SVG动画函数
 */
const SVGAnimations = {
  /**
   * 路径绘制动画
   */
  drawPath(pathElement, duration = 2000) {
    const length = pathElement.getTotalLength();
    pathElement.style.strokeDasharray = length;
    pathElement.style.strokeDashoffset = length;

    if (typeof gsap !== 'undefined') {
      gsap.to(pathElement, {
        strokeDashoffset: 0,
        duration: duration / 1000,
        ease: 'power2.out'
      });
    } else {
      pathElement.style.transition = `stroke-dashoffset ${duration}ms ease-out`;
      requestAnimationFrame(() => {
        pathElement.style.strokeDashoffset = '0';
      });
    }
  },

  /**
   * 数字动画
   */
  animateNumber(element, start, end, duration = 2000) {
    const startTime = Date.now();
    const animate = () => {
      const elapsed = Date.now() - startTime;
      const progress = Math.min(elapsed / duration, 1);
      const current = start + (end - start) * this.easeOutCubic(progress);

      element.textContent = Math.round(current);

      if (progress < 1) {
        requestAnimationFrame(animate);
      }
    };
    animate();
  },

  /**
   * 柱状图增长动画
   */
  animateBar(rectElement, targetHeight, duration = 1000) {
    const startHeight = 0;
    const startY = parseFloat(rectElement.getAttribute('y')) + targetHeight;

    if (typeof gsap !== 'undefined') {
      gsap.fromTo(rectElement,
        { attr: { height: startHeight, y: startY } },
        {
          attr: { height: targetHeight, y: startY - targetHeight },
          duration: duration / 1000,
          ease: 'power2.out'
        }
      );
    } else {
      rectElement.style.transition = `all ${duration}ms ease-out`;
      requestAnimationFrame(() => {
        rectElement.setAttribute('height', targetHeight);
        rectElement.setAttribute('y', startY - targetHeight);
      });
    }
  },

  /**
   * 脉冲动画
   */
  pulse(element, scale = 1.1, duration = 1000) {
    if (typeof gsap !== 'undefined') {
      gsap.to(element, {
        scale: scale,
        duration: duration / 2000,
        yoyo: true,
        repeat: -1,
        ease: 'power1.inOut'
      });
    }
  },

  /**
   * 缓动函数
   */
  easeOutCubic(t) {
    return 1 - Math.pow(1 - t, 3);
  },

  easeInOutCubic(t) {
    return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
  }
};

/**
 * 初始化函数
 */
function initAnimations() {
  const animSystem = new AnimationSystem();

  // 创建目录
  animSystem.createTableOfContents();

  // 键盘导航
  animSystem.setupKeyboardNavigation();

  // 性能监控 (开发模式)
  if (window.location.hostname === 'localhost') {
    animSystem.monitorPerformance();
  }

  return animSystem;
}

// 自动初始化
if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initAnimations);
} else {
  initAnimations();
}

// 导出
if (typeof module !== 'undefined' && module.exports) {
  module.exports = { AnimationSystem, SVGAnimations, initAnimations };
}
