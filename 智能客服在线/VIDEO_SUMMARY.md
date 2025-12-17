# 视频列表完整清单

## 统计数据

| 指标 | 数量 |
|-----|------|
| 总视频数 | 61个 |
| 总讲座时间 | 约40-50小时 |
| 代码文件 | 15+个 |
| 配置文件 | 40+个 |
| 项目压缩包 | 5个 |
| 微调资源 | 4个 |

---

## Day 01 - 多轮对话系统基础与NLU (20个视频)

### 基础理论模块 (5个)
1. **01_对话系统概述.mp4** - 介绍对话系统的基本概念和应用领域
2. **02_多轮对话系统常见架构.mp4** - NLU/DM/NLG三层架构详解
3. **03_pipeline_NLU和DM流程梳理.mp4** - Pipeline中NLU和对话管理的工作流
4. **04_pipeline_DM和NLG.mp4** - 对话管理和自然语言生成详解
5. **05_多轮对话_小结.mp4** - 第一部分知识总结

### Rasa框架学习 (5个)
6. **06_rasa介绍&pro环境安装.mp4** - Rasa框架介绍和Pro版本安装
7. **07_rasa-pro环境安装与验证.mp4** - Pro环境配置验证
8. **08_老版本Rasa_环境安装&注意事项.mp4** - Rasa 3.x安装指南和注意事项
9. **09_老版本Rasa_整体结构介绍.mp4** - Rasa项目结构完整介绍
10. **10_老版本Rasa_天气查询机器人效果演示.mp4** - 天气查询Demo完整演示

### NLU案例实现 (10个)
11. **11_基于NLU_NLU Pipeline&DM.mp4** - NLU Pipeline详细配置讲解
12. **12_基于NLU_工程初始化&内容介绍.mp4** - 项目初始化和项目结构
13. **13_基于NLU案例_config配置及说明.mp4** - NLU管道配置文件详解
14. **14_基于NLU案例_domain配置.mp4** - 机器人领域和意图定义
15. **15_基于NLU案例_自定义查询天气的action.mp4** - 编写天气查询Action代码
16. **16_基于NLU案例_自定义fallback的action.mp4** - Fallback处理机制和实现
17. **17_基于NLU案例_训练数据说明&外部服务&凭证配置.mp4** - NLU训练数据和外部服务配置
18. **18_基于NLU案例_训练&启动调试.mp4** - 模型训练、启动和本地调试
19. **19_基于NLU案例_正式启动测试.mp4** - 完整系统测试和效果演示
20. **20_基于NLU案例_windows环境bug解决.mp4** - Windows平台兼容性问题解决

**关键资源**:
- `rasa_nlu_0319/` - 完整的NLU项目
- `config.yml` - NLU管道配置
- `domain.yml` - 领域定义
- `actions/action_query_weather.py` - 天气查询实现
- `actions/action_fallback.py` - Fallback实现
- `data/nlu.yml` - NLU训练数据

---

## Day 02 - CALM框架与电商系统基础 (12个视频)

### CALM架构讲解 (5个)
1. **01_昨日回顾.mp4** - Day 01内容回顾
2. **02_基于CALM_架构组成&工作流程.mp4** - CALM架构完整讲解
3. **03_基于CALM_项目结构介绍&创建示例工程.mp4** - 创建CALM项目步骤
4. **04_基于CALM案例_工程结构&内容介绍.mp4** - CALM项目的结构和组件
5. **05_基于CALM案例_流程分析&配置.mp4** - Flow和Pattern配置详解

### CALM实现细节 (4个)
6. **06_基于CALM案例_自定义action.mp4** - 在CALM中编写自定义Action
7. **07_基于CALM案例_编写flow.mp4** - Flow编写语法和最佳实践
8. **08_基于CALM案例_bug修复&演示效果.mp4** - 常见问题排查和功能演示
9. **09_基于CALM案例_路径问题&几个优化项.mp4** - 路径配置和性能优化

### 电商系统初始化 (3个)
10. **10_电商客服_功能需求说明.mp4** - 电商客服系统需求分析
11. **11_电商客服_环境准备&数据准备.mp4** - 环境配置和数据库初始化
12. **12_电商客服_生成业务数据并插入.mp4** - 使用脚本生成和导入业务数据

**关键资源**:
- `rasa_calm_0319/` - CALM示例项目
- `rasa_ecs_0319.zip` - 初始电商项目
- `data/flows.yml` - Flow定义
- `data/patterns.yml` - Pattern定义
- `sql脚本及数据生成脚本/gen_data.py` - 数据生成脚本

---

## Day 03 - 物流模块完整实现 (14个视频)

### 环境和框架准备 (2个)
1. **01_进度回顾&sqlalchemy扫盲.mp4** - SQLAlchemy ORM基础教学
2. **02_项目环境准备_结构调整&修改配置文件.mp4** - 项目重构和配置调整

### 物流查询功能 (5个)
3. **03_物流模块_切换用户&查询支持的快递.mp4** - 用户管理和快递商品查询
4. **04_物流模块_效果演示&注意的地方.mp4** - 功能演示和关键要点
5. **05_物流模块_查询物流信息分析&flow实现.mp4** - 查询流程设计和Flow实现
6. **06_物流模块_查询物流domain实现.mp4** - 物流模块Domain配置
7. **07_物流模块_查询物流_查询订单信息的action实现.mp4** - 订单查询Action编码
8. **08_物流模块_查询物流_物流查询action实现.mp4** - 物流信息查询Action编码
9. **09_物流模块_查询物流_效果演示.mp4** - 物流查询完整演示

### 物流投诉处理 (7个)
10. **10_物流模块_物流投诉需求和思路分析.mp4** - 投诉处理需求分析
11. **11_物流模块_物流投诉flow和domain实现.mp4** - 投诉Flow和Domain配置
12. **12_物流模块_物流投诉action实现.mp4** - 投诉信息提交Action
13. **13_物流模块_物流投诉记录投诉action实现.mp4** - 投诉记录持久化
14. **14_物流模块_物流投诉效果演示.mp4** - 投诉处理完整流程演示

**关键资源**:
- `rasa_ecs_0319/` - 电商系统(含物流模块)
- `actions/action_logistics.py` - 物流相关Action
- `actions/db.py` - 数据库连接和管理
- `actions/db_table_class.py` - ORM表定义
- `domain/domain_logistics.yml` - 物流领域配置
- `data/flows/flow_logistics.yml` - 物流业务流程
- `e2e_tests/` - 端到端测试用例

---

## Day 04 - 订单/售后模块与LLM微调 (15个视频)

### 订单和售后功能 (9个)
1. **01_订单详情_详情实现分析.mp4** - 订单详情查询功能设计
2. **02_订单详情_售后信息查询分析&效果演示.mp4** - 售后信息关联查询
3. **03_修改收货信息_需求分析&flow分析.mp4** - 修改收货地址需求分析
4. **04_修改收货信息_flow梳理.mp4** - 修改流程Flow配置
5. **05_修改收货信息_action实现分析.mp4** - 修改地址Action编码
6. **06_修改收货信息_效果演示.mp4** - 完整功能演示
7. **07_售后处理_需求分析&实现分析.mp4** - 售后处理流程设计
8. **08_售后处理_效果演示.mp4** - 售后功能完整演示
9. **09_其他处理_闲聊和异常处理的接入.mp4** - 通用对话和异常处理

### LLM微调实战 (6个)
10. **10_微调LLM_需求场景&微调数据生成分析.mp4** - 微调需求分析
11. **11_微调LLM_准备对话样本&e2e测试.mp4** - E2E测试框架和数据准备
12. **12_微调LLM_生成微调数据集.mp4** - 微调数据集生成流程
13. **13_微调LLM_机器准备&环境安装&模型下载.mp4** - 环境配置和模型准备
14. **14_微调LLM_执行训练&vllm启动&ngrok穿透.mp4** - 模型训练、vLLM启动和内网穿透
15. **15_微调LLM_微调效果验证.mp4** - 微调效果评估和测试

**关键资源**:
- `rasa_ecs_0319/` - 完整电商系统
- `actions/action_order.py` - 订单相关Action
- `actions/action_postsale.py` - 售后相关Action
- `微调相关/ngrok_run.py` - ngrok穿透脚本
- `微调相关/finetuning-adapter.ipynb` - 微调实现Notebook
- `微调相关/output/` - 微调数据集和配置
  - `1_command_annotations/e2e_test.yml` - 命令注解
  - `2_rephrasings/e2e_test.yml` - 重述数据
  - `4_train_test_split/` - 训练/验证集划分
  - `params.yaml` - 训练参数
- `微调相关/finetuned_model/Qwen3-8B-adapter-only/` - 微调后的LoRA适配器
- `微调相关/e2e_coverage_results/` - E2E测试结果

---

## 配套文档和资源

### 课程讲义
- **01_笔记/** - 包含完整课程讲义
  - `尚硅谷大模型技术之智服在线1.0.0.docx` (22.7 MB)
  - `04_视频/day04/尚硅谷大模型技术之智服在线1.0.1.docx` (更新版本)

### 微调实战资料
位于项目根目录:
- `微调实战day1.txt` (222 KB) - 第一天微调实战步骤和代码
- `微调实战day2.txt` (146 KB) - 第二天微调实战内容
- `微调实战day3.txt` (111 KB) - 第三天微调实战内容
- `微调实战day4.txt` (112 KB) - 第四天微调实战内容

### 预训练模型
- **02_资料/bert-base-chinese.zip** (382.2 MB)
  - BERT中文预训练模型完整资源

### 项目压缩包
- `/day01/rasa_nlu_0319.zip` - NLU示例项目
- `/day02/rasa_calm_0319.zip` - CALM示例项目
- `/day02/rasa_ecs_0319.zip` - 初始电商项目
- `/day03/rasa_ecs_0319.zip` - 含物流模块项目
- `/day04/rasa_ecs_0319.zip` - 完整电商项目

### 微调相关资源包
- `/day04/微调相关/e2e_tests示例.zip`
- `/day04/微调相关/e2e测试诊断结果.zip`
- `/day04/微调相关/微调后的lora适配器.zip`
- `/day04/微调相关/合成的微调数据集.zip`

### 配置和说明
- `/day04/思维链禁用方式.txt`

---

## 核心技术点总结

### Day 01 核心技术
- **Rasa 3.x框架** - 对话机器人框架
- **NLU Pipeline** - 意图识别和实体提取
- **Intent & Entity** - 意图和实体分类
- **Action** - 自定义业务逻辑
- **Fallback机制** - 异常处理
- **BERT模型** - 中文文本理解

### Day 02 核心技术
- **CALM架构** - Conversational AI with Language Models
- **Flow定义语言** - 业务流程描述
- **Pattern匹配** - 意图识别模式
- **电商业务系统** - 商品、订单、用户管理
- **数据库集成** - SQLAlchemy ORM

### Day 03 核心技术
- **SQLAlchemy ORM** - 对象关系映射
- **数据库设计** - 表结构和关系
- **多Action协调** - Action间通信
- **状态管理** - 对话状态追踪
- **物流查询API集成** - 第三方服务接入
- **投诉流程设计** - 业务流程编排

### Day 04 核心技术
- **订单管理系统** - 查询、修改、状态追踪
- **售后处理流程** - 多步骤业务流程
- **LLM微调** - Qwen3模型微调
- **LoRA适配器** - 参数高效微调
- **E2E测试框架** - 端到端测试
- **数据集生成** - 微调数据准备
- **Model Deployment** - vLLM部署和ngrok穿透

---

## 文件统计

### 视频文件
- **总计**: 61个MP4视频
  - Day 01: 20个视频
  - Day 02: 12个视频
  - Day 03: 14个视频
  - Day 04: 15个视频

### 代码文件 (Python)
- **总计**: 15+个.py文件
  - Action实现: 6个
  - 数据库管理: 2个
  - 数据生成脚本: 2个
  - 其他工具: 5+个

### 配置文件 (YAML/JSON)
- **总计**: 40+个文件
  - 核心配置: config.yml, domain.yml等
  - 数据文件: nlu.yml, stories.yml等
  - Flow定义: flows.yml, flow_*.yml
  - 模型配置: tokenizer_config.json等

### 文档资源
- **总计**: 10+个文档文件
  - Word讲义: 2个DOCX文件 (22.7 MB)
  - 微调实战: 4个TXT文件 (591 KB)
  - 配置说明: 1个TXT文件

### 压缩包
- **总计**: 9个ZIP文件
  - 项目包: 5个
  - 微调资源: 4个

---

## 项目实现功能清单

### Day 01 NLU系统
- 对话系统架构理解
- Rasa框架搭建
- 意图识别 (Intent Classification)
- 实体识别 (Entity Extraction)
- 天气查询机器人
- Fallback处理

### Day 02 CALM系统
- CALM架构理解
- Flow编程语言
- Pattern匹配
- 电商系统初始化
- 数据库设计
- 业务数据生成

### Day 03 物流模块
- 用户管理和切换
- 订单查询
- 物流信息查询
- 物流投诉处理
- 投诉记录管理
- E2E测试

### Day 04 订单售后与微调
- 订单详情查询
- 售后信息查询
- 修改收货地址
- 售后处理流程
- 闲聊和异常处理
- LLM微调
- 微调效果验证

---

## 学习资源导航

| 学习内容 | 对应视频 | 关键文件 | 代码示例 |
|---------|--------|--------|--------|
| 对话系统基础 | Day01-01-05 | 讲义.docx | - |
| Rasa框架 | Day01-06-10 | config.yml | rasa_nlu_0319/ |
| NLU实现 | Day01-11-20 | nlu.yml | action_*.py |
| CALM架构 | Day02-02-05 | flows.yml | rasa_calm_0319/ |
| Flow编程 | Day02-06-09 | flow_*.yml | actions.py |
| 电商初始 | Day02-10-12 | gen_data.py | domain.yml |
| 物流查询 | Day03-05-09 | flow_logistics.yml | action_logistics.py |
| 物流投诉 | Day03-10-14 | action_logistics.py | e2e_tests/ |
| 订单管理 | Day04-01-02 | action_order.py | rasa_ecs_0319/ |
| 售后处理 | Day04-07-08 | action_postsale.py | - |
| 微调实战 | Day04-10-15 | params.yaml | finetuning-adapter.ipynb |

---

## 快速开始指南

1. **查看讲义** - 阅读 `01_笔记/` 中的DOCX文档
2. **下载模型** - 解压 `02_资料/bert-base-chinese.zip`
3. **观看Day01** - 理解对话系统基础
4. **运行示例** - 解压并运行 `day01/rasa_nlu_0319/`
5. **学习Day02** - 了解CALM框架和Flow
6. **实现Day03** - 完成物流模块开发
7. **完成Day04** - 实现订单和微调
8. **参考实战** - 阅读 `微调实战day*.txt` 进行微调

