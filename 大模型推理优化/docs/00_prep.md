# 阶段0：前置准备（打基础）

本篇面向零基础入门者，目标是在一台普通电脑上完成从“环境可用—>基础数学—>最小验证”的完整闭环。读完后你将具备运行后续章节实验的能力，即使没有 GPU 也能用替代路径完成练习。

## 学习目标
- 建立“推理优化”全景的基本认识：数据流、算子、瓶颈在哪里。
- 完成环境搭建（CPU 必选，GPU 可选），学会自检与排错。
- 掌握数值稳定性的直觉（log-sum-exp、稳定 softmax）。
- 能运行“最小推理基线”，读懂 tokens/s 与延迟指标。

## 你将学会
- 安装并验证 Python 与 PyTorch（或 NumPy 退化路径）。
- 固定随机种子、采集软硬件信息，确保实验可复现。
- 用一段代码重现实数下溢/上溢问题，并用稳定版本修复。

## 前置知识（不要求精通）
- Python 基础：包管理（pip/conda）、虚拟环境（venv）、基本语法。
- 线性代数最小集：向量、矩阵乘法、范数与缩放。
- 概率与信息：log 概率、归一化、交叉熵的直观含义。

## 环境搭建（逐步）
1) 安装 Python 3.10+，并创建虚拟环境：
```
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
python -V
```
2) 安装依赖（CPU 路线）：
```
pip install --upgrade pip
pip install numpy
# 可选：若本机支持 PyTorch（CPU 版也可）
pip install torch --index-url https://download.pytorch.org/whl/cpu
```
3) 验证可用性：
```
python - << 'PY'
try:
    import torch
    print('torch ok, cuda:', torch.cuda.is_available())
except Exception as e:
    print('torch unavailable, fallback to numpy. reason:', e)
import numpy as np
print('numpy ok, version:', np.__version__)
PY
```

## 环境自检脚本与最小基线
- 自检：后续会提供 `scripts/env_check.py`，输出 Python/NumPy/PyTorch 版本、设备信息与随机种子固定状态。
- 基线：已提供 `labs/baseline_infer.py`，在 CPU/GPU 或 NumPy 上运行一个最小“伪解码器”，并输出：
  - tokens/s（吞吐）
  - 单 token 延迟分布的 p50/p95
  - 软硬件与配置快照

运行命令：
```
python labs/baseline_infer.py --batch-size 1 --context-length 64 --max-new-tokens 64 \
  --device auto --out benchmarks/baseline.json
```
验证输出包含 `tokens_per_s`、`latency_ms_p95` 字段，并且没有 NaN/Inf。

## 数值稳定性最小实验
理解“为什么 softmax 需要稳定处理”：
```
import numpy as np

def softmax_naive(x):
    ex = np.exp(x)
    return ex / ex.sum(axis=-1, keepdims=True)

def softmax_stable(x):
    x_max = np.max(x, axis=-1, keepdims=True)
    ex = np.exp(x - x_max)
    return ex / np.sum(ex, axis=-1, keepdims=True)

x = np.array([[1000.0, 1.0, 0.1]])
print('naive:', softmax_naive(x))      # 可能溢出为 inf 或 nan
print('stable:', softmax_stable(x))    # 数值稳定
```
要点：在指数前减去最大值等价于重新缩放，不改变相对概率，避免上溢。

## 可复现性与随机种子
- 在任何实验脚本开始处固定随机种子：
```
import random, os, numpy as np
SEED = int(os.getenv('SEED', 42))
random.seed(SEED)
np.random.seed(SEED)
try:
    import torch
    torch.manual_seed(SEED)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(SEED)
except Exception:
    pass
```
- 记录硬件/软件版本，保存到 JSON，便于日后复现。

## 验收标准
- 基线脚本在本机运行成功，生成 `benchmarks/baseline.json`，含 tokens/s 与 p95 延迟。
- 能说明为何稳定 softmax 需要“减最大值”。
- 能在 CPU-only 情况下完成所有示例（无 GPU 也能学完）。

## 思考题（带提示）
- 为什么需要验证集？什么是交叉熵？
  - 提示：避免过拟合；交叉熵等价于负对数似然。
- 多头注意力相比单头的主要收益是什么？
  - 提示：不同的子空间关注，表达更丰富。
- 若内存不够，如何用“分块”完成矩阵乘法？
  - 提示：把大矩阵切成子块，逐块计算与累加。

## 常见坑与排错
- CUDA/驱动不匹配：尝试 CPU 版运行，或重新安装对应 CUDA 版本的 PyTorch。
- 随机种子未固定：相同配置下指标抖动大，难以比较优化收益。
- 环境污染：混用系统 Python 与虚拟环境导致依赖错乱，务必启用 venv/conda。

## 性能提示
- 提前规划 batch 与序列长度（context_length、max_new_tokens），避免 OOM。
- 首次运行可能较慢（JIT/缓存未命中），比较时应忽略预热阶段。

## 对应 SVG（示例）
- `docs/assets/svg/scaled-dot-product.svg`
- `docs/assets/svg/attention-block.svg`
