# 尚硅谷大模型项目之智服在线 - 快速参考索引

## 视频目录快速导航

### Day 01 - 多轮对话系统基础与NLU (20个视频)

| # | 视频标题 | 核心内容 |
|---|---------|--------|
| 01 | 对话系统概述 | 对话系统基本概念 |
| 02 | 多轮对话系统常见架构 | NLU/DM/NLG三层架构 |
| 03 | pipeline_NLU和DM流程梳理 | Pipeline工作流程 |
| 04 | pipeline_DM和NLG | 对话管理和自然语言生成 |
| 05 | 多轮对话_小结 | Day 01总结回顾 |
| 06 | rasa介绍&pro环境安装 | Rasa框架介绍和环境配置 |
| 07 | rasa-pro环境安装与验证 | Rasa Pro版本验证 |
| 08 | 老版本Rasa_环境安装&注意事项 | Rasa 3.x安装要点 |
| 09 | 老版本Rasa_整体结构介绍 | Rasa项目结构概览 |
| 10 | 老版本Rasa_天气查询机器人效果演示 | 天气查询Demo演示 |
| 11 | 基于NLU_NLU Pipeline&DM | NLU Pipeline详解 |
| 12 | 基于NLU_工程初始化&内容介绍 | 项目初始化步骤 |
| 13 | 基于NLU案例_config配置及说明 | config.yml配置详解 |
| 14 | 基于NLU案例_domain配置 | domain.yml定义 |
| 15 | 基于NLU案例_自定义查询天气的action | Action编码实现 |
| 16 | 基于NLU案例_自定义fallback的action | Fallback处理机制 |
| 17 | 基于NLU案例_训练数据说明&外部服务&凭证配置 | NLU训练数据和外部服务 |
| 18 | 基于NLU案例_训练&启动调试 | 模型训练和本地调试 |
| 19 | 基于NLU案例_正式启动测试 | 完整系统测试 |
| 20 | 基于NLU案例_windows环境bug解决 | Windows兼容性问题 |

**关键代码**: `/day01/rasa_nlu_0319/`

---

### Day 02 - CALM框架与电商系统基础 (12个视频)

| # | 视频标题 | 核心内容 |
|---|---------|--------|
| 01 | 昨日回顾 | Day 01内容回顾 |
| 02 | 基于CALM_架构组成&工作流程 | CALM架构详解 |
| 03 | 基于CALM_项目结构介绍&创建示例工程 | 创建CALM项目 |
| 04 | 基于CALM案例_工程结构&内容介绍 | CALM项目结构 |
| 05 | 基于CALM案例_流程分析&配置 | Flow和Pattern配置 |
| 06 | 基于CALM案例_自定义action | CALM中的Action |
| 07 | 基于CALM案例_编写flow | Flow编写细节 |
| 08 | 基于CALM案例_bug修复&演示效果 | 问题排查和演示 |
| 09 | 基于CALM案例_路径问题&几个优化项 | 优化建议 |
| 10 | 电商客服_功能需求说明 | 需求分析 |
| 11 | 电商客服_环境准备&数据准备 | 环境和数据配置 |
| 12 | 电商客服_生成业务数据并插入 | 数据库操作 |

**关键代码**: 
- `/day02/rasa_calm_0319/` - CALM示例项目
- `/day02/sql脚本及数据生成脚本/gen_data.py` - 数据生成脚本

---

### Day 03 - 物流模块完整实现 (14个视频)

| # | 视频标题 | 核心功能 |
|---|---------|--------|
| 01 | 进度回顾&sqlalchemy扫盲 | SQLAlchemy ORM基础 |
| 02 | 项目环境准备_结构调整&修改配置文件 | 项目重构 |
| 03 | 物流模块_切换用户&查询支持的快递 | 用户管理 |
| 04 | 物流模块_效果演示&注意的地方 | 功能演示 |
| 05 | 物流模块_查询物流信息分析&flow实现 | 查询逻辑设计 |
| 06 | 物流模块_查询物流domain实现 | Domain配置 |
| 07 | 物流模块_查询物流_查询订单信息的action实现 | 订单查询Action |
| 08 | 物流模块_查询物流_物流查询action实现 | 物流查询Action |
| 09 | 物流模块_查询物流_效果演示 | 功能演示 |
| 10 | 物流模块_物流投诉需求和思路分析 | 投诉流程设计 |
| 11 | 物流模块_物流投诉flow和domain实现 | Flow和Domain配置 |
| 12 | 物流模块_物流投诉action实现 | 投诉Action实现 |
| 13 | 物流模块_物流投诉记录投诉action实现 | 数据持久化 |
| 14 | 物流模块_物流投诉效果演示 | 完整功能演示 |

**关键代码**: `/day03/rasa_ecs_0319/`

**核心文件**:
```
actions/
  - action_logistics.py       # 物流查询和投诉
  - action_order.py          # 订单操作
  - action_postsale.py       # 售后处理
  - db.py                    # 数据库管理
  - db_table_class.py        # ORM表定义

domain/
  - domain_logistics.yml     # 物流意图和实体
  - domain_order.yml        # 订单意图
  - domain_postsale.yml     # 售后意图

data/flows/
  - flow_logistics.yml       # 物流业务流程
```

---

### Day 04 - 订单/售后模块与LLM微调 (15个视频)

#### 订单和售后处理 (9个视频)

| # | 视频标题 | 核心功能 |
|---|---------|--------|
| 01 | 订单详情_详情实现分析 | 查询订单详情 |
| 02 | 订单详情_售后信息查询分析&效果演示 | 售后信息查询 |
| 03 | 修改收货信息_需求分析&flow分析 | 需求和设计 |
| 04 | 修改收货信息_flow梳理 | Flow配置 |
| 05 | 修改收货信息_action实现分析 | Action实现 |
| 06 | 修改收货信息_效果演示 | 功能演示 |
| 07 | 售后处理_需求分析&实现分析 | 售后处理逻辑 |
| 08 | 售后处理_效果演示 | 功能演示 |
| 09 | 其他处理_闲聊和异常处理的接入 | 通用处理能力 |

#### LLM微调实战 (6个视频)

| # | 视频标题 | 核心内容 |
|---|---------|--------|
| 10 | 微调LLM_需求场景&微调数据生成分析 | 微调需求分析 |
| 11 | 微调LLM_准备对话样本&e2e测试 | E2E测试框架 |
| 12 | 微调LLM_生成微调数据集 | 数据集生成 |
| 13 | 微调LLM_机器准备&环境安装&模型下载 | 环境配置 |
| 14 | 微调LLM_执行训练&vllm启动&ngrok穿透 | 模型训练和部署 |
| 15 | 微调LLM_微调效果验证 | 效果评估 |

**关键代码**: 
- `/day04/rasa_ecs_0319/` - 完整项目
- `/day04/微调相关/ngrok_run.py` - 穿透脚本

**微调资料**:
```
微调相关/
  - finetuned_model/              # 微调后的模型
  - output/                       # 微调数据和结果
    - 1_command_annotations/
    - 2_rephrasings/
    - 4_train_test_split/        # 训练/验证集
  - e2e_coverage_results/        # 测试结果
```

---

## 核心代码文件速查

### Action实现

**Day 01 - 基础Action**
- `actions/action_query_weather.py` - 天气查询
- `actions/action_fallback.py` - Fallback处理

**Day 03 - 业务Action**
- `actions/action_logistics.py` - 物流相关
- `actions/action_order.py` - 订单相关
- `actions/action_postsale.py` - 售后相关
- `actions/db.py` - 数据库连接
- `actions/db_table_class.py` - ORM表定义

### 配置文件

**标准配置** (每个项目都有):
- `config.yml` - NLU管道和策略配置
- `domain.yml` - 意图、实体、Action、Response定义
- `credentials.yml` - 外部服务凭证
- `endpoints.yml` - Action Server端点

**数据配置** (data目录):
- `nlu.yml` - NLU训练数据
- `stories.yml` - 对话故事
- `rules.yml` - 对话规则
- `flows.yml` - Flow定义 (CALM)
- `patterns.yml` - 意图模式

### 数据生成脚本

- `/day02/sql脚本及数据生成脚本/gen_data.py`
- `/day03/rasa_ecs_0319/gen_data.py`

### 微调相关

- `/day04/微调相关/ngrok_run.py` - ngrok穿透
- `/day04/微调相关/finetuning-adapter.ipynb` - 微调Notebook
- `/day04/微调相关/output/params.yaml` - 训练参数

---

## 资源文件位置

### 文档和笔记

| 位置 | 文件 | 大小 | 说明 |
|-----|-----|------|------|
| `/01_笔记/` | `尚硅谷大模型技术之智服在线1.0.0.docx` | 22.7MB | 完整讲义 |
| `/` | `微调实战day1.txt` | 222KB | 微调实战1 |
| `/` | `微调实战day2.txt` | 146KB | 微调实战2 |
| `/` | `微调实战day3.txt` | 111KB | 微调实战3 |
| `/` | `微调实战day4.txt` | 112KB | 微调实战4 |
| `/04_视频/day04/` | `尚硅谷大模型技术之智服在线1.0.1.docx` | - | 更新讲义 |

### 预训练模型

| 位置 | 文件 | 大小 | 说明 |
|-----|-----|------|------|
| `/02_资料/` | `bert-base-chinese.zip` | 382.2MB | BERT中文模型 |
| `/day01/rasa_nlu_0319/models/bert-base-chinese/` | 已解压模型 | - | 配置文件 |

### 项目压缩包

| 位置 | 文件 | 说明 |
|-----|-----|------|
| `/day01/` | `rasa_nlu_0319.zip` | NLU示例项目 |
| `/day02/` | `rasa_calm_0319.zip` | CALM示例项目 |
| `/day02/` | `rasa_ecs_0319.zip` | 初始电商项目 |
| `/day03/` | `rasa_ecs_0319.zip` | 含物流模块项目 |
| `/day04/` | `rasa_ecs_0319.zip` | 完整项目 |

### 微调相关资源

| 位置 | 文件 | 说明 |
|-----|-----|------|
| `/day04/微调相关/` | `e2e_tests示例.zip` | E2E测试样例 |
| `/day04/微调相关/` | `e2e测试诊断结果.zip` | 测试诊断结果 |
| `/day04/微调相关/` | `微调后的lora适配器.zip` | LoRA适配器 |
| `/day04/微调相关/` | `合成的微调数据集.zip` | 微调数据集 |

---

## 学习路径建议

### 初级学习路径 (0-2周)
1. 观看 Day01 视频 01-05，了解对话系统基础
2. 查看 `domain.yml` 和 `config.yml` 的结构
3. 运行 `rasa_nlu_0319` 项目，训练天气查询机器人
4. 修改训练数据，测试自己的意图识别

### 进阶学习路径 (2-4周)
1. 学习 Day02 视频 01-09，了解CALM框架
2. 研究 Flow 和 Pattern 的配置方式
3. 学习 Action 编写，理解 `db.py` 的数据库操作
4. 在 `rasa_calm_0319` 上添加新的Action

### 高级学习路径 (4-8周)
1. 完整学习 Day03 和 Day04 视频
2. 深入研究 `action_logistics.py` 等复杂Action实现
3. 理解 E2E 测试框架
4. 学习 LLM 微调流程和 LoRA 适配器使用

### 微调实战路径 (2-3周)
1. 观看 Day04 视频 10-15
2. 准备 E2E 测试数据
3. 按照 `微调实战day*.txt` 执行微调步骤
4. 使用 ngrok 进行模型穿透测试

---

## 常见问题快速查找

### 配置相关
- NLU Pipeline配置: 视频 Day01-13，文件 `config.yml`
- Domain定义: 视频 Day01-14，文件 `domain.yml`
- 外部服务: 视频 Day01-17，文件 `credentials.yml`

### 代码实现
- 自定义Action: 视频 Day01-15/16，文件 `actions/`
- 数据库操作: 视频 Day03-01，文件 `actions/db.py`
- ORM表定义: 视频 Day03，文件 `actions/db_table_class.py`

### 业务流程
- 物流查询: 视频 Day03-05~09，文件 `flow_logistics.yml`
- 物流投诉: 视频 Day03-10~14，文件 `action_logistics.py`
- 订单管理: 视频 Day04-01~02，文件 `action_order.py`
- 售后处理: 视频 Day04-07~08，文件 `action_postsale.py`

### 微调调试
- 数据集生成: 视频 Day04-12，文件 `/day04/微调相关/output/`
- 模型训练: 视频 Day04-14，文件 `/day04/微调相关/finetuning-adapter.ipynb`
- 效果验证: 视频 Day04-15，文件 `/day04/微调相关/e2e_coverage_results/`

---

## 目录结构完整图

```
21_尚硅谷大模型项目之智服在线/
├── 01_笔记/                          # 课程讲义
│   └── 尚硅谷大模型技术之智服在线1.0.0.docx
├── 02_资料/                          # 模型和数据资源
│   └── bert-base-chinese.zip         # BERT中文模型
├── 03_代码/                          # (为空，代码在视频文件夹)
├── 04_视频/                          # 视频和代码项目
│   ├── day01/                        # 多轮对话和NLU
│   │   ├── 01-20.mp4                 # 20个视频
│   │   └── rasa_nlu_0319/            # NLU项目
│   │       ├── config.yml
│   │       ├── domain.yml
│   │       ├── actions/
│   │       ├── data/
│   │       └── models/
│   ├── day02/                        # CALM框架和电商
│   │   ├── 01-12.mp4                 # 12个视频
│   │   ├── rasa_calm_0319/           # CALM项目
│   │   ├── rasa_ecs_0319.zip         # 初始项目
│   │   └── sql脚本及数据生成脚本/
│   │       └── gen_data.py
│   ├── day03/                        # 物流模块
│   │   ├── 01-14.mp4                 # 14个视频
│   │   ├── rasa_ecs_0319/            # 物流项目
│   │   │   ├── actions/
│   │   │   ├── domain/
│   │   │   ├── data/flows/
│   │   │   └── e2e_tests/
│   │   └── rasa_ecs_0319.zip
│   └── day04/                        # 订单/售后与微调
│       ├── 01-15.mp4                 # 15个视频
│       ├── rasa_ecs_0319/            # 完整项目
│       ├── 微调相关/                  # 微调资源
│       │   ├── ngrok_run.py
│       │   ├── finetuned_model/
│       │   ├── output/               # 数据集和结果
│       │   ├── e2e_coverage_results/
│       │   └── *.zip                 # 资源包
│       └── 尚硅谷大模型技术之智服在线1.0.1.docx
└── 微调实战day*.txt                  # 微调实战文档
```

---

## 文件列表速查

### Python代码文件 (.py)
- `action_query_weather.py` - 天气查询
- `action_fallback.py` - Fallback
- `action_logistics.py` - 物流操作
- `action_order.py` - 订单操作
- `action_postsale.py` - 售后操作
- `db.py` - 数据库管理
- `db_table_class.py` - 表定义
- `gen_data.py` - 数据生成
- `ngrok_run.py` - 穿透脚本
- `actions.py` - 基础action

### YAML配置文件 (.yml, .yaml)
- `config.yml` - 管道配置
- `domain.yml` - 领域定义
- `credentials.yml` - 凭证配置
- `endpoints.yml` - 端点配置
- `nlu.yml` - NLU训练数据
- `stories.yml` - 故事数据
- `rules.yml` - 规则数据
- `flows.yml` - Flow定义
- `patterns.yml` - 模式定义
- `domain_*.yml` - 分离的领域定义
- `flow_*.yml` - 分离的Flow定义
- `params.yaml` - 训练参数
- `result_summary.yaml` - 结果总结

### 文档文件
- `*.docx` - Word讲义
- `*.txt` - 文本笔记
- `*.md` - Markdown文档
- `README.md` - 模型说明

### 压缩包文件 (.zip)
- `rasa_nlu_0319.zip`
- `rasa_calm_0319.zip`
- `rasa_ecs_0319.zip` (多个)
- `e2e_tests示例.zip`
- `e2e测试诊断结果.zip`
- `微调后的lora适配器.zip`
- `合成的微调数据集.zip`

