# 阶段1：基础理解（0→1）

本篇建立“从输入到输出 token”的完整心智模型，拆解 LLM 推理的关键环节与术语，让你能读图、能画图、能口述数据流。

## 学习目标
- 清晰理解“prefill—decode”两阶段与复杂度差异。
- 搞懂 KV Cache、采样策略、张量/流水并行的基本概念。
- 能在纸上画出推理路径与典型瓶颈位置。

## 推理路径总览
输入文本 → 分词（tokenize）→ 词嵌入（embedding）→ 若干层 Transformer（注意力 + MLP）→ logits → 采样/解码策略 → 新 token → 循环。

- Prefill：一次性处理完整输入序列，复杂度近似 O(L^2·H)（L=序列长，H=隐藏维）。
- Decode：每次只新增一个 token，但仍需与历史 token 做注意力，若无缓存则是 O(t^2)。
- 瓶颈：注意力的矩阵乘（Q·K^T）与内存带宽；大词表的 logits 归一化与采样。

## 关键术语卡片
- KV Cache：保存历史 token 的 K/V，decode 阶段只与“新增 token”做注意力，复杂度从 O(t^2) 近似降为 O(t)。
- 采样策略：将 logits 转概率并挑选下一个 token 的规则。常见：greedy、temperature、top-k、top-p（又名 nucleus）。
- 并行方式：
  - 张量并行（Tensor Parallel）：按维度切分矩阵乘参与者。
  - 流水并行（Pipeline）：不同层/阶段分配到不同设备，分批流水推进。
  - 专家并行（MoE）：路由到少数“专家层”，减少激活开销。

## 采样策略入门
给定 logits 向量 z：
- 温度（temperature τ）：p ∝ softmax(z/τ)，τ>1 更均匀，更随机；τ<1 更陡峭，更确定。
- greedy：直接取概率最大的 token，快但多样性差。
- top-k：保留概率前 k 个，重新归一化后采样。
- top-p：从概率排序的前缀中选取最小的集合，使累积概率 ≥ p，然后在该集合中采样。

参考实现（简化版，NumPy）：
```
import numpy as np

def softmax(x):
    x = x - np.max(x)
    e = np.exp(x)
    return e / (e.sum() + 1e-9)

def sample_logits(logits, temperature=1.0, top_k=None, top_p=None, rng=None):
    rng = rng or np.random.default_rng(42)
    z = logits / max(1e-6, float(temperature))
    probs = softmax(z)
    idx = np.arange(len(probs))
    # top-k
    if top_k is not None:
        kth = np.argpartition(probs, -top_k)[-top_k:]
        mask = np.zeros_like(probs, dtype=bool)
        mask[kth] = True
        probs = np.where(mask, probs, 0.0)
        probs /= probs.sum() + 1e-9
    # top-p
    if top_p is not None:
        order = probs.argsort()[::-1]
        csum = np.cumsum(probs[order])
        keep = order[csum <= top_p]
        # 至少保留一个
        if keep.size == 0:
            keep = order[:1]
        mask = np.zeros_like(probs, dtype=bool)
        mask[keep] = True
        probs = np.where(mask, probs, 0.0)
        probs /= probs.sum() + 1e-9
    return int(rng.choice(idx, p=probs))
```

要点：top-k 与 top-p 可组合；先 top-k 再 top-p 更可控，但需小心边界导致分布塌缩（所有概率被置零）。

## KV Cache 直觉
- 没有缓存：第 t 步需要与 1..t 所有 token 做注意力，复杂度近似 O(t^2)。
- 有缓存：用前 t-1 步保存的 K/V，当前仅计算新 token 的 Q 与历史 K 做乘法，复杂度近似 O(t)。
- 代价：需要额外显存保存历史 K/V；长对话时会成为主要内存压力。

## 动手实操
- 在 `labs/sampling.py` 中实现上面的 `sample_logits`，固定随机种子，比较不同 τ、k、p 对输出序列的影响。
- 用纸笔画出“prefill—decode”的数据流图，并标出 KV Cache 使用位置。

## 思考题
- KV Cache 为什么能降低 decode 的复杂度？它带来哪些新问题（提示：显存、碎片、管理策略）。
- top-k 与 top-p 的差异、边界与组合方式？何时只用温度就够了？
- logits 的尺度变化会如何影响采样质量？

## 常见坑
- 温度过高/过低导致输出质量与多样性失衡；过低可能“卡住”重复。
- 未做数值稳定的 softmax 导致概率为 NaN/Inf。
- top-p 在小词表/极端分布下可能只保留 1 个 token，退化为 greedy。

## 性能提示
- 统一张量 dtype（fp16/bf16）可减少转换开销；但 CPU 环境下以 float32 更稳。
- 先优化 decode（长对话更常见），prefill 的收益多在大批量/长输入中体现。

## 对应 SVG（示例）
- `docs/assets/svg/sampling-pipeline.svg`
- `docs/assets/svg/kv-cache.svg`
