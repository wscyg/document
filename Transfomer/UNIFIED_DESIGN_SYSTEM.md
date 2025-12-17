# Transformer 教程统一视觉设计系统

> 基于对所有13个章节的深度分析,整合 test.html 的便签美学与 chapter14.html 的沉浸式暗黑主题

## 📊 现状分析总结

### 当前设计差异

| 维度 | Chapter 1-4 | Chapter 5-8 | Chapter 9-13 |
|------|------------|------------|--------------|
| **主色调** | 电影级柔和 → 现代暗黑 | 多彩渐变 → 蓝紫科学 | 紫色 → 多色 → 金色 |
| **导航** | 基础 | 中等复杂度 | 固定+侧边栏 |
| **SVG数量** | 少-中 | 60+ | 30+ |
| **动画** | 基础 | 丰富(8-10种) | 复杂背景动画 |
| **教学法** | 故事+对话 | 问题驱动 | 对话+追踪 |

### 关键发现

**优点:**
- ✅ 深色主题一致性好
- ✅ 丰富的SVG可视化(总计100+)
- ✅ 创新的教学方法(苏格拉底对话、引导问题)
- ✅ 代码示例展示完善

**问题:**
- ❌ 颜色系统分裂(至少3套不同的调色板)
- ❌ 组件样式重复定义
- ❌ 动画库不统一
- ❌ 响应式处理不完整
- ❌ 缺乏辅助功能支持

---

## 🎨 统一设计令牌 (Design Tokens)

### 颜色系统

#### 主色调 (Primary Colors)
```css
:root {
  /* 深色背景层级 - 三层渐进 */
  --bg-deep: #08080c;           /* 最深背景 */
  --bg-primary: #0c0c12;        /* 主背景 */
  --bg-secondary: #12121a;      /* 次背景 */
  --bg-tertiary: #1a1a24;       /* 第三层 */

  /* 强调色 - 基于test.html的启发 + chapter14的暗黑主题 */
  --accent-primary: #6ee7b7;    /* 青绿色 - 主要强调 */
  --accent-secondary: #a78bfa;  /* 紫色 - 次要强调 */
  --accent-tertiary: #fbbf24;   /* 金黄色 - 第三强调 */

  /* 语义色 */
  --color-success: #22c55e;     /* 绿色 - 成功/正确 */
  --color-warning: #fbbf24;     /* 黄色 - 警告/重点 */
  --color-error: #ef4444;       /* 红色 - 错误/危险 */
  --color-info: #06b6d4;        /* 青色 - 信息/提示 */

  /* 渐变色 - 用于标题和特殊元素 */
  --gradient-primary: linear-gradient(135deg, #6ee7b7 0%, #a78bfa 50%, #ec4899 100%);
  --gradient-accent: linear-gradient(45deg, #fbbf24, #f59e0b, #f97316);
  --gradient-soft: linear-gradient(135deg, rgba(110,231,183,0.1) 0%, rgba(167,139,250,0.1) 100%);

  /* 发光效果 */
  --glow-green: rgba(110, 231, 183, 0.15);
  --glow-purple: rgba(167, 139, 250, 0.15);
  --glow-gold: rgba(251, 191, 36, 0.15);
}
```

#### 文本颜色
```css
:root {
  --text-primary: rgba(255, 255, 255, 0.95);
  --text-secondary: rgba(255, 255, 255, 0.75);
  --text-tertiary: rgba(255, 255, 255, 0.55);
  --text-muted: rgba(255, 255, 255, 0.35);

  /* 代码高亮 */
  --code-keyword: #a78bfa;
  --code-function: #38bdf8;
  --code-string: #fbbf24;
  --code-comment: #94a3b8;
  --code-number: #4ade80;
  --code-class: #06b6d4;
}
```

#### 便签纸颜色 (来自 test.html)
```css
:root {
  /* 便签纸基色 */
  --note-default: linear-gradient(135deg, #fffef9 0%, #fff9e6 25%, #fffef5 50%, #fefcf3 75%, #fffdf7 100%);
  --note-yellow: linear-gradient(135deg, #fefce8 0%, #fef9c3 30%, #fef08a 60%, #fefce8 100%);
  --note-pink: linear-gradient(135deg, #fdf2f8 0%, #fce7f3 30%, #fbcfe8 60%, #fdf2f8 100%);
  --note-blue: linear-gradient(135deg, #eff6ff 0%, #dbeafe 30%, #bfdbfe 60%, #eff6ff 100%);
  --note-green: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 30%, #bbf7d0 60%, #f0fdf4 100%);

  /* 图钉颜色 */
  --pin-red: linear-gradient(135deg, #ef4444, #dc2626, #b91c1c);
  --pin-blue: linear-gradient(135deg, #3b82f6, #2563eb, #1d4ed8);
  --pin-gold: linear-gradient(135deg, #f59e0b, #d97706, #b45309);
}
```

---

### 字体系统

#### 字体家族
```css
:root {
  /* 正文字体 */
  --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI',
               'Noto Sans SC', 'Microsoft YaHei', sans-serif;

  /* 标题字体 */
  --font-display: 'Noto Serif SC', 'Inter', -apple-system, serif;

  /* 代码字体 */
  --font-mono: 'JetBrains Mono', 'Fira Code', 'SF Mono',
               'Consolas', 'Monaco', monospace;

  /* 手写字体 (用于便签) */
  --font-handwriting: 'Caveat', 'Patrick Hand', cursive;
}
```

#### 字体大小阶梯
```css
:root {
  /* 使用 clamp() 实现响应式 */
  --text-xs: clamp(0.75rem, 1.5vw, 0.875rem);
  --text-sm: clamp(0.875rem, 2vw, 1rem);
  --text-base: clamp(1rem, 2.5vw, 1.125rem);
  --text-lg: clamp(1.125rem, 3vw, 1.25rem);
  --text-xl: clamp(1.25rem, 3.5vw, 1.5rem);
  --text-2xl: clamp(1.5rem, 4vw, 1.875rem);
  --text-3xl: clamp(1.875rem, 5vw, 2.25rem);
  --text-4xl: clamp(2.25rem, 6vw, 3rem);
  --text-5xl: clamp(2.5rem, 7vw, 3.75rem);

  /* 行高 */
  --leading-tight: 1.25;
  --leading-normal: 1.5;
  --leading-relaxed: 1.75;
  --leading-loose: 2;

  /* 字重 */
  --font-light: 300;
  --font-normal: 400;
  --font-medium: 500;
  --font-semibold: 600;
  --font-bold: 700;
  --font-black: 900;
}
```

---

### 间距系统

```css
:root {
  /* 基础单位 */
  --spacing-xs: 0.5rem;      /* 8px */
  --spacing-sm: 0.75rem;     /* 12px */
  --spacing-md: 1rem;        /* 16px */
  --spacing-lg: 1.5rem;      /* 24px */
  --spacing-xl: 2rem;        /* 32px */
  --spacing-2xl: 2.5rem;     /* 40px */
  --spacing-3xl: 3rem;       /* 48px */
  --spacing-4xl: 4rem;       /* 64px */

  /* 特殊间距 */
  --spacing-section: var(--spacing-4xl);
  --spacing-component: var(--spacing-2xl);
  --spacing-card: var(--spacing-xl);
}
```

---

### 圆角系统

```css
:root {
  --radius-sm: 0.5rem;       /* 8px - 小卡片 */
  --radius-md: 0.75rem;      /* 12px - 标准卡片 */
  --radius-lg: 1rem;         /* 16px - 大卡片 */
  --radius-xl: 1.5rem;       /* 24px - 特大卡片 */
  --radius-2xl: 2rem;        /* 32px - Hero区域 */
  --radius-full: 999px;      /* 完全圆角 - 按钮/标签 */
}
```

---

### 阴影系统

```css
:root {
  /* 卡片阴影 - 多层叠加营造深度 */
  --shadow-sm:
    0 1px 2px rgba(0, 0, 0, 0.05),
    0 1px 3px rgba(0, 0, 0, 0.1);

  --shadow-md:
    0 2px 4px rgba(0, 0, 0, 0.08),
    0 4px 8px rgba(0, 0, 0, 0.12);

  --shadow-lg:
    0 4px 8px rgba(0, 0, 0, 0.12),
    0 8px 16px rgba(0, 0, 0, 0.16);

  --shadow-xl:
    0 8px 16px rgba(0, 0, 0, 0.16),
    0 16px 32px rgba(0, 0, 0, 0.24);

  --shadow-2xl:
    0 16px 32px rgba(0, 0, 0, 0.24),
    0 32px 64px rgba(0, 0, 0, 0.32);

  /* 便签纸阴影 (来自 test.html) */
  --shadow-note:
    0 1px 1px rgba(0,0,0,0.08),
    0 2px 2px rgba(0,0,0,0.08),
    0 4px 4px rgba(0,0,0,0.08),
    0 8px 8px rgba(0,0,0,0.08),
    0 16px 32px rgba(0,0,0,0.15);

  /* 发光阴影 */
  --shadow-glow-green: 0 0 20px var(--glow-green);
  --shadow-glow-purple: 0 0 20px var(--glow-purple);
  --shadow-glow-gold: 0 0 20px var(--glow-gold);
}
```

---

### 动画系统

#### 时长和缓动
```css
:root {
  /* 持续时间 */
  --duration-fast: 0.15s;
  --duration-normal: 0.3s;
  --duration-slow: 0.5s;
  --duration-slower: 0.8s;

  /* 缓动函数 */
  --ease-in: cubic-bezier(0.4, 0, 1, 1);
  --ease-out: cubic-bezier(0, 0, 0.2, 1);
  --ease-in-out: cubic-bezier(0.4, 0, 0.2, 1);
  --ease-bounce: cubic-bezier(0.68, -0.55, 0.265, 1.55);
}
```

#### 核心动画关键帧
```css
/* 脉冲动画 */
@keyframes pulse {
  0%, 100% {
    transform: scale(1);
    opacity: 1;
  }
  50% {
    transform: scale(1.05);
    opacity: 0.85;
  }
}

/* 淡入上升 */
@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* 滑入 */
@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateX(-30px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

/* 环境光移动 (来自 chapter14) */
@keyframes ambientMove {
  0%, 100% {
    transform: translate(0, 0) scale(1);
  }
  33% {
    transform: translate(10%, -10%) scale(1.1);
  }
  66% {
    transform: translate(-10%, 10%) scale(0.9);
  }
}

/* 渐变流动 */
@keyframes gradientShift {
  0%, 100% {
    background-position: 0% 50%;
  }
  50% {
    background-position: 100% 50%;
  }
}

/* 字符逐个显现 (来自 chapter14) */
.char {
  display: inline-block;
  opacity: 0;
  transform: translateY(10px);
  transition: all 0.3s ease;
}

.char.visible {
  opacity: 1;
  transform: translateY(0);
}
```

---

### 响应式断点

```css
:root {
  --breakpoint-sm: 640px;    /* 手机横屏 */
  --breakpoint-md: 768px;    /* 平板竖屏 */
  --breakpoint-lg: 1024px;   /* 平板横屏/小笔记本 */
  --breakpoint-xl: 1280px;   /* 桌面 */
  --breakpoint-2xl: 1536px;  /* 大屏 */
}

/* 媒体查询混合 */
@media (max-width: 768px) {
  :root {
    /* 移动端调整 */
    --spacing-section: var(--spacing-2xl);
    --spacing-component: var(--spacing-lg);
  }
}
```

---

## 🧩 统一组件系统

### 1. 导航栏组件

```css
/* 固定导航栏 */
.nav-header {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  height: 64px;
  background: rgba(12, 12, 18, 0.85);
  backdrop-filter: blur(20px);
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
  z-index: 1000;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 var(--spacing-xl);
}

/* 进度条 */
.progress-bar {
  position: absolute;
  bottom: 0;
  left: 0;
  height: 3px;
  background: var(--gradient-primary);
  transition: width var(--duration-normal) var(--ease-out);
}

/* 侧边栏 */
.sidebar {
  position: fixed;
  top: 64px;
  left: 0;
  width: 280px;
  height: calc(100vh - 64px);
  background: rgba(12, 12, 18, 0.95);
  backdrop-filter: blur(20px);
  border-right: 1px solid rgba(255, 255, 255, 0.05);
  overflow-y: auto;
  padding: var(--spacing-xl);
  transition: transform var(--duration-normal) var(--ease-in-out);
}

.sidebar.hidden {
  transform: translateX(-100%);
}

/* 目录项 */
.toc-item {
  display: block;
  padding: var(--spacing-sm) var(--spacing-md);
  color: var(--text-secondary);
  text-decoration: none;
  border-radius: var(--radius-md);
  transition: all var(--duration-fast) var(--ease-out);
  position: relative;
}

.toc-item:hover {
  color: var(--text-primary);
  background: rgba(110, 231, 183, 0.08);
  transform: translateX(4px);
}

.toc-item.active {
  color: var(--accent-primary);
  background: var(--gradient-soft);
  border-left: 3px solid var(--accent-primary);
}
```

---

### 2. 卡片系统

```css
/* 基础卡片 */
.card {
  background: rgba(18, 18, 26, 0.85);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: var(--radius-lg);
  padding: var(--spacing-xl);
  box-shadow: var(--shadow-lg);
  transition: all var(--duration-normal) var(--ease-out);
}

.card:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-xl);
  border-color: rgba(110, 231, 183, 0.2);
}

/* 卡片变体 */
.card--success {
  border-left: 4px solid var(--color-success);
  background: linear-gradient(
    135deg,
    rgba(34, 197, 94, 0.08),
    rgba(18, 18, 26, 0.85)
  );
}

.card--warning {
  border-left: 4px solid var(--color-warning);
  background: linear-gradient(
    135deg,
    rgba(251, 191, 36, 0.08),
    rgba(18, 18, 26, 0.85)
  );
}

.card--error {
  border-left: 4px solid var(--color-error);
  background: linear-gradient(
    135deg,
    rgba(239, 68, 68, 0.08),
    rgba(18, 18, 26, 0.85)
  );
}

.card--info {
  border-left: 4px solid var(--color-info);
  background: linear-gradient(
    135deg,
    rgba(6, 182, 212, 0.08),
    rgba(18, 18, 26, 0.85)
  );
}

/* 概念卡片网格 */
.concept-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: var(--spacing-xl);
  margin: var(--spacing-3xl) 0;
}

.concept-card {
  position: relative;
  padding: var(--spacing-xl);
  border-radius: var(--radius-lg);
  transition: all var(--duration-normal) var(--ease-out);
}

.concept-card:hover {
  transform: translateY(-4px);
}

.concept-card--why {
  background: linear-gradient(135deg, rgba(239, 68, 68, 0.1), rgba(18, 18, 26, 0.85));
  border: 1px solid rgba(239, 68, 68, 0.2);
}

.concept-card--what {
  background: linear-gradient(135deg, rgba(34, 197, 94, 0.1), rgba(18, 18, 26, 0.85));
  border: 1px solid rgba(34, 197, 94, 0.2);
}

.concept-card--how {
  background: linear-gradient(135deg, rgba(59, 130, 246, 0.1), rgba(18, 18, 26, 0.85));
  border: 1px solid rgba(59, 130, 246, 0.2);
}

.concept-card--pitfall {
  background: linear-gradient(135deg, rgba(251, 191, 36, 0.1), rgba(18, 18, 26, 0.85));
  border: 1px solid rgba(251, 191, 36, 0.2);
}
```

---

### 3. 便签纸组件 (来自 test.html)

```css
/* 便签容器 */
.sticky-note {
  position: relative;
  display: inline-block;
  max-width: 400px;
  margin: var(--spacing-xl) auto;
}

/* 图钉 */
.pin {
  position: absolute;
  width: 24px;
  height: 24px;
  border-radius: 50%;
  z-index: 10;
  box-shadow:
    0 2px 4px rgba(0, 0, 0, 0.2),
    inset 0 -2px 4px rgba(0, 0, 0, 0.2),
    inset 0 2px 4px rgba(255, 255, 255, 0.3);
}

.pin.red {
  background: var(--pin-red);
  top: -8px;
  left: 30%;
}

.pin.blue {
  background: var(--pin-blue);
  top: -8px;
  right: 30%;
}

/* 便签纸 */
.note-paper {
  background: var(--note-default);
  padding: 2rem 2.5rem;
  border-radius: 4px;
  box-shadow: var(--shadow-note);
  transform: rotate(-1deg);
  transition: all var(--duration-normal) var(--ease-out);
}

.note-paper:hover {
  transform: rotate(0deg) translateY(-4px);
  box-shadow:
    0 2px 2px rgba(0,0,0,0.1),
    0 4px 4px rgba(0,0,0,0.1),
    0 8px 8px rgba(0,0,0,0.1),
    0 16px 16px rgba(0,0,0,0.1),
    0 32px 64px rgba(0,0,0,0.2);
}

/* 便签颜色变体 */
.note-paper.yellow {
  background: var(--note-yellow);
}

.note-paper.pink {
  background: var(--note-pink);
}

.note-paper.blue {
  background: var(--note-blue);
}

.note-paper.green {
  background: var(--note-green);
}

/* 便签内容 */
.note-content {
  position: relative;
}

.note-text {
  font-family: var(--font-handwriting);
  font-size: 1.5rem;
  color: #334155;
  line-height: var(--leading-relaxed);
  margin-bottom: var(--spacing-md);
}

.note-signature {
  font-family: var(--font-handwriting);
  font-size: 1.1rem;
  color: #64748b;
  text-align: right;
  font-style: italic;
}

/* 波浪下划线 */
.wavy-underline {
  text-decoration: underline wavy;
  text-decoration-color: #ef4444;
  text-underline-offset: 4px;
}

/* 胶带效果 */
.tape {
  position: absolute;
  width: 80px;
  height: 28px;
  background: linear-gradient(
    180deg,
    rgba(255, 255, 255, 0.6) 0%,
    rgba(255, 255, 255, 0.3) 50%,
    rgba(255, 255, 255, 0.5) 100%
  );
  opacity: 0.85;
  z-index: 10;
}

.tape.top-left {
  top: -8px;
  left: 30px;
  transform: rotate(-25deg);
}

.tape.top-right {
  top: -8px;
  right: 30px;
  transform: rotate(25deg);
}
```

---

### 4. 苏格拉底对话组件

```css
/* 对话容器 */
.socratic-dialogue {
  background: linear-gradient(
    135deg,
    rgba(99, 102, 241, 0.08),
    rgba(168, 85, 247, 0.08)
  );
  border-left: 4px solid var(--accent-secondary);
  border-radius: var(--radius-lg);
  padding: var(--spacing-xl);
  margin: var(--spacing-2xl) 0;
  transition: all var(--duration-normal) var(--ease-out);
}

.socratic-dialogue:hover {
  background: linear-gradient(
    135deg,
    rgba(99, 102, 241, 0.12),
    rgba(168, 85, 247, 0.12)
  );
}

/* 对话项 */
.dialogue-item {
  margin: var(--spacing-lg) 0;
}

.dialogue-speaker {
  font-weight: var(--font-semibold);
  font-size: var(--text-sm);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: var(--spacing-sm);
}

.dialogue-speaker.socrates {
  color: var(--accent-secondary);
}

.dialogue-speaker.student {
  color: var(--color-info);
}

.dialogue-text {
  color: var(--text-primary);
  line-height: var(--leading-relaxed);
  padding-left: var(--spacing-lg);
  border-left: 2px solid rgba(167, 139, 250, 0.3);
}
```

---

### 5. 引导问题组件

```css
/* 引导问题容器 */
.guided-question {
  position: relative;
  background: rgba(6, 182, 212, 0.08);
  border: 1px solid rgba(6, 182, 212, 0.2);
  border-radius: var(--radius-lg);
  padding: var(--spacing-xl);
  margin: var(--spacing-2xl) 0;
  transition: all var(--duration-normal) var(--ease-out);
}

.guided-question::before {
  content: '❓';
  position: absolute;
  top: -12px;
  left: var(--spacing-xl);
  font-size: 1.5rem;
  background: var(--bg-primary);
  padding: 0 var(--spacing-sm);
}

.guided-question:hover {
  transform: translateX(4px);
  background: rgba(6, 182, 212, 0.12);
}

/* 揭示答案 */
.reveal-answer {
  margin-top: var(--spacing-lg);
}

.reveal-button {
  background: var(--color-success);
  color: white;
  border: none;
  padding: var(--spacing-sm) var(--spacing-lg);
  border-radius: var(--radius-full);
  cursor: pointer;
  font-weight: var(--font-semibold);
  transition: all var(--duration-fast) var(--ease-out);
  display: flex;
  align-items: center;
  gap: var(--spacing-sm);
}

.reveal-button:hover {
  background: #16a34a;
  transform: translateY(-2px);
  box-shadow: var(--shadow-md);
}

.reveal-button .arrow {
  transition: transform var(--duration-fast) var(--ease-out);
}

.reveal-button.active .arrow {
  transform: rotate(90deg);
}

.answer-content {
  max-height: 0;
  overflow: hidden;
  opacity: 0;
  transition: all var(--duration-slow) var(--ease-in-out);
  border-top: 2px dashed rgba(34, 197, 94, 0.3);
  margin-top: var(--spacing-lg);
}

.answer-content.show {
  max-height: 2000px;
  opacity: 1;
  padding-top: var(--spacing-lg);
}
```

---

### 6. 代码块组件

```css
/* 代码容器 */
.code-container {
  background: rgba(11, 22, 45, 0.95);
  border: 1px solid rgba(110, 231, 183, 0.2);
  border-radius: var(--radius-lg);
  overflow: hidden;
  margin: var(--spacing-2xl) 0;
  box-shadow: var(--shadow-lg);
}

/* 代码头部 */
.code-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: var(--spacing-md) var(--spacing-lg);
  background: rgba(0, 0, 0, 0.3);
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
}

/* macOS 风格圆点 */
.code-dots {
  display: flex;
  gap: var(--spacing-sm);
}

.code-dot {
  width: 12px;
  height: 12px;
  border-radius: 50%;
}

.code-dot.red {
  background: #ef4444;
}

.code-dot.yellow {
  background: #fbbf24;
}

.code-dot.green {
  background: #22c55e;
}

/* 代码标签页 */
.code-tabs {
  display: flex;
  gap: var(--spacing-sm);
}

.code-tab {
  padding: var(--spacing-xs) var(--spacing-md);
  border-radius: var(--radius-sm);
  background: transparent;
  color: var(--text-secondary);
  border: none;
  cursor: pointer;
  transition: all var(--duration-fast) var(--ease-out);
  font-size: var(--text-sm);
}

.code-tab:hover {
  background: rgba(110, 231, 183, 0.1);
  color: var(--text-primary);
}

.code-tab.active {
  background: var(--accent-secondary);
  color: white;
}

/* 复制按钮 */
.copy-button {
  padding: var(--spacing-xs) var(--spacing-md);
  background: rgba(110, 231, 183, 0.1);
  color: var(--accent-primary);
  border: 1px solid var(--accent-primary);
  border-radius: var(--radius-sm);
  cursor: pointer;
  font-size: var(--text-sm);
  transition: all var(--duration-fast) var(--ease-out);
}

.copy-button:hover {
  background: var(--accent-primary);
  color: var(--bg-primary);
}

/* 代码内容 */
.code-content {
  padding: var(--spacing-xl);
  overflow-x: auto;
}

.code-content pre {
  margin: 0;
  font-family: var(--font-mono);
  font-size: 0.9rem;
  line-height: var(--leading-relaxed);
  color: var(--text-primary);
}

/* 代码语法高亮 */
.code-keyword { color: var(--code-keyword); font-weight: var(--font-semibold); }
.code-function { color: var(--code-function); }
.code-string { color: var(--code-string); }
.code-comment { color: var(--code-comment); font-style: italic; }
.code-number { color: var(--code-number); }
.code-class { color: var(--code-class); }
```

---

### 7. 学习旅程追踪

```css
/* 学习旅程容器 */
.learning-journey {
  background: var(--gradient-soft);
  border: 1px solid rgba(110, 231, 183, 0.2);
  border-radius: var(--radius-xl);
  padding: var(--spacing-2xl);
  margin: var(--spacing-3xl) 0;
}

.journey-title {
  font-size: var(--text-2xl);
  font-weight: var(--font-bold);
  color: var(--accent-primary);
  margin-bottom: var(--spacing-xl);
}

/* 进度条 */
.journey-progress {
  width: 100%;
  height: 8px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: var(--radius-full);
  overflow: hidden;
  margin-bottom: var(--spacing-xl);
}

.journey-progress-fill {
  height: 100%;
  background: var(--gradient-primary);
  border-radius: var(--radius-full);
  transition: width var(--duration-slow) var(--ease-out);
}

/* 检查点列表 */
.checkpoint-list {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-md);
}

.checkpoint {
  display: flex;
  align-items: center;
  gap: var(--spacing-md);
  padding: var(--spacing-md);
  border-radius: var(--radius-md);
  transition: all var(--duration-fast) var(--ease-out);
  cursor: pointer;
}

.checkpoint:hover {
  background: rgba(110, 231, 183, 0.08);
}

.checkpoint.completed {
  color: var(--color-success);
}

.checkpoint-icon {
  width: 24px;
  height: 24px;
  border: 2px solid currentColor;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.checkpoint.completed .checkpoint-icon {
  background: var(--color-success);
  border-color: var(--color-success);
}

.checkpoint.completed .checkpoint-icon::after {
  content: '✓';
  color: white;
  font-weight: var(--font-bold);
}
```

---

### 8. SVG 可视化容器

```css
/* SVG 包装器 */
.diagram-wrapper {
  background: rgba(15, 23, 42, 0.8);
  border: 1px solid rgba(110, 231, 183, 0.15);
  border-radius: var(--radius-lg);
  padding: var(--spacing-xl);
  margin: var(--spacing-2xl) 0;
  overflow: auto;
  transition: all var(--duration-normal) var(--ease-out);
}

.diagram-wrapper:hover {
  border-color: rgba(110, 231, 183, 0.3);
  box-shadow: var(--shadow-glow-green);
}

/* SVG 缩放功能 */
.diagram-wrapper.zoomed svg {
  transform: scale(1.5);
  transform-origin: center;
  transition: transform var(--duration-normal) var(--ease-out);
}

/* 图表标题 */
.diagram-title {
  font-size: var(--text-lg);
  font-weight: var(--font-semibold);
  color: var(--accent-primary);
  margin-bottom: var(--spacing-md);
  text-align: center;
}

/* 响应式 SVG */
.diagram-wrapper svg {
  max-width: 100%;
  height: auto;
  display: block;
}
```

---

## 📱 响应式设计

### 移动端优化

```css
@media (max-width: 768px) {
  /* 导航调整 */
  .nav-header {
    padding: 0 var(--spacing-md);
  }

  /* 侧边栏全屏 */
  .sidebar {
    width: 85vw;
  }

  /* 卡片网格单列 */
  .concept-grid {
    grid-template-columns: 1fr;
    gap: var(--spacing-lg);
  }

  /* 便签纸缩小 */
  .sticky-note {
    max-width: 100%;
  }

  .note-text {
    font-size: 1.2rem;
  }

  /* 代码块滚动 */
  .code-content {
    font-size: 0.8rem;
  }

  /* SVG 图表缩放 */
  .diagram-wrapper.zoomed svg {
    transform: scale(1.2);
  }
}

/* 平板优化 */
@media (min-width: 769px) and (max-width: 1024px) {
  .concept-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}
```

---

## ♿ 辅助功能

### 可访问性增强

```css
/* 焦点可见 */
*:focus-visible {
  outline: 2px solid var(--accent-primary);
  outline-offset: 2px;
  border-radius: var(--radius-sm);
}

/* 跳过导航链接 */
.skip-to-content {
  position: absolute;
  top: -100px;
  left: 0;
  background: var(--accent-primary);
  color: var(--bg-primary);
  padding: var(--spacing-md) var(--spacing-lg);
  z-index: 9999;
  transition: top var(--duration-fast) var(--ease-out);
}

.skip-to-content:focus {
  top: 0;
}

/* 减少动画偏好 */
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}

/* 高对比度模式 */
@media (prefers-contrast: high) {
  :root {
    --text-primary: #ffffff;
    --bg-primary: #000000;
  }

  .card {
    border: 2px solid currentColor;
  }
}
```

---

## 🎯 实施路线图

### 阶段1: 基础架构 (优先级: 高)
1. 创建 `shared-styles.css` - 所有设计令牌
2. 创建 `shared-components.css` - 通用组件
3. 创建 `shared-animations.css` - 动画库

### 阶段2: 组件库 (优先级: 高)
1. 导航组件
2. 卡片系统
3. 便签纸组件
4. 代码块组件

### 阶段3: 教学组件 (优先级: 中)
1. 苏格拉底对话
2. 引导问题
3. 学习旅程追踪
4. 测验组件

### 阶段4: 可视化 (优先级: 中)
1. SVG 容器标准化
2. 图表交互增强
3. 响应式优化

### 阶段5: 增强与优化 (优先级: 低)
1. 辅助功能完善
2. 性能优化
3. 暗黑/亮色主题切换

---

## 📝 使用指南

### 如何引入到章节中

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Chapter X - Transformer 教程</title>

  <!-- 引入统一样式 -->
  <link rel="stylesheet" href="../shared/shared-styles.css">
  <link rel="stylesheet" href="../shared/shared-components.css">
  <link rel="stylesheet" href="../shared/shared-animations.css">

  <!-- 章节特定样式 -->
  <style>
    /* 仅添加本章节特有的样式 */
  </style>
</head>
<body>
  <!-- 导航栏 -->
  <nav class="nav-header">
    <!-- ... -->
  </nav>

  <!-- 侧边栏 -->
  <aside class="sidebar">
    <!-- ... -->
  </aside>

  <!-- 主内容 -->
  <main class="main-content">
    <!-- 使用统一组件 -->
    <div class="sticky-note">
      <!-- 便签内容 -->
    </div>

    <div class="socratic-dialogue">
      <!-- 对话内容 -->
    </div>

    <div class="code-container">
      <!-- 代码内容 -->
    </div>
  </main>

  <!-- 引入统一脚本 -->
  <script src="../shared/shared-interactions.js"></script>
</body>
</html>
```

---

## ✅ 检查清单

### 设计一致性
- [ ] 颜色使用CSS变量
- [ ] 字体使用统一堆栈
- [ ] 间距使用标准系统
- [ ] 圆角使用预定义值
- [ ] 阴影使用标准层级

### 组件规范
- [ ] 使用统一的卡片组件
- [ ] 代码块统一样式
- [ ] 导航栏一致
- [ ] SVG容器标准化

### 响应式
- [ ] 测试768px断点
- [ ] 测试1024px断点
- [ ] 移动端菜单可用
- [ ] 图表适配小屏

### 辅助功能
- [ ] 添加ARIA标签
- [ ] 键盘导航完整
- [ ] 颜色对比达标
- [ ] 支持减少动画

---

## 🚀 下一步

1. 创建共享样式文件
2. 开始优化 Chapter 1-4
3. 并行优化 Chapter 5-8
4. 并行优化 Chapter 9-13
5. 创建组件文档和示例
6. 性能测试和优化

---

**版本**: 1.0
**最后更新**: 2025-12-16
**作者**: Claude Sonnet 4.5
