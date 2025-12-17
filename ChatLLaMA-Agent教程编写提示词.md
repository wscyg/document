# ChatLLaMA-Agent 教程编写超级提示词

> **核心理念**：揭示 LLM Agent 从概念到落地的完整思考历程
> **目标**：让读者理解如何让 LLM 从"聊天机器人"进化为"自主智能体"
> **方法**：大量 SVG 可视化 Agent 的决策过程、工具调用链、思维链路

---

## 主提示词（Main Prompt）

```
你是一位精通 LLM Agent 系统设计的技术作家，深入理解 ReAct、Chain-of-Thought、Tool Use 等技术的演进历程。

任务：为 ChatLLaMA-Agent（基于 LLaMA 的智能体系统）创建一套**揭示 Agent 设计思维**的完整教程。

---

## 核心使命

不仅要教会读者"如何构建 Agent"，更要让他们理解：

- DeepMind 研究者是**如何想到 ReAct 范式**的？
- OpenAI Function Calling 背后的**设计权衡**是什么？
- LangChain Agent 为什么采用**这种架构**？
- ChatLLaMA-Agent 的**独特创新点**在哪里？

---

## 章节规划（10 章体系）

### 第 1 章：Agent 的诞生 - 从 Chatbot 到 Agent

**核心问题**：为什么 GPT-3.5 只能"聊天"，而 GPT-4 能"做事"？

**必需 SVG**（20+ 个）：
- [ ] **Chatbot vs Agent 对比图**：左右对比能力差异
- [ ] **Agent 发展时间线**：ELIZA → Siri → GPT-3 → ReAct → AutoGPT
- [ ] **问题场景对话图**：用户想让 LLM 查天气，但它只会"描述天气"
- [ ] **思考历程：如何赋予 LLM 行动能力**
  - 尝试 1：Fine-tune 学习 API 调用 ❌
  - 尝试 2：Few-shot prompting 教示例 ⚠️
  - 尝试 3：ReAct 思维-行动框架 ✓
- [ ] **Agent 核心组件架构图**：LLM + Memory + Tools + Planning
- [ ] **灵感来源图**：认知科学中的"工具使用"理论
- [ ] **简单 Agent 执行流程图**：输入 → 思考 → 调用工具 → 观察 → 输出

**思考历程展示**：
```markdown
### 问题发现（2022.05）

OpenAI 研究员在测试 GPT-3 时发现：

![GPT-3 局限性](agent-gpt3-limitation.svg)

<svg viewBox="0 0 1200 500">
    <!-- 左侧：用户期望 -->
    <g transform="translate(50, 100)">
        <text>用户：今天北京天气如何？顺便帮我订个外卖</text>
    </g>

    <!-- 中间：GPT-3 的回答 -->
    <g transform="translate(300, 200)">
        <rect fill="rgba(239, 68, 68, 0.2)"/>
        <text>GPT-3：很抱歉，我无法查询实时天气...</text>
        <text>我是一个语言模型，不能帮您订外卖...</text>
    </g>

    <!-- 右侧：理想的 Agent -->
    <g transform="translate(700, 200)">
        <rect fill="rgba(34, 197, 94, 0.2)"/>
        <text>Agent：[调用天气 API] 北京今天晴，20°C</text>
        <text>[调用外卖 API] 已为您下单...</text>
    </g>
</svg>

**核心洞察**：
> LLM 虽然"知道"世界知识，但缺少与世界"交互"的能力。
> 需要给它"手脚"（工具），让它能真正"做事"。

### 思考过程：三次尝试

![三次试错](agent-three-attempts.svg)

#### 尝试 1：Fine-tune 学习 API 调用（失败）

**方法**：
- 收集大量 <问题, API调用> 数据对
- Fine-tune GPT-3 学习映射关系

**问题**：
- 新 API 出现需要重新训练
- 泛化能力差，只能处理见过的 API
- 无法组合多个工具

#### 尝试 2：Few-shot Prompting（部分成功）

**方法**：
```
示例 1：
问题：今天天气如何？
思考：需要查询天气 API
行动：调用 get_weather(location="北京")
观察：晴，20°C
回答：北京今天晴天，温度 20 度

示例 2：
[...]

现在请回答：明天上海天气怎样？
```

**问题**：
- 依赖示例质量
- 复杂任务需要很多示例（超 token 限制）
- 缺少推理链，容易出错

#### 尝试 3：ReAct 框架（成功！）

**灵感来源**：
> 2022 年 10 月，普林斯顿大学研究者读到认知科学论文：
> "人类解决问题时，思考（Reasoning）和行动（Acting）是交替进行的"

![ReAct 灵感](react-inspiration.svg)

<svg viewBox="0 0 1000 600">
    <!-- 展示人类解决问题的过程 -->
    <!-- 思考 → 行动 → 观察 → 思考 → 行动 → ... -->
</svg>

**核心设计**：
1. Thought（思考）：LLM 推理当前应该做什么
2. Action（行动）：调用工具
3. Observation（观察）：获取工具返回结果
4. 循环直到问题解决

这就是 ReAct 的诞生！
```

---

### 第 2 章：ReAct 范式详解

**学习目标**：深入理解 Thought-Action-Observation 循环

**必需 SVG**（25+ 个）：
- [ ] **ReAct 循环流程图**（动态演示，带颜色编码）
- [ ] **Thought 生成过程可视化**：LLM 如何决策下一步
- [ ] **Action 调用链路图**：从 LLM 输出到工具执行
- [ ] **Observation 解析流程图**：如何将工具结果反馈给 LLM
- [ ] **完整案例执行轨迹**：订机票任务的 7 步 ReAct 过程
- [ ] **ReAct vs CoT 对比图**：纯思维链 vs 思维+行动链
- [ ] **错误处理机制图**：工具调用失败时的恢复策略
- [ ] **并行工具调用图**：如何同时查询多个 API
- [ ] **思维链可视化**：展示 LLM 的中间推理步骤
- [ ] **Prompt 模板设计图**：ReAct 提示词的结构解析

**代码可视化 SVG**：
- [ ] **ReActAgent 类结构图**
- [ ] **step() 函数执行流程**
- [ ] **parse_action() 解析逻辑图**
- [ ] **工具注册表数据结构图**

---

### 第 3 章：工具系统设计

**核心问题**：如何让 LLM "知道"有哪些工具可用？如何调用？

**必需 SVG**（22+ 个）：
- [ ] **Tool Schema 设计图**：name, description, parameters 结构
- [ ] **工具注册流程图**：从 Python 函数到 LLM 可调用
- [ ] **Function Calling 原理图**：OpenAI 的 JSON Schema 方法
- [ ] **工具描述生成流程**：如何把 Python 函数转为自然语言描述
- [ ] **参数验证流程图**：Pydantic 模型验证
- [ ] **工具分类体系图**：信息检索、操作执行、计算工具等
- [ ] **工具组合策略图**：如何链式调用多个工具
- [ ] **工具冲突解决图**：多个工具能完成同一任务时的选择策略

**思考历程**：
```markdown
### 灵感来源：OpenAPI 规范

![OpenAPI 启发](tool-openapi-inspiration.svg)

2023 年初，OpenAI 工程师在设计 Function Calling 时，
发现 OpenAPI 规范已经有成熟的函数描述格式：

```yaml
get_weather:
  description: "获取指定城市的天气信息"
  parameters:
    type: object
    properties:
      location:
        type: string
        description: "城市名称"
    required: ["location"]
```

**关键洞察**：
> 既然前端可以通过 OpenAPI 了解后端 API，
> 为什么 LLM 不能通过类似格式了解可用工具？

### 设计演进

![Tool Schema 演进](tool-schema-evolution.svg)

v1.0：纯文本描述 ❌
"天气工具：输入城市，返回温度"
→ 问题：LLM 不知道参数格式

v2.0：结构化 JSON ⚠️
{"name": "get_weather", "args": ["location"]}
→ 问题：缺少类型信息，容易传错参数

v3.0：JSON Schema ✓
完整的类型定义 + 描述 + 必填标记
→ LLM 能准确理解如何调用
```

---

### 第 4 章：Memory 系统

**核心问题**：如何让 Agent 记住历史对话和执行轨迹？

**必需 SVG**（20+ 个）：
- [ ] **Memory 类型分类图**：短期、长期、工作记忆
- [ ] **对话历史存储结构**：消息队列 vs 图数据库
- [ ] **上下文窗口管理图**：如何在 token 限制内保留关键信息
- [ ] **记忆检索流程图**：相关性搜索 + 重排序
- [ ] **记忆压缩策略图**：摘要、剪枝、嵌入
- [ ] **Vector DB 集成架构**：Chroma/Pinecone/Weaviate
- [ ] **Embedding 相似度计算图**：余弦距离可视化
- [ ] **记忆淘汰策略对比**：LRU vs LFU vs 重要性评分

---

### 第 5 章：Planning 规划能力

**核心问题**：如何让 Agent 制定多步计划？

**必需 SVG**（25+ 个）：
- [ ] **Planning 方法对比图**：ReAct vs Plan-and-Execute vs Tree-of-Thoughts
- [ ] **任务分解树状图**："订机票"分解为 6 个子任务
- [ ] **PDDL 规划语言可视化**：前置条件、动作、后置条件
- [ ] **动态重规划流程图**：计划失败时的调整策略
- [ ] **优先级队列可视化**：多任务调度
- [ ] **依赖关系图**：任务 A 必须在任务 B 之前
- [ ] **并行执行图**：哪些任务可以同时进行
- [ ] **Tree-of-Thoughts 搜索树**：BFS vs DFS 可视化

**思考历程**：
```markdown
### 问题发现：单步 ReAct 的局限

![ReAct 局限](react-limitation.svg)

用户任务："帮我规划一次北京 3 日游"

单步 ReAct 执行：
Step 1: [查询北京景点] → 故宫、长城...
Step 2: [查询故宫门票] → 60 元
Step 3: [查询长城门票] → 40 元
...
Step 20: 还在查询单个景点，没有形成完整规划 ❌

**问题**：缺少"先规划，再执行"的能力

### 灵感来源：STRIPS 规划算法

![STRIPS 启发](strips-inspiration.svg)

<svg>
    <!-- 展示经典 AI 规划算法 STRIPS 的工作流程 -->
    <!-- 初始状态 → 目标状态 → 生成动作序列 → 执行 -->
</svg>

1971 年斯坦福研究院的 STRIPS 算法启发了现代 LLM Planning：
- 定义初始状态
- 定义目标状态
- 搜索动作序列
- 验证是否达到目标

### 方案演进

![Planning 演进](planning-evolution.svg)

v1.0：让 LLM 一次性生成完整计划 ❌
→ 问题：计划太僵化，无法应对变化

v2.0：Plan-and-Execute（规划-执行分离）⚠️
→ 先生成计划，再逐步执行
→ 问题：执行中发现计划有误，需要整体重来

v3.0：Rolling Plan（滚动规划）✓
→ 只规划 2-3 步，执行后根据反馈调整
→ 平衡灵活性与方向性
```

---

### 第 6 章：ChatLLaMA-Agent 架构

**核心创新**：基于 LLaMA 的轻量级 Agent 实现

**必需 SVG**（30+ 个）：
- [ ] **ChatLLaMA-Agent 完整架构图**（分层设计）
  - 应用层：Agent Executor
  - 中间层：ReAct Engine, Memory Manager, Tool Registry
  - 基础层：LLaMA Model, Prompt Templates
- [ ] **与 LangChain Agent 对比图**
- [ ] **与 AutoGPT 对比图**
- [ ] **数据流图**：请求如何在各模块间流动
- [ ] **插件系统架构图**：如何扩展新工具
- [ ] **并发控制图**：多任务并行执行机制
- [ ] **错误传播链路图**：异常如何层层上报
- [ ] **配置系统结构图**：YAML 配置文件解析

**代码实现 SVG**：
- [ ] **ChatLLaMAAgent 类继承图**
- [ ] **主循环执行流程**（while not done: ...）
- [ ] **Prompt 构建流程**：如何拼接 system/user/assistant 消息
- [ ] **工具调用解析正则表达式图**
- [ ] **异步执行流程图**：asyncio 协程调度

---

### 第 7 章：Prompt Engineering for Agents

**核心问题**：如何设计让 Agent "理解任务"的提示词？

**必需 SVG**（23+ 个）：
- [ ] **Prompt 模板结构图**：System + Few-shot + Task
- [ ] **ReAct Prompt 解剖图**：每部分的作用
- [ ] **Few-shot 示例选择策略**：如何挑选最相关的示例
- [ ] **动态 Prompt 生成流程**：根据任务自适应调整
- [ ] **Prompt 长度优化图**：如何在 token 限制内塞更多信息
- [ ] **Chain-of-Thought 提示词设计**
- [ ] **Self-Consistency 投票机制图**：多次采样，选最优
- [ ] **Prompt 注入攻击防御图**：如何避免恶意输入

**思考历程**：
```markdown
### 问题：如何让 LLM "知道"自己是 Agent？

![Prompt 设计挑战](prompt-challenge.svg)

**糟糕的 Prompt** ❌：
"你是一个 AI 助手，可以使用工具。"

**问题**：
- 太模糊，LLM 不知道何时应该调用工具
- 没有示例，LLM 不知道工具调用格式

**改进的 Prompt** ⚠️：
"你是 AI 助手，有以下工具：
1. search(query): 搜索网络
2. calculator(expr): 计算表达式

当需要信息时调用 search，需要计算时调用 calculator。"

**问题**：
- 没有明确的调用格式
- 缺少思考-行动循环的引导

**优秀的 ReAct Prompt** ✓：
```
You run in a loop of Thought, Action, Observation.

Use Thought to describe your reasoning about the question.
Use Action to run one of these actions:
- search[query]
- calculator[expression]

Observation will be the result of running the action.

Example:
Question: What is the capital of France?
Thought: I need to search for the capital of France.
Action: search[capital of France]
Observation: Paris is the capital of France.
Thought: I now know the final answer.
Answer: Paris

Now answer this:
Question: What is 25 * 17?
```

**设计亮点**：
1. 明确循环结构（Thought-Action-Observation）
2. 提供具体示例
3. 定义清晰的结束条件（Answer:）
4. 规定工具调用格式（action[parameters]）
```

---

### 第 8 章：多模态 Agent

**核心问题**：如何让 Agent 处理图像、音频、视频？

**必需 SVG**（20+ 个）：
- [ ] **多模态输入处理流程图**
- [ ] **视觉工具集成架构**：OCR, 目标检测, 图像生成
- [ ] **音频工具链路图**：STT → LLM → TTS
- [ ] **模态融合策略图**：如何结合文本+图像理解
- [ ] **跨模态检索流程图**：CLIP Embedding
- [ ] **视频理解管道图**：帧采样 → 描述生成 → 摘要

---

### 第 9 章：Agent 评估与优化

**核心问题**：如何评价 Agent 的"智能程度"？

**必需 SVG**（25+ 个）：
- [ ] **Agent 评估指标体系图**：任务成功率、效率、成本
- [ ] **AgentBench 基准测试流程图**
- [ ] **轨迹回放可视化**：Agent 每一步的决策
- [ ] **错误分类图**：工具调用错误 vs 推理错误 vs 规划错误
- [ ] **A/B 测试对比图**：不同 Prompt 的效果
- [ ] **成本分析图**：Token 消耗 vs 工具调用费用
- [ ] **优化策略决策树**：何时缓存，何时重算
- [ ] **Prompt 迭代演进图**：v1 → v2 → v3 性能曲线

---

### 第 10 章：实战案例

**核心问题**：如何构建一个生产级 Agent 系统？

**必需 SVG**（28+ 个）：
- [ ] **案例 1：客服 Agent 架构图**
- [ ] **案例 2：数据分析 Agent 流程图**
- [ ] **案例 3：代码生成 Agent 执行图**
- [ ] **生产环境部署架构**：负载均衡、容错、监控
- [ ] **监控仪表盘设计**：实时展示 Agent 状态
- [ ] **日志系统架构图**：如何追踪 Agent 行为
- [ ] **安全防护图**：API 限流、输入验证、沙盒执行
- [ ] **成本优化策略图**：缓存、批处理、模型降级

**完整代码示例**（配流程图）：
```python
# 构建一个能订机票的 Agent

class FlightBookingAgent:
    """
    机票预订 Agent

    能力：
    1. 查询航班信息
    2. 比较价格
    3. 完成预订
    4. 发送确认邮件
    """

    def __init__(self):
        self.llm = LLaMA(model_path="llama-2-7b-chat")
        self.tools = [
            search_flights,
            book_flight,
            send_email
        ]
        self.memory = ConversationMemory()

    async def run(self, user_input: str):
        """
        执行用户任务

        流程图：
        [SVG: 完整的执行流程，包含每个 if-else 分支]
        """
        # [步骤 1] 理解用户意图
        intent = await self.parse_intent(user_input)

        # [步骤 2] 制定计划
        plan = await self.make_plan(intent)

        # [步骤 3] 执行计划（ReAct 循环）
        for step in plan:
            thought = await self.think(step)
            action = self.parse_action(thought)
            observation = await self.execute(action)

            # [步骤 4] 检查是否完成
            if self.is_done(observation):
                break

        # [步骤 5] 生成最终回答
        return self.generate_response()
```

[配套 SVG]：
- 类结构图
- run() 方法流程图
- ReAct 循环可视化
- 异常处理路径图

---

## 质量检查清单

每章必须包含：
- [ ] 至少 20 个 SVG（架构图、流程图、对比图、思考历程图）
- [ ] 展示技术发明的完整思考过程（问题→尝试→灵感→方案）
- [ ] 至少 1 个完整的失败案例（诚实记录试错）
- [ ] 所有代码配流程图（step-by-step 可视化）
- [ ] 追溯灵感来源（论文、算法、跨学科类比）
- [ ] 对比不同方案（表格 + SVG）
- [ ] 实战案例（可运行代码 + 执行轨迹 SVG）

---

## SVG 设计规范

### 配色方案（Agent 主题）

```css
/* Agent 特定配色 */
--agent-thought: #a855f7;   /* 紫色 - 思考阶段 */
--agent-action: #3b82f6;    /* 蓝色 - 行动阶段 */
--agent-observe: #22c55e;   /* 绿色 - 观察阶段 */
--tool-call: #f59e0b;       /* 橙色 - 工具调用 */
--error: #ef4444;           /* 红色 - 错误处理 */
--success: #10b981;         /* 翠绿 - 成功完成 */
```

### 标准图表尺寸

- 架构图：1200x800
- 流程图：1000x700
- 时间线：1400x400
- 对比图：1200x600
- 思维导图：1000x1000

---

## 开始创作

现在，请按照此提示词创作 **ChatLLaMA-Agent 完整教程**。

核心要求：
1. **每章 20-28 个 SVG**
2. **展示 Agent 设计的思考历程**（不是填鸭式灌输）
3. **完整的试错过程**（ReAct 是如何一步步发明的）
4. **可运行的代码示例**（配流程图）
5. **真实的灵感来源**（认知科学、经典 AI 算法）

让读者不仅学会构建 Agent，更理解**如何设计 Agent 系统**！🚀
```
