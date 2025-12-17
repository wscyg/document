# Transformer 全面讲解（从零到推理优化）

本篇面向零基础读者，从“为什么需要 Transformer”讲起，逐步覆盖核心组件（词嵌入、位置编码、注意力、前馈层、残差与归一化）、训练与推理、复杂度与内存估算、工程实践与常见坑，最后给出动手微实验与参考资料。读完后，你应能：

- 用自己的话解释 Transformer 的工作原理并画出结构图；
- 说清楚自注意力中 Q/K/V 的含义与因果掩码的作用；
- 理解 RoPE/正余弦位置编码的直觉，对不同方案的取舍有判断；
- 掌握推理阶段的采样策略与 KV Cache 的收益与代价；
- 对复杂度/内存有数量级估算能力，并能指出主要瓶颈与优化方向。

## 1. 为什么是 Transformer

- RNN/CNN 的局限：RNN 序列依赖、难并行；CNN 感受野受限、需深层叠加。Transformer 通过自注意力在同一层即可建模远距离依赖，并天然并行。
- 自注意力思想：让每个位置与序列中所有位置“对话”，按相关性加权汇聚信息。

数据流（高层）：Tokenize → Embedding → 多层 [自注意力 + 前馈] → 线性投影到词表 → 采样/解码。

## 2. 关键组件逐一讲透

### 2.1 分词与嵌入（Tokenization & Embedding）
- 分词：BPE/WordPiece/Unigram 等将文本切分为子词/字节级 token。不同 tokenizer 影响词表大小、分词一致性与跨语言能力。
- 词嵌入：将离散 token 映射到连续向量（维度 d_model），与输出层（词表投影）常做权重共享以降低参数量。

### 2.2 位置编码（Positional Encoding）
- 绝对位置（正余弦/学习型）：为每个位置注入唯一的位置信息；正余弦具有“平移可泛化”的优点。
- RoPE（旋转位置编码）：通过对 Q/K 施加复数旋转（实现为二维旋转）使相对位置信息隐式编码，更适合长上下文外推。
- 选择建议：
  - 训练与推理上下文差距大时倾向 RoPE；
  - 对 CPU/移动端简化实现，正余弦更直接；
  - 统一 dtype，避免位置编码引入不必要的类型转换。

### 2.3 多头自注意力（Multi-Head Self-Attention）

形状与符号：
- 输入 X ∈ R^{B×L×d_model}（批 B、长度 L、隐藏维 d_model）。
- 线性映射得到 Q,K,V（通常将 d_model 拆分为 H 个头，每头维度 d_k=d_v=d_model/H）。

核心步骤（单头）：
1) 打分：S = Q · Kᵀ / √d_k（缩放点积，改善数值范围）。
2) 掩码：
   - 因果掩码（自回归）：禁止看到未来位置；
   - Padding 掩码：忽略无效 token。
3) 归一化：softmax(S) → 注意力权重 A。
4) 聚合：Y = A · V。
5) 多头拼接并线性映射回 d_model。

直觉：K/V 提供“被查询的信息与内容”；Q 表示“要找什么”。注意力让每个位置根据“相似度”从全序列取信息。

数值稳定性：softmax 前做减最大值；大维度时缩放有助避免梯度消失/爆炸。

### 2.4 前馈网络（FFN/MLP）
- 结构：两层线性层，中间常用 GELU/SiLU，隐藏维通常是 4×d_model；变体：SwiGLU/GEGLU（门控）更稳定。
- 作用：跨通道的非线性变换，增强表达能力。

### 2.5 残差与归一化（Residual & LayerNorm）
- Post-LN/Pre-LN：现代模型多用 Pre-LN（归一化放在子层前），训练更稳定、梯度更好传递。
- 残差连接：让梯度更容易流动，避免深层训练退化。

## 3. 训练：目标、优化与工程要点

- 训练目标：自回归语言建模（预测下一个 token）。teacher forcing：用真实历史作为输入预测下一步。
- 优化器与调度：AdamW + 余弦退火/线性 warmup；梯度裁剪防止爆炸；混合精度（fp16/bf16）提升吞吐。
- 正则化：Dropout、权重衰减、数据增强（多样化提示）。
- 大模型技巧：梯度累计扩大有效 batch；ZeRO 减少显存；检查点重计算（activation checkpointing）用算力换显存。

## 4. 推理：从 logits 到文本

- 解码策略：greedy、beam search、top-k、top-p（nucleus）、温度、重复惩罚、频率/存在惩罚。
- KV Cache：保存历史 K/V 以降低 decode 复杂度（近似 O(t)），代价是显存线性增长；长对话需分页/整理。
- 首 token 延迟 vs 稳态吞吐：prefill 决定首 token 延迟，decode 决定稳态吞吐。优化优先级常先 decode 再 prefill。

参考伪代码（稳定 softmax + 基本采样）：
```
import numpy as np

def softmax_stable(x, axis=-1):
    x = x - np.max(x, axis=axis, keepdims=True)
    ex = np.exp(x)
    return ex / (np.sum(ex, axis=axis, keepdims=True) + 1e-9)

def sample_next(logits, temperature=1.0, top_k=None, top_p=None, rng=None):
    rng = rng or np.random.default_rng(42)
    z = logits / max(1e-6, float(temperature))
    p = softmax_stable(z)
    # top-k
    if top_k is not None:
        k = min(top_k, p.size)
        idx = np.argpartition(p, -k)[-k:]
        m = np.zeros_like(p); m[idx] = p[idx]
        p = m / (m.sum() + 1e-9)
    # top-p
    if top_p is not None:
        order = p.argsort()[::-1]
        csum = np.cumsum(p[order])
        keep = order[csum <= top_p]
        if keep.size == 0: keep = order[:1]
        m = np.zeros_like(p); m[keep] = p[keep]
        p = m / (m.sum() + 1e-9)
    vocab = np.arange(p.size)
    return int(rng.choice(vocab, p=p))
```

## 5. 复杂度与内存估算（会算账）

- 注意力计算：单层 O(B·H·L²·d_k)；decode 阶段若用 KV Cache，则每步近似 O(B·H·L·d_k)。
- 权重内存：约为各线性层参数总和；以 d_model=4096、层数 32、头 32 粗算，模型权重数十亿量级。
- 激活内存：prefill 难点；可用张量并行、激活检查点、低精度（fp16/bf16）缓解。
- KV Cache 内存：B×H×L×(d_k+d_v)×dtype_size；以 bf16 2 字节计，增长线性明显。

## 6. 工程实践与优化路径

- 并行：张量并行、流水并行、专家并行（MoE）；多卡/多机需权衡通信与利用率。
- 低精度与量化：bf16/fp16 训练与推理；INT8/INT4 量化（权重量化、激活量化、校准方法）。
- 注意力优化：SDPA/FlashAttention；流式分块减少中间态落地；数值一致性回归。
- Serving：动态批与分桶、SSE/WebSocket 流式输出、背压与排队、观测与告警、降级路径。

## 7. 常见坑与排错

- Tokenizer 不一致：训练/推理端 tokenizer 版本不同会导致严重退化；务必固化版本与词表文件。
- 数值不稳：未做稳定 softmax/缩放；温度/惩罚参数极端导致 NaN/Inf。
- 编译/融合回退：动态图/shape 变化过多导致 torch.compile 回退；需固定形状或使用 bucketing。
- KV 爆内存：忽略 KV 管理策略导致 OOM；需分页、截断、回收策略。

## 8. 动手微实验（CPU/NumPy 友好）

1) 稳定 softmax：复现上溢/下溢与稳定版本的差异。
2) 最小注意力：实现单头缩放点积注意力（小尺寸），验证形状与概率和值域。
3) KV Cache 玩具：用最小数组缓存 K/V，比较“有/无缓存”在 decode 的时间差异（即使是 NumPy 也能看到趋势）。
4) 采样策略：生成短序列，比较不同温度/Top-k/Top-p 的输出差异。

## 9. 进一步阅读

- Attention Is All You Need（Vaswani et al., 2017）
- The Illustrated Transformer（Jay Alammar）
- FlashAttention: Fast and Memory-Efficient Exact Attention
- Scaling Laws for Neural Language Models
- Hugging Face Transformers 文档与课程

## 小结

Transformer 的核心是“基于相似度的全局信息汇聚”与“并行友好的网络结构”。掌握其结构与数值稳定性后，你就能理解推理阶段为何要做 KV Cache、为何需要不同的采样策略与并行手段。结合本教程其他章节中的工程化实践（动态批、融合、量化、分页等），可以将“理论—实现—部署—优化”贯通起来。

