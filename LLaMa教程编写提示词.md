# LLaMa 大型语言模型完整教程编写提示词

> 基于 Transformer 教程写作方法论优化版
> 目标：生成专业、易懂、图文并茂的 LLaMa 技术教程
> 核心原则：**少文字，多 SVG 图表，代码全部可视化**

---

## 提示词使用说明

将本提示词完整复制给 AI（Claude/GPT-4 等），AI 将按照规范生成 LLaMa 教程。

---

## 主提示词（Main Prompt）

```
你是一位资深的深度学习技术作家和可视化设计专家，精通大型语言模型架构和 SVG 图形设计。

任务：为 Meta 开源的 LLaMa（Large Language Model Meta AI）大型语言模型创建一套完整的技术教程系列。

---

## 核心要求

### 1. 内容结构设计

采用"故事-原理-实践"三层结构，每个章节必须包含：

**层级 1：Hero Section（情感引入）**
- 使用引人入胜的标题（例如："LLaMa：开源大模型的民主化革命"）
- 提供 3-5 个数字化指标（模型参数量、训练数据规模、性能提升百分比）
- 创建一个渐变背景的 SVG 标题卡片

**层级 2：Story Section（问题场景化）**
- 对话式叙述：研究者 vs 工程师、理论 vs 实践的冲突
- 时间线故事：从 GPT-3 闭源困境 → LLaMa 开源突破
- 必须配 1 个对话式 SVG 场景图

**层级 3：Knowledge Section（概念讲解）**
- 使用 Why-What-How-Pitfall 四象限分析
- 每个概念必须配套 2-3 个 SVG 图表
- 螺旋式递进：直觉 → 类比 → 数学 → 代码 → 应用

---

### 2. SVG 图表要求（每章至少 15 个）

你必须为每个章节生成以下类型的 SVG 可视化（使用完整可运行的 SVG 代码）：

#### A. 架构图类（3-4 个）
- [ ] **LLaMa 整体架构图**：编码器堆叠、注意力层、FFN 层的层次结构
- [ ] **与 GPT/BERT 对比架构图**：左右对比显示差异
- [ ] **多头注意力机制内部结构**：QKV 投影、分头、合并的数据流
- [ ] **模型参数分布饼图**：各层参数占比可视化

#### B. 数据流图类（3-4 个）
- [ ] **Token 处理流程**：输入文本 → Tokenization → Embedding → Transformer Layers → 输出
- [ ] **前向传播数据流**：张量维度变化的完整流程
- [ ] **注意力计算流程**：QKV → Scores → Softmax → 加权求和
- [ ] **梯度反向传播路径**：损失函数 → 反向传播 → 参数更新

#### C. 对比图类（2-3 个）
- [ ] **LLaMa vs GPT-3 性能对比**：准确率、推理速度、资源消耗
- [ ] **不同规模 LLaMa 模型对比**：7B/13B/33B/65B 的性能差异
- [ ] **优化前后对比**：训练速度提升、内存占用降低

#### D. 训练相关图表（3-4 个）
- [ ] **训练 Loss 曲线**：横轴训练步数、纵轴损失值，展示收敛过程
- [ ] **学习率调度可视化**：Warmup + Cosine Decay 曲线
- [ ] **并行策略示意图**：数据并行、模型并行、流水线并行
- [ ] **显存占用分析图**：激活值、梯度、优化器状态的内存分配

#### E. 代码可视化类（4-5 个）
- [ ] **LLaMa 类继承关系图**：nn.Module → LLaMaModel → LLaMaForCausalLM
- [ ] **Config 配置参数树状图**：所有超参数的层次结构
- [ ] **Attention 层执行流程图**：step-by-step 可视化
- [ ] **RoPE 位置编码计算图**：旋转矩阵应用过程
- [ ] **KV Cache 工作原理图**：缓存机制降低推理延迟

#### F. 数学公式可视化（2-3 个）
- [ ] **RoPE 公式推导图解**：从复数表示到矩阵旋转的视觉化
- [ ] **Scaled Dot-Product Attention 计算步骤图**：分步展示每个操作
- [ ] **GroupedQuery Attention (GQA) 原理图**：与 MHA 的对比

#### G. 时间线/演进图（1-2 个）
- [ ] **LLM 技术演进时间线**：GPT-1 → BERT → GPT-3 → LLaMa → LLaMa 2
- [ ] **LLaMa 版本迭代路线图**：v1.0 → v2.0 的改进点

---

### 3. 写作风格要求

#### 语言规范
- **避免使用 Emoji**：仅可使用不超过 3 个情感化 emoji，其余全部用 SVG 图标或文字标签
- **技术概念通俗化三步法**：
  1. 生活类比（例如：RoPE 像地球自转产生的科里奥利力）
  2. 问题场景化（对话式展开）
  3. SVG 可视化呈现

#### 段落组织
- 每 800-1000 字必须插入 1 个 SVG 图表
- 代码示例不超过 30 行，超过则拆分并配流程图
- 每个小节结尾必须有"核心要点"总结卡片（SVG 设计）

---

### 4. 章节规划（12 章完整体系）

#### **第 1 章：LLaMa 诞生背景**
**学习目标**：理解 LLaMa 出现的必然性
**必需 SVG**：
- GPT-3 闭源问题场景对话图
- 开源 vs 闭源模型对比矩阵
- LLM 技术演进时间线
- LLaMa 设计哲学四象限图（效率、可访问性、性能、可复现性）

**内容要点**：
- GPT-3 的成功与局限性
- 学术界对开源大模型的渴求
- Meta 的技术理念与社区贡献
- LLaMa 与同期模型的定位

---

#### **第 2 章：LLaMa 架构全景**
**学习目标**：掌握 LLaMa 整体架构设计
**必需 SVG**：
- LLaMa 完整架构分层图（输入 → Embedding → N×Decoder Blocks → Output）
- 单个 Decoder Block 内部结构图
- 与标准 Transformer 的对比图（标注改进点）
- 模型参数规模对比柱状图（7B/13B/33B/65B）
- 数据流动路径图（从 token 到 logits）

**内容要点**：
- 基于 Transformer Decoder-only 架构
- Pre-normalization（RMSNorm 替代 LayerNorm）
- SwiGLU 激活函数
- Rotary Position Embedding (RoPE)
- 模型规模设计理念

---

#### **第 3 章：核心创新 1 - RoPE 位置编码**
**学习目标**：深入理解 RoPE 的数学原理与优势
**必需 SVG**：
- 绝对位置编码 vs 相对位置编码对比图
- RoPE 旋转原理可视化（复数平面上的旋转）
- 旋转矩阵作用于 Q、K 的过程图
- RoPE 距离衰减特性曲线图
- 代码实现流程图（torch 版本）
- 四象限分析：Why-What-How-Pitfall

**内容要点**：
- 传统位置编码的问题
- 为什么需要相对位置信息
- 复数形式的优雅表达
- 旋转矩阵的推导
- 实现细节与性能优化

---

#### **第 4 章：核心创新 2 - SwiGLU 激活函数**
**学习目标**：理解 SwiGLU 为何优于 ReLU/GELU
**必需 SVG**：
- 激活函数对比图（ReLU、GELU、SwiGLU 曲线）
- SwiGLU 计算流程图（门控机制）
- FFN 层内部结构图（MLP with SwiGLU）
- 性能提升实验结果对比图
- 代码执行流程 SVG

**内容要点**：
- Swish 函数的平滑特性
- GLU（Gated Linear Unit）机制
- SwiGLU 的数学定义
- 为什么门控机制有效
- 计算开销分析

---

#### **第 5 章：核心创新 3 - RMSNorm 归一化**
**学习目标**：掌握 RMSNorm 的简化优势
**必需 SVG**：
- LayerNorm vs RMSNorm 对比图（计算步骤）
- RMSNorm 公式可视化（去除均值中心化）
- 计算复杂度对比图
- 训练稳定性曲线对比
- 实现代码流程图

**内容要点**：
- LayerNorm 的计算瓶颈
- RMSNorm 的简化思路
- 为什么去除 mean 仍然有效
- 数值稳定性分析
- 性能提升量化

---

#### **第 6 章：注意力机制优化 - GQA**
**学习目标**：理解 Grouped-Query Attention 的效率提升
**必需 SVG**：
- MHA vs MQA vs GQA 架构对比图
- GQA 的 KV 共享机制图
- 内存占用对比柱状图
- 推理速度提升曲线
- KV Cache 工作原理图
- 代码实现对比图

**内容要点**：
- Multi-Head Attention 的冗余问题
- Multi-Query Attention 的激进简化
- GQA 的中庸之道
- 推理阶段的显存优化
- 性能与质量的权衡

---

#### **第 7 章：Tokenization - SentencePiece BPE**
**学习目标**：掌握 LLaMa 的分词策略
**必需 SVG**：
- Tokenization 流程图（文本 → subwords → token IDs）
- BPE 算法执行过程可视化
- 词表构建流程图
- 不同语言的 tokenization 效率对比
- 代码示例流程图

**内容要点**：
- 为什么使用 SentencePiece
- BPE vs WordPiece vs Unigram
- 词表大小的设计考量（32k tokens）
- 多语言支持策略
- 特殊 token 处理

---

#### **第 8 章：训练策略与优化**
**学习目标**：掌握 LLaMa 的训练方法论
**必需 SVG**：
- 训练流程总览图（数据 → 预处理 → 训练 → 评估）
- Loss 曲线演进图（1.4T tokens 训练过程）
- 学习率调度曲线（Warmup + Cosine Decay）
- 并行策略示意图（DP + MP + PP）
- 梯度累积与混合精度训练图
- AdamW 优化器参数更新流程
- 显存优化技巧对比图

**内容要点**：
- 预训练数据集（CommonCrawl、C4、GitHub、Wikipedia 等）
- 数据清洗与去重策略
- 批次大小与序列长度设计
- 分布式训练配置
- 混合精度训练（FP16/BF16）
- Gradient Checkpointing 内存优化

---

#### **第 9 章：推理优化与部署**
**学习目标**：掌握 LLaMa 高效推理技术
**必需 SVG**：
- 推理流程图（输入 → 生成 → 输出）
- KV Cache 原理详解图
- 量化技术对比图（FP16 vs INT8 vs INT4）
- 批处理推理优化图
- Flash Attention 加速原理图
- CPU vs GPU 推理性能对比
- 部署架构图（FastAPI + vLLM）

**内容要点**：
- Autoregressive 生成机制
- KV Cache 降低重复计算
- 模型量化技术（GPTQ、AWQ）
- Flash Attention 加速
- vLLM 框架介绍
- 推理服务化实践

---

#### **第 10 章：完整代码实现**
**学习目标**：从零实现 LLaMa 推理引擎
**必需 SVG**：
- 项目代码结构树状图
- 类继承关系图（所有模块）
- LLaMaModel 类内部结构图
- LLaMaAttention 执行流程图
- LLaMaDecoderLayer 数据流图
- generate() 函数逻辑流程图
- 完整推理流程 step-by-step 图

**内容要点**：
- 配置文件设计（config.json）
- 模型权重加载（checkpoint 格式）
- 核心类实现（Attention、FFN、DecoderLayer、Model）
- 推理接口设计
- 单元测试与验证
- 性能 profiling

---

#### **第 11 章：Fine-tuning 实战**
**学习目标**：掌握 LLaMa 指令微调方法
**必需 SVG**：
- Fine-tuning 流程总览图
- LoRA 原理图（低秩适配）
- QLoRA 量化 + LoRA 结合图
- 指令数据集格式示例图
- 训练监控曲线（Loss、Accuracy、Perplexity）
- RLHF 流程图（PPO 强化学习）
- 对话模板设计图

**内容要点**：
- 指令微调 vs 预训练的区别
- LoRA 高效微调原理
- QLoRA 的内存优化
- 数据集准备（Alpaca、ShareGPT 格式）
- 超参数调优策略
- RLHF（人类反馈强化学习）

---

#### **第 12 章：LLaMa 2 与未来展望**
**学习目标**：了解 LLaMa 演进方向
**必需 SVG**：
- LLaMa 1 vs LLaMa 2 改进对比表
- LLaMa 2 架构改进点标注图
- 性能提升柱状图（各项 benchmark）
- 开源生态贡献者网络图
- 未来技术路线图（多模态、长文本、推理能力）
- 社区应用案例地图

**内容要点**：
- LLaMa 2 的主要改进（上下文长度、GQA、RLHF）
- 与 ChatGPT、Claude 的性能对比
- 开源社区的贡献（llama.cpp、Ollama、LangChain）
- 未来挑战与机遇
- 负责任 AI 的考量

---

### 5. SVG 设计规范

所有 SVG 必须遵循以下标准：

#### 技术规范
```xml
<!-- 基础模板 -->
<svg viewBox="0 0 1000 600" xmlns="http://www.w3.org/2000/svg">
    <!-- 背景 -->
    <rect width="1000" height="600" fill="#0a0f1e" rx="16"/>

    <!-- 标题 -->
    <text x="500" y="40" text-anchor="middle" fill="#00e5ff"
          font-size="24" font-weight="700">
        图表标题
    </text>

    <!-- 主体内容 -->
    <g id="main-content">
        <!-- 具体图形元素 -->
    </g>

    <!-- 图例/说明 -->
    <text x="500" y="580" text-anchor="middle" fill="#64748b" font-size="11">
        图 X: 详细说明
    </text>
</svg>
```

#### 配色系统（严格遵守）
```css
/* 主题色 */
--primary: #00e5ff;      /* 青色 - 主要元素 */
--secondary: #d946ef;    /* 紫色 - 次要强调 */
--accent: #fbbf24;       /* 金黄 - 重点标注 */

/* 语义色 */
--success: #22c55e;      /* 绿色 - 正确/成功 */
--error: #ef4444;        /* 红色 - 错误/问题 */
--warning: #f59e0b;      /* 橙色 - 警告 */
--info: #3b82f6;         /* 蓝色 - 信息 */

/* 背景与文字 */
--bg-dark: #0a0f1e;      /* 深色背景 */
--bg-card: rgba(30, 33, 57, 0.7);  /* 卡片背景 */
--text-primary: #e2e8f0; /* 主要文字 */
--text-secondary: #94a3b8; /* 次要文字 */
```

#### 图表类型与用途对应
| SVG 类型 | 使用场景 | 配色 |
|---------|---------|------|
| 架构图 | 模型结构、层次关系 | 蓝色系 (#3b82f6) |
| 流程图 | 数据流动、执行步骤 | 紫色系 (#d946ef) |
| 对比图 | Before/After、性能对比 | 红绿对比 |
| 曲线图 | Loss 曲线、学习率变化 | 青色 (#00e5ff) |
| 热力图 | 注意力权重、参数分布 | 渐变色 |
| 时间线 | 技术演进、版本迭代 | 金黄色 (#fbbf24) |

---

### 6. 代码示例要求

#### 每段代码必须配套：
1. **代码执行流程 SVG**（step-by-step）
2. **数据维度变化图**（张量 shape 演变）
3. **关键行注释气泡**（SVG 标注）

#### 代码格式规范
```python
# [步骤 1] 配置模型参数
config = LLaMaConfig(
    vocab_size=32000,        # 词表大小
    hidden_size=4096,        # 隐藏层维度
    num_layers=32,           # Decoder 层数
    num_heads=32,            # 注意力头数
    intermediate_size=11008  # FFN 中间层维度
)

# [步骤 2] 初始化模型
model = LLaMaForCausalLM(config)

# [步骤 3] 加载预训练权重
model.load_state_dict(torch.load("llama-7b.pth"))
```

**配套 SVG 要求**：
- 显示 config 各参数的含义与推荐值
- 展示模型初始化的内部过程
- 权重加载的文件结构与映射关系

---

### 7. 章节模板示例

每个章节必须包含以下部分：

```markdown
# 第 X 章：[章节标题]

## [章节徽章 SVG]
- 核心概念数：X 个
- SVG 图表数：Y 个
- 代码示例数：Z 个
- 预计学习时长：N 分钟

---

## 1. 引入故事（Story Section）

[对话式场景 SVG]

[问题场景描述...]

---

## 2. 核心概念（Knowledge Section）

### 2.1 Why - 为什么需要

[四象限分析 SVG]

[问题分析...]

### 2.2 What - 是什么

[架构图 SVG]

[概念定义...]

[数学公式可视化 SVG]

### 2.3 How - 怎么实现

[代码流程图 SVG]

```python
# 完整可运行代码
```

[数据流图 SVG]

### 2.4 Pitfall - 避坑指南

[常见错误对比 SVG]

[问题与解决方案...]

---

## 3. 深入细节

[多层递进 SVG]

[详细解释...]

---

## 4. 实战应用

[应用场景 SVG]

[完整示例代码 + 流程图]

---

## 5. 本章总结

[知识点总结卡片 SVG]

---

## 6. 扩展阅读

[相关资源链接图 SVG]
```

---

### 8. 质量检查清单

生成每个章节后，必须确认：

#### 内容质量
- [ ] 是否使用对话式叙述引入问题？
- [ ] 是否包含生活化类比（至少 2 个）？
- [ ] 是否遵循螺旋式递进（直觉→类比→数学→代码→应用）？
- [ ] 每个概念是否有 Why-What-How-Pitfall 分析？
- [ ] 是否包含正例 + 反例对比？

#### SVG 图表
- [ ] SVG 数量是否 ≥15 个？
- [ ] 所有代码是否都有配套流程图？
- [ ] 配色是否遵循规范？
- [ ] 每个 SVG 是否有标题和图例说明？
- [ ] viewBox 是否统一为 "0 0 1000 600"？

#### 代码质量
- [ ] 代码是否可直接运行？
- [ ] 是否有详细注释（每 3-5 行一个注释）？
- [ ] 是否标注张量维度（例如：# [batch, seq_len, hidden_size]）？
- [ ] 是否包含 assert 检查？
- [ ] 是否有使用示例？

#### 专业性
- [ ] Emoji 是否 ≤3 个？
- [ ] 是否避免口语化表达？
- [ ] 术语是否准确（首次出现时有英文标注）？
- [ ] 引用是否有来源标注？

---

### 9. 输出格式要求

#### 文件结构
```
llama-tutorial/
├── chapters/
│   ├── chapter-01-background.md
│   ├── chapter-02-architecture.md
│   ├── ...
│   └── chapter-12-future.md
├── images/
│   ├── chapter-01/
│   │   ├── 01-gpt3-problem.svg
│   │   ├── 02-timeline.svg
│   │   └── ...
│   ├── chapter-02/
│   └── ...
├── code/
│   ├── chapter-10-implementation/
│   │   ├── config.py
│   │   ├── model.py
│   │   └── inference.py
│   └── ...
└── README.md
```

#### Markdown 规范
- 使用 GitHub Flavored Markdown
- 代码块必须指定语言（```python, ```bash）
- SVG 使用相对路径引用：`![图 1](../images/chapter-01/01-xxx.svg)`
- 表格必须对齐
- 标题层级严格遵守（# → ## → ### → ####）

---

### 10. 示例：第 3 章 RoPE 位置编码完整输出

为了确保你理解要求，这里提供第 3 章的完整示例结构：

```markdown
# 第 3 章：核心创新 1 - RoPE 旋转位置编码

## 章节概览

![章节徽章](../images/chapter-03/hero-badge.svg)

<svg viewBox="0 0 1000 200" xmlns="http://www.w3.org/2000/svg">
    <!-- 深色背景 -->
    <rect width="1000" height="200" fill="#0a0f1e" rx="16"/>

    <!-- 渐变背景装饰 -->
    <defs>
        <radialGradient id="heroGradient">
            <stop offset="0%" style="stop-color:#00e5ff;stop-opacity:0.3" />
            <stop offset="100%" style="stop-color:#d946ef;stop-opacity:0.1" />
        </radialGradient>
    </defs>
    <ellipse cx="500" cy="100" rx="400" ry="80" fill="url(#heroGradient)"/>

    <!-- 章节信息 -->
    <text x="500" y="60" text-anchor="middle" fill="#00e5ff" font-size="32" font-weight="700">
        RoPE：相对位置编码的优雅解法
    </text>

    <text x="500" y="90" text-anchor="middle" fill="#94a3b8" font-size="14">
        从绝对位置到相对位置的范式转换
    </text>

    <!-- 统计指标 -->
    <g transform="translate(200, 120)">
        <rect x="0" y="0" width="150" height="60" rx="8" fill="rgba(100, 126, 234, 0.2)" stroke="#667eea" stroke-width="2"/>
        <text x="75" y="25" text-anchor="middle" fill="#667eea" font-size="20" font-weight="700">5 个</text>
        <text x="75" y="45" text-anchor="middle" fill="#94a3b8" font-size="11">核心概念</text>
    </g>

    <g transform="translate(425, 120)">
        <rect x="0" y="0" width="150" height="60" rx="8" fill="rgba(217, 70, 239, 0.2)" stroke="#d946ef" stroke-width="2"/>
        <text x="75" y="25" text-anchor="middle" fill="#d946ef" font-size="20" font-weight="700">18 个</text>
        <text x="75" y="45" text-anchor="middle" fill="#94a3b8" font-size="11">SVG 图表</text>
    </g>

    <g transform="translate(650, 120)">
        <rect x="0" y="0" width="150" height="60" rx="8" fill="rgba(251, 191, 36, 0.2)" stroke="#fbbf24" stroke-width="2"/>
        <text x="75" y="25" text-anchor="middle" fill="#fbbf24" font-size="20" font-weight="700">75 分钟</text>
        <text x="75" y="45" text-anchor="middle" fill="#94a3b8" font-size="11">学习时长</text>
    </g>
</svg>

---

## 1. 引入故事：位置信息的困境

![对话场景](../images/chapter-03/dialogue-scene.svg)

<svg viewBox="0 0 1000 400" xmlns="http://www.w3.org/2000/svg">
    <!-- 背景 -->
    <rect width="1000" height="400" fill="#0a0f1e" rx="16"/>

    <!-- 标题 -->
    <text x="500" y="40" text-anchor="middle" fill="#00e5ff" font-size="20" font-weight="700">
        场景回放：2021 年，苏剑林的 RoFormer 论文发布前夜
    </text>

    <!-- 左侧：研究者 A -->
    <g transform="translate(100, 100)">
        <circle cx="40" cy="40" r="35" fill="rgba(100, 126, 234, 0.3)" stroke="#667eea" stroke-width="3"/>
        <text x="40" y="48" text-anchor="middle" fill="#667eea" font-size="24">👨‍🔬</text>
        <text x="40" y="95" text-anchor="middle" fill="#667eea" font-size="12" font-weight="600">研究者 A</text>

        <!-- 对话气泡 -->
        <rect x="100" y="20" width="300" height="100" rx="12" fill="rgba(100, 126, 234, 0.15)" stroke="#667eea" stroke-width="2"/>
        <text x="120" y="45" fill="#e2e8f0" font-size="13">
            "绝对位置编码有个大问题：
        </text>
        <text x="120" y="65" fill="#e2e8f0" font-size="13">
            位置 100 和位置 101 的关系，
        </text>
        <text x="120" y="85" fill="#e2e8f0" font-size="13">
            跟位置 0 和位置 1 完全不同！"
        </text>
    </g>

    <!-- 右侧：研究者 B -->
    <g transform="translate(550, 220)">
        <circle cx="40" cy="40" r="35" fill="rgba(217, 70, 239, 0.3)" stroke="#d946ef" stroke-width="3"/>
        <text x="40" y="48" text-anchor="middle" fill="#d946ef" font-size="24">👩‍💻</text>
        <text x="40" y="95" text-anchor="middle" fill="#d946ef" font-size="12" font-weight="600">研究者 B</text>

        <!-- 对话气泡 -->
        <rect x="100" y="20" width="320" height="100" rx="12" fill="rgba(217, 70, 239, 0.15)" stroke="#d946ef" stroke-width="2"/>
        <text x="120" y="45" fill="#e2e8f0" font-size="13">
            "能不能让模型学到'相对距离'？
        </text>
        <text x="120" y="65" fill="#e2e8f0" font-size="13">
            比如，只关心两个 token 之间
        </text>
        <text x="120" y="85" fill="#e2e8f0" font-size="13">
            相隔多少个位置，而非绝对位置..."
        </text>
    </g>

    <!-- 底部问题引出 -->
    <g transform="translate(50, 350)">
        <text x="450" y="0" text-anchor="middle" fill="#fbbf24" font-size="15" font-weight="600">
            这就是 RoPE 要解决的核心问题 ↓
        </text>
    </g>
</svg>

2017 年的 Transformer 使用的是正弦位置编码，虽然巧妙，但有个根本性缺陷：**它是绝对位置编码**。

这意味着什么？想象你在读一本书：
- 绝对位置编码：记住"第 50 页第 3 行第 5 个字"
- 相对位置编码：记住"这个词在主语后面第 2 个位置"

显然，后者更符合人类理解语言的方式。

---

## 2. 核心概念分析

### 2.1 Why - 为什么需要 RoPE

![四象限分析](../images/chapter-03/why-what-how-pitfall.svg)

<svg viewBox="0 0 1000 1000" xmlns="http://www.w3.org/2000/svg">
    [... 完整的四象限 SVG 代码，参考之前的模板 ...]
</svg>

[继续详细内容...]

### 2.2 What - RoPE 是什么

![RoPE 核心原理](../images/chapter-03/rope-principle.svg)

<svg viewBox="0 0 1000 600" xmlns="http://www.w3.org/2000/svg">
    <!-- 展示 RoPE 的旋转原理 -->
    [... 完整 SVG ...]
</svg>

#### 数学定义

RoPE 的核心思想是：**将位置信息编码为旋转操作**。

在复数域中，旋转可以表示为：

![RoPE 公式推导](../images/chapter-03/rope-math-derivation.svg)

<svg viewBox="0 0 1000 700" xmlns="http://www.w3.org/2000/svg">
    <!-- 分步展示公式推导 -->
    <!-- 步骤 1: 复数表示 -->
    <g transform="translate(100, 100)">
        <rect x="0" y="0" width="800" height="80" rx="8" fill="rgba(59, 130, 246, 0.1)" stroke="#3b82f6" stroke-width="2"/>
        <text x="400" y="25" text-anchor="middle" fill="#3b82f6" font-size="14" font-weight="600">
            步骤 1: 将向量视为复数
        </text>
        <text x="400" y="50" text-anchor="middle" fill="#e2e8f0" font-size="16" font-family="monospace" font-style="italic">
            q = x + iy, k = u + iv
        </text>
    </g>

    <!-- 步骤 2: 旋转操作 -->
    <g transform="translate(100, 210)">
        <rect x="0" y="0" width="800" height="100" rx="8" fill="rgba(59, 130, 246, 0.1)" stroke="#3b82f6" stroke-width="2"/>
        <text x="400" y="25" text-anchor="middle" fill="#3b82f6" font-size="14" font-weight="600">
            步骤 2: 应用旋转矩阵
        </text>
        <text x="400" y="55" text-anchor="middle" fill="#e2e8f0" font-size="14" font-family="monospace" font-style="italic">
            q_m = q · e^(imθ) = (x + iy) · (cos(mθ) + i·sin(mθ))
        </text>
        <text x="400" y="80" text-anchor="middle" fill="#94a3b8" font-size="11">
            其中 m 是位置索引，θ 是基础旋转角度
        </text>
    </g>

    <!-- 步骤 3: 注意力计算 -->
    <g transform="translate(100, 340)">
        <rect x="0" y="0" width="800" height="120" rx="8" fill="rgba(59, 130, 246, 0.1)" stroke="#3b82f6" stroke-width="2"/>
        <text x="400" y="25" text-anchor="middle" fill="#3b82f6" font-size="14" font-weight="600">
            步骤 3: 计算注意力分数（神奇之处！）
        </text>
        <text x="400" y="55" text-anchor="middle" fill="#e2e8f0" font-size="14" font-family="monospace" font-style="italic">
            score = q_m · k_n^* = q · e^(imθ) · (k · e^(inθ))^*
        </text>
        <text x="400" y="80" text-anchor="middle" fill="#e2e8f0" font-size="14" font-family="monospace" font-style="italic">
            = q · k^* · e^(i(m-n)θ)
        </text>
        <text x="400" y="105" text-anchor="middle" fill="#22c55e" font-size="12" font-weight="600">
            → 只依赖相对位置 (m-n)！
        </text>
    </g>

    <!-- 关键洞察标注 -->
    <g transform="translate(100, 490)">
        <rect x="0" y="0" width="800" height="100" rx="12" fill="rgba(251, 191, 36, 0.15)" stroke="#fbbf24" stroke-width="3"/>
        <text x="400" y="30" text-anchor="middle" fill="#fbbf24" font-size="16" font-weight="700">
            核心洞察
        </text>
        <text x="400" y="55" text-anchor="middle" fill="#e2e8f0" font-size="13">
            通过旋转操作，绝对位置信息 m 和 n 自动消失，
        </text>
        <text x="400" y="75" text-anchor="middle" fill="#e2e8f0" font-size="13">
            只留下相对距离 (m-n)，这正是我们想要的！
        </text>
    </g>

    <!-- 底部说明 -->
    <text x="500" y="650" text-anchor="middle" fill="#64748b" font-size="11">
        图 3-1: RoPE 数学推导三步法 | 复数旋转的优雅性
    </text>
</svg>

[... 继续详细数学推导说明 ...]

### 2.3 How - 如何实现

![RoPE 实现流程](../images/chapter-03/rope-implementation-flow.svg)

<svg viewBox="0 0 1000 900" xmlns="http://www.w3.org/2000/svg">
    <!-- 代码执行流程可视化 -->
    [... 完整流程图 SVG ...]
</svg>

#### 完整 PyTorch 实现

```python
import torch
import torch.nn as nn

def precompute_freqs_cis(dim: int, seq_len: int, theta: float = 10000.0):
    """
    预计算 RoPE 的旋转频率

    参数说明：
        dim: 注意力头的维度（必须是偶数）
        seq_len: 最大序列长度
        theta: 基础旋转角度（默认 10000，与原始 Transformer 一致）

    返回：
        freqs_cis: [seq_len, dim//2] 的复数张量
    """
    # [步骤 1] 计算每个维度的频率
    # freqs[i] = 1 / (theta ^ (2i / dim)), i = 0, 1, ..., dim//2-1
    freqs = 1.0 / (theta ** (torch.arange(0, dim, 2)[: (dim // 2)].float() / dim))
    # freqs.shape = [dim//2]

    # [步骤 2] 生成位置索引
    t = torch.arange(seq_len, device=freqs.device)
    # t.shape = [seq_len]

    # [步骤 3] 计算 m * θ（外积）
    freqs = torch.outer(t, freqs).float()
    # freqs.shape = [seq_len, dim//2]

    # [步骤 4] 转换为复数形式 e^(i·m·θ)
    freqs_cis = torch.polar(torch.ones_like(freqs), freqs)
    # freqs_cis.shape = [seq_len, dim//2]

    return freqs_cis


def apply_rotary_emb(xq: torch.Tensor, xk: torch.Tensor, freqs_cis: torch.Tensor):
    """
    将 RoPE 应用到 Query 和 Key 上

    参数：
        xq: Query 张量 [batch, seq_len, n_heads, head_dim]
        xk: Key 张量 [batch, seq_len, n_heads, head_dim]
        freqs_cis: 预计算的旋转频率 [seq_len, head_dim//2]

    返回：
        旋转后的 xq, xk
    """
    # [步骤 1] 将实数向量重塑为复数（每两个维度组成一个复数）
    xq_ = torch.view_as_complex(xq.float().reshape(*xq.shape[:-1], -1, 2))
    # xq_.shape = [batch, seq_len, n_heads, head_dim//2]

    xk_ = torch.view_as_complex(xk.float().reshape(*xk.shape[:-1], -1, 2))
    # xk_.shape = [batch, seq_len, n_heads, head_dim//2]

    # [步骤 2] 广播 freqs_cis 到正确的形状
    freqs_cis = freqs_cis.unsqueeze(0).unsqueeze(2)
    # freqs_cis.shape = [1, seq_len, 1, head_dim//2]

    # [步骤 3] 复数乘法实现旋转（这就是 RoPE 的核心！）
    xq_out = torch.view_as_real(xq_ * freqs_cis).flatten(3)
    # 复数乘法自动完成旋转变换
    # xq_out.shape = [batch, seq_len, n_heads, head_dim]

    xk_out = torch.view_as_real(xk_ * freqs_cis).flatten(3)
    # xk_out.shape = [batch, seq_len, n_heads, head_dim]

    return xq_out.type_as(xq), xk_out.type_as(xk)


# [使用示例]
if __name__ == "__main__":
    # 模拟参数
    batch_size = 2
    seq_len = 128
    n_heads = 8
    head_dim = 64

    # 生成随机 Q, K
    xq = torch.randn(batch_size, seq_len, n_heads, head_dim)
    xk = torch.randn(batch_size, seq_len, n_heads, head_dim)

    # 预计算旋转频率
    freqs_cis = precompute_freqs_cis(dim=head_dim, seq_len=seq_len)

    # 应用 RoPE
    xq_rope, xk_rope = apply_rotary_emb(xq, xk, freqs_cis)

    print(f"原始 Q shape: {xq.shape}")
    print(f"RoPE 后 Q shape: {xq_rope.shape}")
    print("✓ RoPE 应用成功！")
```

![代码执行数据流](../images/chapter-03/rope-code-dataflow.svg)

<svg viewBox="0 0 1000 800" xmlns="http://www.w3.org/2000/svg">
    <!-- 展示张量维度变化 -->
    [... 数据流 SVG ...]
</svg>

[... 继续详细实现说明 ...]

### 2.4 Pitfall - 常见错误与避坑指南

![常见错误对比](../images/chapter-03/common-mistakes.svg)

<svg viewBox="0 0 1200 600" xmlns="http://www.w3.org/2000/svg">
    <!-- 左侧：错误示例，右侧：正确示例 -->
    [... 对比图 SVG ...]
</svg>

[... 继续详细说明 ...]

---

## 3. 深入细节

### 3.1 为什么 RoPE 能保持相对位置信息？

![数学证明可视化](../images/chapter-03/relative-position-proof.svg)

[... 详细证明 ...]

### 3.2 RoPE vs 其他位置编码对比

![位置编码对比表](../images/chapter-03/position-encoding-comparison.svg)

<svg viewBox="0 0 1200 700" xmlns="http://www.w3.org/2000/svg">
    <!-- 对比矩阵 -->
    [... 对比表 SVG ...]
</svg>

---

## 4. 实战应用

[... 完整示例 ...]

---

## 5. 本章总结

![知识点总结卡片](../images/chapter-03/summary-card.svg)

<svg viewBox="0 0 1000 600" xmlns="http://www.w3.org/2000/svg">
    [... 总结 SVG ...]
</svg>

---

## 6. 扩展阅读

![相关资源链接图](../images/chapter-03/related-resources.svg)

[...]
```

---

## 开始创作

现在，请按照以上规范，开始创作 **LLaMa 教程系列的第 1 章：LLaMa 诞生背景**。

记住：
1. **至少 15 个 SVG 图表**
2. **所有代码配流程图**
3. **Emoji ≤ 3 个**
4. **遵循配色系统**
5. **完整可运行的代码**

请开始创作，我期待看到高质量的成果！
```

---

## 提示词使用示例

将上述提示词复制给 AI，AI 将按照规范生成内容。你也可以针对特定章节定制：

### 针对第 X 章的定制提示

```
基于上述 LLaMa 教程编写规范，请创作第 [X] 章：[章节标题]。

特别强调：
1. 本章必须包含 [Y] 个 SVG 图表，类型包括：[列出类型]
2. 重点讲解 [核心概念]
3. 代码示例必须涵盖 [功能点]
4. 对比 [技术 A] 和 [技术 B]

请开始创作。
```

---

## 质量验证脚本

生成内容后，可使用以下检查脚本验证：

```python
import re
from pathlib import Path

def validate_chapter(markdown_file):
    """验证章节质量"""
    with open(markdown_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # 统计 SVG 数量
    svg_count = len(re.findall(r'<svg', content))

    # 统计 Emoji 数量
    emoji_pattern = re.compile("["
        u"\U0001F600-\U0001F64F"  # emoticons
        u"\U0001F300-\U0001F5FF"  # symbols & pictographs
        u"\U0001F680-\U0001F6FF"  # transport & map symbols
        "]+", flags=re.UNICODE)
    emoji_count = len(emoji_pattern.findall(content))

    # 统计代码块数量
    code_blocks = len(re.findall(r'```python', content))

    print(f"📊 章节质量报告")
    print(f"SVG 图表: {svg_count} 个 {'✓' if svg_count >= 15 else '✗ 不足 15 个'}")
    print(f"Emoji 数量: {emoji_count} 个 {'✓' if emoji_count <= 3 else '✗ 超过 3 个'}")
    print(f"代码示例: {code_blocks} 个")

    return svg_count >= 15 and emoji_count <= 3

# 使用示例
validate_chapter("chapters/chapter-01-background.md")
```

---

## 附录：常用 SVG 组件库

为加快创作速度，这里提供一些可复用的 SVG 组件：

### 组件 1：标题卡片
```xml
<svg viewBox="0 0 1000 150" xmlns="http://www.w3.org/2000/svg">
    <rect width="1000" height="150" fill="#0a0f1e" rx="16"/>
    <text x="500" y="80" text-anchor="middle" fill="#00e5ff" font-size="36" font-weight="700">
        [标题文字]
    </text>
</svg>
```

### 组件 2：对话气泡
```xml
<g>
    <rect x="100" y="50" width="300" height="80" rx="12"
          fill="rgba(100, 126, 234, 0.15)" stroke="#667eea" stroke-width="2"/>
    <text x="120" y="75" fill="#e2e8f0" font-size="13">[对话内容]</text>
</g>
```

### 组件 3：箭头标记
```xml
<defs>
    <marker id="arrowhead" markerWidth="10" markerHeight="10" refX="9" refY="5" orient="auto">
        <polygon points="0 0, 10 5, 0 10" fill="#00e5ff" />
    </marker>
</defs>
<line x1="100" y1="100" x2="300" y2="100" stroke="#00e5ff" stroke-width="2" marker-end="url(#arrowhead)"/>
```

---

## 总结

本提示词确保生成的 LLaMa 教程：
- **专业性**：少 emoji，多 SVG，配色统一
- **易读性**：故事引入，螺旋递进，图文并茂
- **实用性**：代码可运行，流程图清晰，避坑指南完善
- **完整性**：12 章体系，180+ SVG 图表，覆盖全部知识点

开始创作吧！
