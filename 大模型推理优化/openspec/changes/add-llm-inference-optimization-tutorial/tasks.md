## 1. Implementation

- [ ] 1.1 变更目录初始化
  - 创建 `docs/`、`docs/assets/svg/`、`labs/`、`benchmarks/`、`scripts/` 目录
  - 验收：目录存在且可写；新增空的占位 README

- [ ] 1.2 教程结构骨架对齐参考格式与要求
  - 参照 `参考格式.html` 的代码讲解风格与注释层次；参照 `要求.html` 的阶段式学习路径
  - 产出 `docs/index.md`，列出阶段0→5目录与导航
  - 验收：`docs/index.md` 包含阶段导航与大纲（中文），链接占位文件存在

- [ ] 1.3 最小可运行基线脚本（推理基线）
  - 在 `labs/` 编写 `baseline_infer.py`：加载小模型或伪模型，跑一次前向并记录 tokens/s、p50/p95 延迟
  - 输出 `benchmarks/baseline.json`
  - 验收：可运行，无 NaN/Inf，生成 JSON 含硬件/环境与指标

## 2. Stage 0 前置准备（打基础）

- [ ] 2.1 环境自检与依赖校验脚本
  - `scripts/env_check.py`：Python/NumPy/PyTorch 可用性、GPU 可用性、随机种子固定
  - 验收：脚本输出版本/设备信息并返回码 0

- [ ] 2.2 数学与数值稳定性微实验
  - `labs/softmax_stability.py`：对比普通 softmax 与数值稳定版，覆盖极值溢出/下溢
  - 验收：图表或日志展示差异；包含单元断言无 NaN/Inf

- [ ] 2.3 注意力最小实现与断言
  - 仿照 `参考格式.html` 产出 `labs/attention_min.py` 与 `labs/attention_prod.py`
  - 验收：两者在小张量上输出形状一致；prod 版本加入输入校验、日志与可选 debug 信息

## 3. Stage 1 基础理解（0→1）

- [ ] 3.1 推理路径速览与术语卡片
  - `docs/01_fundamentals.md`：覆盖 KV Cache、采样策略、批处理、张量并行等核心概念
  - 验收：每个术语含“是什么/为什么/何时用/注意事项”四要素

- [ ] 3.2 思考题与自测清单（每节≥5题）
  - 在 `docs/01_fundamentals.md` 添加“思考与自测”区块
  - 验收：问题覆盖定义、对比、边界条件、故障排查

- [ ] 3.3 基线采样器实现
  - `labs/sampling.py`：实现 greedy、top-k、top-p、temperature；可复现（固定 seed）
  - 验收：单元断言分布性质正确；相同 seed 输出一致

## 4. Stage 2 实践入门（会用）

- [ ] 4.1 KV Cache 实作与收益测量
  - `labs/kvcache.py`：实现 prefill+decode 流程，对比有/无缓存延迟
  - 验收：在 `benchmarks/kvcache.json` 记录提升比与配置

- [ ] 4.2 批处理与动态批次
  - `labs/batching.py`：静态批与简单动态批调度（基于队列与最长序列优先）
  - 验收：同吞吐对比延迟曲线；边界：空队列、超时切分

- [ ] 4.3 可插拔 Logits Warpers
  - 设计 `SamplingPipeline`：可组合多个 warper（温度、重复惩罚、惩罚窗口）
  - 验收：管线顺序可配置；新增 warper 有最小示例与单测

## 5. Stage 3 进阶优化（掌握高效方法）

- [ ] 5.1 计算图与运算融合
  - `labs/fusion.py`：逐步合并操作，比较 kernel 数与时间；尝试 `torch.compile`/`nvFuser`（若可用）
  - 验收：记录 kernel 次数、时间、正确性对比

- [ ] 5.2 FlashAttention/Scaled-Dot-Product 优化路径
  - `docs/03_attention_optim.md`：理论与局限；若库可用，给启用/禁用对比
  - 验收：有“场景选择矩阵”；无库时提供等价内存分块实现示例

- [ ] 5.3 量化推理（INT8/4-bit 思路）
  - `docs/03_quant.md`：对称/非对称、逐张量/逐通道；误差传播与校准要点
  - `labs/quant_sim.py`：模拟量化与反量化影响（不依赖外部库）
  - 验收：在 `benchmarks/quant_sim.json` 记录准确度/延迟权衡

- [ ] 5.4 稀疏与剪枝（概念与模拟）
  - `docs/03_sparse.md`：结构化/非结构化稀疏的利弊；剪枝-蒸馏组合
  - `labs/sparse_sim.py`：掩码稀疏的矩阵乘模拟，观察速度/精度
  - 验收：生成稀疏度-收益曲线图

## 6. Stage 4 生产部署（可上线）

- [ ] 6.1 服务形态与并发模型
  - `docs/04_serving.md`：线程/协程/多进程对比；阻塞与背压；请求整形
  - 验收：给出推荐默认配置表与取舍说明

- [ ] 6.2 动态批处理与排队策略
  - `labs/scheduler.py`：实现简单的“最大延迟门限 + 令牌预算”调度器
  - 验收：仿真多请求轨迹，输出 p50/p95 延迟与吞吐

- [ ] 6.3 流式输出与早停
  - `labs/streaming.py`：按 token 流式产出；实现多种早停条件（长度、正则、EOS 集）
  - 验收：端到端最小服务脚本可运行，出现稳定流

- [ ] 6.4 观测与告警最小集
  - `labs/metrics.py`：埋点 QPS、请求队列长度、GPU 利用率、OOM 次数
  - 验收：本地文件/标准输出记录指标，支持阈值告警回调（打印）

## 7. Stage 5 专家与前沿（精通）

- [ ] 7.1 推测解码（Speculative Decoding）
  - `docs/05_speculative.md`：原理、收益模型、失败回退
  - `labs/speculative_sim.py`：用“草稿模型”分布模拟加速与拒绝率
  - 验收：报告加速比随拒绝率/草稿质量变化曲线

- [ ] 7.2 Paged/KV 管理策略思想实作
  - `docs/05_kv_paging.md`：分页/复用/碎片与整理策略
  - `labs/kv_paging_sim.py`：模拟 KV 页分配回收，测内存碎片率
  - 验收：给出不同策略的内存占用与碎片对比

- [ ] 7.3 多路复用与请求混洗
  - `labs/mux_sim.py`：多路复用/混洗策略对吞吐与公平性的影响
  - 验收：绘制延迟分布差异与 starvation 观察

## 8. SVG 可视化与素材

- [ ] 8.1 SVG 资产清单与命名
  - 在 `docs/assets/svg/` 产出≥20 张 SVG：`scaled-dot-product.svg`、`kv-cache.svg`、`sampling-pipeline.svg`、`dynamic-batching.svg`、`speculative-decoding.svg` 等
  - 验收：每张图含标题、图例、可读的中文标签与 `desc` 无障碍文本

- [ ] 8.2 流程类与数据流图模板
  - `docs/svg_templates.md`：复用网格/箭头/泳道模板，统一风格
  - 验收：新图可基于模板快速产出且一致

## 9. 基准与验证

- [ ] 9.1 基准驱动脚本与数据协议
  - `benchmarks/run.py`：统一 CLI（场景、批次、长度、并发）；结果写入 NDJSON/JSON
  - 验收：支持对比任意两次运行并输出提升百分比

- [ ] 9.2 正确性与稳定性测试
  - 单测：维度一致、数值稳定（阈值）、seed 可复现
  - 验收：`pytest -q` 通过（或等价最小测试脚本 0 退出）

- [ ] 9.3 文档内嵌可执行片段
  - 用 `scripts/run_snippets.py` 扫描 `docs/*.md` 的代码块并执行校验（可标记 `no-exec` 跳过）
  - 验收：所有可执行片段通过且输出与文档描述一致

## 10. 文档装帧与发布

- [ ] 10.1 静态站点最小版
  - 基于纯 HTML/CSS（无外部构建）在 `docs/site/` 生成入口页与导航（可由简易脚本拼装 Markdown→HTML）
  - 验收：本地打开 `docs/site/index.html` 可浏览所有章节与 SVG

- [ ] 10.2 参考样式对齐
  - 标注“理论讲解/动手实操/思考题/常见坑/性能提示”固定组件；在每章复用
  - 验收：随机抽查两章，组件完整且视觉一致

- [ ] 10.3 完整交付检查清单
  - 包含：目录完整性、脚本可运行、基准结果、SVG 清单、README 导航
  - 验收：通过检查清单的全项打勾

## 附：依赖与并行化建议

- 依赖顺序：2.x → 3.x → 4.x → 5.x → 6.x → 7.x（章节递进）；8.x/9.x/10.x 可与 4.x/5.x 并行
- 若无 GPU：保留所有“模拟/简化实现”路径，确保实验仍可运行；相关文档需标注“无 GPU 方案”

