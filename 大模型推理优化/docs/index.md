# 大模型推理优化教程（从0到专家）

> 目标：系统、全面、可实践。每章包含：理论讲解、动手实操、思考题、常见坑、性能提示，以及多幅 SVG 机制图与流程图。

## 导航
- 阶段0：前置准备 → `docs/00_prep.md`
- 阶段1：基础理解 → `docs/01_fundamentals.md`
- 阶段2：实践入门 → `docs/02_practice.md`
- 阶段3：进阶优化 → `docs/03_advanced.md`
- 阶段4：生产部署 → `docs/04_serving.md`
- 阶段5：专家与前沿 → `docs/05_expert.md`
- SVG 图集与模板 → `docs/svg_templates.md`

## 目录结构
- 文档：`docs/`
- 实验：`labs/`
- 基准：`benchmarks/`
- 脚本：`scripts/`
- 资产：`docs/assets/svg/`

## SVG 图集（示例预览）
- 注意力缩放点积：`docs/assets/svg/scaled-dot-product.svg`
- 注意力模块解剖：`docs/assets/svg/attention-block.svg`
- KV Cache：`docs/assets/svg/kv-cache.svg`
- 采样管线：`docs/assets/svg/sampling-pipeline.svg`
- 动态批处理：`docs/assets/svg/dynamic-batching.svg`
- 运算融合对比：`docs/assets/svg/fusion-vs-naive.svg`
- 量化谱系：`docs/assets/svg/quantization-spectrum.svg`
- 稀疏 vs 稠密：`docs/assets/svg/sparse-vs-dense.svg`
- 推测解码：`docs/assets/svg/speculative-decoding.svg`
- KV 分页：`docs/assets/svg/kv-paging.svg`
- 吞吐-延迟权衡：`docs/assets/svg/throughput-latency.svg`

## 最小可运行
- 运行基线推理并生成指标：`python labs/baseline_infer.py`
- 环境自检：`python scripts/env_check.py`（阶段0）

