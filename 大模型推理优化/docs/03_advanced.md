# 阶段3：进阶优化（掌握高效方法）

本篇面向“把工程做快做稳”。我们将覆盖运算融合、SDPA/FlashAttention 路径、量化（INT8/4-bit）与稀疏/剪枝模拟，强调“如何正确测量与验证无回退”。

## 学习目标
- 减少 kernel 数与中间张量落地，提升算子级效率。
- 理解注意力的内存/带宽瓶颈，知道何时启用 SDPA/FlashAttention。
- 掌握对称/非对称、逐张量/逐通道量化的核心取舍，并能做误差分析。
- 用掩码稀疏做可控模拟，建立“稀疏度—收益—精度”的直觉。

## 1) 运算融合（Operator Fusion）
动机：A→B→C 链式算子各自发起 kernel 与读写内存，若能合并到一个 kernel/函数中，可减少调度与带宽消耗。

示例：bias + GELU + dropout（伪代码）
```
import torch, torch.nn.functional as F

def naive(x, bias, p=0.1):
    y = x + bias
    y = F.gelu(y)
    y = F.dropout(y, p=p, training=True)
    return y

@torch.compile(mode="default")
def fused(x, bias, p=0.1):
    y = x + bias
    y = F.gelu(y)
    y = F.dropout(y, p=p, training=True)
    return y
```

测量要点：
- 先运行 3–5 次预热；固定形状与 dtype；收集平均耗时与 p95。
- 观察 kernel 次数（NVIDIA: Nsight/torch.autograd.profiler）与内存带宽。
- 注意 compile 回退：动态 shape 或控制流复杂可能失去收益。

常见坑：
- 过度融合导致 compile 时间过长；建议先锁定热点再试。
- 内存访问模式不佳（未对齐/未连续）抵消了融合收益。

## 2) SDPA/FlashAttention
Scaled Dot-Product Attention（SDPA）在 PyTorch 中可选择不同后端；FlashAttention 通过块化/流式减少中间态内存与读写。

对比建议：
- 输入：(B, H, L, D)，在 L∈{128,512,2048}、B∈{1,8} 下比较吞吐与显存。
- 有/无掩码、因果掩码两种；验证数值误差在容忍阈值内（如相对误差 <1e-3）。

启用/禁用（示意）：
```
with torch.backends.cuda.sdp_kernel(enable_flash=True, enable_math=False, enable_mem_efficient=True):
    y = F.scaled_dot_product_attention(q, k, v, attn_mask=None, is_causal=True)
```

注意：GPU 代际差异明显；小规模/CPU 环境下可能无收益或不可用，需提供“等价分块实现”作保底。

## 3) 量化（INT8/4-bit）入门与模拟
目标：降低权重/激活精度以减少带宽与算力；代价是数值误差，需要校准与评估。

核心概念：
- 映射：x_fp32 ≈ scale · (x_int − zero_point)
- 对称（zero_point=0） vs 非对称；逐张量 vs 逐通道（后者精度更好，开销略大）。
- 校准：从代表性数据估计 scale（如 min-max、MSE、KL）。

简化模拟（逐张量，对称，NumPy）：
```
import numpy as np

def quantize(x, bits=8):
    qmax = 2**(bits-1) - 1
    s = np.max(np.abs(x)) / qmax + 1e-12
    q = np.clip(np.round(x / s), -qmax-1, qmax).astype(np.int32)
    x_hat = q.astype(np.float32) * s
    return x_hat, s

def matmul_quant_sim(a, b, bits=8):
    a_q, sa = quantize(a, bits)
    b_q, sb = quantize(b, bits)
    # 这里仍用 FP32 做 matmul，只是数值等同于量化后反量化
    return (a_q @ b_q), sa*sb

def rel_mse(a, b):
    return ((a-b)**2).mean() / (a**2 + 1e-9).mean()
```

评估：对若干层的线性/注意力块进行“推理前向”模拟，记录延迟变化（粗略）与误差（rel_mse/top-1 一致率）。

## 4) 稀疏与剪枝
动机：许多权重/激活对最终输出贡献小；将其置零可省算力/带宽。非结构化稀疏对通用硬件不友好，结构化稀疏（如 N:M、block-sparse）更易加速。

最小 block-sparse 模拟：
```
def block_mask(shape, block=16, density=0.5, rng=None):
    import numpy as np
    rng = rng or np.random.default_rng(42)
    H, W = shape
    BH, BW = H//block, W//block
    keep = rng.random((BH, BW)) < density
    M = np.zeros((H, W), dtype=np.float32)
    for i in range(BH):
        for j in range(BW):
            if keep[i,j]:
                M[i*block:(i+1)*block, j*block:(j+1)*block] = 1.0
    return M
```

建议：
- 先做“掩码前后”正确性对比与误差评估，再考虑真实 kernel 支持。
- 与蒸馏结合：用稀疏学生网络模仿稠密教师，弥补精度损失。

## 测试与验证清单
- 正确性：融合前后输出接近（阈值设定）；SDPA/FlashAttention 关闭/启用结果一致性。
- 性能：记录 kernel 数、吞吐、p95 延迟；报告环境/配置。
- 量化：记录每层 scale；误差曲线（bits 从 8→4）。
- 稀疏：稀疏度—收益—误差三元关系曲线。

## 思考题
- 在不同序列长度与 batch 下，融合收益如何变化？为何有时“更慢”？
- 量化误差如何沿层传播？哪类层更敏感？
- 稀疏图的局部性如何影响缓存命中？

## 常见坑
- 过度融合导致编译时间过长或回退；动态 shape 破坏优化路径。
- 量化 scale 校准不充分导致溢出/饱和；逐层 scale 不匹配带来失真。
- 稀疏掩码与硬件不匹配，理论稀疏但实测不加速。

## 性能提示
- 先做可测的微型融合，逐步扩大范围；保留“关闭编译”的回退开关。
- 选择与目标硬件相容的稀疏模式；尽量块化提升内存连续性。

## 对应 SVG（示例）
- `docs/assets/svg/fusion-vs-naive.svg`
- `docs/assets/svg/quantization-spectrum.svg`
- `docs/assets/svg/sparse-vs-dense.svg`
