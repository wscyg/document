# Day 02: CALM架构与电商系统基础
## 从规则到智能：对话系统的范式转变

---

## 📖 学习目标

1. 理解CALM架构的设计哲学和工作原理
2. 掌握Flow编程语言的语法和最佳实践
3. 学习Pattern匹配和意图识别的新方法
4. 构建电商客服系统的数据基础（SQLAlchemy ORM）

---

## 第一节：为什么需要CALM？NLU方案的局限性

### 🤔 问题引入：NLU方案的三大困境

**困境1：意图爆炸问题**

```
电商客服场景的意图数量：
├─ 物流相关: 查询物流、投诉物流、修改地址... (10+个意图)
├─ 订单相关: 查询订单、取消订单、修改订单... (15+个意图)
├─ 售后相关: 退货、换货、维修申请... (12+个意图)
├─ 商品相关: 查询商品、推荐商品... (8+个意图)
└─ 通用对话: 问候、闲聊、投诉... (10+个意图)

总计: 55+个意图

问题：
- 训练数据量：55 × 50条 = 2750条样本
- 意图混淆：相似意图难以区分
- 维护成本：新增意图需要重新训练
```

**困境2：多轮对话状态管理复杂**

传统NLU方案的多轮对话实现：

```python
# 传统Story方式（繁琐）
stories:
  - story: 查询物流完整流程
    steps:
      - intent: query_logistics
      - action: ask_order_id
      - intent: inform_order_id
        entities:
          - order_id
      - action: action_query_order
      - action: ask_confirm_query_logistics
      - intent: affirm
      - action: action_query_logistics
```

问题：
- 每个分支都需要写Story
- 用户跳转难以处理
- 测试覆盖率低

**困境3：无法利用大模型的语义理解能力**

```python
# NLU方案
用户: "我的包裹怎么还没送到？都过了三天了！"
系统: Intent=query_logistics (仅识别意图)

# CALM方案
用户: "我的包裹怎么还没送到？都过了三天了！"
系统:
  - 识别意图: query_logistics
  - 理解情绪: 焦急、不满
  - 提取信息: 已经等待三天
  - 调整策略: 使用安抚性话术 + 优先处理
```

---

### 💡 CALM架构：对话系统的新范式

#### 核心理念

**CALM = Conversational AI with Language Models**

三大创新：
1. **Command理解**：LLM理解用户意图，而非分类
2. **Flow编程**：声明式描述业务流程
3. **Pattern匹配**：灵活的意图识别

---

### 第二节：CALM架构完整解析

#### 📊 CALM vs NLU架构对比（SVG可视化）

```svg
<svg viewBox="0 0 1200 800" xmlns="http://www.w3.org/2000/svg">
  <!-- 背景 -->
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#0f172a;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#1e293b;stop-opacity:1" />
    </linearGradient>
  </defs>
  <rect width="1200" height="800" fill="url(#bg)"/>

  <!-- 标题 -->
  <text x="600" y="40" font-size="28" fill="#3b82f6" text-anchor="middle" font-weight="bold">
    CALM vs 传统NLU架构对比
  </text>

  <!-- 分隔线 -->
  <line x1="600" y1="70" x2="600" y2="750" stroke="#94a3b8" stroke-width="2" stroke-dasharray="10,5"/>

  <!-- 左侧：传统NLU -->
  <text x="300" y="100" font-size="22" fill="#ef4444" text-anchor="middle" font-weight="bold">
    传统NLU方案
  </text>

  <!-- NLU流程 -->
  <g id="nlu-flow">
    <!-- 用户输入 -->
    <rect x="150" y="130" width="300" height="60" rx="8" fill="#1e3a8a" stroke="#3b82f6" stroke-width="2"/>
    <text x="300" y="165" font-size="14" fill="#e2e8f0" text-anchor="middle">
      用户："我的订单到哪了？"
    </text>

    <!-- 箭头 -->
    <defs>
      <marker id="arrow1" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto">
        <polygon points="0 0, 10 5, 0 10" fill="#8b5cf6"/>
      </marker>
    </defs>
    <path d="M 300 190 L 300 230" stroke="#8b5cf6" stroke-width="2" marker-end="url(#arrow1)"/>

    <!-- Intent分类 -->
    <rect x="150" y="230" width="300" height="80" rx="8" fill="#4c1d95" stroke="#8b5cf6" stroke-width="2"/>
    <text x="300" y="260" font-size="16" fill="#c084fc" text-anchor="middle" font-weight="bold">
      Intent Classification
    </text>
    <text x="300" y="285" font-size="13" fill="#e2e8f0" text-anchor="middle">
      BERT → Softmax
    </text>
    <text x="300" y="305" font-size="12" fill="#94a3b8" text-anchor="middle">
      意图: query_logistics (0.92)
    </text>

    <path d="M 300 310 L 300 350" stroke="#8b5cf6" stroke-width="2" marker-end="url(#arrow1)"/>

    <!-- Story匹配 -->
    <rect x="150" y="350" width="300" height="80" rx="8" fill="#134e4a" stroke="#14b8a6" stroke-width="2"/>
    <text x="300" y="380" font-size="16" fill="#5eead4" text-anchor="middle" font-weight="bold">
      Story Matching
    </text>
    <text x="300" y="405" font-size="12" fill="#e2e8f0" text-anchor="middle">
      查找预定义的对话故事
    </text>

    <path d="M 300 430 L 300 470" stroke="#8b5cf6" stroke-width="2" marker-end="url(#arrow1)"/>

    <!-- Action执行 -->
    <rect x="150" y="470" width="300" height="60" rx="8" fill="#7c2d12" stroke="#fb923c" stroke-width="2"/>
    <text x="300" y="505" font-size="14" fill="#fdba74" text-anchor="middle" font-weight="bold">
      执行Action: ask_order_id
    </text>

    <path d="M 300 530 L 300 570" stroke="#8b5cf6" stroke-width="2" marker-end="url(#arrow1)"/>

    <!-- 系统回复 -->
    <rect x="150" y="570" width="300" height="60" rx="8" fill="#1e3a8a" stroke="#3b82f6" stroke-width="2"/>
    <text x="300" y="605" font-size="14" fill="#e2e8f0" text-anchor="middle">
      系统："请提供您的订单号"
    </text>

    <!-- 问题标注 -->
    <rect x="50" y="650" width="150" height="80" rx="6" fill="#7f1d1d" stroke="#ef4444" stroke-width="2"/>
    <text x="125" y="675" font-size="13" fill="#ef4444" text-anchor="middle" font-weight="bold">
      ❌ 局限性
    </text>
    <text x="60" y="695" font-size="10" fill="#fca5a5" text-anchor="start">
      • 意图爆炸
    </text>
    <text x="60" y="710" font-size="10" fill="#fca5a5" text-anchor="start">
      • Story繁琐
    </text>
    <text x="60" y="725" font-size="10" fill="#fca5a5" text-anchor="start">
      • 难以维护
    </text>
  </g>

  <!-- 右侧：CALM -->
  <text x="900" y="100" font-size="22" fill="#22c55e" text-anchor="middle" font-weight="bold">
    CALM方案
  </text>

  <!-- CALM流程 -->
  <g id="calm-flow">
    <!-- 用户输入 -->
    <rect x="750" y="130" width="300" height="60" rx="8" fill="#1e3a8a" stroke="#3b82f6" stroke-width="2"/>
    <text x="900" y="165" font-size="14" fill="#e2e8f0" text-anchor="middle">
      用户："我的订单到哪了？"
    </text>

    <path d="M 900 190 L 900 230" stroke="#8b5cf6" stroke-width="2" marker-end="url(#arrow1)"/>

    <!-- LLM理解 -->
    <rect x="750" y="230" width="300" height="100" rx="8" fill="#4c1d95" stroke="#8b5cf6" stroke-width="2"/>
    <text x="900" y="260" font-size="16" fill="#c084fc" text-anchor="middle" font-weight="bold">
      LLM Command理解
    </text>
    <text x="900" y="285" font-size="13" fill="#22c55e" text-anchor="middle">
      ✓ 意图: 查询物流
    </text>
    <text x="900" y="305" font-size="13" fill="#22c55e" text-anchor="middle">
      ✓ 语义: 用户想知道订单位置
    </text>
    <text x="900" y="325" font-size="13" fill="#22c55e" text-anchor="middle">
      ✓ 上下文: 首次查询
    </text>

    <path d="M 900 330 L 900 370" stroke="#8b5cf6" stroke-width="2" marker-end="url(#arrow1)"/>

    <!-- Pattern匹配 -->
    <rect x="750" y="370" width="300" height="80" rx="8" fill="#134e4a" stroke="#14b8a6" stroke-width="2"/>
    <text x="900" y="400" font-size="16" fill="#5eead4" text-anchor="middle" font-weight="bold">
      Pattern Matching
    </text>
    <text x="900" y="425" font-size="12" fill="#e2e8f0" text-anchor="middle">
      匹配: search_logistics
    </text>
    <text x="900" y="443" font-size="11" fill="#94a3b8" text-anchor="middle">
      触发Flow: logistics_query_flow
    </text>

    <path d="M 900 450 L 900 490" stroke="#8b5cf6" stroke-width="2" marker-end="url(#arrow1)"/>

    <!-- Flow执行 -->
    <rect x="750" y="490" width="300" height="80" rx="8" fill="#7c2d12" stroke="#fb923c" stroke-width="2"/>
    <text x="900" y="520" font-size="16" fill="#fdba74" text-anchor="middle" font-weight="bold">
      Flow Execution
    </text>
    <text x="900" y="545" font-size="12" fill="#e2e8f0" text-anchor="middle">
      执行: collect(order_id)
    </text>
    <text x="900" y="563" font-size="11" fill="#94a3b8" text-anchor="middle">
      自动处理收集逻辑
    </text>

    <path d="M 900 570 L 900 610" stroke="#8b5cf6" stroke-width="2" marker-end="url(#arrow1)"/>

    <!-- 系统回复 -->
    <rect x="750" y="610" width="300" height="60" rx="8" fill="#1e3a8a" stroke="#3b82f6" stroke-width="2"/>
    <text x="900" y="645" font-size="14" fill="#e2e8f0" text-anchor="middle">
      系统："请提供您的订单号"
    </text>

    <!-- 优势标注 -->
    <rect x="1000" y="650" width="150" height="80" rx="6" fill="#14532d" stroke="#22c55e" stroke-width="2"/>
    <text x="1075" y="675" font-size="13" fill="#22c55e" text-anchor="middle" font-weight="bold">
      ✓ 优势
    </text>
    <text x="1010" y="695" font-size="10" fill="#86efac" text-anchor="start">
      • 语义理解
    </text>
    <text x="1010" y="710" font-size="10" fill="#86efac" text-anchor="start">
      • Flow简洁
    </text>
    <text x="1010" y="725" font-size="10" fill="#86efac" text-anchor="start">
      • 易于扩展
    </text>
  </g>
</svg>
```

---

### 第三节：Flow编程语言详解

#### 🎯 Flow的核心概念

Flow是CALM架构的核心，它是一种**声明式编程语言**，用于描述对话的业务流程。

**设计哲学**：
- 业务人员可读可写
- 自动处理状态管理
- 支持条件分支和循环

#### 📝 Flow语法详解

**1. 基础Flow结构**

```yaml
flows:
  search_logistics:  # Flow名称
    description: 查询物流信息的完整流程

    steps:
      # Step 1: 收集订单号
      - collect: order_id
        description: "收集用户的订单号"

      # Step 2: 查询订单
      - action: action_query_order

      # Step 3: 确认是否查询物流
      - collect: confirm_query_logistics
        next:
          - if: slots.confirm_query_logistics == true
            then:
              - action: action_query_logistics
          - else:
              - action: utter_goodbye
```

**可视化Flow执行流程**：

```svg
<svg viewBox="0 0 800 900" xmlns="http://www.w3.org/2000/svg">
  <rect width="800" height="900" fill="#0f172a"/>

  <text x="400" y="40" font-size="24" fill="#3b82f6" text-anchor="middle" font-weight="bold">
    Flow执行流程可视化
  </text>

  <!-- 开始节点 -->
  <circle cx="400" cy="100" r="30" fill="#22c55e" stroke="#86efac" stroke-width="2"/>
  <text x="400" y="108" font-size="14" fill="#0f172a" text-anchor="middle" font-weight="bold">
    START
  </text>

  <defs>
    <marker id="arrow2" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto">
      <polygon points="0 0, 10 5, 0 10" fill="#8b5cf6"/>
    </marker>
  </defs>

  <path d="M 400 130 L 400 180" stroke="#8b5cf6" stroke-width="3" marker-end="url(#arrow2)"/>

  <!-- Step 1: collect order_id -->
  <rect x="250" y="180" width="300" height="80" rx="10" fill="#1e3a8a" stroke="#3b82f6" stroke-width="2"/>
  <text x="400" y="210" font-size="16" fill="#60a5fa" text-anchor="middle" font-weight="bold">
    Step 1: collect(order_id)
  </text>
  <text x="400" y="235" font-size="13" fill="#e2e8f0" text-anchor="middle">
    系统："请提供您的订单号"
  </text>
  <text x="400" y="253" font-size="11" fill="#94a3b8" text-anchor="middle">
    等待用户输入...
  </text>

  <path d="M 400 260 L 400 310" stroke="#8b5cf6" stroke-width="3" marker-end="url(#arrow2)"/>

  <!-- 用户输入 -->
  <rect x="250" y="310" width="300" height="50" rx="8" fill="#134e4a" stroke="#14b8a6" stroke-width="2"/>
  <text x="400" y="340" font-size="14" fill="#5eead4" text-anchor="middle">
    用户："123456"
  </text>

  <path d="M 400 360 L 400 410" stroke="#8b5cf6" stroke-width="3" marker-end="url(#arrow2)"/>

  <!-- Step 2: action_query_order -->
  <rect x="250" y="410" width="300" height="80" rx="10" fill="#4c1d95" stroke="#8b5cf6" stroke-width="2"/>
  <text x="400" y="440" font-size="16" fill="#c084fc" text-anchor="middle" font-weight="bold">
    Step 2: action_query_order
  </text>
  <text x="400" y="465" font-size="13" fill="#e2e8f0" text-anchor="middle">
    查询订单：123456
  </text>
  <text x="400" y="483" font-size="11" fill="#94a3b8" text-anchor="middle">
    找到订单信息
  </text>

  <path d="M 400 490 L 400 540" stroke="#8b5cf6" stroke-width="3" marker-end="url(#arrow2)"/>

  <!-- Step 3: collect confirm -->
  <rect x="250" y="540" width="300" height="80" rx="10" fill="#1e3a8a" stroke="#3b82f6" stroke-width="2"/>
  <text x="400" y="570" font-size="16" fill="#60a5fa" text-anchor="middle" font-weight="bold">
    Step 3: collect(confirm)
  </text>
  <text x="400" y="595" font-size="13" fill="#e2e8f0" text-anchor="middle">
    系统："是否查询物流？"
  </text>
  <text x="400" y="613" font-size="11" fill="#94a3b8" text-anchor="middle">
    等待确认...
  </text>

  <path d="M 400 620 L 400 670" stroke="#8b5cf6" stroke-width="3" marker-end="url(#arrow2)"/>

  <!-- 条件分支 -->
  <polygon points="400,670 500,720 400,770 300,720" fill="#7c2d12" stroke="#fb923c" stroke-width="2"/>
  <text x="400" y="728" font-size="14" fill="#fdba74" text-anchor="middle" font-weight="bold">
    confirm == true?
  </text>

  <!-- 是分支 -->
  <path d="M 500 720 L 620 720" stroke="#22c55e" stroke-width="3" marker-end="url(#arrow2)"/>
  <text x="560" y="710" font-size="12" fill="#22c55e" font-weight="bold">YES</text>

  <rect x="620" y="690" width="150" height="60" rx="8" fill="#134e4a" stroke="#22c55e" stroke-width="2"/>
  <text x="695" y="715" font-size="13" fill="#5eead4" text-anchor="middle">
    action_query
  </text>
  <text x="695" y="735" font-size="13" fill="#5eead4" text-anchor="middle">
    _logistics
  </text>

  <!-- 否分支 -->
  <path d="M 300 720 L 180 720" stroke="#ef4444" stroke-width="3" marker-end="url(#arrow2)"/>
  <text x="240" y="710" font-size="12" fill="#ef4444" font-weight="bold">NO</text>

  <rect x="30" y="690" width="150" height="60" rx="8" fill="#7f1d1d" stroke="#ef4444" stroke-width="2"/>
  <text x="105" y="715" font-size="13" fill="#fca5a5" text-anchor="middle">
    utter_goodbye
  </text>
  <text x="105" y="735" font-size="13" fill="#fca5a5" text-anchor="middle">
    结束对话
  </text>

  <!-- 汇聚到结束 -->
  <path d="M 695 750 L 695 820 L 400 820" stroke="#8b5cf6" stroke-width="2" marker-end="url(#arrow2)"/>
  <path d="M 105 750 L 105 820 L 400 820" stroke="#8b5cf6" stroke-width="2" marker-end="url(#arrow2)"/>

  <!-- 结束节点 -->
  <circle cx="400" cy="850" r="30" fill="#ef4444" stroke="#fca5a5" stroke-width="2"/>
  <text x="400" y="858" font-size="14" fill="#0f172a" text-anchor="middle" font-weight="bold">
    END
  </text>
</svg>
```

**2. Flow的高级特性**

**A. 条件分支**

```yaml
flows:
  order_management:
    steps:
      - collect: order_status

      - if: slots.order_status == "已发货"
        then:
          - action: action_query_logistics
      - elif: slots.order_status == "待付款"
        then:
          - action: action_remind_payment
      - else:
          - action: action_query_order_detail
```

**B. 循环处理**

```yaml
flows:
  batch_query:
    steps:
      - collect: order_ids  # 收集多个订单号

      - loop:
          over: slots.order_ids
          as: order_id
          do:
            - action: action_query_single_order
              with:
                order_id: ${order_id}
```

**C. 子Flow调用**

```yaml
flows:
  main_flow:
    steps:
      - action: greet_user

      - link: logistics_flow  # 调用子Flow

      - action: say_goodbye

  logistics_flow:
    steps:
      - collect: order_id
      - action: action_query_logistics
```

---

### 第四节：Pattern匹配系统

#### 🎯 Pattern的作用

Pattern替代了传统的Intent，它使用**自然语言描述**而非分类标签。

**传统Intent vs Pattern**：

```yaml
# 传统Intent方式
intents:
  - query_logistics

nlu:
  - intent: query_logistics
    examples: |
      - 我的订单到哪了
      - 查询物流
      - 包裹到哪里了
      # 需要50+条样本

# CALM Pattern方式
patterns:
  search_logistics:
    description: "用户想要查询订单的物流信息"
    # LLM自动理解，无需大量样本！
```

#### 📊 Pattern工作原理（SVG可视化）

```svg
<svg viewBox="0 0 900 600" xmlns="http://www.w3.org/2000/svg">
  <rect width="900" height="600" fill="#0f172a"/>

  <text x="450" y="35" font-size="22" fill="#3b82f6" text-anchor="middle" font-weight="bold">
    Pattern匹配工作流程
  </text>

  <!-- 用户输入 -->
  <rect x="50" y="70" width="250" height="70" rx="8" fill="#1e3a8a" stroke="#3b82f6" stroke-width="2"/>
  <text x="175" y="100" font-size="15" fill="#e2e8f0" text-anchor="middle">
    用户输入：
  </text>
  <text x="175" y="125" font-size="13" fill="#94a3b8" text-anchor="middle">
    "我的包裹怎么还没到？"
  </text>

  <defs>
    <marker id="arrow3" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto">
      <polygon points="0 0, 10 5, 0 10" fill="#8b5cf6"/>
    </marker>
  </defs>

  <path d="M 300 105 L 380 105" stroke="#8b5cf6" stroke-width="2" marker-end="url(#arrow3)"/>

  <!-- LLM处理 -->
  <rect x="380" y="70" width="200" height="70" rx="8" fill="#4c1d95" stroke="#8b5cf6" stroke-width="2"/>
  <text x="480" y="100" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="bold">
    LLM理解
  </text>
  <text x="480" y="125" font-size="12" fill="#e2e8f0" text-anchor="middle">
    提取语义特征
  </text>

  <path d="M 480 140 L 480 200" stroke="#8b5cf6" stroke-width="2" marker-end="url(#arrow3)"/>

  <!-- Pattern库 -->
  <rect x="250" y="200" width="460" height="320" rx="10" fill="#1e293b" stroke="#14b8a6" stroke-width="2"/>
  <text x="480" y="230" font-size="18" fill="#14b8a6" text-anchor="middle" font-weight="bold">
    Pattern库匹配
  </text>

  <!-- Pattern 1 -->
  <g id="pattern1">
    <rect x="270" y="250" width="200" height="80" rx="6" fill="#134e4a" stroke="#5eead4" stroke-width="1.5"/>
    <text x="370" y="275" font-size="14" fill="#5eead4" text-anchor="middle" font-weight="bold">
      search_logistics
    </text>
    <text x="280" y="295" font-size="11" fill="#94a3b8" text-anchor="start">
      描述: 用户想查询
    </text>
    <text x="280" y="310" font-size="11" fill="#94a3b8" text-anchor="start">
      订单的物流信息
    </text>
    <text x="370" y="325" font-size="13" fill="#22c55e" text-anchor="middle" font-weight="bold">
      匹配度: 0.95 ✓
    </text>
  </g>

  <!-- Pattern 2 -->
  <g id="pattern2">
    <rect x="490" y="250" width="200" height="80" rx="6" fill="#1e3a8a" stroke="#3b82f6" stroke-width="1.5"/>
    <text x="590" y="275" font-size="14" fill="#60a5fa" text-anchor="middle" font-weight="bold">
      complaint_logistics
    </text>
    <text x="500" y="295" font-size="11" fill="#94a3b8" text-anchor="start">
      描述: 用户对物流
    </text>
    <text x="500" y="310" font-size="11" fill="#94a3b8" text-anchor="start">
      速度不满，投诉
    </text>
    <text x="590" y="325" font-size="13" fill="#94a3b8" text-anchor="middle">
      匹配度: 0.78
    </text>
  </g>

  <!-- Pattern 3 -->
  <g id="pattern3">
    <rect x="270" y="350" width="200" height="80" rx="6" fill="#1e3a8a" stroke="#3b82f6" stroke-width="1.5"/>
    <text x="370" y="375" font-size="14" fill="#60a5fa" text-anchor="middle" font-weight="bold">
      modify_address
    </text>
    <text x="280" y="395" font-size="11" fill="#94a3b8" text-anchor="start">
      描述: 用户想修改
    </text>
    <text x="280" y="410" font-size="11" fill="#94a3b8" text-anchor="start">
      收货地址
    </text>
    <text x="370" y="425" font-size="13" fill="#94a3b8" text-anchor="middle">
      匹配度: 0.15
    </text>
  </g>

  <!-- Pattern 4 -->
  <g id="pattern4">
    <rect x="490" y="350" width="200" height="80" rx="6" fill="#1e3a8a" stroke="#3b82f6" stroke-width="1.5"/>
    <text x="590" y="375" font-size="14" fill="#60a5fa" text-anchor="middle" font-weight="bold">
      cancel_order
    </text>
    <text x="500" y="395" font-size="11" fill="#94a3b8" text-anchor="start">
      描述: 用户想取消
    </text>
    <text x="500" y="410" font-size="11" fill="#94a3b8" text-anchor="start">
      已下的订单
    </text>
    <text x="590" y="425" font-size="13" fill="#94a3b8" text-anchor="middle">
      匹配度: 0.08
    </text>
  </g>

  <!-- Pattern 5 -->
  <g id="pattern5">
    <rect x="270" y="450" width="200" height="60" rx="6" fill="#1e3a8a" stroke="#3b82f6" stroke-width="1.5"/>
    <text x="370" y="475" font-size="14" fill="#60a5fa" text-anchor="middle" font-weight="bold">
      refund_request
    </text>
    <text x="370" y="498" font-size="13" fill="#94a3b8" text-anchor="middle">
      匹配度: 0.12
    </text>
  </g>

  <!-- Pattern 6 -->
  <g id="pattern6">
    <rect x="490" y="450" width="200" height="60" rx="6" fill="#1e3a8a" stroke="#3b82f6" stroke-width="1.5"/>
    <text x="590" y="475" font-size="14" fill="#60a5fa" text-anchor="middle" font-weight="bold">
      product_inquiry
    </text>
    <text x="590" y="498" font-size="13" fill="#94a3b8" text-anchor="middle">
      匹配度: 0.05
    </text>
  </g>

  <!-- 箭头指向最佳匹配 -->
  <path d="M 370 330 L 370 560" stroke="#22c55e" stroke-width="3" marker-end="url(#arrow3)"/>

  <!-- 触发Flow -->
  <rect x="250" y="560" width="460" height="30" rx="6" fill="#22c55e" stroke="#86efac" stroke-width="2"/>
  <text x="480" y="580" font-size="14" fill="#0f172a" text-anchor="middle" font-weight="bold">
    触发Flow: search_logistics
  </text>
</svg>
```

#### 💻 Pattern配置示例

```yaml
# data/patterns.yml
version: "3.1"

patterns:
  # 物流查询
  search_logistics:
    description: "用户想要查询订单的物流信息，了解包裹当前位置和预计送达时间"

  # 物流投诉
  complaint_logistics:
    description: "用户对物流速度、快递服务态度或包裹损坏等问题表示不满，想要投诉"

  # 修改地址
  modify_address:
    description: "用户想要修改订单的收货地址"

  # 查询订单
  search_order:
    description: "用户想要查看订单详情，包括商品、价格、状态等信息"

  # 取消订单
  cancel_order:
    description: "用户想要取消还未发货的订单"

  # 退货申请
  refund_request:
    description: "用户想要申请退货退款"

  # 换货申请
  exchange_request:
    description: "用户想要申请换货"
```

**📖 思考：Pattern的优势**

```
问题：为什么Pattern比Intent更好？

答：三大优势

1. 样本效率
   - Intent: 需要50+条训练样本
   - Pattern: 只需1条描述，LLM理解

2. 语义泛化
   - Intent: "我的订单到哪了" → query_logistics
   - Pattern: "包裹啥时候能到" → search_logistics (自动理解)
   - Pattern: "快递怎么还没送到" → search_logistics (自动理解)

3. 易于维护
   - Intent: 新增意图需要重新训练
   - Pattern: 新增描述即可，无需训练
```

---

### 第五节：电商系统数据库设计

#### 🗄️ SQLAlchemy ORM基础

**ORM = Object-Relational Mapping（对象关系映射）**

核心思想：用Python类表示数据库表

**传统SQL vs ORM对比**：

```python
# 传统SQL方式
cursor.execute("""
    SELECT * FROM orders
    WHERE user_id = ? AND status = '已发货'
""", (user_id,))
orders = cursor.fetchall()

# ORM方式
orders = session.query(Order)\\
    .filter(Order.user_id == user_id)\\
    .filter(Order.status == "已发货")\\
    .all()

# 更pythonic的写法
orders = Order.query.filter_by(
    user_id=user_id,
    status="已发货"
).all()
```

#### 📋 电商系统表结构设计

```svg
<svg viewBox="0 0 1000 700" xmlns="http://www.w3.org/2000/svg">
  <rect width="1000" height="700" fill="#0f172a"/>

  <text x="500" y="35" font-size="24" fill="#3b82f6" text-anchor="middle" font-weight="bold">
    电商系统数据库ER图
  </text>

  <!-- 用户表 -->
  <g id="users-table">
    <rect x="50" y="80" width="220" height="200" rx="8" fill="#1e3a8a" stroke="#3b82f6" stroke-width="2"/>
    <rect x="50" y="80" width="220" height="40" rx="8" fill="#3b82f6"/>
    <text x="160" y="105" font-size="16" fill="#0f172a" text-anchor="middle" font-weight="bold">
      Users (用户表)
    </text>

    <!-- 字段 -->
    <text x="60" y="145" font-size="13" fill="#fbbf24" font-family="monospace">🔑 id</text>
    <text x="170" y="145" font-size="11" fill="#94a3b8">INT PK</text>

    <text x="60" y="168" font-size="13" fill="#e2e8f0" font-family="monospace">username</text>
    <text x="170" y="168" font-size="11" fill="#94a3b8">VARCHAR</text>

    <text x="60" y="191" font-size="13" fill="#e2e8f0" font-family="monospace">phone</text>
    <text x="170" y="191" font-size="11" fill="#94a3b8">VARCHAR</text>

    <text x="60" y="214" font-size="13" fill="#e2e8f0" font-family="monospace">address</text>
    <text x="170" y="214" font-size="11" fill="#94a3b8">TEXT</text>

    <text x="60" y="237" font-size="13" fill="#e2e8f0" font-family="monospace">created_at</text>
    <text x="170" y="237" font-size="11" fill="#94a3b8">DATETIME</text>
  </g>

  <!-- 订单表 -->
  <g id="orders-table">
    <rect x="390" y="80" width="220" height="250" rx="8" fill="#4c1d95" stroke="#8b5cf6" stroke-width="2"/>
    <rect x="390" y="80" width="220" height="40" rx="8" fill="#8b5cf6"/>
    <text x="500" y="105" font-size="16" fill="#0f172a" text-anchor="middle" font-weight="bold">
      Orders (订单表)
    </text>

    <text x="400" y="145" font-size="13" fill="#fbbf24" font-family="monospace">🔑 id</text>
    <text x="520" y="145" font-size="11" fill="#94a3b8">INT PK</text>

    <text x="400" y="168" font-size="13" fill="#22c55e" font-family="monospace">🔗 user_id</text>
    <text x="520" y="168" font-size="11" fill="#94a3b8">INT FK</text>

    <text x="400" y="191" font-size="13" fill="#e2e8f0" font-family="monospace">order_no</text>
    <text x="520" y="191" font-size="11" fill="#94a3b8">VARCHAR</text>

    <text x="400" y="214" font-size="13" fill="#e2e8f0" font-family="monospace">total_price</text>
    <text x="520" y="214" font-size="11" fill="#94a3b8">DECIMAL</text>

    <text x="400" y="237" font-size="13" fill="#e2e8f0" font-family="monospace">status</text>
    <text x="520" y="237" font-size="11" fill="#94a3b8">VARCHAR</text>

    <text x="400" y="260" font-size="13" fill="#e2e8f0" font-family="monospace">ship_address</text>
    <text x="520" y="260" font-size="11" fill="#94a3b8">TEXT</text>

    <text x="400" y="283" font-size="13" fill="#e2e8f0" font-family="monospace">created_at</text>
    <text x="520" y="283" font-size="11" fill="#94a3b8">DATETIME</text>

    <text x="400" y="306" font-size="13" fill="#e2e8f0" font-family="monospace">updated_at</text>
    <text x="520" y="306" font-size="11" fill="#94a3b8">DATETIME</text>
  </g>

  <!-- 物流表 -->
  <g id="logistics-table">
    <rect x="730" y="80" width="220" height="220" rx="8" fill="#134e4a" stroke="#14b8a6" stroke-width="2"/>
    <rect x="730" y="80" width="220" height="40" rx="8" fill="#14b8a6"/>
    <text x="840" y="105" font-size="16" fill="#0f172a" text-anchor="middle" font-weight="bold">
      Logistics (物流表)
    </text>

    <text x="740" y="145" font-size="13" fill="#fbbf24" font-family="monospace">🔑 id</text>
    <text x="870" y="145" font-size="11" fill="#94a3b8">INT PK</text>

    <text x="740" y="168" font-size="13" fill="#22c55e" font-family="monospace">🔗 order_id</text>
    <text x="870" y="168" font-size="11" fill="#94a3b8">INT FK</text>

    <text x="740" y="191" font-size="13" fill="#e2e8f0" font-family="monospace">courier</text>
    <text x="870" y="191" font-size="11" fill="#94a3b8">VARCHAR</text>

    <text x="740" y="214" font-size="13" fill="#e2e8f0" font-family="monospace">tracking_no</text>
    <text x="870" y="214" font-size="11" fill="#94a3b8">VARCHAR</text>

    <text x="740" y="237" font-size="13" fill="#e2e8f0" font-family="monospace">status</text>
    <text x="870" y="237" font-size="11" fill="#94a3b8">VARCHAR</text>

    <text x="740" y="260" font-size="13" fill="#e2e8f0" font-family="monospace">current_loc</text>
    <text x="870" y="260" font-size="11" fill="#94a3b8">VARCHAR</text>

    <text x="740" y="283" font-size="13" fill="#e2e8f0" font-family="monospace">updated_at</text>
    <text x="870" y="283" font-size="11" fill="#94a3b8">DATETIME</text>
  </g>

  <!-- 投诉表 -->
  <g id="complaints-table">
    <rect x="390" y="400" width="220" height="220" rx="8" fill="#7c2d12" stroke="#fb923c" stroke-width="2"/>
    <rect x="390" y="400" width="220" height="40" rx="8" fill="#fb923c"/>
    <text x="500" y="425" font-size="16" fill="#0f172a" text-anchor="middle" font-weight="bold">
      Complaints (投诉表)
    </text>

    <text x="400" y="465" font-size="13" fill="#fbbf24" font-family="monospace">🔑 id</text>
    <text x="520" y="465" font-size="11" fill="#94a3b8">INT PK</text>

    <text x="400" y="488" font-size="13" fill="#22c55e" font-family="monospace">🔗 user_id</text>
    <text x="520" y="488" font-size="11" fill="#94a3b8">INT FK</text>

    <text x="400" y="511" font-size="13" fill="#22c55e" font-family="monospace">🔗 order_id</text>
    <text x="520" y="511" font-size="11" fill="#94a3b8">INT FK</text>

    <text x="400" y="534" font-size="13" fill="#e2e8f0" font-family="monospace">type</text>
    <text x="520" y="534" font-size="11" fill="#94a3b8">VARCHAR</text>

    <text x="400" y="557" font-size="13" fill="#e2e8f0" font-family="monospace">content</text>
    <text x="520" y="557" font-size="11" fill="#94a3b8">TEXT</text>

    <text x="400" y="580" font-size="13" fill="#e2e8f0" font-family="monospace">status</text>
    <text x="520" y="580" font-size="11" fill="#94a3b8">VARCHAR</text>

    <text x="400" y="603" font-size="13" fill="#e2e8f0" font-family="monospace">created_at</text>
    <text x="520" y="603" font-size="11" fill="#94a3b8">DATETIME</text>
  </g>

  <!-- 关系连线 -->
  <defs>
    <marker id="fk-arrow" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto">
      <polygon points="0 0, 8 4, 0 8" fill="#22c55e"/>
    </marker>
  </defs>

  <!-- Users -> Orders -->
  <path d="M 270 180 L 390 180" stroke="#22c55e" stroke-width="2" marker-end="url(#fk-arrow)"/>
  <text x="330" y="170" font-size="11" fill="#22c55e">1:N</text>

  <!-- Orders -> Logistics -->
  <path d="M 610 180 L 730 180" stroke="#22c55e" stroke-width="2" marker-end="url(#fk-arrow)"/>
  <text x="670" y="170" font-size="11" fill="#22c55e">1:1</text>

  <!-- Users -> Complaints -->
  <path d="M 160 280 L 160 510 L 390 510" stroke="#22c55e" stroke-width="2" marker-end="url(#fk-arrow)"/>
  <text x="170" y="400" font-size="11" fill="#22c55e">1:N</text>

  <!-- Orders -> Complaints -->
  <path d="M 500 330 L 500 400" stroke="#22c55e" stroke-width="2" marker-end="url(#fk-arrow)"/>
  <text x="510" y="365" font-size="11" fill="#22c55e">1:N</text>
</svg>
```

#### 💻 SQLAlchemy ORM实现

```python
# actions/db_table_class.py
from sqlalchemy import Column, Integer, String, DECIMAL, DateTime, Text, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class User(Base):
    """用户表"""
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False)
    phone = Column(String(20))
    address = Column(Text)
    created_at = Column(DateTime, default=datetime.now)

    # 关系定义
    orders = relationship("Order", back_populates="user")
    complaints = relationship("Complaint", back_populates="user")

    def __repr__(self):
        return f"<User(id={self.id}, username='{self.username}')>"


class Order(Base):
    """订单表"""
    __tablename__ = 'orders'

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    order_no = Column(String(50), unique=True, nullable=False)
    total_price = Column(DECIMAL(10, 2))
    status = Column(String(20))  # 待付款、待发货、已发货、已完成、已取消
    ship_address = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    # 关系定义
    user = relationship("User", back_populates="orders")
    logistics = relationship("Logistics", back_populates="order", uselist=False)
    complaints = relationship("Complaint", back_populates="order")

    def __repr__(self):
        return f"<Order(order_no='{self.order_no}', status='{self.status}')>"


class Logistics(Base):
    """物流表"""
    __tablename__ = 'logistics'

    id = Column(Integer, primary_key=True, autoincrement=True)
    order_id = Column(Integer, ForeignKey('orders.id'), unique=True, nullable=False)
    courier = Column(String(50))  # 快递公司
    tracking_no = Column(String(50))  # 快递单号
    status = Column(String(20))  # 已揽收、运输中、派送中、已签收
    current_location = Column(String(100))
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    # 关系定义
    order = relationship("Order", back_populates="logistics")

    def __repr__(self):
        return f"<Logistics(tracking_no='{self.tracking_no}', status='{self.status}')>"


class Complaint(Base):
    """投诉表"""
    __tablename__ = 'complaints'

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    order_id = Column(Integer, ForeignKey('orders.id'))
    type = Column(String(20))  # 物流投诉、商品投诉、服务投诉
    content = Column(Text)
    status = Column(String(20))  # 待处理、处理中、已解决
    created_at = Column(DateTime, default=datetime.now)

    # 关系定义
    user = relationship("User", back_populates="complaints")
    order = relationship("Order", back_populates="complaints")

    def __repr__(self):
        return f"<Complaint(id={self.id}, type='{self.type}', status='{self.status}')>"
```

#### 🔧 数据库连接管理

```python
# actions/db.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
from contextlib import contextmanager
import logging

logger = logging.getLogger(__name__)

# 数据库连接配置
DATABASE_URL = "mysql+pymysql://root:password@localhost:3306/ecommerce"

# 创建引擎
engine = create_engine(
    DATABASE_URL,
    echo=False,  # 生产环境设为False
    pool_size=10,  # 连接池大小
    max_overflow=20,  # 最大溢出连接数
    pool_recycle=3600,  # 连接回收时间（秒）
)

# 创建Session工厂
SessionFactory = sessionmaker(bind=engine)

# 线程安全的Session
ScopedSession = scoped_session(SessionFactory)


@contextmanager
def get_db_session():
    """获取数据库会话（上下文管理器）"""
    session = ScopedSession()
    try:
        yield session
        session.commit()
    except Exception as e:
        session.rollback()
        logger.error(f"数据库操作失败: {e}")
        raise
    finally:
        session.close()


def init_database():
    """初始化数据库（创建表）"""
    from actions.db_table_class import Base
    Base.metadata.create_all(engine)
    logger.info("数据库表创建成功")


# 使用示例
def query_order_example(order_no: str):
    """查询订单示例"""
    with get_db_session() as session:
        order = session.query(Order).filter_by(order_no=order_no).first()
        if order:
            print(f"订单状态: {order.status}")
            print(f"用户: {order.user.username}")
            if order.logistics:
                print(f"物流状态: {order.logistics.status}")
        return order
```

---

### Day 02 总结与思考

#### ✅ 核心知识点回顾

1. **CALM架构**
   - Command理解：LLM语义理解
   - Flow编程：声明式业务流程
   - Pattern匹配：自然语言描述意图

2. **Flow编程语言**
   - collect: 收集信息
   - action: 执行业务逻辑
   - if/elif/else: 条件分支
   - loop: 循环处理

3. **SQLAlchemy ORM**
   - 表定义：继承Base类
   - 关系映射：relationship定义
   - 会话管理：上下文管理器

#### 🤔 深度思考题

1. **CALM vs 传统对话管理的本质区别**

   传统方式：
   ```
   对话 = 状态机
   每个节点 = 一个状态
   转移条件 = Intent + Entities
   ```

   CALM方式：
   ```
   对话 = 业务流程
   Flow = 流程描述
   LLM = 理解引擎
   ```

   核心差异：**从工程问题到业务问题的转变**

2. **为什么Flow能简化多轮对话？**

   ```yaml
   # 传统方式：需要写N个Story覆盖所有路径
   story1: A → B → C
   story2: A → C → B
   story3: A → D
   ...

   # CALM方式：一个Flow自动处理所有情况
   flow:
     - collect: B
     - collect: C  # 自动处理B、C的收集顺序
     - if: D needed
       then: collect D
   ```

   答：Flow是**声明式**的，描述"要什么"而非"怎么做"

3. **ORM的优势与代价**

   优势：
   - Pythonic：用对象思维而非SQL
   - 安全：自动防SQL注入
   - 可移植：支持多种数据库

   代价：
   - 性能：复杂查询可能比原生SQL慢
   - 学习成本：需要理解ORM概念
   - N+1问题：需要注意查询优化

#### 📚 扩展学习

- **CALM论文**: "Conversational AI with LLMs"
- **SQLAlchemy文档**: https://docs.sqlalchemy.org/
- **Flow编程**: Rasa Pro官方文档

---

*Day 02完成！接下来Day 03将实现完整的物流查询和投诉模块。*
