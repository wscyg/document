## ADDED Requirements

### Requirement: LLM 推理优化从零到专家教程
系统 SHALL 提供一套阶段式（0→5）的推理优化教程，涵盖理论讲解、动手实操、思考题与 SVG 视觉素材，并配套可运行的最小实验与基准工具。

#### Scenario: 教程结构就绪
- WHEN 打开 `docs/index.md`
- THEN 能看到阶段 0→5 的章节导航与每章占位文件

#### Scenario: 基线可运行
- WHEN 运行 `python labs/baseline_infer.py`
- THEN 退出码为 0，且生成 `benchmarks/baseline.json`（包含 tokens/s、p50/p95 延迟与环境信息）

#### Scenario: 动手实验最小集合
- WHEN 运行 `python labs/softmax_stability.py`、`python labs/attention_min.py` 与 `python labs/attention_prod.py`
- THEN 所有脚本均完成且无 NaN/Inf/断言失败，输出维度一致

#### Scenario: SVG 资产可用
- WHEN 检查 `docs/assets/svg/`
- THEN 至少存在 20 张主题相关 SVG，文件含 `<title>` 与 `<desc>` 元素

#### Scenario: 统一基准脚本
- WHEN 执行 `python benchmarks/run.py --help`
- THEN 显示可用场景参数；运行默认场景后生成结果文件并支持两次运行对比
