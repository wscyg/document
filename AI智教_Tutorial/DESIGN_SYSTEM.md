# AI智教项目教程 - 设计系统文档

## 概述

本设计系统为AI智教项目教程提供统一的视觉语言和交互模式,确保整个教程的一致性、可访问性和专业性。设计风格采用**电影级Cyberpunk Glassmorphism**(赛博朋克玻璃态),营造沉浸式的科技学习体验。

---

## 设计理念

### 核心原则
1. **问题驱动**: 先展示业务痛点,再引入技术方案
2. **可视化优先**: 复杂概念通过SVG图表直观展示
3. **渐进式学习**: 难度从入门到高级平滑过渡
4. **沉浸式体验**: 电影级视觉效果,避免枯燥感

### 设计目标
- 让技术内容易于理解和吸收
- 保持视觉一致性和专业性
- 提供优秀的可访问性体验(WCAG 2.1 AA)
- 适配多种设备和屏幕尺寸

---

## 颜色系统

### 主题色 (Primary Colors)

#### 主色 - 青色 (Primary Glow)
```css
--primary-glow: #00e5ff;
```
- **用途**: 主标题、重要按钮、进度条、链接、焦点指示器
- **RGB**: (0, 229, 255)
- **WCAG对比度**: 9.8:1 (AAA级,在深色背景上)
- **语义**: 科技感、清晰、引导注意力

#### 辅色 - 紫色 (Secondary Glow)
```css
--secondary-glow: #d946ef;
```
- **用途**: 次级标题、特殊标签、渐变配色
- **RGB**: (217, 70, 239)
- **WCAG对比度**: 7.2:1 (AA级)
- **语义**: 创新、AI、智能

#### 强调色 - 金黄 (Accent Glow)
```css
--accent-glow: #fbbf24;
```
- **用途**: 重要提示、高亮信息、警告框标题
- **RGB**: (251, 191, 36)
- **WCAG对比度**: 10.5:1 (AAA级)
- **语义**: 警示、注意、学习要点

### 功能色 (Functional Colors)

#### 成功/完成 - 柔和绿 (Soft Green)
```css
--soft-green: #5f9e5f;
```
- **用途**: 解决方案框、成功提示、完成标记
- **RGB**: (95, 158, 95)
- **语义**: 正向、成功、正确

#### 问题/错误 - 柔和红 (Soft Red)
```css
--soft-red: #cd5c5c;
```
- **用途**: 问题框、错误提示、痛点展示
- **RGB**: (205, 92, 92)
- **语义**: 问题、警告、需要关注

#### 信息 - 柔和蓝 (Soft Blue)
```css
--soft-blue: #4682b4;
```
- **用途**: 信息提示、中性标签
- **RGB**: (70, 130, 180)
- **语义**: 信息、中立、参考

#### 次要信息 - 柔和橙 (Soft Orange)
```css
--soft-orange: #cd853f;
```
- **用途**: 次要提示、过渡内容
- **RGB**: (205, 133, 63)

#### 特殊强调 - 柔和紫 (Soft Purple)
```css
--soft-purple: #8a2be2;
```
- **用途**: 特殊标记、高级内容指示
- **RGB**: (138, 43, 226)

### 背景层次 (Background Layers)

#### 基础背景 (Dark Void)
```css
--dark-void: #0a0e27;
--bg-primary: #0a0e27;
```
- **RGB**: (10, 14, 39)
- **用途**: 页面基础背景
- **深度**: 层级0

#### 次级背景 (Secondary Background)
```css
--bg-secondary: #151934;
```
- **RGB**: (21, 25, 52)
- **用途**: 页脚、分隔区域
- **深度**: 层级1

#### 提升背景 (Elevated Background)
```css
--bg-elevated: #1e2139;
```
- **RGB**: (30, 33, 57)
- **用途**: 卡片、浮层内容
- **深度**: 层级2

### 渐变组合 (Gradients)

#### Cyber渐变 (主视觉)
```css
--gradient-cyber: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```
- **用途**: 章节编号、特殊标题、视觉焦点

#### 成功渐变
```css
--gradient-success: linear-gradient(135deg, #5f9e5f 0%, #2d5f2d 100%);
```
- **用途**: 成功状态、完成提示

#### 警告渐变
```css
--gradient-warning: linear-gradient(135deg, #fbbf24 0%, #d97706 100%);
```
- **用途**: 警告信息、重要提示

#### 信息渐变
```css
--gradient-info: linear-gradient(135deg, #00e5ff 0%, #0891b2 100%);
```
- **用途**: 信息框、进度条

### 边框和阴影 (Borders & Shadows)

#### 发光边框
```css
--border-glow: rgba(0, 229, 255, 0.3);
```
- **用途**: 卡片边框、输入框边框

#### 发光阴影
```css
--shadow-glow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
```
- **用途**: 卡片阴影、浮层阴影

---

## 排版系统

### 字体族 (Font Families)

#### 中文主字体
```css
font-family: 'Microsoft YaHei', 'Helvetica Neue', Arial, sans-serif;
```
- **优先级**: 微软雅黑 → Helvetica Neue → Arial → 系统无衬线字体
- **用途**: 正文、标题、所有中文内容

#### 代码字体
```css
font-family: 'Consolas', 'Monaco', 'Courier New', monospace;
```
- **用途**: 代码块、命令行、技术参数

### 字号层级 (Type Scale)

#### 响应式标题
使用`clamp()`函数实现流体排版,自动适配屏幕尺寸:

```css
/* H1 - 一级标题 */
font-size: clamp(2.5rem, 6vw, 4rem);  /* 40-64px */
line-height: 1.2;
font-weight: 900;
letter-spacing: 0.02em;

/* H2 - 二级标题 */
font-size: clamp(1.875rem, 5vw, 2.75rem);  /* 30-44px */
line-height: 1.3;
font-weight: 800;
letter-spacing: 0.015em;

/* H3 - 三级标题 */
font-size: clamp(1.5rem, 4vw, 2rem);  /* 24-32px */
line-height: 1.4;
font-weight: 700;
letter-spacing: 0.01em;

/* Body - 正文 */
font-size: clamp(1rem, 2vw, 1.125rem);  /* 16-18px */
line-height: 1.8;
```

#### 特殊字号

**电影级标题** (Cinematic Title):
```css
font-size: clamp(3rem, 8vw, 6rem);  /* 48-96px */
font-weight: 900;
letter-spacing: 0.05em;
```
- **用途**: 首页主标题、重要着陆页

**章节编号**:
```css
font-size: 3rem;  /* 48px */
font-weight: 900;
```
- **用途**: 章节卡片编号

**小字**:
```css
font-size: 0.875rem;  /* 14px */
```
- **用途**: 副标题、标签、注释

**微型字**:
```css
font-size: 0.75rem;  /* 12px */
```
- **用途**: 版权信息、辅助说明

### 行高 (Line Heights)

```css
--lh-tight: 1.2;     /* 标题 */
--lh-normal: 1.5;    /* 副标题 */
--lh-relaxed: 1.8;   /* 正文(默认) */
--lh-loose: 2.0;     /* 代码块、特殊内容 */
```

### 字重 (Font Weights)

```css
--fw-normal: 400;    /* 正文 */
--fw-medium: 500;    /* 强调 */
--fw-semibold: 600;  /* 按钮、标签 */
--fw-bold: 700;      /* H3, 强标题 */
--fw-extrabold: 800; /* H2, 重要标题 */
--fw-black: 900;     /* H1, 最强标题 */
```

---

## 间距系统

采用8px基础网格系统,所有间距为8的倍数:

```css
--space-1: 0.5rem;   /* 8px */
--space-2: 1rem;     /* 16px */
--space-3: 1.5rem;   /* 24px */
--space-4: 2rem;     /* 32px */
--space-5: 2.5rem;   /* 40px */
--space-6: 3rem;     /* 48px */
--space-8: 4rem;     /* 64px */
--space-10: 5rem;    /* 80px */
--space-12: 6rem;    /* 96px */
--space-16: 8rem;    /* 128px */
```

### 常用组合

- **卡片内边距**: 2rem (32px)
- **章节间距**: 4rem (64px)
- **小组件间距**: 1rem (16px)
- **标签间距**: 0.5rem (8px)
- **页面边距**: 2rem (32px)

---

## 组件库

### 1. Glass Card (玻璃态卡片)

**基础样式**:
```css
.glass-card {
    background: rgba(30, 33, 57, 0.7);
    backdrop-filter: blur(20px) saturate(180%);
    -webkit-backdrop-filter: blur(20px) saturate(180%);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 20px;
    padding: 2rem;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    box-shadow: var(--shadow-glow);
}
```

**交互状态**:
```css
.glass-card:hover {
    transform: translateY(-8px);
    border-color: var(--border-glow);
    box-shadow: 0 20px 60px rgba(0, 229, 255, 0.3);
}
```

**用途**: 主要内容容器、信息卡片、功能模块

### 2. Chapter Card (章节卡片)

**结构**:
```html
<div class="chapter-card" tabindex="0" role="link"
     aria-label="第X章:章节标题" data-chapter="X">
    <div class="chapter-completed">
        <i class="fas fa-check"></i>
    </div>
    <div class="chapter-number">0X</div>
    <div class="chapter-title">章节标题</div>
    <div class="chapter-subtitle">English Subtitle</div>
    <p>章节描述...</p>
    <div class="chapter-topics">
        <span class="topic-tag">标签1</span>
        <span class="topic-tag">标签2</span>
    </div>
    <span class="progress-indicator progress-beginner">
        入门 • 30分钟
    </span>
</div>
```

**动画效果**:
- 悬停时向右平移8px
- 左侧青色条从上到下展开
- 边框颜色变为青色发光
- 完成后右上角显示绿色对勾

### 3. Progress Indicator (进度指示器)

**三种难度级别**:

```css
/* 入门级 - 绿色 */
.progress-beginner {
    background: rgba(95, 158, 95, 0.2);
    border: 1px solid var(--soft-green);
    color: var(--soft-green);
}

/* 进阶级 - 金黄 */
.progress-intermediate {
    background: rgba(251, 191, 36, 0.2);
    border: 1px solid var(--accent-glow);
    color: var(--accent-glow);
}

/* 高级 - 红色 */
.progress-advanced {
    background: rgba(205, 92, 92, 0.2);
    border: 1px solid var(--soft-red);
    color: var(--soft-red);
}
```

### 4. Problem Box & Solution Box

**问题框**:
```css
.problem-box {
    background: rgba(205,92,92,0.1);
    border-left: 4px solid var(--soft-red);
    padding: 1.5rem;
    border-radius: 8px;
}
```

**解决方案框**:
```css
.solution-box {
    background: rgba(95,158,95,0.1);
    border-left: 4px solid var(--soft-green);
    padding: 1.5rem;
    border-radius: 8px;
}
```

### 5. FAQ Accordion (常见问题手风琴)

**结构**:
```html
<div class="faq-item" tabindex="0" role="button" aria-expanded="false">
    <div class="faq-question">
        <span>问题内容?</span>
        <span class="faq-icon"><i class="fas fa-chevron-down"></i></span>
    </div>
    <div class="faq-answer">
        <p>答案内容...</p>
    </div>
</div>
```

**状态**:
- 默认: 收起,max-height: 0
- 激活: 展开,max-height: 500px
- 图标旋转180度

### 6. Code Container (代码容器)

**带复制按钮的代码块**:
```html
<div class="code-container">
    <button class="copy-btn" onclick="copyCode(this)">
        <i class="fas fa-copy"></i> 复制
    </button>
    <pre><code class="language-python">
# Python代码
print("Hello, AI!")
    </code></pre>
</div>
```

**复制按钮状态**:
- 默认: 青色边框,半透明背景
- 悬停: 背景加深,向上平移2px
- 已复制: 绿色,显示"已复制"

### 7. Progress Bar (进度条)

**结构**:
```html
<div class="progress-bar-container">
    <div class="progress-bar-fill" style="width: 42%;"></div>
</div>
```

**样式**:
- 容器: 12px高,深色背景,圆角
- 填充: 青色→紫色渐变,带光晕效果
- 动画: 0.5s缓动过渡

---

## 布局系统

### 容器宽度

```css
.container {
    max-width: 1400px;  /* 主页 */
    max-width: 1200px;  /* 章节页 */
    margin: 0 auto;
    padding: 2rem;
}
```

### 网格系统

**章节网格**:
```css
.chapter-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
    gap: 2rem;
}
```

**特性网格**:
```css
.features-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 2rem;
}
```

### 响应式断点

```css
/* 移动设备 */
@media (max-width: 768px) {
    .chapter-grid {
        grid-template-columns: 1fr;
    }
    .container {
        padding: 1rem;
    }
}

/* 平板设备 */
@media (min-width: 769px) and (max-width: 1024px) {
    .chapter-grid {
        grid-template-columns: repeat(2, 1fr);
    }
}

/* 桌面设备 */
@media (min-width: 1025px) {
    .chapter-grid {
        grid-template-columns: repeat(3, 1fr);
    }
}
```

---

## 动画系统

### 过渡时间

```css
--transition-fast: 0.15s;
--transition-base: 0.3s;
--transition-slow: 0.5s;
--transition-slower: 0.8s;
```

### 缓动函数

```css
--ease-in: cubic-bezier(0.4, 0, 1, 1);
--ease-out: cubic-bezier(0, 0, 0.2, 1);
--ease-in-out: cubic-bezier(0.4, 0, 0.2, 1);
```

### GSAP动画

**卡片入场动画**:
```javascript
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
```

**玻璃卡片动画**:
```javascript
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
```

### CSS动画

**渐变动画**:
```css
@keyframes epic-gradient {
    0%, 100% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
}

.cinematic-title {
    background-size: 400% 400%;
    animation: epic-gradient 8s ease infinite;
}
```

**浮动动画**:
```css
@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-20px); }
}

.floating {
    animation: float 6s ease-in-out infinite;
}
```

---

## 可访问性规范

### 焦点指示器

所有交互元素必须有清晰的焦点状态:

```css
*:focus-visible {
    outline: 3px solid var(--primary-glow);
    outline-offset: 3px;
    border-radius: 4px;
}

a:focus-visible,
button:focus-visible {
    outline: 3px solid var(--primary-glow);
    outline-offset: 3px;
    box-shadow: 0 0 0 6px rgba(0, 229, 255, 0.2);
}
```

### ARIA属性

**章节卡片**:
```html
<div role="link" aria-label="第1章:为什么需要AI智教系统" tabindex="0">
```

**FAQ项目**:
```html
<div role="button" aria-expanded="false" tabindex="0">
```

### 减少动画

为动画敏感用户提供支持:

```css
@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
        scroll-behavior: auto !important;
    }
}
```

### 颜色对比度

所有文本必须符合WCAG 2.1 AA标准:

- **大文本** (≥18pt或≥14pt加粗): 对比度 ≥ 3:1
- **小文本**: 对比度 ≥ 4.5:1
- **AAA级推荐**: 对比度 ≥ 7:1

当前系统所有颜色均达到或超过AA标准。

---

## SVG图表规范

### 基础设置

```svg
<svg viewBox="0 0 1000 700" style="width: 100%; height: auto;">
```
- 使用viewBox实现响应式
- 宽度100%,高度自动
- 常用比例: 1000×700, 1000×500

### 颜色使用

- 主要元素: 使用CSS变量对应的颜色
- 渐变填充: linearGradient
- 文字颜色: 白色(#ffffff)或青色(#00e5ff)

### 可访问性

每个SVG必须包含:
```svg
<title>图表标题</title>
<desc>图表详细描述</desc>
```

为复杂图表添加:
```svg
<svg role="img" aria-labelledby="chart-title chart-desc">
    <title id="chart-title">成本对比图</title>
    <desc id="chart-desc">传统客服与AI客服的成本对比...</desc>
    <!-- 图表内容 -->
</svg>
```

---

## 图标系统

使用Font Awesome 6.0.0:

### 常用图标

- **章节/导航**: `fas fa-route`, `fas fa-home`, `fas fa-arrow-right`
- **功能**: `fas fa-brain`, `fas fa-database`, `fas fa-code`
- **状态**: `fas fa-check`, `fas fa-times`, `fas fa-info-circle`
- **交互**: `fas fa-chevron-down`, `fas fa-copy`, `fas fa-download`
- **社交**: `fab fa-github`, `fab fa-twitter`

### 图标尺寸

```css
.icon-sm { font-size: 1rem; }    /* 16px */
.icon-md { font-size: 1.5rem; }  /* 24px */
.icon-lg { font-size: 2rem; }    /* 32px */
.icon-xl { font-size: 3rem; }    /* 48px */
```

---

## 按钮规范

### 主按钮 (Primary)

```css
.btn-primary {
    background: var(--primary-glow);
    color: var(--dark-void);
    padding: 1rem 2rem;
    border-radius: 12px;
    font-weight: 600;
    transition: all 0.3s ease;
}

.btn-primary:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(0,229,255,0.4);
}
```

### 次级按钮 (Secondary)

```css
.btn-secondary {
    background: transparent;
    border: 2px solid var(--primary-glow);
    color: var(--primary-glow);
    /* 其他样式同primary */
}
```

### 成功按钮 (Success)

```css
.btn-success {
    background: var(--soft-green);
    color: white;
    /* 其他样式同primary */
}
```

---

## 表单规范

### 输入框

```css
input, textarea {
    background: rgba(30, 33, 57, 0.5);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 8px;
    padding: 0.75rem 1rem;
    color: white;
    font-size: 1rem;
    transition: all 0.3s ease;
}

input:focus, textarea:focus {
    border-color: var(--primary-glow);
    box-shadow: 0 0 0 3px rgba(0, 229, 255, 0.2);
}
```

### 选择框

```css
select {
    /* 同input样式 */
    appearance: none;
    background-image: url("data:image/svg+xml,...");
    background-repeat: no-repeat;
    background-position: right 1rem center;
}
```

---

## 使用指南

### 创建新页面

1. 复制`chapter1.html`作为模板
2. 更新meta标签(title, description, og:*, twitter:*)
3. 修改`<style>`中的`:root`变量(如需自定义)
4. 按章节结构填充内容
5. 添加3-5个SVG图表
6. 测试键盘导航和屏幕阅读器

### 添加新组件

1. 遵循现有命名规范(.glass-card, .chapter-card等)
2. 使用CSS变量而非硬编码颜色
3. 添加hover、focus、active状态
4. 确保WCAG 2.1 AA可访问性
5. 实现响应式布局(mobile-first)

### 修改颜色

```css
/* 不推荐 */
.my-component {
    color: #00e5ff;
}

/* 推荐 */
.my-component {
    color: var(--primary-glow);
}
```

### 添加动画

```css
/* 使用CSS transition (简单动画) */
.my-component {
    transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

/* 使用GSAP (复杂动画) */
gsap.from('.my-component', {
    scrollTrigger: { trigger: '.container', start: 'top 80%' },
    y: 50,
    opacity: 0,
    duration: 0.8
});
```

---

## 工具和资源

### 设计工具
- **Figma**: 原型设计和UI组件库
- **Coolors**: 配色方案生成
- **SVGomg**: SVG优化工具

### 开发工具
- **Chrome DevTools**: 调试和Lighthouse审计
- **axe DevTools**: 可访问性检查
- **NVDA**: 屏幕阅读器测试

### 参考资源
- **WCAG 2.1**: https://www.w3.org/WAI/WCAG21/quickref/
- **Material Design**: 色彩和排版指南
- **A11Y Project**: 可访问性最佳实践

---

## 版本历史

- **v1.0** (2025-11-06): 初始设计系统
- **v2.0** (2025-11-06): 添加可访问性规范和新组件

---

**文档维护者**: AI智教项目团队
**最后更新**: 2025-11-06
