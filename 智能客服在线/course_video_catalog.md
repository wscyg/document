# 尚硅谷大模型项目之智服在线 - 完整视频和资料清单

## 项目总览
这是一套关于大模型技术应用到客服系统的完整项目教程，共4天课程，包含70个视频讲座和丰富的代码示例及配置文件。

---

## 第一天 (Day 01) - 多轮对话系统基础与NLU
**视频总数: 20个**

### 基础理论 (5个视频)
1. 01_对话系统概述.mp4
2. 02_多轮对话系统常见架构.mp4
3. 03_pipeline_NLU和DM流程梳理.mp4
4. 04_pipeline_DM和NLG.mp4
5. 05_多轮对话_小结.mp4

### Rasa框架学习 (5个视频)
6. 06_rasa介绍&pro环境安装.mp4
7. 07_rasa-pro环境安装与验证.mp4
8. 08_老版本Rasa_环境安装&注意事项.mp4
9. 09_老版本Rasa_整体结构介绍.mp4
10. 10_老版本Rasa_天气查询机器人效果演示.mp4

### NLU方案实现 (10个视频)
11. 11_基于NLU_NLU Pipeline&DM.mp4
12. 12_基于NLU_工程初始化&内容介绍.mp4
13. 13_基于NLU案例_config配置及说明.mp4
14. 14_基于NLU案例_domain配置.mp4
15. 15_基于NLU案例_自定义查询天气的action.mp4
16. 16_基于NLU案例_自定义fallback的action.mp4
17. 17_基于NLU案例_训练数据说明&外部服务&凭证配置.mp4
18. 18_基于NLU案例_训练&启动调试.mp4
19. 19_基于NLU案例_正式启动测试.mp4
20. 20_基于NLU案例_windows环境bug解决.mp4

### Day 01 代码资料
- **项目文件夹**: rasa_nlu_0319/ (包含完整的Rasa NLU项目)
- **核心配置文件**:
  - config.yml (NLU管道配置)
  - domain.yml (机器人领域定义)
  - credentials.yml (外部服务凭证)
  - endpoints.yml (端点配置)
  
- **数据文件** (data/):
  - nlu.yml (NLU训练数据)
  - stories.yml (对话故事)
  - rules.yml (对话规则)
  
- **Action代码** (actions/):
  - actions.py (基础action)
  - action_query_weather.py (天气查询action)
  - action_fallback.py (fallback处理action)

- **模型文件**:
  - bert-base-chinese/ (BERT中文预训练模型)
  - 20250826-163819-frosty-hash.tar.gz (训练好的模型)

- **压缩包**: rasa_nlu_0319.zip (完整项目包)

---

## 第二天 (Day 02) - CALM框架与电商数据系统
**视频总数: 12个**

### 课程进度与CALM架构 (5个视频)
1. 01_昨日回顾.mp4
2. 02_基于CALM_架构组成&工作流程.mp4
3. 03_基于CALM_项目结构介绍&创建示例工程.mp4
4. 04_基于CALM案例_工程结构&内容介绍.mp4
5. 05_基于CALM案例_流程分析&配置.mp4

### CALM实现细节 (4个视频)
6. 06_基于CALM案例_自定义action.mp4
7. 07_基于CALM案例_编写flow.mp4
8. 08_基于CALM案例_bug修复&演示效果.mp4
9. 09_基于CALM案例_路径问题&几个优化项.mp4

### 电商客服系统 (3个视频)
10. 10_电商客服_功能需求说明.mp4
11. 11_电商客服_环境准备&数据准备.mp4
12. 12_电商客服_生成业务数据并插入.mp4

### Day 02 代码资料
- **CALM项目文件夹**: rasa_calm_0319/ 
- **核心配置**:
  - config.yml
  - domain.yml
  - credentials.yml
  - endpoints.yml
  
- **Flow & Pattern数据**:
  - data/flows.yml (Flow配置)
  - data/patterns.yml (意图模式)
  
- **Action代码**:
  - actions/actions.py
  
- **SQL脚本**:
  - sql脚本及数据生成脚本/gen_data.py (生成业务数据)

- **压缩包**: 
  - rasa_calm_0319.zip
  - rasa_ecs_0319.zip (初始版本)

---

## 第三天 (Day 03) - 物流模块完整实现
**视频总数: 14个**

### 系统框架与环境准备 (2个视频)
1. 01_进度回顾&sqlalchemy扫盲.mp4
2. 02_项目环境准备_结构调整&修改配置文件.mp4

### 物流模块功能实现 (12个视频)
#### 用户管理 (2个视频)
3. 03_物流模块_切换用户&查询支持的快递.mp4
4. 04_物流模块_效果演示&注意的地方.mp4

#### 物流查询 (4个视频)
5. 05_物流模块_查询物流信息分析&flow实现.mp4
6. 06_物流模块_查询物流domain实现.mp4
7. 07_物流模块_查询物流_查询订单信息的action实现.mp4
8. 08_物流模块_查询物流_物流查询action实现.mp4
9. 09_物流模块_查询物流_效果演示.mp4

#### 物流投诉处理 (4个视频)
10. 10_物流模块_物流投诉需求和思路分析.mp4
11. 11_物流模块_物流投诉flow和domain实现.mp4
12. 12_物流模块_物流投诉action实现.mp4
13. 13_物流模块_物流投诉记录投诉action实现.mp4
14. 14_物流模块_物流投诉效果演示.mp4

### Day 03 代码资料
- **完整电商系统项目**: rasa_ecs_0319/
- **Domain (领域配置)** (domain/):
  - domain_patterns.yml (通用模式)
  - domain_logistics.yml (物流模块)
  - domain_order.yml (订单模块)
  - domain_postsale.yml (售后模块)
  
- **Flow (业务流)** (data/flows/):
  - flow_patterns.yml
  - flow_logistics.yml (物流查询与投诉流程)
  - flow_order.yml
  - flow_postsale.yml
  
- **Action代码** (actions/):
  - action_logistics.py (物流相关Action)
  - action_order.py (订单相关Action)
  - action_postsale.py (售后相关Action)
  - action_template.py (Action模板)
  - db.py (数据库连接管理)
  - db_table_class.py (ORM表定义)
  
- **数据生成**:
  - gen_data.py (数据生成脚本)
  
- **E2E测试** (e2e_tests/):
  - happy_paths/ (正常路径测试)
  - corrections/ (纠正路径测试)
  - cancelations/ (取消路径测试)
  
- **基础配置**:
  - config.yml
  - credentials.yml
  - endpoints.yml

- **压缩包**: rasa_ecs_0319.zip

---

## 第四天 (Day 04) - 订单模块、售后处理与LLM微调
**视频总数: 15个**

### 订单与售后模块 (9个视频)
1. 01_订单详情_详情实现分析.mp4
2. 02_订单详情_售后信息查询分析&效果演示.mp4
3. 03_修改收货信息_需求分析&flow分析.mp4
4. 04_修改收货信息_flow梳理.mp4
5. 05_修改收货信息_action实现分析.mp4
6. 06_修改收货信息_效果演示.mp4
7. 07_售后处理_需求分析&实现分析.mp4
8. 08_售后处理_效果演示.mp4
9. 09_其他处理_闲聊和异常处理的接入.mp4

### LLM微调实战 (6个视频)
10. 10_微调LLM_需求场景&微调数据生成分析.mp4
11. 11_微调LLM_准备对话样本&e2e测试.mp4
12. 12_微调LLM_生成微调数据集.mp4
13. 13_微调LLM_机器准备&环境安装&模型下载.mp4
14. 14_微调LLM_执行训练&vllm启动&ngrok穿透.mp4
15. 15_微调LLM_微调效果验证.mp4

### Day 04 代码资料
- **完整电商系统项目**: rasa_ecs_0319/ (Day 03基础上扩展)

- **微调相关资料** (微调相关/):
  - ngrok_run.py (ngrok穿透脚本)
  - finetuned_model/Qwen3-8B-adapter-only/ (微调后的模型适配器)
    - adapter_config.json
    - tokenizer_config.json
    - vocab.json
    - README.md
  
  - **微调数据集** (output/):
    - 1_command_annotations/e2e_test.yml (命令注解)
    - 2_rephrasings/e2e_test.yml (重述数据)
    - 4_train_test_split/e2e_tests/
      - train.yaml (训练集)
      - validation.yaml (验证集)
    - params.yaml (参数配置)
    - result_summary.yaml (结果总结)
  
  - **E2E测试结果**:
    - e2e_coverage_results/
      - passed.yml (通过的测试)
      - failed.yml (失败的测试)
  
  - **资源包**:
    - e2e_tests示例.zip
    - e2e测试诊断结果.zip
    - 微调后的lora适配器.zip
    - 合成的微调数据集.zip

- **配置文档**:
  - 思维链禁用方式.txt
  - 尚硅谷大模型技术之智服在线1.0.1.docx

---

## 笔记与文档资料

### 笔记目录 (01_笔记/)
- **尚硅谷大模型技术之智服在线1.0.0.docx** (22.7 MB)
  - 完整的课程笔记和讲义

### 微调实战文本资料
位于项目根目录:
- **微调实战day1.txt** (222 KB) - 第一天微调实战内容
- **微调实战day2.txt** (146 KB) - 第二天微调实战内容
- **微调实战day3.txt** (111 KB) - 第三天微调实战内容
- **微调实战day4.txt** (112 KB) - 第四天微调实战内容

### 资料目录 (02_资料/)
- **bert-base-chinese.zip** (382.2 MB)
  - BERT中文预训练模型完整包

---

## 项目代码结构总览

### Rasa项目通用结构
```
项目目录/
├── config.yml              # NLU和对话策略配置
├── domain.yml             # 机器人领域和意图定义
├── credentials.yml        # 外部服务连接凭证
├── endpoints.yml          # Action服务端点配置
├── data/                  # 训练数据目录
│   ├── nlu.yml           # NLU意图和实体训练数据
│   ├── stories.yml       # 对话故事
│   ├── rules.yml         # 对话规则
│   ├── flows.yml         # Flow定义 (CALM)
│   └── patterns.yml      # 意图模式
├── domain/               # 多个域的分离定义 (Day 03+)
│   ├── domain_patterns.yml
│   ├── domain_logistics.yml
│   ├── domain_order.yml
│   └── domain_postsale.yml
├── data/flows/           # 分离的Flow定义 (Day 03+)
│   ├── flow_logistics.yml
│   ├── flow_order.yml
│   └── flow_postsale.yml
├── actions/              # 自定义Action实现
│   ├── __init__.py
│   ├── actions.py
│   ├── action_query_weather.py
│   ├── action_fallback.py
│   ├── action_logistics.py
│   ├── action_order.py
│   ├── action_postsale.py
│   ├── action_template.py
│   ├── db.py
│   └── db_table_class.py
├── e2e_tests/            # 端到端测试 (Day 03+)
└── models/               # 预训练模型
    ├── bert-base-chinese/
    └── [训练后的模型包]
```

---

## 关键技术点

### Day 01 - NLU方案
- Rasa 3.x框架
- NLU Pipeline配置
- Intent和Entity识别
- 天气查询Action实现
- Fallback机制

### Day 02 - CALM架构
- CALM (Conversational AI with Language Models)
- Flow配置语言
- Pattern匹配
- 电商系统需求分析
- 数据库集成准备

### Day 03 - 物流模块
- SQLAlchemy ORM使用
- 数据库设计与操作
- Flow复杂业务流程
- 多Action协调
- 状态管理
- 物流信息查询
- 投诉处理流程

### Day 04 - 订单售后与微调
- 订单查询功能
- 售后处理流程
- LLM微调(Qwen3)
- LoRA适配器
- E2E测试框架
- 数据集生成与处理
- 模型验证评估

---

## 文件统计

### 视频文件
- 总计: 61个MP4视频文件
- Day 01: 20个视频
- Day 02: 12个视频  
- Day 03: 14个视频
- Day 04: 15个视频

### 代码文件
- Python文件: 15+个 (actions, 数据生成脚本等)
- YAML配置: 40+个 (配置、数据、测试)
- JSON文件: 20+个 (模型配置、令牌化器等)

### 文档与资源
- 笔记: 1个DOCX文档 (22.7 MB)
- 微调实战文本: 4个TXT文件 (共591 KB)
- BERT模型资源: 1个ZIP文件 (382.2 MB)
- 项目压缩包: 4个ZIP文件 (各项目阶段)
- 微调相关资源: 4个ZIP文件 + 其他配置

---

## 使用指南

### 快速开始
1. 查看Day 01视频了解Rasa框架基础
2. 下载rasa_nlu_0319.zip并解压
3. 按照视频指引配置Rasa环境
4. 逐步完成Day 02-04的功能实现

### 关键文件路径
- NLU示例: `/day01/rasa_nlu_0319/`
- CALM示例: `/day02/rasa_calm_0319/`
- 完整项目: `/day03/rasa_ecs_0319/` → `/day04/rasa_ecs_0319/`
- 微调资料: `/day04/微调相关/`

### 学习建议
1. 按顺序观看视频，理解架构演进
2. 关注代码实现细节，特别是Action部分
3. 理解Domain和Flow的配置逻辑
4. 实践微调流程，验证模型效果

