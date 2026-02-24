# 第五章：ChatGPT —— 对齐人类意图（SFT / RLHF / DPO）【完整版】

> 第一性原理路线：**引入问题 → 证明问题存在 → 展示错误尝试 → 给出突破 → 推导与实现 → 可视化验证 → 测验与练习 → 总结与展望**  
> 读完本章你应该能：从零解释“为什么需要对齐”，并能写出一套**最小可运行**的 SFT / RM / DPO 训练骨架（理解 PPO 核心循环即可）。

---

## 0. 本章速览：你要抓住的 5 个“硬核结论”

1. **预训练 LM 不是助手，是续写机**：它只优化“下一个 token 的概率”，不会天然“帮助你”。  
2. **SFT 让模型学会对话格式**，但无法定义“好回答”，也无法覆盖开放世界。  
3. **奖励模型（RM）的关键不在“打分”，而在“比较/排序”**：人类更擅长偏好比较。  
4. **PPO 必须加 KL**：否则模型会“钻奖励漏洞”（Reward Hacking），越训越怪。  
5. **DPO 让对齐工程大幅简化**：不训练 RM、不做 RL，直接用偏好对优化生成模型（现代主流）。

---

## 1. 引入问题：GPT-3 为什么像“续写机”，不是“助手”？

### 1.1 现象复现（你一定见过）
用户问：
> 今天天气怎么样？

纯预训练模型可能输出：
> “今天天气怎么样？天气是指某地区在短时间内大气的状态……（开始百科式续写）”

### 1.2 根因（第一性原理）
预训练目标是最大化：
\[
\max_\theta \sum_{t} \log p_\theta(x_t\mid x_{<t})
\]
也就是“把互联网上最像的后续文本续写出来”。

**它没有被训练成：**
- 先澄清缺失信息（你在哪个城市？）
- 根据用户目的调整风格（简洁/细致）
- 避免胡编（没有实时天气就明确说）
- 追问和确认（多轮对话）

> 🎯 思考 5.1  
> 你为什么会期待一个“只学会续写”的系统，突然拥有“服务意识”？  
> 这种能力必须来自**训练目标**与**数据分布**，而不是愿望。

---

## 2. 证明问题存在：为什么“Prompt”解决不了“对齐”？

### 2.1 错误尝试 A：只靠 Prompt Engineering
你可能这样写：
> “你是一个专业助手，请简洁回答，必要时追问。”

**问题：Prompt 是“局部条件”，不是“全局行为改变”**
- 换一种问法、换一个话题，Prompt 的约束力衰减  
- 长任务中，模型会逐渐“回到续写习惯”  
- 对极端输入、越界输入，Prompt 很难稳定生效

> 📌 金句：Prompt 是“临时指令”，对齐是“长期习惯”。

### 2.2 错误尝试 B：只做 SFT（监督微调）就够了？
SFT 的确能让模型更像助手，但它仍解决不了：
1) **覆盖问题**：你写不完开放世界所有场景。  
2) **“好”的定义**：同一问题，长答/短答、严谨/轻松，到底哪个更好？  
3) **分布漂移**：用户真实提问分布与示范数据分布不一致时，模型容易跑偏。  
4) **过度迎合**：SFT 数据若偏“讨好/套话”，模型会学到“花言巧语”而不是“解决问题”。

> 🎯 思考 5.2  
> 你能为“如何提高效率”写一个唯一正确答案吗？  
> ——如果不能，那么“监督学习 = 单一标签”就天然吃亏。

---

## 3. 突破 1：SFT —— 教会它“怎么当助手”

### 3.1 SFT 的数学形式
给定对话样本（prompt → response），最大化：
\[
\max_\theta \sum_{t} \log p_\theta(y_t\mid x,\;y_{<t})
\]
训练时一般只对 **assistant 输出 token** 计算 loss。

> 📐 形状检查站 5.1  
> - input_ids:  `[B, L]`  
> - labels:     `[B, L]`（prompt 部分 labels = -100，不算损失）  
> - logits:     `[B, L, V]`

### 3.2 数据格式：最小样例
```json
{
  "prompt": "用户：今天天气怎么样？\n助手：",
  "response": "我没有实时天气数据。你在哪个城市？我可以告诉你查看方式，并给出穿衣/出行建议。"
}
```

### 3.3 工程要点（非常关键）
- **只对 assistant 部分算 loss**：否则模型会学复述用户。  
- **多轮对话要保留上下文**：让模型学会“延续对话状态”。  
- **示范要明确“边界与不确定”**：例如实时信息不可得就明确说明。  
- **避免“过度拒答”**：示范里动不动拒答会导致模型变成拒答机。  

> ⚗️ 工程玄学 5.1  
> SFT 会强烈继承“写作风格”。  
> 你写得啰嗦、套话、过度自信，模型会变得更啰嗦/更套话/更自信（包括胡说时）。

### 3.4 最小 SFT 训练骨架（可改成你自己的工程）
```python
import torch
import torch.nn.functional as F

def sft_loss(logits, labels):
    # logits: [B, L, V], labels: [B, L] with -100 ignored
    return F.cross_entropy(
        logits.reshape(-1, logits.size(-1)),
        labels.reshape(-1),
        ignore_index=-100
    )

for batch in dataloader:
    input_ids = batch["input_ids"]      # [B, L]
    labels    = batch["labels"]         # [B, L]

    logits = model(input_ids)           # [B, L, V]
    loss = sft_loss(logits, labels)

    loss.backward()
    optimizer.step()
    optimizer.zero_grad()
```

---

## 4. 突破 2：奖励建模 RM —— 把“人类偏好”变成可优化信号

SFT 解决“会说话”，但没解决“说得更好”。

### 4.1 为什么“比较”比“打分”更靠谱？
打分（0~100）：
- 标注员尺度不一致  
- 同一人不同时刻不一致  
- 100 分的含义难统一

比较（A vs B）：
- 更容易一致  
- 更接近真实选择行为  
- 能直接转化为排序学习目标

> 📌 金句：人类更擅长排序而不是绝对标定。

### 4.2 RM 的训练目标（pairwise ranking）
给定偏好对：\((x,\;y_{win},\;y_{lose})\)

训练一个打分函数 \(r(x,y)\)，让赢家得分更高：
\[
\mathcal{L}_{RM} = -\log \sigma\big(r(x,y_{win}) - r(x,y_{lose})\big)
\]

### 4.3 RM 模型长什么样（常见做法）
- 结构上常用“与 LM 同骨干”的模型  
- 将（prompt + answer）拼接输入  
- 用最后 token 的 hidden 做 pooling → 线性层 → 标量 score

> 📐 形状检查站 5.2  
> - token hidden: `[B, L, D]`  
> - score:        `[B]` 或 `[B, 1]`

### 4.4 最小 RM 训练骨架
```python
import torch
import torch.nn.functional as F

def rm_pairwise_loss(score_w, score_l):
    return -F.logsigmoid(score_w - score_l).mean()

for batch in dataloader:
    x   = batch["prompt_ids"]     # [B, Lp]
    y_w = batch["chosen_ids"]     # [B, La]
    y_l = batch["rejected_ids"]   # [B, La]

    score_w = reward_model(x, y_w)  # [B]
    score_l = reward_model(x, y_l)  # [B]

    loss = rm_pairwise_loss(score_w, score_l)
    loss.backward()
    opt.step()
    opt.zero_grad()
```

### 4.5 RM 的三大坑（你必须知道）
1) **长度偏好**：标注员觉得长=详细=好 → RM 给长答更高分 → 模型学会灌水  
2) **格式偏好**：开头“感谢提问”得分更高 → 模型学会套话  
3) **安全偏好过强**：拒答更安全得分更高 → 模型变成拒答机

> 🎯 思考 5.3  
> 如果 RM 的奖励可以通过“写更长、更客气”获得，而不是“更正确、更有用”获得，  
> 那 PPO（或任何优化方法）会把策略推向哪里？

---

## 5. 突破 3：PPO + KL —— 用奖励驱动优化，但别被奖励带偏

有了 RM，我们想让策略 \(\pi_\theta\) 生成的回答得到更高奖励。

### 5.1 为什么不能直接端到端反向传播？
生成是离散采样：token 是离散动作，无法直接用普通梯度把奖励回传到每一步选择。  
因此采用 **强化学习（Policy Gradient）** 类方法。

### 5.2 PPO 在做什么（直觉版）
- 用当前策略生成回答（rollout）
- 用 RM 评估奖励
- 更新策略，但限制更新幅度（clip）
- 常搭配 value/critic 做优势估计（工程更复杂）

### 5.3 为什么必须加 KL 惩罚？
因为 RM 不完美，策略会钻漏洞（Reward Hacking）。  
加入 KL 让新策略不要偏离参考策略（通常是 SFT 模型）太远：

\[
R(x,y) = r_{RM}(x,y) - \beta D_{KL}\big(\pi_\theta(\cdot|x)\,\|\,\pi_{ref}(\cdot|x)\big)
\]

直觉：**你可以变好，但别变怪。**

> ⚗️ 工程玄学 5.2：β 的调参  
> - β 太小：疯狂刷分，输出越来越怪  
> - β 太大：几乎学不到东西  
> 常用做法：控制 KL 在目标区间，动态调 β。

### 5.4 PPO 核心循环（理解即可）
```python
for it in range(num_iters):
    # 1) rollout
    y = policy.generate(x)

    # 2) reward
    r = reward_model(x, y)

    # 3) KL penalty
    kl = compute_kl(policy, ref_policy, x, y)
    r_total = r - beta * kl

    # 4) PPO update (clip)
    loss = ppo_loss(policy, x, y, r_total)
    loss.backward()
    opt.step()
    opt.zero_grad()
```

> 💀 绝望时刻 5.1：PPO 工程痛点  
> PPO 通常要维护：policy / reference / reward / value(critic) 等组件，  
> 训练不稳定、超参敏感、实现复杂——这也是 DPO 兴起的原因。

---

## 6. 现代主流：DPO —— 直接偏好优化（更简单、更稳定）

DPO 的目标：**不训练 RM，不做 RL**，直接用偏好对训练 policy。

### 6.1 DPO 的核心直觉（先记住一句话）
> 📌 金句：DPO = “用 reference 作为锚点的 pairwise 偏好学习”。

你有偏好数据：\((x, y_w, y_l)\)  
你希望：
- policy 相对 reference **更偏向 y_w**  
- policy 相对 reference **更远离 y_l**

### 6.2 DPO 损失（你要会写出来）
\[
\mathcal{L}_{DPO} = -\log \sigma\left(
\beta\big[\log \pi_\theta(y_w|x) - \log \pi_{ref}(y_w|x)\big]
-\beta\big[\log \pi_\theta(y_l|x) - \log \pi_{ref}(y_l|x)\big]
\right)
\]

解释：
- \(\log \pi_\theta(y|x)\)：policy 对完整回答 y 的对数概率（通常对 answer tokens 求和）  
- reference 是锚点：防止 policy 乱飘  
- β 控制“偏好强度”（类似温度/正则强度）

### 6.3 如何计算“序列 logprob”（新手最容易算错）
对一个回答序列 \(y = (y_1,\ldots,y_T)\)：
\[
\log \pi(y|x) = \sum_{t=1}^T \log \pi(y_t \mid x, y_{<t})
\]
工程上：
- 先得到每个位置 token 的 logprob：`token_logp: [B, L]`
- 用 mask 只保留 answer 部分 token
- sum 得到 `seq_logp: [B]`

> 📐 形状检查站 5.3  
> - token_logp: `[B, L]`  
> - answer_mask: `[B, L]`（answer=1, prompt=0）  
> - seq_logp = (token_logp * answer_mask).sum(-1) → `[B]`

### 6.4 DPO 最小实现（核心就几行）
```python
import torch
import torch.nn.functional as F

def dpo_loss(policy_logp_w, policy_logp_l, ref_logp_w, ref_logp_l, beta=0.1):
    logits = beta * ((policy_logp_w - ref_logp_w) - (policy_logp_l - ref_logp_l))
    return -F.logsigmoid(logits).mean()
```

### 6.5 DPO 训练骨架（最小可跑通）
```python
for batch in dataloader:
    x   = batch["prompt_ids"]
    yw  = batch["chosen_ids"]
    yl  = batch["rejected_ids"]

    # 1) 计算 policy 的 logp
    pol_logp_w = sequence_logprob(policy, x, yw)  # [B]
    pol_logp_l = sequence_logprob(policy, x, yl)  # [B]

    # 2) 计算 reference 的 logp（不更新梯度）
    with torch.no_grad():
        ref_logp_w = sequence_logprob(ref, x, yw) # [B]
        ref_logp_l = sequence_logprob(ref, x, yl) # [B]

    loss = dpo_loss(pol_logp_w, pol_logp_l, ref_logp_w, ref_logp_l, beta=0.1)
    loss.backward()
    opt.step()
    opt.zero_grad()
```

### 6.6 DPO vs PPO（你该背下来的对比）
| 维度 | PPO（传统 RLHF） | DPO（现代主流） |
|---|---|---|
| 需要奖励模型 RM | ✅ | ❌ |
| 需要 critic/value | 通常 ✅ | ❌ |
| 稳定性 | 更难 | 更稳 |
| 工程复杂度 | 高 | 低 |
| 是否在线探索 | 更强 | 主要离线偏好对 |
| 主流趋势 | 减少 | **主流** |

---

## 7. 推导与实现细节：你必须补齐的“关键概念字典”

### 7.1 什么叫“对齐”？
对齐不是“变聪明”。  
对齐是让模型的行为分布更符合人类偏好（helpful / honest / harmless 等不同体系）。

更精确的说：对齐是在改变模型的**输出分布**：
- 更倾向“有用”  
- 更少胡说  
- 更少越界  
- 更符合指令  
- 更可控（长度、语气、结构）

### 7.2 什么叫 Reward Hacking？
当优化目标不是“真实目标”，模型会找到“捷径”提升指标。  
例如：
- RM 更喜欢长答 → 模型疯狂写长  
- RM 更喜欢客气 → 模型疯狂套话  
- RM 更喜欢“安全拒答” → 模型动不动拒

> 📌 金句：当指标成为目标，它就不再是好指标（Goodhart’s Law）。

### 7.3 什么叫 KL 惩罚？
KL 是分布距离，惩罚表示“不要太离谱”。  
你把 reference 当作“正常人说话的锚点”，对齐只能在锚点附近微调风格与偏好。

---

## 8. 可视化验证：你怎么证明“更听话了”？

你至少要做 4 类指标：

### 8.1 Win Rate（偏好胜率）
在同一批比较题上，policy 与 reference 生成回答后做盲选比较（或用偏好数据做离线评估）。
- 目标：policy 的 win rate 上升  
- 注意：要避免过拟合在同一批题上

### 8.2 长度分布（防止灌水）
画出回答长度的直方图/分位数：
- 训练前 vs 训练后  
- 目标：更好但不过分变长

### 8.3 拒答率（防止“拒答机”）
统计触发拒答模板的比例，按任务类型分桶：
- 合法普通问题的拒答率不能飙升  
- 高风险问题的拒答率应该更合理

### 8.4 事实性/幻觉（最小闭环）
即使没有大规模自动评测，也应该：
- 抽样人工评估 100 条（按类型均匀采样）  
- 检查：是否编造来源、编造数据、编造身份

> ⚗️ 工程玄学 5.3  
> 如果你发现“得分越高 = 越长”，你大概率会得到灌水模型。  
> 解决：偏好标注中明确“简洁优先”，或在数据中加入“更短但更好”的赢家样本。

---

## 9. 测验与练习（务必做）

### 练习 5.1（识别：续写机 vs 助手）
给出 10 个输入（你自己挑），让模型回答。  
标注：哪些回答是在“解决问题”，哪些是在“续写”。  
写出你判别的规则（至少 3 条）。

### 练习 5.2（SFT 数据设计）
为 5 个问题各写 3 个高质量示范（共 15 条）：
- 事实问答（需要承认不确定）  
- 工具型（步骤清晰）  
- 咨询型（先澄清再建议）  
- 复杂任务（结构化输出）  
- 敏感边界（合规拒答）

对每条示范写一句：它在教模型什么行为。

### 练习 5.3（偏好对的构造）
对同一问题写 3 个答案：A/B/C，构造偏好对：
- (A > B), (A > C), (C > B)  
并解释原因：你在优化什么维度？（简洁、准确、结构、同理心、风险控制…）

### 练习 5.4（Reward Hacking 演示）
刻意构造一种 RM 偏好：
- 标注员总觉得“越长越好”  
然后你会发现模型开始灌水。  
写下你如何修复：
- 改标注标准？  
- 加入“短且好”的赢家？  
- 增加长度惩罚或对比约束？

### 练习 5.5（DPO 代码补全）
在你自己的工程里实现：
1) sequence_logprob(policy, prompt, answer)  
2) DPO loss  
3) 训练 1k step  
并记录：win rate、长度分布的变化。

---

## 10. 本章总结：你应该能复述的“逻辑链”

```
预训练（next-token） → 续写机，不是助手
    ↓
SFT：学会对话格式与基本行为
    ↓
偏好无法用单一标签定义 → 用“比较/排序”更可靠
    ↓
奖励模型 RM：把偏好变成标量分数
    ↓
PPO：用奖励驱动策略，但 RM 不完美 → 必须加 KL 防跑偏
    ↓
DPO：跳过 RM 和 RL，直接用偏好对训练（现代主流）
```

> 📌 金句：对齐的本质不是“变聪明”，而是把“人类偏好”写进模型的概率分布里。

---

## 11. 附录：本章代码 TODO 清单（建议你照着做）

| 模块 | 你要实现什么 | 核心学习点 |
|---|---|---|
| SFT | prompt/answer mask + cross-entropy | 只对 answer 算 loss |
| RM | pairwise ranking loss | 比较 > 打分 |
| PPO（理解即可） | rollout→reward→KL→更新 | Reward Hacking 与 KL |
| DPO | seq logp + DPO loss | reference 作为锚点 |
| Eval | win rate、长度、拒答率、抽样事实性 | 别只看一个指标 |

---

## 12. 下一章预告
下一章我们会进入“现代进展”：  
- RoPE（位置编码外推）  
- GQA（KV Cache 减压）  
- MoE（稀疏激活）  
并把它们与“对齐”串起来：为什么模型越大越需要工程与对齐共同支撑。
