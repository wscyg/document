# 阶段2：实践入门（会用）

从本篇起进入“能用、会测、会比较”的实践阶段。我们将实现最小版 KV Cache、批处理/动态批、可插拔采样管线（logits warpers），并用可复现的方式量化收益与副作用。

## 学习目标
- 读懂并实现 prefill/decode 与 KV Cache 的最小闭环。
- 掌握“静态批”和“动态批”的基本调度与边界处理。
- 构建可插拔的 logits warper 管线，理解各组件的作用与组合坑点。
- 会测：设计输入分布、记录吞吐/延迟、写出对比表述。

## 1) KV Cache：原理与实现
没有缓存时，decode 第 t 步注意力需要与 1..t 历史 token 做乘法。KV Cache 将历史步的 K/V 存储起来，当前步仅计算新 token 的 Q，再与历史 K 做乘法，显著降低计算量，但增加显存占用。

最小实现（NumPy 伪代码，演示接口与数据流）：
```
import numpy as np

class KVCache:
    def __init__(self, max_len, n_heads, d_k):
        self.max_len = max_len
        self.n_heads = n_heads
        self.d_k = d_k
        self.K = np.zeros((max_len, n_heads, d_k), dtype=np.float32)
        self.V = np.zeros((max_len, n_heads, d_k), dtype=np.float32)
        self.t = 0

    def append(self, K_new, V_new):  # [1, H, D]
        self.K[self.t:self.t+1] = K_new
        self.V[self.t:self.t+1] = V_new
        self.t += 1

    def attend(self, Q):  # Q: [1, H, D]
        # 注意力：Q·K^T / sqrt(D)
        K_hist = self.K[:self.t]  # [t, H, D]
        scores = (Q[0] @ K_hist.transpose(0,2,1)) / np.sqrt(self.d_k)  # [H, t]
        # 因为是自回归，mask 已天然满足（只看历史）
        attn = softmax(scores, axis=-1)  # 自行实现稳定 softmax
        # 聚合：attn @ V
        out = attn @ self.V[:self.t]  # [H, D]
        return out
```

测量建议：
- 配置不同的上下文长度（context_length）和生成长度（max_new_tokens），记录“有缓存 vs 无缓存”的 decode 每步时间；比较 tokens/s 与 p95 延迟。
- 记录显存/内存占用随 t 的变化，估算“每 token 的 KV 占用”。

常见坑：
- Cache 未按批/头分组，导致访问不连续、缓存命中差；应采用 [B, H, T, D] 或 [T, B, H, D] 的一致布局。
- 长对话导致显存爆炸：需设计清理策略（截断、分段、分页，详见阶段5）。

## 2) 批处理与动态批
静态批：收集一批请求后一起前向，吞吐高但单请求等待时间增加。
动态批：设定“最大延迟门限”与“最大批次规模”，在门限内尽可能合并请求；超时立即发出，避免长尾。

最小调度示意：
```
import time, queue, threading

class DynamicBatcher:
    def __init__(self, max_batch=8, max_wait_ms=20):
        self.max_batch = max_batch
        self.max_wait_ms = max_wait_ms
        self.q = queue.Queue()

    def submit(self, item):
        fut = queue.Queue(maxsize=1)
        self.q.put((time.time(), item, fut))
        return fut

    def loop(self, runner):  # runner(batch) -> results
        while True:
            t0, item, fut = self.q.get()
            batch = [(t0, item, fut)]
            deadline = t0 + self.max_wait_ms/1000.0
            # 拉取更多直到到达批次上限或时间门限
            while len(batch) < self.max_batch and time.time() < deadline:
                try:
                    batch.append(self.q.get(timeout=deadline - time.time()))
                except queue.Empty:
                    break
            _, items, futs = zip(*batch)
            results = runner(list(items))
            for r, f in zip(results, futs):
                f.put(r)
```

测量建议：
- 生成不同到达过程（泊松流/突发），统计吞吐、p50/p95 延迟；绘制“批大小 vs 延迟/吞吐”的曲线。
- 边界：空队列、超时分割、多批次并发；确保不会饥饿（一直等不到凑满批）。

常见坑：
- 只追求吞吐导致尾延迟飙升；应设硬门限并在监控中关注 p95/p99。
- 不同长度请求混批时，Pad 过多拖慢；可采用“相似长度分组”或 bucket 化。

## 3) 可插拔 Logits Warpers（采样管线）
将温度、重复惩罚、频率/存在惩罚、top-k、top-p 等“logits 变换器”设计为可组合流水线：

接口示意：
```
class Warper:
    def __call__(self, logits):
        raise NotImplementedError

class Temperature(Warper):
    def __init__(self, tau): self.tau=tau
    def __call__(self, z): return z / max(1e-6, float(self.tau))

class TopK(Warper):
    def __init__(self, k): self.k=k
    def __call__(self, z):
        import numpy as np
        k = min(self.k, z.size)
        idx = np.argpartition(z, -k)[-k:]
        m = np.full_like(z, -1e9)
        m[idx] = z[idx]
        return m

class Pipeline:
    def __init__(self, warpers): self.warpers=warpers
    def __call__(self, logits):
        z = logits
        for w in self.warpers: z = w(z)
        return z
```

组合顺序建议：先温度/惩罚（影响分布形状），再 top-k/top-p（裁剪支持集）。错误组合可能导致全被裁零（需兜底：若总和为零，回退到 greedy）。

## 4) 测试与验证清单
- 维度一致：prefill/decode 输出形状正确；采样分布归一化（∑p≈1）。
- 可复现：固定随机种子后，多次运行得到相同序列。
- 数值稳定：logits 规模极端时仍无 NaN/Inf；top-k/p 边界处理正确。
- 指标采集：记录 tokens/s、p50/p95；配置与环境快照随结果保存。

## 思考题
- 队列超时阈值如何选择以兼顾体验与吞吐？试给出一个基于到达率与服务率的经验公式。
- KV Cache 的内存占用如何随层数、头数、隐藏维增长？有没有更省内存的布局？
- 在何种分布下，top-p 会比 top-k 更鲁棒？

## 常见坑
- 动态批策略不当导致尾延迟升高；未分桶导致 Pad 浪费。
- 忽略预热阶段导致对比不公；未固定 dtype 导致隐式转换开销。

## 性能提示
- 预热与固定形状可帮助编译器优化；将输入长度做成常量维度（或 bucketing）。
- 在 CPU-only 环境，优先减少 Python 循环层数，使用向量化。

## 对应 SVG（示例）
- `docs/assets/svg/dynamic-batching.svg`
- `docs/assets/svg/throughput-latency.svg`
