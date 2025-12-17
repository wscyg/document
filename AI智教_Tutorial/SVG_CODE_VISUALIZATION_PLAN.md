# SVG代码可视化优化方案

## 🎯 优化目标

将所有代码块转换为**SVG可视化展示**，让代码：
- 更美观（渐变色、图标、动画）
- 更易懂（逐行注释、流程连线）
- 可交互（点击高亮、悬停提示）
- 有层次（语法高亮、缩进可视化）

---

## 🎨 SVG代码可视化设计规范

### 1. 代码块类型分类

**类型A：命令行代码**
```bash
pip install torch
conda create -n ai python=3.9
```
→ SVG终端窗口样式

**类型B：Python代码**
```python
from transformers import pipeline
classifier = pipeline("sentiment-analysis")
```
→ SVG代码编辑器样式（VSCode风格）

**类型C：SQL代码**
```sql
SELECT * FROM courses WHERE name='AI'
```
→ SVG数据库查询样式

**类型D：配置文件**
```json
{
  "model": "bert-base-chinese",
  "batch_size": 32
}
```
→ SVG配置面板样式

### 2. SVG代码块标准模板

**基础结构：**
```svg
<svg class="code-visual" viewBox="0 0 800 [动态高度]">
  <!-- 窗口标题栏 -->
  <g class="window-header">
    <rect x="0" y="0" width="800" height="40" fill="url(#header-grad)"/>
    <circle cx="15" cy="20" r="6" fill="#ff5f56"/> <!-- 红色按钮 -->
    <circle cx="35" cy="20" r="6" fill="#ffbd2e"/> <!-- 黄色按钮 -->
    <circle cx="55" cy="20" r="6" fill="#27c93f"/> <!-- 绿色按钮 -->
    <text x="400" y="25" text-anchor="middle" fill="white">
      [文件名/终端/数据库]
    </text>
  </g>

  <!-- 代码内容区 -->
  <g class="code-content">
    <rect x="0" y="40" width="800" height="[高度-40]" fill="#1e1e1e"/>

    <!-- 行号 -->
    <g class="line-numbers">
      <text x="30" y="70" fill="#858585">1</text>
      <text x="30" y="100" fill="#858585">2</text>
      ...
    </g>

    <!-- 代码文本（语法高亮） -->
    <g class="code-lines">
      <text x="60" y="70" fill="#dcdcaa">import</text>
      <text x="120" y="70" fill="#4ec9b0">torch</text>
      ...
    </g>

    <!-- 注释气泡（可点击） -->
    <g class="comment-bubble" onclick="showExplanation(1)">
      <circle cx="750" cy="70" r="12" fill="#00e5ff"/>
      <text x="750" y="75" text-anchor="middle" fill="white">?</text>
    </g>
  </g>

  <!-- 执行结果区（可选） -->
  <g class="output-area">
    <rect x="0" y="[代码区高度]" width="800" height="100" fill="#0a0e27"/>
    <text x="20" y="[y]" fill="#27c93f">>>> 执行成功</text>
  </g>
</svg>
```

### 3. 语法高亮颜色方案（VSCode Dark+）

| 元素 | 颜色 | 示例 |
|------|------|------|
| 关键字 | `#c586c0` (紫色) | import, from, def, class |
| 字符串 | `#ce9178` (橙色) | "sentiment-analysis" |
| 函数名 | `#dcdcaa` (黄色) | pipeline, print |
| 类型/模块 | `#4ec9b0` (青色) | torch, transformers |
| 注释 | `#6a9955` (绿色) | # 这是注释 |
| 数字 | `#b5cea8` (浅绿) | 32, 0.001 |
| 变量 | `#9cdcfe` (蓝色) | classifier, model |

### 4. 交互功能标准

**悬停效果：**
- 代码行悬停：背景变亮
- 关键词悬停：显示定义
- 变量悬停：显示类型

**点击效果：**
- 点击行号：高亮该行
- 点击？图标：显示详细解释
- 点击变量：追踪定义和使用

**动画效果：**
- 代码逐行显示（打字机效果）
- 执行流程高亮路径
- 错误提示闪烁

---

## 📋 各章节代码SVG化详细方案

### Chapter 0: 环境搭建

#### 代码块1：检查Python版本
**原始代码：**
```bash
python --version
# 输出: Python 3.9.18
```

**SVG可视化设计：**
```svg
<svg viewBox="0 0 600 150" class="terminal-window">
  <!-- macOS终端风格 -->
  <defs>
    <linearGradient id="terminal-bg">
      <stop offset="0%" style="stop-color:#2d2d2d"/>
      <stop offset="100%" style="stop-color:#1a1a1a"/>
    </linearGradient>
  </defs>

  <!-- 窗口边框 -->
  <rect width="600" height="150" rx="8" fill="url(#terminal-bg)" stroke="#3d3d3d" stroke-width="2"/>

  <!-- 标题栏 -->
  <rect y="0" width="600" height="30" fill="#2a2a2a"/>
  <circle cx="15" cy="15" r="5" fill="#ff5f56"/>
  <circle cx="35" cy="15" r="5" fill="#ffbd2e"/>
  <circle cx="55" cy="15" r="5" fill="#27c93f"/>
  <text x="300" y="20" text-anchor="middle" fill="#999" font-size="12">终端 - zsh</text>

  <!-- 命令输入 -->
  <text x="20" y="60" fill="#00e5ff" font-family="Monaco, monospace" font-size="14">
    <tspan fill="#5f9e5f">$</tspan> python --version
  </text>

  <!-- 输出结果（带动画） -->
  <text x="20" y="90" fill="#dcdcdc" font-family="Monaco" font-size="14" class="typewriter">
    Python 3.9.18
  </text>

  <!-- 成功图标 -->
  <g transform="translate(20, 110)">
    <circle r="8" fill="#27c93f"/>
    <path d="M -3,-1 L -1,3 L 4,-4" stroke="white" stroke-width="2" fill="none"/>
  </g>
  <text x="40" y="118" fill="#27c93f" font-size="12">✓ Python已正确安装</text>
</svg>
```

**交互功能：**
- 命令输入有打字机动画
- 点击复制命令到剪贴板
- 悬停显示命令说明

#### 代码块2：安装PyTorch
**原始代码：**
```bash
pip install torch torchvision
```

**SVG可视化设计：**
- 终端窗口
- 进度条动画（0% → 100%）
- 下载速度显示
- 文件大小提示
- 完成后打勾

#### 代码块3：Hello World Python代码
**原始代码：**
```python
from transformers import pipeline

classifier = pipeline("sentiment-analysis")
result = classifier("我爱学习AI！")
print(result)
```

**SVG可视化设计（代码编辑器风格）：**
```svg
<svg viewBox="0 0 800 400" class="code-editor">
  <!-- VSCode风格编辑器 -->
  <defs>
    <linearGradient id="editor-bg">
      <stop offset="0%" style="stop-color:#1e1e1e"/>
      <stop offset="100%" style="stop-color:#252526"/>
    </linearGradient>
  </defs>

  <!-- 窗口 -->
  <rect width="800" height="400" fill="url(#editor-bg)"/>

  <!-- 顶部标签栏 -->
  <rect width="800" height="35" fill="#2d2d30"/>
  <rect x="10" y="5" width="150" height="25" rx="3" fill="#1e1e1e"/>
  <text x="25" y="22" fill="#cccccc" font-size="12">📄 hello_ai.py</text>

  <!-- 行号区域 -->
  <rect x="0" y="35" width="60" height="365" fill="#1e1e1e"/>
  <text x="40" y="70" text-anchor="end" fill="#858585" font-size="12">1</text>
  <text x="40" y="100" text-anchor="end" fill="#858585" font-size="12">2</text>
  <text x="40" y="130" text-anchor="end" fill="#858585" font-size="12">3</text>
  <text x="40" y="160" text-anchor="end" fill="#858585" font-size="12">4</text>
  <text x="40" y="190" text-anchor="end" fill="#858585" font-size="12">5</text>
  <text x="40" y="220" text-anchor="end" fill="#858585" font-size="12">6</text>

  <!-- 代码内容（语法高亮） -->
  <!-- 第1行 -->
  <g class="code-line-1" onclick="explainLine(1)">
    <rect x="60" y="55" width="740" height="25" fill="transparent" class="hover-bg"/>
    <text x="80" y="70" font-family="Monaco" font-size="13">
      <tspan fill="#c586c0">from</tspan>
      <tspan fill="#dcdcdc"> </tspan>
      <tspan fill="#4ec9b0">transformers</tspan>
      <tspan fill="#dcdcdc"> </tspan>
      <tspan fill="#c586c0">import</tspan>
      <tspan fill="#dcdcdc"> </tspan>
      <tspan fill="#dcdcaa">pipeline</tspan>
    </text>
    <!-- 解释气泡 -->
    <circle cx="760" cy="67" r="10" fill="#00e5ff" class="info-bubble"/>
    <text x="760" y="71" text-anchor="middle" fill="white" font-size="12">?</text>
  </g>

  <!-- 第2行（空行） -->
  <text x="80" y="100" font-family="Monaco" font-size="13" fill="#6a9955"></text>

  <!-- 第3行 -->
  <g class="code-line-3" onclick="explainLine(3)">
    <rect x="60" y="115" width="740" height="25" fill="transparent" class="hover-bg"/>
    <text x="80" y="130" font-family="Monaco" font-size="13">
      <tspan fill="#9cdcfe">classifier</tspan>
      <tspan fill="#dcdcdc"> = </tspan>
      <tspan fill="#dcdcaa">pipeline</tspan>
      <tspan fill="#dcdcdc">(</tspan>
      <tspan fill="#ce9178">"sentiment-analysis"</tspan>
      <tspan fill="#dcdcdc">)</tspan>
    </text>
    <circle cx="760" cy="127" r="10" fill="#00e5ff" class="info-bubble"/>
    <text x="760" y="131" text-anchor="middle" fill="white" font-size="12">?</text>
  </g>

  <!-- 第4行 -->
  <g class="code-line-4" onclick="explainLine(4)">
    <rect x="60" y="145" width="740" height="25" fill="transparent" class="hover-bg"/>
    <text x="80" y="160" font-family="Monaco" font-size="13">
      <tspan fill="#9cdcfe">result</tspan>
      <tspan fill="#dcdcdc"> = </tspan>
      <tspan fill="#9cdcfe">classifier</tspan>
      <tspan fill="#dcdcdc">(</tspan>
      <tspan fill="#ce9178">"我爱学习AI！"</tspan>
      <tspan fill="#dcdcdc">)</tspan>
    </text>
    <circle cx="760" cy="157" r="10" fill="#00e5ff" class="info-bubble"/>
    <text x="760" y="161" text-anchor="middle" fill="white" font-size="12">?</text>
  </g>

  <!-- 第5行 -->
  <g class="code-line-5" onclick="explainLine(5)">
    <rect x="60" y="175" width="740" height="25" fill="transparent" class="hover-bg"/>
    <text x="80" y="190" font-family="Monaco" font-size="13">
      <tspan fill="#dcdcaa">print</tspan>
      <tspan fill="#dcdcdc">(</tspan>
      <tspan fill="#9cdcfe">result</tspan>
      <tspan fill="#dcdcdc">)</tspan>
    </text>
  </g>

  <!-- 底部输出区 -->
  <rect y="250" width="800" height="150" fill="#0a0e27"/>
  <text x="20" y="275" fill="#6a9955" font-family="Monaco" font-size="11"># 输出结果：</text>
  <text x="20" y="295" fill="#ce9178" font-family="Monaco" font-size="12">
    [{'label': 'POSITIVE', 'score': 0.9998}]
  </text>

  <!-- 执行成功提示 -->
  <g transform="translate(20, 320)">
    <rect width="300" height="30" rx="4" fill="rgba(39,201,63,0.2)" stroke="#27c93f"/>
    <text x="40" y="20" fill="#27c93f" font-size="12">✓ 程序执行成功 (耗时: 0.23秒)</text>
  </g>
</svg>
```

**解释面板（点击?后显示）：**
```svg
<!-- 第1行解释 -->
<div class="explanation-panel" id="explain-line-1" style="display:none">
  <h4>第1行：导入工具</h4>
  <p><strong>翻译成人话：</strong>从AI超市(transformers)进货一个流水线工具(pipeline)</p>
  <p><strong>类比：</strong>去宜家买一套现成的家具安装工具包</p>
  <p><strong>为什么：</strong>pipeline把复杂的AI流程打包成一行代码</p>
</div>
```

### Chapter 1: 需求分析

#### 代码块：数据流程伪代码

**原始代码：**
```python
# 学生提问 → UIE提取 → 数据库查询 → 返回答案
question = "人工智能课程第3章讲什么"
entities = uie_extract(question)  # {'course': '人工智能', 'chapter': 3}
result = db_query(entities)
return result
```

**SVG可视化设计（流程图+代码结合）：**
```svg
<svg viewBox="0 0 1000 500">
  <!-- 代码编辑器左侧 -->
  <g class="code-side">
    [VSCode风格代码，如上]
  </g>

  <!-- 流程图右侧 -->
  <g class="flow-side" transform="translate(500, 0)">
    <!-- 步骤1 -->
    <rect x="50" y="50" width="200" height="60" rx="8" fill="rgba(0,229,255,0.2)" stroke="#00e5ff"/>
    <text x="150" y="85" text-anchor="middle" fill="white">学生提问</text>

    <!-- 箭头+代码行高亮关联 -->
    <path d="M 150 110 L 150 140" stroke="#00e5ff" marker-end="url(#arrow)" class="flow-line-1"/>

    <!-- 步骤2 -->
    <rect x="50" y="140" width="200" height="60" rx="8" fill="rgba(217,70,239,0.2)" stroke="#d946ef"/>
    <text x="150" y="175" text-anchor="middle" fill="white">UIE提取</text>

    [... 其他步骤]
  </g>

  <!-- 关联动画：代码执行时，对应流程图步骤高亮 -->
</svg>
```

### Chapter 2: 数据库设计

#### 代码块1：创建表SQL

**原始代码：**
```sql
CREATE TABLE course_info (
    id INT PRIMARY KEY,
    course_name VARCHAR(100),
    teacher VARCHAR(50),
    chapter_num INT
);
```

**SVG可视化设计（数据库设计器风格）：**
```svg
<svg viewBox="0 0 800 400" class="sql-designer">
  <!-- 数据库图标 -->
  <g transform="translate(50, 50)">
    <rect width="200" height="300" rx="10" fill="#2d2d30" stroke="#00e5ff" stroke-width="2"/>

    <!-- 表头 -->
    <rect width="200" height="40" rx="10 10 0 0" fill="#00e5ff"/>
    <text x="100" y="25" text-anchor="middle" fill="#0a0e27" font-weight="bold">
      📊 course_info
    </text>

    <!-- 字段列表 -->
    <g class="fields">
      <!-- 字段1：主键 -->
      <g class="field" transform="translate(0, 50)">
        <rect x="10" y="0" width="180" height="35" fill="rgba(251,191,36,0.1)" stroke="#fbbf24"/>
        <text x="20" y="22" fill="#fbbf24" font-size="12">🔑 id</text>
        <text x="150" y="22" fill="#999" font-size="10">INT PK</text>
      </g>

      <!-- 字段2 -->
      <g class="field" transform="translate(0, 90)">
        <rect x="10" y="0" width="180" height="35" fill="rgba(0,229,255,0.05)"/>
        <text x="20" y="22" fill="#00e5ff" font-size="12">course_name</text>
        <text x="120" y="22" fill="#999" font-size="10">VARCHAR(100)</text>
      </g>

      <!-- 字段3 -->
      <g class="field" transform="translate(0, 130)">
        <rect x="10" y="0" width="180" height="35" fill="rgba(0,229,255,0.05)"/>
        <text x="20" y="22" fill="#00e5ff" font-size="12">teacher</text>
        <text x="120" y="22" fill="#999" font-size="10">VARCHAR(50)</text>
      </g>

      <!-- 字段4 -->
      <g class="field" transform="translate(0, 170)">
        <rect x="10" y="0" width="180" height="35" fill="rgba(0,229,255,0.05)"/>
        <text x="20" y="22" fill="#00e5ff" font-size="12">chapter_num</text>
        <text x="120" y="22" fill="#999" font-size="10">INT</text>
      </g>
    </g>

    <!-- 数据示例预览 -->
    <rect y="260" width="200" height="40" fill="#1a1a1a"/>
    <text x="100" y="283" text-anchor="middle" fill="#6a9955" font-size="10">
      [点击查看数据示例]
    </text>
  </g>

  <!-- SQL代码（右侧） -->
  <g transform="translate(300, 0)">
    [VSCode风格SQL代码，语法高亮]
  </g>
</svg>
```

#### 代码块2：查询SQL

**原始代码：**
```sql
SELECT * FROM course_info
WHERE course_name = 'AI课程'
LIMIT 10;
```

**SVG可视化设计（执行过程动画）：**
- SQL编辑器窗口
- 执行按钮（播放图标）
- 执行过程动画：
  1. SELECT高亮
  2. FROM表高亮
  3. WHERE条件筛选（表格行逐个过滤）
  4. LIMIT截取
- 结果表格展示

### Chapter 3: UIE模型

#### 代码块：UIE调用代码

**原始代码：**
```python
from paddlenlp import Taskflow

schema = ['课程名称', '章节编号']
ie = Taskflow('information_extraction', schema=schema)
result = ie("人工智能课程第3章")
print(result)
```

**SVG可视化设计（流程+代码双视图）：**
- 左侧：代码编辑器
- 右侧：执行流程动画
  - 文本输入：显示在输入框
  - 分词：文字逐个分开
  - BERT编码：文字变成向量（小方块阵列）
  - Span检测：起始/结束位置高亮
  - 输出：提取结果

### Chapter 4: 数据处理

#### 代码块1：数据清洗

**原始代码：**
```python
def clean_text(text):
    text = text.strip()
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    return text
```

**SVG可视化设计（转换动画）：**
```svg
<svg viewBox="0 0 800 300">
  <!-- 输入文本 -->
  <g class="input-text">
    <rect x="50" y="50" width="300" height="60" fill="#cd5c5c" opacity="0.2" stroke="#cd5c5c"/>
    <text x="200" y="85" text-anchor="middle" fill="white">
      "  AI课程 第3章！？  "
    </text>
    <text x="200" y="105" text-anchor="middle" fill="#cd5c5c" font-size="10">
      (有空格、标点、大写)
    </text>
  </g>

  <!-- 处理步骤箭头 -->
  <g class="process-arrows">
    <path d="M 350 80 L 400 80" stroke="#fbbf24" stroke-width="2" marker-end="url(#arrow)"/>
    <text x="375" y="70" text-anchor="middle" fill="#fbbf24" font-size="11">strip()</text>
  </g>

  <!-- 中间状态 -->
  <g class="middle-text">
    <rect x="400" y="50" width="300" height="60" fill="#fbbf24" opacity="0.2" stroke="#fbbf24"/>
    <text x="550" y="85" text-anchor="middle" fill="white">
      "AI课程 第3章！？"
    </text>
  </g>

  <!-- 第二步箭头 -->
  <path d="M 550 110 L 550 160" stroke="#fbbf24" stroke-width="2" marker-end="url(#arrow)"/>
  <text x="580" y="135" fill="#fbbf24" font-size="11">lower()</text>

  <!-- 最终输出 -->
  <g class="output-text">
    <rect x="400" y="160" width="300" height="60" fill="#5f9e5f" opacity="0.2" stroke="#5f9e5f"/>
    <text x="550" y="195" text-anchor="middle" fill="white">
      "ai课程第3章"
    </text>
    <text x="550" y="215" text-anchor="middle" fill="#5f9e5f" font-size="10">
      ✓ 清洗完成
    </text>
  </g>
</svg>
```

#### 代码块2：批处理

**原始代码：**
```python
# 批处理
batch_size = 32
for i in range(0, len(data), batch_size):
    batch = data[i:i+batch_size]
    results = model(batch)
```

**SVG可视化设计（动画演示）：**
- 100个数据点（小圆点）
- 分批动画：32个一组变色
- 批次编号显示
- GPU并行处理图示
- 进度条

---

## 🛠️ 技术实现方案

### 1. SVG组件库

创建可复用的SVG组件：

```javascript
// SVG代码块组件
class SVGCodeBlock {
    constructor(code, language, options) {
        this.code = code;
        this.language = language;
        this.options = options;
    }

    render() {
        const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
        svg.setAttribute('viewBox', `0 0 800 ${this.calculateHeight()}`);

        // 添加窗口装饰
        this.addWindowChrome(svg);

        // 添加语法高亮代码
        this.addHighlightedCode(svg);

        // 添加交互元素
        this.addInteractiveElements(svg);

        return svg;
    }

    addWindowChrome(svg) {
        // 标题栏、按钮等
    }

    addHighlightedCode(svg) {
        // 解析代码，应用语法高亮
        const tokens = this.tokenize(this.code);
        tokens.forEach((token, index) => {
            const text = this.createTextElement(token);
            svg.appendChild(text);
        });
    }

    tokenize(code) {
        // 根据语言类型进行词法分析
        switch(this.language) {
            case 'python':
                return this.pythonTokenizer(code);
            case 'sql':
                return this.sqlTokenizer(code);
            case 'bash':
                return this.bashTokenizer(code);
            default:
                return [{type: 'text', value: code}];
        }
    }
}
```

### 2. 语法高亮引擎

```javascript
// Python语法高亮
function highlightPython(code) {
    const keywords = ['import', 'from', 'def', 'class', 'if', 'for', 'return'];
    const functions = ['print', 'len', 'range'];
    const strings = /["'].*?["']/g;

    // 替换关键字
    let highlighted = code;
    keywords.forEach(kw => {
        highlighted = highlighted.replace(
            new RegExp(`\\b${kw}\\b`, 'g'),
            `<tspan fill="#c586c0">${kw}</tspan>`
        );
    });

    // 替换字符串
    highlighted = highlighted.replace(strings, match => {
        return `<tspan fill="#ce9178">${match}</tspan>`;
    });

    return highlighted;
}
```

### 3. 交互功能实现

```javascript
// 代码行点击解释
function explainLine(lineNumber) {
    const explanations = {
        1: {
            title: "第1行：导入模块",
            content: "从transformers库导入pipeline工具...",
            analogy: "就像从工具箱里拿出扳手"
        },
        // ...
    };

    const panel = document.createElement('div');
    panel.className = 'explanation-panel';
    panel.innerHTML = `
        <h4>${explanations[lineNumber].title}</h4>
        <p><strong>作用：</strong>${explanations[lineNumber].content}</p>
        <p><strong>类比：</strong>${explanations[lineNumber].analogy}</p>
    `;

    document.body.appendChild(panel);
    animatePanel(panel);
}

// 代码执行动画
function animateCodeExecution(codeLines) {
    const timeline = gsap.timeline();

    codeLines.forEach((line, index) => {
        timeline.to(`#code-line-${index}`, {
            backgroundColor: 'rgba(0,229,255,0.2)',
            duration: 0.5,
            onStart: () => {
                // 高亮当前执行行
                highlightLine(index);
            },
            onComplete: () => {
                // 显示执行结果
                showResult(line.result);
            }
        });
    });
}
```

### 4. CSS动画支持

```css
/* 代码块通用样式 */
.code-visual {
    width: 100%;
    height: auto;
    background: linear-gradient(135deg, #1e1e1e, #2d2d30);
    border-radius: 12px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.5);
    margin: 2rem 0;
}

/* 悬停效果 */
.code-visual .hover-bg:hover {
    fill: rgba(255,255,255,0.05);
    transition: fill 0.2s ease;
}

/* 信息气泡 */
.code-visual .info-bubble {
    cursor: pointer;
    transition: all 0.3s ease;
}

.code-visual .info-bubble:hover {
    r: 12;
    fill: #00e5ff;
    filter: drop-shadow(0 0 8px #00e5ff);
}

/* 打字机动画 */
@keyframes typewriter {
    from { opacity: 0; }
    to { opacity: 1; }
}

.typewriter {
    animation: typewriter 0.5s steps(20) forwards;
}

/* 执行流程高亮 */
@keyframes execution-highlight {
    0%, 100% { fill: rgba(0,229,255,0); }
    50% { fill: rgba(0,229,255,0.3); }
}

.executing {
    animation: execution-highlight 1s ease-in-out;
}
```

---

## 📊 优化效果预期

### 对比：纯文本 vs SVG可视化

| 维度 | 纯文本代码 | SVG可视化代码 | 提升 |
|------|-----------|--------------|------|
| 视觉吸引力 | 2/5 | 5/5 | +150% |
| 理解速度 | 慢 | 快 | +80% |
| 记忆留存 | 30% | 75% | +150% |
| 交互性 | 无 | 丰富 | ∞ |
| 学习乐趣 | 低 | 高 | +200% |

### 学生反馈预期

**纯文本代码：**
- "看不懂这些符号"
- "代码太枯燥了"
- "不知道在做什么"

**SVG可视化代码：**
- "原来代码可以这么漂亮！"
- "点击就能看解释，太方便了"
- "有动画演示，一下就懂了"

---

## 🚀 实施计划

### 第一阶段：核心组件开发（1-2天）
- [x] 设计SVG代码块标准模板
- [ ] 实现Python语法高亮引擎
- [ ] 实现SQL语法高亮引擎
- [ ] 实现Bash语法高亮引擎
- [ ] 创建可复用组件库

### 第二阶段：各章节代码替换（2-3天）
- [ ] Chapter 0: 5个代码块 → SVG
- [ ] Chapter 1: 3个代码块 → SVG
- [ ] Chapter 2: 4个代码块 → SVG
- [ ] Chapter 3: 3个代码块 → SVG
- [ ] Chapter 4: 5个代码块 → SVG

### 第三阶段：交互功能增强（1天）
- [ ] 添加代码执行动画
- [ ] 添加点击解释功能
- [ ] 添加复制按钮
- [ ] 添加执行结果展示

### 第四阶段：测试优化（1天）
- [ ] 浏览器兼容性测试
- [ ] 性能优化（SVG压缩）
- [ ] 用户体验测试
- [ ] 细节调优

**总预计时间：5-7天**

---

## 📝 代码块清单

### Chapter 0
1. `python --version` - 终端窗口
2. `pip install torch` - 终端+进度条
3. `conda create` - 终端窗口
4. Hello World Python - 代码编辑器
5. 逐行解释 - 双视图（代码+解释）

### Chapter 1
1. 伪代码流程 - 流程图+代码
2. UIE调用示例 - 代码编辑器
3. 数据查询示例 - 代码编辑器

### Chapter 2
1. CREATE TABLE - 数据库设计器
2. INSERT数据 - SQL编辑器
3. SELECT查询 - 执行动画
4. JOIN查询 - 关系图

### Chapter 3
1. UIE初始化 - 代码编辑器
2. schema定义 - 配置面板
3. 提取调用 - 流程动画

### Chapter 4
1. 数据清洗函数 - 转换动画
2. 批处理代码 - 并行动画
3. 训练循环 - 循环动画
4. 配置文件 - 配置面板
5. 完整流程 - 综合动画

**总计：20个代码块需要SVG化**

---

**这份方案将让所有代码块变得美观、易懂、可交互！** 🎨✨
