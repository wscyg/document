# 第 2 章：GPT-1 —— 无标注数据的炼金术（完整版 · 可直接复制）

> 本章目标：你不仅要“知道 GPT-1 是啥”，而是要能从 **问题 → 失败 → 突破 → 推导 → 实验 → 练习** 的链条，把 **“为什么是 next-token + Decoder-only + 预训练/微调范式”** 这件事重新推导出来，并能写出最小可跑代码。

---

## 2.0 本章路线图（你将重新发明的东西）

你将依次解决 6 个问题：

1. **数据**：标注数据贵到离谱，怎么办？
2. **任务**：不需要标注、又能学通用语言能力的任务是什么？
3. **架构**：任务对模型结构提出什么硬性约束？为什么是 Decoder-only？
4. **数据工程**：如何把海量文本高效喂给模型？（BPE + packing + mask）
5. **训练工程**：如何训练不炸？如何验证自己真的在学语言规律？
6. **使用方式**：预训练后如何迁移到下游任务？为什么微调要分学习率？

---

# 2.1 问题：NLP 的“标注税”把人逼疯

## 2.1.1 你想做的事情都要标签

- 情感分析：每条评论都要“正/负”标签  
- 问答：要问题-答案对  
- 摘要：要长文-摘要对  
- 翻译：要平行语料（两种语言对齐）

**痛点**：每个任务都像“重新造轮子”，因为数据格式不同、标签不同、目标不同。  
而且标注不仅贵，还慢，且不可扩展。

> 💀 绝望时刻  
> 互联网文本多到爆炸，但我们“用不上”，因为没人给它贴标签。  
> 这就像站在大海边，却因为没有桶而渴死。

---

## 2.1.2 第一波失败：多任务从零训练（传统监督学习）

**错误尝试**：  
- 为每个任务单独训练一个模型  
- 或者做多任务监督学习（任务 A、B、C 都有标签）

**致命缺陷**：  
1. **标签仍然是瓶颈**：多任务也只是在“换一种方式交标注税”  
2. **泛化很差**：任务外的能力（常识、世界知识）学不到  
3. **成本线性增长**：任务越多，标注越多、工程越复杂

> 🎯 思考 2.1  
> 如果你只有“无标注文本”，你会设计什么训练目标？  
> 目标必须满足：  
> 1）不需要人工标签；2）逼迫模型学习语言结构；3）最好还能生成。

---

# 2.2 失败：无监督 ≠ 无目标，任务选错就白训练

## 2.2.1 常见错误方向 A：自编码重构（AutoEncoder）

**想法**：输入句子 → 编码 → 解码 → 重构原句  
类似传统 AutoEncoder。

**致命缺陷**：  
- 容易学成“复制机器”：只要记住局部模式就够了  
- 对生成不自然：生成时没有“逐 token 续写”的训练习惯  
- 训练/推理不一致：训练时能看到完整输入，生成时不行

---

## 2.2.2 常见错误方向 B：判别式代理任务（分类/排序）

比如：判断句子是否通顺、判断两句是否相邻（NSP 一类）。

**致命缺陷**：  
- 学到的能力偏“判别”，不天然支持“生成”  
- 任务设计很脆弱：代理任务的偏差会把模型带偏（学会“投机”）

---

# 2.3 突破：把“语言理解”变成一个不需要标签的终极考试

## 2.3.1 一句话的天才想法：**预测下一个词（Next-token Prediction）**

给定前文：

\[
x_1, x_2, \dots, x_t
\]

预测：

\[
x_{t+1}
\]

训练目标（最大似然）：

\[
\max_\theta \sum_{t=1}^{T-1}\log p_\theta(x_{t+1}\mid x_{\le t})
\]

等价的最小化交叉熵损失：

\[
\mathcal{L} = -\sum_{t=1}^{T-1}\log p_\theta(x_{t+1}\mid x_{\le t})
\]

> 📌 金句  
> “预测下一个词”看似幼稚，实际上逼你学会语法、语义、常识、推理——因为预测准确必须全都懂一点。

---

## 2.3.2 为什么它是“通用能力”的强约束？

为了预测得准，你不得不：

- 学语法：`The cat ... was` 单复数一致  
- 学语义：`sat on` 后面更可能是地点/物体  
- 学常识：`drink` 通常需要液体  
- 学指代：`it` 指代前文实体  
- 学结构：段落、标题、引用、列表等格式规律  
- 学世界知识：人物、地名、事件、术语（来自语料）

**关键**：这些都不需要标签，文本本身就是监督信号。

---

## 2.3.3 和“完形填空（MLM）”对比：为什么 GPT-1 选单向？

| 任务 | 典型代表 | 优点 | 缺点 |
|---|---|---|---|
| MLM（随机遮住词再预测） | BERT | 双向上下文强 | 生成不自然；训练-生成不一致 |
| Next-token（自回归） | GPT | 天然就是生成；训练-推理一致 | 单向信息，理解任务可能弱一点 |

**GPT-1 的历史定位**：它瞄准的是“预训练能迁移 + 能生成”的通用路线。

---

# 2.4 推导：任务决定架构，Decoder-only 不是“拍脑袋”

## 2.4.1 硬性约束 1：不能偷看未来（因果性）

预测 \(x_{t+1}\) 时，模型只能用 \(x_{\le t}\)。  
所以注意力必须是 **下三角**：

```
允许注意的区域（1=可看，0=不可看）
t=1: 1 0 0 0 0
t=2: 1 1 0 0 0
t=3: 1 1 1 0 0
...
```

数学上：令 mask \(M\in\{0,1\}^{L\times L}\)，  

\[
M_{ij}=1 \;\text{当且仅当}\; j\le i
\]

softmax 前把不可看的位置置为 \(-\infty\)：

\[
\text{scores}_{ij}=
\begin{cases}
\frac{q_i k_j^\top}{\sqrt{d_k}}, & M_{ij}=1\\
-\infty, & M_{ij}=0
\end{cases}
\]

> ⚗️ 工程玄学 2.1  
> mask 不能填 0，要填 `-inf`，否则 softmax 后仍有概率质量泄漏。

---

## 2.4.2 硬性约束 2：不需要 Encoder，不需要 Cross-Attention

Next-token 是纯“语言模型”任务：输入就是要续写的文本本身。  
没有“源序列/目标序列”的配对结构，因此：

- 不需要 Encoder（没地方 encode）  
- 不需要 Cross-Attention（没 encoder 输出可 cross）

> 📌 结论  
> **Next-token + 因果掩码 → Decoder-only 是推导出来的必然结构**。

---

## 2.4.3 📐 形状检查站 2.1（Decoder-only 的最小张量流）

设：
- B=batch size  
- L=上下文长度  
- D=d_model  
- H=注意力头数  

输入 token id：
- `input_ids`: `[B, L]`

embedding 后：
- `x`: `[B, L, D]`

QKV 投影：
- `Q,K,V`: `[B, L, D]`

分头：
- `Q,K,V`: `[B, H, L, D/H]`

注意力分数：
- `scores`: `[B, H, L, L]`

输出：
- `attn_out`: `[B, L, D]`

最终 logits（词表大小 Vocab）：
- `logits`: `[B, L, Vocab]`

---

# 2.5 数据工程（一）：如何把文本喂进模型（Batch 的真实难点）

## 2.5.1 失败：Padding 让 GPU 变成取暖器

**错误方案**：把每条句子 padding 到 batch 内最大长度。  
如果一个 batch 里同时有 10 token 和 1000 token：

- 10 token 的样本也要跑 1000 步  
- 计算/显存浪费巨大  
- 吞吐崩坏

---

## 2.5.2 突破：把短样本拼起来（Packing / Concatenation）

把多个短文本拼成一个长序列，充分利用上下文窗口：

```
doc1: A B C
doc2: D E F G
拼接: A B C <eod> D E F G <eod> ...
```

**关键难点**：doc2 的 token 不能“看见” doc1 的 token（否则跨文档泄漏）。

---

## 2.5.3 推导：Packing 需要“文档级掩码”（Document Mask）

我们有两种 mask：

1) **因果 mask**：防止看未来  
2) **文档 mask**：防止跨文档看过去

最终 mask = 两者 AND：

\[
M = M_{\text{causal}} \land M_{\text{doc}}
\]

### 文档 mask 构造（直觉）

如果 token i 属于文档 id `doc[i]`，token j 属于 `doc[j]`，  
则 i 只能看 j 当且仅当：

- j ≤ i（因果）
- doc[j] == doc[i]（同文档）

也就是：

\[
M_{ij} = (j \le i)\;\land\;(\text{doc}[j]=\text{doc}[i])
\]

---

## 2.5.4 📐 形状检查站 2.2（Packing 所需张量）

- `input_ids`: `[B, L]`
- `doc_ids`: `[B, L]`  （每个 token 的文档编号）
- `attn_mask`: `[B, 1, L, L]` 或 `[B, L, L]`（依实现）

> ⚗️ 工程玄学 2.2  
> 真正大规模训练时不会显式存 `[L,L]` 的 mask（太大），  
> 会用更巧的方式（block mask / packed attention / flash-attn 的 varlen 接口）。  
> 但你学习阶段先把逻辑写对。

---

# 2.6 数据工程（二）：词表设计——BPE 为什么几乎是必选项

## 2.6.1 两难：词级 vs 字符级

| 粒度 | 词表大小 | 序列长度 | OOV |
|---|---:|---:|---|
| 词级 | 大（几十万） | 短 | 严重（新词/错别字/专名） |
| 字符级 | 小（几百） | 很长 | 无 |

我们希望：
- 词表不要爆炸  
- 序列不要太长  
- OOV 不要严重  

---

## 2.6.2 突破：BPE（Byte Pair Encoding）——频率驱动的子词

**核心思想**：  
- 高频片段保留为一个 token（短序列、语义稳定）  
- 低频词拆成多个子词（避免 OOV）

BPE 的过程（高层描述）：

1. 把文本切成字符序列（或 byte 序列）  
2. 统计相邻符号对（bigram）出现频率  
3. 每次合并频率最高的一对，成为新符号  
4. 重复直到词表达到目标大小

> 🎯 思考 2.2  
> 为什么 BPE 会自然产生“词根/后缀”的 token？  
> 因为它们在语料里经常作为片段重复出现（频率驱动）。

---

## 2.6.3 GPT 系列常见做法：Byte-level BPE

把任意文本（包括 emoji、罕见字符）先转成 byte，再做 BPE。  
优点：
- 不会出现“无法编码”的字符  
- 词表更稳健

代价：
- 某些语言（如中文）可能被拆得更碎，需要更合适的数据/词表策略

---

# 2.7 训练工程：从“能跑”到“真的学到语言”

## 2.7.1 训练目标（再次强调）

输入：
- `input_ids` = `[x_1, x_2, ..., x_{L}]`

标签（右移一位）：
- `labels` = `[x_2, x_3, ..., x_{L+1}]`  
通常实现：`labels = input_ids[:, 1:]`，`inputs = input_ids[:, :-1]`

损失：

\[
\mathcal{L} = \text{CE}(\text{logits}_{t}, \text{labels}_{t})
\]

---

## 2.7.2 最小可跑实验：在 tiny 数据上训练一个“会续写”的小 GPT

### 实验目标（可验证）
1. loss 明显下降  
2. 生成文本从乱码变成“有点像样”  
3. 在重复结构上能学到规律（如括号匹配、简单算术模式、固定模板）

---

## 2.7.3 实验代码（PyTorch：最小 GPT 训练骨架）

> 说明：这是教学用最小实现，重点是“逻辑正确”。  
> 真正工程会用 flash-attn、fused ops、分布式、bf16 等。

```python
import math
import torch
import torch.nn as nn
import torch.nn.functional as F

class CausalSelfAttention(nn.Module):
    def __init__(self, d_model, n_heads, dropout=0.0):
        super().__init__()
        assert d_model % n_heads == 0
        self.d_model = d_model
        self.n_heads = n_heads
        self.d_head = d_model // n_heads

        self.qkv = nn.Linear(d_model, 3 * d_model, bias=False)
        self.out = nn.Linear(d_model, d_model, bias=False)
        self.drop = nn.Dropout(dropout)

    def forward(self, x, attn_mask=None):
        # x: [B, L, D]
        B, L, D = x.shape
        qkv = self.qkv(x)  # [B, L, 3D]
        q, k, v = qkv.chunk(3, dim=-1)  # each [B, L, D]

        # reshape to heads: [B, H, L, Dh]
        q = q.view(B, L, self.n_heads, self.d_head).transpose(1, 2)
        k = k.view(B, L, self.n_heads, self.d_head).transpose(1, 2)
        v = v.view(B, L, self.n_heads, self.d_head).transpose(1, 2)

        # scores: [B, H, L, L]
        scores = (q @ k.transpose(-2, -1)) / math.sqrt(self.d_head)

        if attn_mask is not None:
            # attn_mask: [1, 1, L, L] or [B, 1, L, L]
            scores = scores.masked_fill(attn_mask == 0, float("-inf"))

        probs = F.softmax(scores, dim=-1)
        probs = self.drop(probs)

        out = probs @ v  # [B, H, L, Dh]
        out = out.transpose(1, 2).contiguous().view(B, L, D)  # [B, L, D]
        out = self.out(out)
        return out

class MLP(nn.Module):
    def __init__(self, d_model, dropout=0.0):
        super().__init__()
        self.fc1 = nn.Linear(d_model, 4 * d_model)
        self.fc2 = nn.Linear(4 * d_model, d_model)
        self.drop = nn.Dropout(dropout)

    def forward(self, x):
        x = self.fc1(x)
        x = F.gelu(x)
        x = self.drop(x)
        x = self.fc2(x)
        return x

class Block(nn.Module):
    def __init__(self, d_model, n_heads, dropout=0.0):
        super().__init__()
        self.ln1 = nn.LayerNorm(d_model)
        self.attn = CausalSelfAttention(d_model, n_heads, dropout)
        self.ln2 = nn.LayerNorm(d_model)
        self.mlp = MLP(d_model, dropout)
        self.drop = nn.Dropout(dropout)

    def forward(self, x, attn_mask=None):
        # Pre-LN: 更稳定
        x = x + self.drop(self.attn(self.ln1(x), attn_mask=attn_mask))
        x = x + self.drop(self.mlp(self.ln2(x)))
        return x

class TinyGPT(nn.Module):
    def __init__(self, vocab_size, d_model=256, n_layers=4, n_heads=4, max_len=256, dropout=0.0):
        super().__init__()
        self.tok_emb = nn.Embedding(vocab_size, d_model)
        self.pos_emb = nn.Embedding(max_len, d_model)
        self.blocks = nn.ModuleList([Block(d_model, n_heads, dropout) for _ in range(n_layers)])
        self.ln_f = nn.LayerNorm(d_model)
        self.head = nn.Linear(d_model, vocab_size, bias=False)
        self.max_len = max_len

    def forward(self, input_ids, attn_mask):
        # input_ids: [B, L]
        B, L = input_ids.shape
        pos = torch.arange(L, device=input_ids.device).unsqueeze(0)  # [1, L]
        x = self.tok_emb(input_ids) + self.pos_emb(pos)  # [B, L, D]

        for blk in self.blocks:
            x = blk(x, attn_mask=attn_mask)

        x = self.ln_f(x)
        logits = self.head(x)  # [B, L, V]
        return logits

def causal_mask(L, device):
    # [1, 1, L, L]
    m = torch.tril(torch.ones(L, L, device=device))
    return m.view(1, 1, L, L)

@torch.no_grad()
def generate(model, prompt_ids, max_new_tokens, device, temperature=1.0, top_p=1.0):
    model.eval()
    ids = prompt_ids.clone().to(device)  # [1, L]
    for _ in range(max_new_tokens):
        ids_cond = ids[:, -model.max_len:]  # 截断到最大上下文
        L = ids_cond.size(1)
        m = causal_mask(L, device)
        logits = model(ids_cond, attn_mask=m)[:, -1, :]  # [1, V]
        logits = logits / max(temperature, 1e-6)
        probs = F.softmax(logits, dim=-1)

        # Top-p
        if top_p < 1.0:
            sorted_probs, sorted_idx = torch.sort(probs, descending=True)
            cumsum = torch.cumsum(sorted_probs, dim=-1)
            cutoff = cumsum > top_p
            cutoff[..., 0] = False
            sorted_probs[cutoff] = 0
            sorted_probs = sorted_probs / sorted_probs.sum(dim=-1, keepdim=True)
            next_id = torch.multinomial(sorted_probs, 1)
            next_token = sorted_idx.gather(-1, next_id)
        else:
            next_token = torch.multinomial(probs, 1)

        ids = torch.cat([ids, next_token], dim=1)
    return ids
```

---

## 2.7.4 验证你没写错：3 个最关键的 sanity checks

1) **Shift 对齐检查**：  
确保 labels 是 inputs 的右移。错一位，loss 也会下降但模型学的是“胡言乱语规律”。

2) **Mask 检查**：  
把 mask 去掉（允许看未来）训练会“更快下降”，但生成会崩（因为训练作弊）。  
你可以做对照实验：  
- 有 mask：loss 下降慢一点但生成靠谱  
- 无 mask：loss 下降快但生成时像失忆

3) **过拟合小数据检查**：  
在极小数据（如 1KB 文本）上应当能几乎过拟合到低 loss。  
过拟合不了 → 实现/数据 pipeline/优化器很可能有 bug。

---

# 2.8 预训练之后怎么“用”：微调范式（GPT-1 的第二个关键点）

## 2.8.1 问题：预训练任务和下游任务格式不一致

预训练：输入前文 → 预测下一个 token  
下游：输入句子 → 输出类别/答案/分数

如果直接把预训练模型拿来做分类：  
你得把“分类”翻译成“语言模型能做的事”。

---

## 2.8.2 突破：用“最后位置的隐藏状态”做任务头（Head）

把 GPT 主干当作特征提取器：

- 取最后一个 token 的隐藏向量 \(h_T\)
- 过一个线性层（分类头）得到 logits

```
GPT backbone
   ↓
h_T (last token)
   ↓
Linear head
   ↓
class logits
```

---

## 2.8.3 为什么“最后 token”能代表整句？

因为自回归 Transformer 在每个位置做注意力：  
最后位置在理论上可以看到前面所有 token（因果 mask 允许看过去）。  
所以 \(h_T\) 可以聚合整个序列的信息。

> 🎯 思考 2.3  
> 那如果句子很长，最后 token 代表性会不会变差？  
> 提示：注意力的路径长度为 1，但信息仍可能被“平均稀释”。

---

## 2.8.4 工程关键：微调学习率要分层（避免灾难性遗忘）

**常用经验**：

- 预训练主干：小 lr（例如 1e-5）  
- 新加 head：大 lr（例如 1e-3）

原因：  
- 主干已经学到通用语言知识，别“洗掉”  
- head 是随机初始化，需要快速学任务映射

---

# 2.9 实战：Packing + Document Mask 的“教学实现”

下面是一个“概念正确”的实现：把多个短样本拼成固定长度窗口，并构造 doc_mask。

> 注意：此实现生成了 `[L,L]` mask，适合教学/小规模。  
> 工业训练会用 block/varlen/flash-attn 更省内存的做法。

```python
import torch

def build_packed_batch(list_of_docs, block_size, pad_id, eod_id):
    """
    list_of_docs: List[List[int]] 每个 doc 是 token id 列表
    返回一个 packed 序列（长度 block_size）和 doc_ids
    """
    ids = []
    doc_ids = []
    cur_doc = 0
    for doc in list_of_docs:
        for t in doc:
            if len(ids) >= block_size:
                break
            ids.append(t)
            doc_ids.append(cur_doc)
        if len(ids) >= block_size:
            break
        # doc 结束插入 eod，且 eod 也属于当前 doc（也可以定义为特殊 doc）
        ids.append(eod_id)
        doc_ids.append(cur_doc)
        cur_doc += 1

        if len(ids) >= block_size:
            break

    # pad
    while len(ids) < block_size:
        ids.append(pad_id)
        doc_ids.append(-1)  # pad 用 -1

    return torch.tensor(ids), torch.tensor(doc_ids)

def build_causal_doc_mask(doc_ids):
    """
    doc_ids: [L]
    mask: [1, 1, L, L]
    规则：i 只能看 j 当且仅当 j<=i 且 doc[i]==doc[j] 且 doc[i]!=-1
    """
    L = doc_ids.size(0)
    i = doc_ids.view(L, 1)  # [L,1]
    j = doc_ids.view(1, L)  # [1,L]

    causal = torch.tril(torch.ones(L, L, dtype=torch.bool))
    same_doc = (i == j) & (i != -1) & (j != -1)
    mask = causal & same_doc
    return mask.view(1, 1, L, L)

# demo
docs = [
    [10,11,12],
    [20,21,22,23],
    [30]
]
ids, dids = build_packed_batch(docs, block_size=12, pad_id=0, eod_id=2)
mask = build_causal_doc_mask(dids)

print("ids:", ids.tolist())
print("doc_ids:", dids.tolist())
print("mask[0,0]:")
print(mask[0,0].int())
```

---

# 2.10 练习（必须做，做完你才真的掌握）

## 练习 2.1：任务设计（理解 next-token 的“强约束”）
1. 设计一个“看似无监督但其实会失败”的训练目标，并解释为什么它学不到通用语言能力。  
2. 再设计一个“比 next-token 更强或更弱”的目标，并分析权衡。

**提示**：从“训练-推理是否一致”“是否容易投机”“是否支持生成”去评估。

---

## 练习 2.2：实现检验（避免最常见 bug）
把你的 tiny GPT 跑起来后，做 3 个对照实验，并记录结果：
1. 去掉因果 mask：loss 曲线如何变化？生成质量如何变化？  
2. labels shift 错一位：loss 是否仍下降？生成会怎样？  
3. 把训练数据打乱 token 顺序（破坏语言结构）：loss 还能下降吗？生成会怎样？

你要写出结论：**哪些现象说明模型在学结构，哪些说明只是记忆/投机。**

---

## 练习 2.3：Packing 的严谨性
1. 用 2 个文档构造一个 packed 序列  
2. 检查 doc2 的第一个 token 是否能 attention 到 doc1 的 token  
3. 若能，说明 mask 错了；修复并写出你的 mask 逻辑

---

## 练习 2.4：BPE 的直觉训练（不要求写完整 BPE）
拿一小段文本，手工统计 bigram 的频率，做 3 次合并：  
- 你会发现哪些片段被合并？  
- 是否出现词根/后缀？  
- 你的合并是否依赖语义？还是纯频率？

写一句结论：**BPE 的“语言学结构”是统计涌现的，不是人为设计的。**

---

# 2.11 本章总结：GPT-1 做对了哪两件事？

1. **把学习目标从“任务标签”切换到“语言本身”**：next-token 让无标注数据变成监督信号  
2. **把迁移方式工程化**：预训练学通用表征，微调加头适配任务

最终逻辑链：

```
标注贵（问题）
   ↓
传统监督/代理任务（失败）
   ↓
next-token（突破：无标注监督信号）
   ↓
因果性约束 → Decoder-only（推导）
   ↓
BPE + packing + doc mask（数据工程）
   ↓
预训练 + 微调（使用范式）
```

> 📌 金句  
> GPT-1 的革命性不在于“模型大”，而在于：**把无标注文本变成可训练的监督信号，并把迁移变成可复用的工程套路。**
