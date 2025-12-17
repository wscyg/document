# Agent 3 行动计划

## 任务概述

基于 Agent 2 的审查报告，完成 GPT-1 手撕源码教程的核心改进和扩展工作。

**总工作量**: 预计 15-20 工作日
**优先级**: 先完成高优先级任务，确保核心质量

---

## 第1周：核心功能完善（必须完成）

### Day 1: KaTeX数学公式渲染（4小时）

**目标**: 让所有数学公式美观渲染

**任务清单**:
- [ ] 编写 `renderAllMath()` 函数
- [ ] 将所有纯文本公式替换为KaTeX格式
- [ ] 测试公式渲染效果
- [ ] 修复渲染错误

**实现步骤**:
```javascript
// 1. 在 gpt1_chapter1.html 的 <script> 部分添加
function renderAllMath() {
    // 渲染块级公式
    document.querySelectorAll('.math-display').forEach(elem => {
        try {
            katex.render(elem.textContent, elem, {
                throwOnError: false,
                displayMode: true
            });
        } catch (e) {
            console.error('KaTeX error:', e);
        }
    });

    // 渲染行内公式
    document.querySelectorAll('.math-inline').forEach(elem => {
        try {
            katex.render(elem.textContent, elem, {
                throwOnError: false,
                displayMode: false
            });
        } catch (e) {
            console.error('KaTeX error:', e);
        }
    });
}

// 2. 页面加载后执行
document.addEventListener('DOMContentLoaded', () => {
    renderAllMath();
    // 其他初始化...
});
```

**公式替换示例**:
```html
<!-- 之前（纯文本） -->
<div style="text-align: center; font-size: 1.2rem;">
    P(wₜ | w₁, w₂, ..., wₜ₋₁)
</div>

<!-- 之后（KaTeX） -->
<div class="math-display">
    P(w_t | w_1, w_2, \ldots, w_{t-1})
</div>
```

**验收标准**:
- [ ] 所有公式美观渲染
- [ ] 移动端显示正常
- [ ] 无渲染错误

---

### Day 2-3: 增加核心可视化图表（12小时）

**目标**: 新增 4 个关键SVG图表

#### 图表1: 传统方法 vs GPT范式对比（3小时）
- [ ] 绘制左侧：传统方法（多个独立模型）
- [ ] 绘制右侧：GPT范式（一个模型多任务）
- [ ] 添加标注和说明
- [ ] 测试响应式显示

**参考位置**: 第1章 "为什么需要 GPT？" 部分

#### 图表2: 2018年NLP时间线（3小时）
- [ ] 绘制横向时间轴
- [ ] 标注关键事件（ELMo、ULMFiT、GPT-1、BERT）
- [ ] 突出显示GPT-1
- [ ] 添加动画效果（可选）

**参考位置**: 第1章 "OpenAI 的研究动机" 部分

#### 图表3: 注意力掩码对比（3小时）
- [ ] 绘制GPT因果掩码（下三角）
- [ ] 绘制BERT双向掩码（全连接）
- [ ] 并排对比显示
- [ ] 添加说明文字

**参考位置**: 第1章末尾或第3章开头

#### 图表4: 语言建模知识类型（3小时）
- [ ] 设计思维导图布局
- [ ] 绘制中心节点（语言建模）
- [ ] 绘制分支（词汇、语法、常识、推理）
- [ ] 添加示例说明

**参考位置**: 第1章 "语言建模的本质" 部分

**验收标准**:
- [ ] 图表清晰美观
- [ ] 颜色协调统一
- [ ] 响应式布局良好
- [ ] 移动端正常显示

---

### Day 4: 补充代码运行输出（6小时）

**目标**: 所有代码示例都有实际运行结果

**任务清单**:
- [ ] 安装Python 3.8+ 和 PyTorch 2.0+
- [ ] 运行第1章所有代码示例
- [ ] 记录实际输出
- [ ] 测量性能数据（时间、内存）
- [ ] 在HTML中添加输出块

**示例**:
```html
<div class="code-container">
    <div class="code-header">
        <span class="code-title">语言建模测试</span>
    </div>
    <div class="code-content">
        <pre><code class="language-python">
# 代码...
print("预测结果：")
for prob, idx in zip(top_probs[0], top_indices[0]):
    word = list(vocab.keys())[idx]
    print(f"  {word}: {prob:.2%}")
        </code></pre>
    </div>
</div>

<!-- 新增：实际输出 -->
<div class="output-container">
    <div class="output-header">
        <span class="output-title">📊 实际运行输出</span>
        <span class="output-badge">PyTorch 2.0.1 | CPU</span>
    </div>
    <div class="output-content">
        <pre>
预测结果：
  floor: 12.34%
  mat: 11.87%
  table: 10.92%

⏱️ 性能数据:
  前向传播时间: 2.3ms (CPU)
  模型参数量: 1.2M
  内存占用: 4.8MB

💡 提示: 由于模型未训练，概率分布接近随机
        </pre>
    </div>
</div>

<style>
.output-container {
    margin-top: 1rem;
    border-radius: 0.75rem;
    overflow: hidden;
    border: 1px solid var(--border-color);
    background: rgba(15, 23, 42, 0.4);
}
.output-header {
    background: rgba(34, 197, 94, 0.1);
    padding: 1rem 1.5rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid var(--border-color);
}
.output-title {
    color: var(--accent-green);
    font-weight: 600;
}
.output-badge {
    font-size: 0.875rem;
    color: var(--text-muted);
}
.output-content pre {
    margin: 0;
    padding: 1.5rem;
    color: var(--accent-green);
    font-family: 'JetBrains Mono', monospace;
}
</style>
```

**验收标准**:
- [ ] 所有示例都有输出
- [ ] 输出真实可信
- [ ] 性能数据准确
- [ ] 格式美观一致

---

### Day 5: 增强错误处理（6小时）

**目标**: 代码更健壮，展示工程最佳实践

**任务清单**:
- [ ] 为 `LanguageModel` 添加输入验证
- [ ] 为 `autoregressive_generate` 添加异常处理
- [ ] 创建常见错误测试用例
- [ ] 编写错误处理文档

**实现步骤**:
```python
class LanguageModel(nn.Module):
    def __init__(self, vocab_size, embed_dim, hidden_dim, max_seq_len=512):
        super().__init__()

        # ⚠️ 参数验证
        if vocab_size <= 0:
            raise ValueError(f"vocab_size必须>0，当前: {vocab_size}")
        if embed_dim <= 0:
            raise ValueError(f"embed_dim必须>0，当前: {embed_dim}")

        self.vocab_size = vocab_size
        self.max_seq_len = max_seq_len
        # ... 其余初始化

    def forward(self, input_ids):
        # ⚠️ 输入验证
        if input_ids.dim() != 2:
            raise ValueError(
                f"期望2维输入[batch, seq_len]，实际: {input_ids.dim()}维，形状: {input_ids.shape}"
            )

        if input_ids.size(1) > self.max_seq_len:
            raise RuntimeError(
                f"序列长度{input_ids.size(1)}超过最大值{self.max_seq_len}"
            )

        if input_ids.max() >= self.vocab_size:
            raise ValueError(
                f"发现token ID {input_ids.max().item()} >= vocab_size {self.vocab_size}"
            )

        # 正常前向传播...
```

**验收标准**:
- [ ] 关键函数都有输入验证
- [ ] 错误信息清晰有用
- [ ] 测试用例完整

---

## 第2周：教学内容增强

### Day 6-7: 渐进式代码示例（12小时）

**目标**: 每个核心概念提供 v1→v2→v3 三个版本

**任务清单**:
- [ ] 为 `LanguageModel` 创建3个版本
- [ ] 为 `autoregressive_generate` 创建3个版本
- [ ] 设计版本演进UI组件
- [ ] 添加版本切换功能

**示例结构**:
```html
<div class="code-evolution">
    <h4>💡 版本演进：从简单到完整</h4>

    <div class="version-tabs">
        <button class="tab active" data-version="v1">v1 - 最简单</button>
        <button class="tab" data-version="v2">v2 - 功能完整</button>
        <button class="tab" data-version="v3">v3 - 生产级</button>
    </div>

    <!-- v1: 最简化版本 -->
    <div class="version-content active" id="v1">
        <div class="version-description">
            <strong>目标:</strong> 理解核心逻辑<br>
            <strong>特点:</strong> 最少代码，单层LSTM
        </div>
        <pre><code class="language-python">
class SimpleLM(nn.Module):
    def __init__(self, vocab_size, hidden_dim):
        super().__init__()
        self.embed = nn.Embedding(vocab_size, hidden_dim)
        self.rnn = nn.LSTM(hidden_dim, hidden_dim)
        self.out = nn.Linear(hidden_dim, vocab_size)

    def forward(self, x):
        x = self.embed(x)
        x, _ = self.rnn(x)
        return self.out(x)
        </code></pre>
    </div>

    <!-- v2: 功能完整 -->
    <div class="version-content" id="v2">
        <!-- 多层LSTM + dropout + batch_first -->
    </div>

    <!-- v3: 生产级 -->
    <div class="version-content" id="v3">
        <!-- 完整错误处理 + 配置类 + 文档 -->
    </div>
</div>

<script>
// 版本切换逻辑
document.querySelectorAll('.tab').forEach(tab => {
    tab.addEventListener('click', () => {
        const version = tab.dataset.version;
        // 切换active状态...
    });
});
</script>
```

**验收标准**:
- [ ] 每个概念3个版本
- [ ] 版本差异清晰
- [ ] 切换功能流畅

---

### Day 8: 交互功能增强（8小时）

**目标**: 提升用户参与度

**任务清单**:
- [ ] 代码复制按钮
- [ ] 参数调整slider
- [ ] 返回顶部按钮
- [ ] 进度保存功能（可选）

#### 功能1: 代码复制（2小时）
```html
<div class="code-header">
    <span class="code-title">语言建模实现</span>
    <button class="copy-btn" onclick="copyCode(this)">
        <i class="fas fa-copy"></i> 复制
    </button>
</div>

<script>
function copyCode(button) {
    const codeBlock = button.closest('.code-container').querySelector('code');
    const code = codeBlock.textContent;

    navigator.clipboard.writeText(code).then(() => {
        button.innerHTML = '<i class="fas fa-check"></i> 已复制';
        setTimeout(() => {
            button.innerHTML = '<i class="fas fa-copy"></i> 复制';
        }, 2000);
    }).catch(err => {
        console.error('复制失败:', err);
    });
}
</script>
```

#### 功能2: 参数调整（3小时）
```html
<div class="interactive-playground">
    <h4>🎮 互动实验室：调整参数观察效果</h4>

    <div class="param-controls">
        <div class="control-group">
            <label>温度 (Temperature): <span id="temp-value">1.0</span></label>
            <input type="range" id="temperature"
                   min="0.1" max="2.0" step="0.1" value="1.0"
                   oninput="updateTemp(this.value)">
        </div>

        <div class="control-group">
            <label>Top-k: <span id="topk-value">5</span></label>
            <input type="range" id="topk"
                   min="1" max="50" step="1" value="5"
                   oninput="updateTopK(this.value)">
        </div>
    </div>

    <button class="neon-button" onclick="regenerateText()">
        🔄 重新生成
    </button>

    <div id="generated-output" class="output-display"></div>
</div>

<script>
function updateTemp(value) {
    document.getElementById('temp-value').textContent = value;
}

function regenerateText() {
    const temp = parseFloat(document.getElementById('temperature').value);
    const topk = parseInt(document.getElementById('topk').value);

    // 模拟生成（实际应该调用模型）
    const output = `温度=${temp}, Top-k=${topk}\n生成的文本: ...`;
    document.getElementById('generated-output').textContent = output;
}
</script>
```

#### 功能3: 返回顶部（1小时）
```html
<button id="back-to-top" class="back-to-top" aria-label="返回顶部">
    <i class="fas fa-arrow-up"></i>
</button>

<style>
.back-to-top {
    position: fixed;
    bottom: 2rem;
    right: 2rem;
    width: 50px;
    height: 50px;
    border-radius: 50%;
    background: var(--primary-gradient);
    border: none;
    color: white;
    cursor: pointer;
    opacity: 0;
    visibility: hidden;
    transition: all 0.3s ease;
    z-index: 999;
}

.back-to-top.visible {
    opacity: 1;
    visibility: visible;
}

.back-to-top:hover {
    transform: translateY(-5px);
}
</style>

<script>
const backToTop = document.getElementById('back-to-top');

window.addEventListener('scroll', () => {
    if (window.pageYOffset > 300) {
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
</script>
```

**验收标准**:
- [ ] 所有按钮功能正常
- [ ] 交互流畅自然
- [ ] 移动端兼容

---

### Day 9: 常见错误指南（6小时）

**目标**: 帮助学生避免踩坑

**任务清单**:
- [ ] 收集10个常见错误
- [ ] 为每个错误编写症状-原因-解决方案
- [ ] 设计错误卡片UI
- [ ] 添加预防建议

**结构**:
```html
<section class="common-errors">
    <h3>⚠️ 常见错误与解决方案</h3>

    <!-- 错误1 -->
    <div class="error-card">
        <div class="error-header">
            <span class="error-icon">❌</span>
            <h4>RuntimeError: Expected all tensors to be on the same device</h4>
        </div>

        <div class="error-body">
            <div class="error-symptom">
                <strong>🔍 错误现象:</strong>
                <pre><code>RuntimeError: Expected all tensors to be on the same device, but found at least two devices, cuda:0 and cpu!</code></pre>
            </div>

            <div class="error-cause">
                <strong>🤔 原因分析:</strong>
                <p>模型在GPU上，但输入数据在CPU上，或者相反。PyTorch要求所有张量必须在同一设备上进行运算。</p>
            </div>

            <div class="error-solution">
                <strong>✅ 解决方案:</strong>
                <pre><code class="language-python">
# 方法1: 统一设备
device = 'cuda' if torch.cuda.is_available() else 'cpu'
model = model.to(device)
input_ids = input_ids.to(device)

# 方法2: 在定义时就指定设备
input_ids = torch.tensor([[1, 2, 3]], device=device)
                </code></pre>
            </div>

            <div class="error-prevention">
                <strong>🛡️ 预防建议:</strong>
                <ul>
                    <li>统一使用device变量管理设备</li>
                    <li>在数据加载器中指定设备</li>
                    <li>训练前打印模型和数据的设备信息</li>
                </ul>
            </div>
        </div>
    </div>

    <!-- 错误2-10... -->
</section>

<style>
.error-card {
    background: rgba(239, 68, 68, 0.05);
    border: 2px solid rgba(239, 68, 68, 0.3);
    border-radius: 1rem;
    margin-bottom: 2rem;
    overflow: hidden;
}

.error-header {
    background: rgba(239, 68, 68, 0.1);
    padding: 1.5rem;
    display: flex;
    align-items: center;
    gap: 1rem;
}

.error-icon {
    font-size: 2rem;
}

.error-body > div {
    padding: 1.5rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.error-body > div:last-child {
    border-bottom: none;
}
</style>
```

**10个常见错误建议**:
1. 设备不匹配（CPU/GPU）
2. 维度错误（2D vs 3D）
3. Token ID超出词表范围
4. 序列长度超过最大限制
5. 梯度消失/爆炸
6. OOM（内存溢出）
7. 学习率过大/过小
8. Batch size设置不当
9. 忘记model.eval()
10. 数据类型不匹配（int vs float）

**验收标准**:
- [ ] 10个错误都有完整说明
- [ ] 解决方案可运行
- [ ] UI设计清晰

---

### Day 10: 性能优化技巧（6小时）

**目标**: 展示工程最佳实践

**任务清单**:
- [ ] 混合精度训练
- [ ] 梯度累积
- [ ] 数据加载优化
- [ ] 推理加速

**结构**:
```html
<section class="optimization-guide">
    <h3>🚀 性能优化指南</h3>

    <!-- 优化1: 混合精度 -->
    <div class="optimization-card">
        <div class="opt-header">
            <h4>1. 混合精度训练 (Mixed Precision Training)</h4>
            <span class="speedup-badge">+2x faster</span>
        </div>

        <div class="opt-description">
            <p>使用FP16进行前向和反向传播，FP32存储权重，既加速训练又节省显存。</p>
        </div>

        <div class="opt-code">
            <pre><code class="language-python">
from torch.cuda.amp import autocast, GradScaler

scaler = GradScaler()

for batch in dataloader:
    optimizer.zero_grad()

    # 自动混合精度上下文
    with autocast():
        logits = model(input_ids)
        loss = criterion(logits, targets)

    # 缩放损失，避免下溢
    scaler.scale(loss).backward()
    scaler.step(optimizer)
    scaler.update()
            </code></pre>
        </div>

        <div class="opt-results">
            <strong>实测效果:</strong>
            <ul>
                <li>训练速度: 100 → 200 samples/sec (+100%)</li>
                <li>显存占用: 8GB → 5GB (-37.5%)</li>
                <li>精度损失: <0.1%（几乎无损）</li>
            </ul>
        </div>
    </div>

    <!-- 优化2-4... -->
</section>
```

**验收标准**:
- [ ] 4种优化技巧都有代码
- [ ] 性能数据真实
- [ ] 适用场景说明清楚

---

## 第3-4周：完善章节

### Week 3: 第3章和第6章

#### Day 11-13: 第3章 Causal Attention（3天）
**目标**: 完整实现因果注意力机制

**任务清单**:
- [ ] 完整HTML结构（参考第1章）
- [ ] `CausalSelfAttention` 完整实现
- [ ] 注意力矩阵可视化（下三角）
- [ ] 掩码前后对比动画
- [ ] 测试代码和输出

#### Day 14-17: 第6章 完整GPT-1架构（4天）
**目标**: 完整实现117M参数的GPT-1

**任务清单**:
- [ ] `GPT1` 完整类实现
- [ ] 12层堆叠可视化
- [ ] 参数统计和分析
- [ ] 前向传播流程图
- [ ] 生成函数完整实现

### Week 4: 第10章实战

#### Day 18-22: 第10章 实战应用（5天）
**目标**: 从零训练Mini-GPT

**任务清单**:
- [ ] 数据集准备（WikiText-2）
- [ ] 完整训练pipeline
- [ ] 训练日志和可视化
- [ ] 模型保存和加载
- [ ] 生成效果演示

---

## 验收清单

### 第1周验收（Day 5结束）
- [ ] KaTeX公式全部渲染
- [ ] 4个核心可视化完成
- [ ] 所有代码有输出
- [ ] 错误处理完善

### 第2周验收（Day 10结束）
- [ ] 渐进式代码示例完成
- [ ] 交互功能正常
- [ ] 常见错误指南完整
- [ ] 性能优化部分完成

### 第3-4周验收（Day 22结束）
- [ ] 第3章完整实现
- [ ] 第6章完整实现
- [ ] 第10章完整实现
- [ ] 所有章节相互链接

### 最终验收
- [ ] 所有HTML文件无错误
- [ ] 移动端显示完美
- [ ] 代码全部可运行
- [ ] 导航功能完善
- [ ] 加载速度快

---

## 质量标准

### 代码质量
- ✅ 可运行、可测试
- ✅ 注释详细、符号清晰
- ✅ 错误处理完善
- ✅ 性能数据真实

### 教学质量
- ✅ 概念解释清晰
- ✅ 递进式推导
- ✅ 可视化充分
- ✅ 交互丰富

### 工程质量
- ✅ 代码规范
- ✅ 文档完整
- ✅ 测试覆盖
- ✅ 错误处理

### 用户体验
- ✅ 导航便捷
- ✅ 响应式完善
- ✅ 加载快速
- ✅ 可访问性好

---

## 紧急联系

如遇到技术难题，参考：
- **详细审查报告**: `AGENT2_REVIEW_REPORT.md`
- **执行摘要**: `AGENT2_EXECUTIVE_SUMMARY.md`
- **Transformer参考**: `/Transfomer/chapter1.html`

**Agent 2 留言**:
> 相信你能完成出色的工作！记住：
> 1. 质量>数量，先把核心做好
> 2. 每天验收，发现问题及时调整
> 3. 保持代码整洁，注释清晰
> 4. 多测试，特别是移动端
>
> 加油！💪

---

**Agent 3**: 准备开始
**开始日期**: _______
**预计完成**: _______
