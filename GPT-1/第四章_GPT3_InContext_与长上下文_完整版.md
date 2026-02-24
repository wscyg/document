# 第四章：GPT-3 —— In-context Learning 与长序列工程危机（完整版·可复制）

> 《手撕 GPT：从第一性原理重新发明生成式智能》  
> **本章目标**：你不仅要“知道 GPT-3 做了什么”，而是要能从 **问题 → 失败 → 突破 → 推导 → 实验 → 练习**，把 *In-context Learning*、*注意力的 O(n²) 危机*、*FlashAttention*、*KV Cache*、*数据配比* 这一整条链条重新推出来，并亲手写出可运行的核心代码。

---

## 本章你将得到什么

你会在本章完成这三件事：

1. **把 In-context Learning 从“现象”变成“机制”**  
   你将理解：为什么“不给梯度、不更新权重”模型也能在上下文里“学会”任务（提示：注意力 = 软编程解释器）。

2. **把长上下文从“概念”变成“工程账本”**  
   你会手算：注意力矩阵、激活、KV cache 到底吃多少显存，为什么“不是算不动，而是搬不动”。

3. **亲手实现两个推理加速支柱**  
   - KV Cache（自回归生成从 O(n²) → O(n)）
   - FlashAttention 的“为什么能省显存”（理解 online softmax 的关键思想，并用 PyTorch 的 SDPA 实操）

---

## 本章符号与标记

| 标记 | 含义 |
|---|---|
| 🎯 思考 | 先停下来想，再看答案 |
| 📐 形状检查站 | 张量维度追踪（防止你写炸） |
| ⚗️ 工程玄学 | 实战经验：这些细节不做，模型就会慢/炸/不收敛 |
| 💀 绝望时刻 | 历史上的“卡死点”：为什么必须换思路 |
| 🔬 数据视角 | 数据工程/采样/清洗与训练动态 |

---

# 4.1 问题：为什么 GPT-3 会“在上下文里学习”？

## 4.1.1 现象：不更新权重也能学会任务

你给它几条示例，它就像学会了规则：

```
输入：
great: 好极了
terrible: 糟透了
wonderful:

输出：
太棒了
```

没有微调，没有梯度下降。**权重完全没变**。这叫 **In-context Learning（ICL）**。

> 🎯 思考 4.1  
> 传统机器学习里，“学习”意味着参数更新。现在参数不更新，它凭什么“学会”？  
> 你能提出 3 个解释猜想吗？  
> - A：它在记忆数据库里检索？  
> - B：它在上下文里做某种“匹配”或“映射”？  
> - C：它其实只是统计续写，看起来像学习？

---

## 4.1.2 失败尝试：把 ICL 当作“真正学习”会出什么问题？

如果你把它当成“训练时学到新知识”，你会得出错误结论：

- 错误结论 1：它能永久记住你给的示例（并不会）
- 错误结论 2：它能在对话间迁移你教的规则（通常不稳定）
- 错误结论 3：它会像梯度学习那样逐步变强（不会，它只是每次输入都重新“算”一遍）

> 💀 绝望时刻  
> 如果 ICL 真的是学习，那它应该像人一样“越做越熟练”。  
> 但你会发现：**同一个任务**，只要 prompt 换个格式，它可能立刻“不会了”。  
> 这说明：它在做的更像 **解释/执行**，而不是 **参数更新式学习**。

---

## 4.1.3 突破：注意力 = “软编程解释器”

把上下文想成一个 **临时代码**：

- 示例（few-shot examples）= 程序（program）
- 新输入（query）= 数据（data）
- 自注意力 = 解释器（interpreter）

模型通过注意力，在推理时“动态选择”：
- 该从哪些示例位置取信息
- 该把哪些 token 对齐起来
- 该把映射规律“复制”到新输入上

> 📌 金句  
> **ICL 的本质：不是学会规则，而是用注意力在上下文里执行规则。**

---

## 4.1.4 推导：为什么注意力能做到“软执行”？

我们只看 decoder-only 的一个 block 的注意力：

\[
\text{Attn}(Q,K,V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V
\]

对于新输入 token（例如 "wonderful" 的位置），它的 Query 会对整段上下文的 Keys 做匹配：

- 如果它发现示例里存在类似结构 `word: 翻译`
- 它会把注意力集中到示例里“对应的翻译 token 区域”
- 通过加权求和把“翻译风格/格式/映射”注入当前 hidden state
- 最终在输出层把这种规律转成下一个 token 的概率

> 🎯 思考 4.2  
> ICL 更像：  
> - (1) KNN 检索 + 模板填充？  
> - (2) 通过注意力做序列对齐 + 复制？  
> - (3) 在隐空间里做线性回归/分类器？  
> 你更倾向哪个？为什么？  
> （提示：近年来有很多研究把 ICL 类比成“隐式学习器”，但工程上你要抓住可操作的机制：注意力对齐与复制。）

---

# 4.2 规模与上下文：为什么 GPT-3 必须更大？

## 4.2.1 规模表（核心直觉：大到足以装下“解释器能力”）

| 指标 | GPT-2 | GPT-3 |
|---|---:|---:|
| 参数量 | 1.5B | 175B |
| 上下文长度 | 1024 | 2048 |
| 训练数据规模 | ~40B tokens 级 | 数百B tokens 级 |

> 🎯 思考 4.3  
> GPT-2 也有注意力，为什么 ICL 在 GPT-2 上弱很多？  
> 你可以从这三方面解释：  
> - 模型容量（表达复杂“程序”的能力）  
> - 数据多样性（见过足够多的“任务格式”）  
> - 优化动态（大模型更容易形成“可组合模块”）

---

# 4.3 💀 长上下文危机：注意力的 O(n²) 不是“慢”，而是“炸”

## 4.3.1 失败：把注意力矩阵完整算出来

注意力最致命的张量：

- scores / attn_probs：`[B, H, L, L]`

这意味着 L 翻倍，显存与计算都 **4 倍**（平方增长）。

### 注意力矩阵大小表（只看 L×L）

| L | L² |
|---:|---:|
| 2K | 4,194,304 |
| 8K | 67,108,864 |
| 32K | 1,073,741,824 |
| 128K | 16,384,000,000+ |

> 📐 形状检查站 4.1  
> ```
> attn_probs: [B, H, L, L]
> 例：B=1, H=32, L=32K
> 元素数 = 1 * 32 * 32768 * 32768 ≈ 34,359,738,368
> FP16（2 bytes）仅这一项显存 ≈ 64 GB
> ```
>
> 你还没算 Q/K/V、FFN 中间激活、梯度、优化器状态……

**结论**：不是“算得慢”，是“存不下”。

---

## 4.3.2 突破：问题本质是“内存墙”，不是算力

GPU 两级主要存储：
- **HBM（显存）**：大，但带宽有限
- **SRAM（片上缓存）**：小，但非常快

标准注意力做了大量“写回 HBM 再读回来”的步骤：

1) 算 `QK^T` → 写到 HBM  
2) 读回来做 softmax → 再写回 HBM  
3) 读回来乘 V → 再写回 HBM

> 📌 金句  
> **注意力的瓶颈是内存搬运，不是 FLOPs。**

---

# 4.4 FlashAttention：如何把注意力从 O(L²) 显存变成 O(L)

## 4.4.1 失败：你以为省显存就是“不存 attention matrix”

没错，但你得解决一个问题：  
softmax 需要全行归一化：

\[
\text{softmax}(s_i)=\frac{e^{s_i}}{\sum_j e^{s_j}}
\]

如果你分块算 `QK^T`，你怎么在不知道整行最大值/总和的情况下，正确算 softmax？

---

## 4.4.2 突破：Online Softmax（分块但保持数值正确）

softmax 的数值稳定写法：

\[
\text{softmax}(s)_i=\frac{e^{s_i-m}}{\sum_j e^{s_j-m}},\quad m=\max_j s_j
\]

Online 的关键：你可以一块一块更新：
- 当前块的最大值 `m_new = max(m_old, max(block))`
- 同步更新归一化分母 `l_new = l_old * exp(m_old - m_new) + sum(exp(block - m_new))`

于是你不用存整行 `scores`，只要维护每行的 `(m, l)` 两个标量状态，就能边扫边算。

> ⚗️ 工程玄学 4.1  
> FlashAttention 的真正价值：  
> - **不把 `[L, L]` 的 attention matrix 写回 HBM**  
> - 只把最终 output 写回  
> - 让计算发生在 SRAM 里  
> => 显存从 O(L²) 降到 O(L)，速度也显著提升

---

## 4.4.3 实验：用 PyTorch SDPA 体验“现代注意力”

PyTorch 2.0+ 提供 `scaled_dot_product_attention`，在支持的硬件/配置下会自动走更优化的路径（可能是 flash/mem-efficient/math）。

> 你不需要手写 CUDA，也能体验“为何现代必须用它”。

```python
import torch
import torch.nn.functional as F

def sdpa_attention(q, k, v, attn_mask=None, is_causal=False):
    # q,k,v: [B, H, L, Dh]
    return F.scaled_dot_product_attention(
        q, k, v,
        attn_mask=attn_mask,
        dropout_p=0.0,
        is_causal=is_causal
    )

# quick sanity
B,H,L,Dh = 2, 4, 128, 64
q = torch.randn(B,H,L,Dh, device="cpu")
k = torch.randn(B,H,L,Dh, device="cpu")
v = torch.randn(B,H,L,Dh, device="cpu")
out = sdpa_attention(q,k,v,is_causal=True)
print(out.shape)  # [2,4,128,64]
```

> 🎯 思考 4.4  
> 为什么 `is_causal=True` 这种 API 设计很重要？  
> 提示：它允许底层 kernel 直接融合 causal mask，而不是你先构造一个巨大 `[L,L]` mask。

---

# 4.5 KV Cache：自回归生成从 O(n²) → O(n)

## 4.5.1 问题：生成第 t 个 token，前 t-1 个 token 还要重复算吗？

自回归生成的朴素做法：

- 每一步都把 **整个序列**（prompt + 已生成 tokens）重新喂进去
- 于是 step=100 时你算了 100 次长度不断增长的注意力
- 总复杂度接近 O(n²)

> 💀 绝望时刻  
> 你会发现：生成越长，速度越来越慢。  
> 因为你在重复做“已经算过的事情”。

---

## 4.5.2 突破：K/V 不变，缓存起来

在 decoder-only 中：
- 过去 token 的 K/V 一旦算完就不会变
- 每一步新增一个 token，只需要算它的 Q（以及它自己的 K/V），再用新的 Q 去“查询”所有缓存的 K

于是每步从 **算一个完整 L×L** 退化成 **算 1×L**。

---

## 4.5.3 📐 形状检查站：KV Cache 的真实形状

以多头注意力为例：

- `past_k`: `[B, H, L_past, Dh]`
- `past_v`: `[B, H, L_past, Dh]`
- 新 token 的 `k_new/v_new`: `[B, H, 1, Dh]`
- 拼接后：`[B, H, L_past+1, Dh]`

---

## 4.5.4 实验：手写一个“最小 KV Cache”注意力（可跑）

> 说明：这是教学版。真正工程实现会更复杂（含 rotary、gqa、flash kernel 等），但核心思想完全一样。

```python
import math
import torch
import torch.nn as nn
import torch.nn.functional as F

def causal_mask(Lq, Lk, device):
    # [Lq, Lk] 下三角（允许看自己与过去）
    m = torch.ones(Lq, Lk, device=device).tril(diagonal=Lk-Lq)
    return m  # 1=keep, 0=mask

class TinySelfAttention(nn.Module):
    def __init__(self, d_model=128, n_heads=4):
        super().__init__()
        assert d_model % n_heads == 0
        self.d_model = d_model
        self.n_heads = n_heads
        self.dh = d_model // n_heads
        self.qkv = nn.Linear(d_model, 3*d_model, bias=False)
        self.out = nn.Linear(d_model, d_model, bias=False)

    def split_heads(self, x):  # x: [B,L,D]
        B,L,D = x.shape
        x = x.view(B, L, self.n_heads, self.dh).transpose(1,2)  # [B,H,L,Dh]
        return x

    def merge_heads(self, x):  # x: [B,H,L,Dh]
        B,H,L,Dh = x.shape
        x = x.transpose(1,2).contiguous().view(B,L,H*Dh)  # [B,L,D]
        return x

    def forward(self, x, past_k=None, past_v=None, use_cache=False):
        # x: [B,L,D]
        qkv = self.qkv(x)  # [B,L,3D]
        q, k, v = qkv.chunk(3, dim=-1)
        q = self.split_heads(q)  # [B,H,L,Dh]
        k = self.split_heads(k)
        v = self.split_heads(v)

        if past_k is not None:
            # 拼接缓存（沿 L 维）
            k = torch.cat([past_k, k], dim=2)  # [B,H,Lpast+L,Dh]
            v = torch.cat([past_v, v], dim=2)

        Lq = q.size(2)
        Lk = k.size(2)

        mask = causal_mask(Lq, Lk, x.device)  # [Lq, Lk]
        scores = torch.matmul(q, k.transpose(-2, -1)) / math.sqrt(self.dh)  # [B,H,Lq,Lk]
        scores = scores.masked_fill(mask==0, float("-inf"))
        probs = F.softmax(scores, dim=-1)
        y = torch.matmul(probs, v)  # [B,H,Lq,Dh]
        y = self.merge_heads(y)     # [B,Lq,D]
        y = self.out(y)

        new_cache = (k, v) if use_cache else (None, None)
        return y, new_cache

# quick test
attn = TinySelfAttention(d_model=128, n_heads=4)
x = torch.randn(2, 8, 128)
y, _ = attn(x, use_cache=False)
print(y.shape)

# simulate incremental generation: feed 1 token each time with cache
past_k = past_v = None
outs = []
for t in range(8):
    xt = x[:, t:t+1, :]  # [B,1,D]
    yt, (past_k, past_v) = attn(xt, past_k, past_v, use_cache=True)
    outs.append(yt)
y_inc = torch.cat(outs, dim=1)
print(y_inc.shape)
```

> 🎯 思考 4.5  
> 为什么增量生成时，mask 很容易？  
> 因为 query 长度 Lq=1，永远只允许看所有 past + 自己。  
> 真正麻烦的是训练时的 full sequence mask、以及 packing + doc mask（上一章做过）。

---

## 4.5.5 工程账本：KV Cache 显存到底多大？

KV cache 大小近似：

\[
\text{bytes} \approx 2 \cdot N_{\text{layers}} \cdot B \cdot H_{kv} \cdot L \cdot D_h \cdot \text{dtype\_bytes}
\]

其中 `2` 是 K 和 V 两份。

> ⚗️ 工程玄学 4.2  
> 长上下文的真正杀手常常不是 attention matrix（推理时可用 flash 避免存），而是 **KV cache**：它必须存着，直到生成结束。

---

# 4.6 GPT-3 的另一个核心：数据配比的艺术（不是“数据多就行”）

## 4.6.1 问题：不同数据质量差别巨大

互联网大爬取数据（如 Common Crawl）：
- 量巨大
- 垃圾也巨大（重复、模板、SEO、乱码、低信息）

高质量数据（Books、Wikipedia）：
- 量小
- 信息密度高
- 对“推理、结构化表达”更友好

---

## 4.6.2 突破：采样权重 ≠ 数据大小比例

训练时不是简单拼接，而是 **混合采样**：

- 大但低质量的数据被 **降权**
- 小但高质量的数据被 **过采样**（重复看很多遍）

> 🔬 数据视角 4.1  
> 这是一种很朴素的“资源分配”：  
> 你宁愿让模型多看几遍高质量书籍，也不想它花同样算力去读垃圾网页。

---

## 4.6.3 失败：过采样也会带来副作用

> 🎯 思考 4.6  
> 高质量数据被重复多次，会有什么风险？  
> - 过拟合 / 记忆化  
> - 风格偏置（模型更“书面”，可能对口语/网络语不友好）  
> - 多样性下降（模型更像“读书人”，但少了“网感”）

工程上你需要：
- 混合足够多样的数据源
- 去重
- 控制重复率
- 增加“任务格式”覆盖（prompt 模式的多样性）

---

# 4.7 本章小结：你应该能复述的“逻辑链”

```
现象：不更新权重也能学会任务（ICL）
   ↓
本质：注意力 = 软编程解释器（在上下文里执行规则）
   ↓
规模：需要足够容量 + 数据多样性来容纳“解释器能力”
   ↓
工程危机：注意力 O(L²) 的显存/带宽墙
   ↓
FlashAttention：分块 + Online Softmax，避免存 L×L
   ↓
KV Cache：推理缓存 K/V，生成从 O(n²) → O(n)
   ↓
数据配比：高质量数据过采样，采样权重 ≠ 数据比例
```

> 📌 金句  
> **GPT-3 的贡献：证明“上下文能当程序”。  
> 但长上下文的代价，是把工程从“算力”推向“内存/带宽”。**

---

# 4.8 练习与挑战（必须动手）

## 练习 4.1：ICL 的“格式敏感性”实验
做一个简单翻译/分类 few-shot prompt，分别改变：
- 示例顺序
- 冒号/箭头等分隔符
- 是否加说明文字（如 “Translate:”）

记录输出是否稳定。  
**目标**：理解“它在执行格式”，而不是“真正学会”。

---

## 练习 4.2：KV Cache 加速测量（最小基准）
用上面 `TinySelfAttention`：
1) 朴素生成：每次喂入 `x[:, :t, :]`  
2) cache 生成：每次只喂 `x[:, t:t+1, :]` + past_kv  
统计两者耗时随 `t` 的增长趋势。

> 提示：你会看到朴素法越长越慢，cache 法近似线性。

---

## 练习 4.3：算显存（必须手算一遍）
给定：
- layers=32
- heads=32
- head_dim=128
- batch=1
- context=8192
- dtype=bf16（2 bytes）

算：KV cache 约多少 GB？

> 你只要套公式即可：  
> `bytes = 2 * layers * batch * heads * context * head_dim * 2`

---

## 练习 4.4：为什么 mask 要填 -inf（再复习一次）
写一个小例子证明：
- mask 填 0 时 softmax 后不会变成 0（除非原值很小）
- mask 填 -inf 时 softmax 后严格为 0

---

## 练习 4.5（挑战）：实现“blockwise softmax”雏形
不用写 CUDA，你可以在 Python 里写一个简化版：
- 对一个 `[L]` 的 score 向量，分块扫描更新 `(m, l)`
- 最后得到等价 softmax

验证它与 `torch.softmax` 误差 < 1e-6。

---

# 4.9 你应该能回答的 15 个检查问题（自测）

1. ICL 为什么不是“参数学习”？  
2. 为什么说注意力是“软编程解释器”？  
3. GPT-2 有注意力，为什么 ICL 弱？  
4. 长上下文的主要瓶颈是什么？（算力还是带宽？）  
5. attention matrix 的形状是什么？为什么是 O(L²)？  
6. FlashAttention 省掉了哪一步的 HBM 写回？  
7. Online softmax 为什么需要维护 max 与 sum？  
8. KV cache 缓存的是什么？为什么 Q 不缓存？  
9. KV cache 把总复杂度从 O(n²) 变成什么？  
10. KV cache 的显存随 L 如何增长？  
11. 为什么说长上下文的显存杀手常常是 KV cache？  
12. 采样权重为什么不等于数据比例？  
13. 过采样高质量数据有什么风险？  
14. 为什么 `is_causal=True` 的内置实现很重要？  
15. 你能写出 KV cache 的形状并在代码里拼接正确吗？

---

## 附录：本章最小可复用代码清单

- ✅ `sdpa_attention`：调用 PyTorch 的 scaled_dot_product_attention  
- ✅ `TinySelfAttention`：教学版多头注意力 + KV cache  
- ✅ `causal_mask`：教学版因果 mask（训练/增量都可用）

---

> 下一章预告（第五章：ChatGPT 对齐）  
> 你已经让模型“能生成、能 in-context”。  
> 下一步是让它“像助手一样听话”：SFT → RM → PPO / DPO → KL 惩罚。
