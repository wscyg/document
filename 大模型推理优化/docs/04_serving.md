# 阶段4：生产部署（可上线）

把实验能力转化为“可靠的在线服务”。本篇覆盖服务形态与并发模型、动态批/队列、流式输出、早停与观测告警，为可上线的最小形态给出清单与默认值建议。

## 学习目标
- 选择合适的并发模型（线程/协程/多进程/混合）。
- 设计请求队列、背压与动态批策略，控制 p95 延迟。
- 提供流式输出（SSE/WebSocket/分块响应）和可配置的早停策略。
- 埋点核心指标、阈值告警，定位性能退化。

## 服务形态与并发模型
- 线程：易用但在 Python 受 GIL 限制，更适合 I/O 密集（结合 C 扩展可释放 GIL）。
- 协程（asyncio）：高并发 I/O；配合计算线程池/进程池执行重算。
- 多进程：绕过 GIL，适合重计算；需注意进程间通信与显存共享。
- 混合：asyncio + 动态批（主进程）+ 推理工作进程池（多卡）。

推荐最小形态：FastAPI/Uvicorn（async）+ 动态批聚合器 + N 个推理工作进程。

## 动态批与排队策略（生产版）
关键参数：
- `max_batch_size`：上限避免单批过大。
- `max_wait_ms`：到达—>发射的门限，控制尾延迟。
- `timeout_ms`：请求最大等待时间，避免饥饿。
- `token_budget`：每拍发射的 token 数预算，限制过度占用。

排队建议：
- 分桶：按输入长度/剩余生成长度分桶，提高批内同质性，减少 Pad。
- 背压：当队列长度/等待时间超阈值，短暂拒绝/降级（如关闭复杂 warper）。

## 流式输出与早停
- 传输协议：
  - SSE：简单、浏览器友好；事件驱动文本增量。
  - WebSocket：双向、低延迟；适合交互强场景。
  - HTTP Chunked：服务端逐块写入，兼容性好。
- 早停条件：
  - 长度上限：达到 `max_new_tokens` 停止。
  - 正则/关键词：命中终止模式提前结束。
  - EOS 集：遇到任一结束 token 终止。

SSE 伪代码（增量 token）：
```
from fastapi import FastAPI
from fastapi.responses import StreamingResponse

app = FastAPI()

def sse(iter_lines):
    for t in iter_lines:
        yield f"data: {t}\n\n"

@app.get("/stream")
def stream(q: str):
    def gen():
        for token in infer_tokens(q):
            yield token
    return StreamingResponse(sse(gen()), media_type="text/event-stream")
```

## 观测与告警最小集
- QPS、并发数、请求队列长度、批大小分布。
- 生成时延统计：p50/p95/p99、首 token 延迟、tokens/s。
- 资源：GPU 利用率/显存、CPU 与内存、上下文切换。
- 异常：OOM 次数、超时/拒绝数、回退触发次数。

告警建议：
- p95 > 目标 × 阈值持续 N 分钟。
- 队列长度 > 上限（可能需要扩容或降级）。
- OOM 连续发生（触发自动重启/清理 KV）。

## 默认值（起步建议）
- `max_batch_size=8`、`max_wait_ms=20`、`timeout_ms=2000`。
- SSE 作为默认流式协议；回退到 chunked。
- 开启基本背压：当队列>100 或 p95>目标×2 时临时拒绝新请求。

## 测试与演练
- 用固定输入集压测：突发、均匀到达两类；对比开启/关闭动态批。
- 故障演练：模拟慢请求、外部依赖变慢、GPU 重置；验证降级路径与告警。

## 思考题
- 吞吐与 p95 延迟的平衡点如何寻找？给出度量并解释取舍。
- 单机多卡与多机部署下，批处理/调度策略如何演进？

## 常见坑
- 未设置背压导致请求无限堆积，系统雪崩。
- 串行化热路径（如 JSON 编解码）成为瓶颈；应避免大 JSON 或采用二进制协议。

## 性能提示
- 分桶与形状对齐大幅减少 Pad；优先提升 decode 热路径。
- 将日志/指标异步写出，避免阻塞请求线程/协程。

## 对应 SVG（示例）
- `docs/assets/svg/dynamic-batching.svg`
- `docs/assets/svg/throughput-latency.svg`
