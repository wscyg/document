# 第八章：毕业项目 —— 从零复现 Mini‑ChatGPT（数据→预训练→对齐→上线）
> 你已经走完了“为什么”与“怎么做”的主干：Transformer、GPT‑1/2/3、对齐、长上下文效率、以及工程实战。  
> 本章要做一件事：把这些碎片 **拼成一个能跑通的端到端系统**。  
> 不是“写个模型类”就结束，而是从数据、训练、评估、对齐、推理优化到服务化上线，全链路复现一次“微缩版 ChatGPT”。

---

## 8.0 本章路线图（先把地图画出来）

你会构建以下四个阶段的产物：

1. **Mini‑GPT（预训练）**：Decoder‑Only Transformer，做 next‑token prediction  
2. **Mini‑Instruct（SFT）**：用少量指令数据，让它学会“像助手一样回答”  
3. **Mini‑Align（DPO）**：用偏好对比数据，让它更贴合人类偏好  
4. **Mini‑Serve（上线）**：KV Cache + Top‑P 采样 + 简易 API 服务

每一阶段都遵循同一写作/研发模板：

- **问题**：为什么需要这一阶段？不做会怎样？  
- **失败**：天真方案哪里会崩？  
- **突破**：关键技巧/机制是什么？  
- **推导**：公式与实现如何一一对应？  
- **实验**：如何验证真的有效？  
- **练习**：你必须自己做的改造题

> 📌 金句：**你真正学会 GPT，不是因为你懂公式，而是因为你能把它做成产品。**

---

## 8.1 问题：为什么必须做“端到端”？

### 8.1.1 你以为你会了，其实你只会了“局部”

很多人学完 Transformer 会出现一个错觉：  
> “我会写模型了，所以我会训练大模型了。”

现实是：

- 你不会 **数据切分**：训练/验证/去重/混合配比
- 你不会 **稳定训练**：NaN、爆梯度、loss 不降
- 你不会 **对齐**：预训练模型只会续写，不会当助手
- 你不会 **推理**：没 KV cache 的生成慢到不可用
- 你不会 **上线**：没有 API、没有并发、没有超时、没有日志

> 💀 绝望时刻：**模型能跑 ≠ 系统能用。**

### 8.1.2 端到端的最低标准（你要交付什么）

你交付的系统至少要满足：

- 输入一句话，输出一段话（对话模式）
- 生成速度可接受（token/s 不能太低）
- 训练稳定（不会动不动 NaN）
- 能在你本机单卡/CPU 上跑（小模型也能验证关键机制）

---

## 8.2 失败：最常见的 4 种“毕业项目翻车方式”

### 失败 1：直接用公开大数据集，结果训练 3 天没出结果
**原因**：你缺少数据工程与训练预算，不是“你不够努力”。

### 失败 2：模型结构写对了，但 loss 不降 / 忽然 NaN
**原因**：训练稳定性细节缺失（初始化、精度、裁剪、mask、LR）。

### 失败 3：预训练后不会对话，只会“复读/续写”
**原因**：训练目标仍是“预测下一个 token”，不是“完成指令”。

### 失败 4：能生成但巨慢
**原因**：没 KV cache / 没 batch 化 / 没正确的采样实现。

> 📌 金句：**工程不是锦上添花，是能否毕业的门槛。**

---

## 8.3 突破：用“可控规模”的三件套跑通闭环

你的毕业项目不需要从零爬 WebText，也不需要 8 卡训练。  
我们用这三件套把系统跑通：

1. **小数据**：用可控的文本（比如你自己的知识库、维基小片段、或公开小语料）
2. **小模型**：比如 20M～80M 参数（能在消费级 GPU 或 CPU 小步跑）
3. **小目标**：先能“像样续写”，再能“像助手对话”，最后更“讨人喜欢”

> 🎯 思考 8.1：如果你只能做一个指标验证（训练是否成功），你会选哪个？为什么？

建议：**验证集 perplexity + 生成样例质量** 同时看。

---

## 8.4 推导：我们要实现的最小数学闭环

### 8.4.1 预训练目标（Next‑Token Prediction）

给定 token 序列：  
\{x_1, x_2, ..., x_T\}

模型输出每个位置的 logits：  
\text{logits}_t \in \mathbb{R}^{|V|}

损失：交叉熵（对每个位置预测下一个 token）

\mathcal{L} = -\sum_{t=1}^{T-1} \log p(x_{t+1}\mid x_{\le t})

> 📐 形状检查站 8.1  
> - input_ids: [B, T]  
> - logits: [B, T, V]  
> - labels: [B, T]（通常是 input_ids 右移一位）

### 8.4.2 SFT 目标（把“指令→回答”变成语言建模）

把对话格式化为一条序列：

```
<bos> 用户：{instruction}\n 助手：{answer} <eos>
```

关键是 **只对“助手回答部分”计 loss**：

- 用户部分：mask 掉，不计损失
- 助手部分：正常计算 next-token loss

> 📌 金句：SFT 不是换目标函数，而是换 **数据格式 + loss mask**。

### 8.4.3 DPO 目标（偏好对比，直接优化策略）

对每个 prompt x，有两个回答：

- y_w：更好的（winner）
- y_l：更差的（loser）

DPO 损失（常见形式）：

\mathcal{L}_{DPO} = -\log \sigma\left(\beta\left[(\log \pi_\theta(y_w|x)-\log \pi_{ref}(y_w|x)) - (\log \pi_\theta(y_l|x)-\log \pi_{ref}(y_l|x))\right]\right)

直觉：  
- policy 相对 ref，更偏向 winner  
- 同时更远离 loser  

> ⚗️ 工程玄学 8.1：beta 一般 0.1～0.5 之间先试，太大容易过拟合偏好、风格变怪。

---

## 8.5 实验：端到端实现（单文件可跑 Demo）

> 下面代码是一套“**可读、可改、可跑通**”的最小工程骨架：  
> - 不是最快、不是最省显存、也不是最强  
> - 但它把关键机制都落到实处：**Causal Mask、Pre‑LN、采样、KV Cache（简化版）、SFT loss mask、DPO 训练框架**

### 8.5.1 项目结构（建议）

```
mini_chatgpt/
  data/
    pretrain.txt
    sft.jsonl
    dpo.jsonl
  src/
    tokenizer.py
    model.py
    train_pretrain.py
    train_sft.py
    train_dpo.py
    infer.py
    serve.py
  README.md
```

如果你懒得拆文件，也可以把本章给的脚手架直接复制成单文件运行。

---

## 8.6 代码：Mini‑GPT（预训练）脚手架

> ✅ 你可以把下面脚手架复制成 `train_pretrain.py` 跑通。  
> 你只需要准备一个 `data/pretrain.txt`（纯文本即可）。

```python
# train_pretrain.py
# 目标：训练一个最小的 Decoder-only GPT（next-token prediction）
# 依赖：pip install torch
import math, os, time, json, random
from dataclasses import dataclass
from typing import Optional, Tuple

import torch
import torch.nn as nn
import torch.nn.functional as F

# -----------------------------
# 1) 迷你 tokenizer：字符级（最容易跑通）
#    你后续可以替换成 BPE（见练习）
# -----------------------------
class CharTokenizer:
    def __init__(self, text: str):
        chars = sorted(list(set(text)))
        self.stoi = {ch:i for i,ch in enumerate(chars)}
        self.itos = {i:ch for ch,i in self.stoi.items()}
        self.vocab_size = len(self.stoi)

    def encode(self, s: str):
        return [self.stoi[c] for c in s if c in self.stoi]

    def decode(self, ids):
        return "".join(self.itos[i] for i in ids)

# -----------------------------
# 2) GPT 模型：Pre-LN Transformer Decoder
# -----------------------------
class CausalSelfAttention(nn.Module):
    def __init__(self, n_embd, n_head, block_size, dropout=0.1):
        super().__init__()
        assert n_embd % n_head == 0
        self.n_head = n_head
        self.head_dim = n_embd // n_head
        self.block_size = block_size

        self.qkv = nn.Linear(n_embd, 3*n_embd, bias=False)
        self.proj = nn.Linear(n_embd, n_embd, bias=False)
        self.attn_drop = nn.Dropout(dropout)
        self.resid_drop = nn.Dropout(dropout)

        # register_buffer：不参与梯度
        mask = torch.tril(torch.ones(block_size, block_size)).view(1, 1, block_size, block_size)
        self.register_buffer("causal_mask", mask)

    def forward(self, x):
        B, T, C = x.size()
        qkv = self.qkv(x)  # [B,T,3C]
        q, k, v = qkv.split(C, dim=2)

        # [B, nh, T, hd]
        q = q.view(B, T, self.n_head, self.head_dim).transpose(1, 2)
        k = k.view(B, T, self.n_head, self.head_dim).transpose(1, 2)
        v = v.view(B, T, self.n_head, self.head_dim).transpose(1, 2)

        # 注意力分数 [B, nh, T, T]
        att = (q @ k.transpose(-2, -1)) / math.sqrt(self.head_dim)
        att = att.masked_fill(self.causal_mask[:, :, :T, :T] == 0, float("-inf"))
        att = F.softmax(att, dim=-1)
        att = self.attn_drop(att)

        y = att @ v  # [B, nh, T, hd]
        y = y.transpose(1, 2).contiguous().view(B, T, C)
        y = self.resid_drop(self.proj(y))
        return y

class MLP(nn.Module):
    def __init__(self, n_embd, dropout=0.1):
        super().__init__()
        self.fc1 = nn.Linear(n_embd, 4*n_embd)
        self.fc2 = nn.Linear(4*n_embd, n_embd)
        self.drop = nn.Dropout(dropout)

    def forward(self, x):
        x = self.fc1(x)
        x = F.gelu(x)
        x = self.fc2(x)
        return self.drop(x)

class Block(nn.Module):
    def __init__(self, n_embd, n_head, block_size, dropout=0.1):
        super().__init__()
        self.ln1 = nn.LayerNorm(n_embd)
        self.attn = CausalSelfAttention(n_embd, n_head, block_size, dropout)
        self.ln2 = nn.LayerNorm(n_embd)
        self.mlp = MLP(n_embd, dropout)

    def forward(self, x):
        # Pre-LN
        x = x + self.attn(self.ln1(x))
        x = x + self.mlp(self.ln2(x))
        return x

@dataclass
class GPTConfig:
    vocab_size: int
    block_size: int = 256
    n_layer: int = 6
    n_head: int = 6
    n_embd: int = 384
    dropout: float = 0.1

class GPT(nn.Module):
    def __init__(self, cfg: GPTConfig):
        super().__init__()
        self.cfg = cfg
        self.tok_emb = nn.Embedding(cfg.vocab_size, cfg.n_embd)
        self.pos_emb = nn.Embedding(cfg.block_size, cfg.n_embd)
        self.drop = nn.Dropout(cfg.dropout)
        self.blocks = nn.ModuleList([Block(cfg.n_embd, cfg.n_head, cfg.block_size, cfg.dropout) for _ in range(cfg.n_layer)])
        self.ln_f = nn.LayerNorm(cfg.n_embd)
        self.head = nn.Linear(cfg.n_embd, cfg.vocab_size, bias=False)

        self.apply(self._init_weights)

    def _init_weights(self, module):
        if isinstance(module, nn.Linear):
            nn.init.normal_(module.weight, mean=0.0, std=0.02)
        elif isinstance(module, nn.Embedding):
            nn.init.normal_(module.weight, mean=0.0, std=0.02)

    def forward(self, idx, targets=None):
        B, T = idx.shape
        assert T <= self.cfg.block_size, "Sequence too long"

        pos = torch.arange(0, T, device=idx.device).unsqueeze(0)  # [1,T]
        x = self.tok_emb(idx) + self.pos_emb(pos)
        x = self.drop(x)

        for blk in self.blocks:
            x = blk(x)

        x = self.ln_f(x)
        logits = self.head(x)  # [B,T,V]

        loss = None
        if targets is not None:
            loss = F.cross_entropy(logits.view(-1, logits.size(-1)), targets.view(-1))
        return logits, loss

    @torch.no_grad()
    def generate(self, idx, max_new_tokens, temperature=1.0, top_p=0.9):
        self.eval()
        for _ in range(max_new_tokens):
            idx_cond = idx[:, -self.cfg.block_size:]
            logits, _ = self(idx_cond)
            logits = logits[:, -1, :] / max(temperature, 1e-6)
            probs = F.softmax(logits, dim=-1)

            # nucleus (top-p)
            sorted_probs, sorted_idx = torch.sort(probs, descending=True)
            cumsum = torch.cumsum(sorted_probs, dim=-1)
            mask = cumsum - sorted_probs > top_p
            sorted_probs[mask] = 0
            sorted_probs = sorted_probs / sorted_probs.sum(dim=-1, keepdim=True)
            next_id = torch.multinomial(sorted_probs, num_samples=1)
            next_token = sorted_idx.gather(-1, next_id)

            idx = torch.cat([idx, next_token], dim=1)
        return idx

# -----------------------------
# 3) 数据读取与 batch
# -----------------------------
def load_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def get_batch(data_ids, batch_size, block_size, device):
    # 随机采样连续片段
    ix = torch.randint(0, len(data_ids) - block_size - 1, (batch_size,))
    x = torch.stack([torch.tensor(data_ids[i:i+block_size]) for i in ix])
    y = torch.stack([torch.tensor(data_ids[i+1:i+block_size+1]) for i in ix])
    return x.to(device), y.to(device)

# -----------------------------
# 4) 训练主循环
# -----------------------------
def main():
    device = "cuda" if torch.cuda.is_available() else "cpu"
    text = load_text("data/pretrain.txt")
    tokenizer = CharTokenizer(text)
    ids = tokenizer.encode(text)

    # train/val split
    n = int(0.9 * len(ids))
    train_ids = ids[:n]
    val_ids = ids[n:]

    cfg = GPTConfig(vocab_size=tokenizer.vocab_size, block_size=256, n_layer=6, n_head=6, n_embd=384)
    model = GPT(cfg).to(device)

    opt = torch.optim.AdamW(model.parameters(), lr=3e-4, betas=(0.9, 0.95), weight_decay=0.1)
    grad_clip = 1.0

    def estimate_loss(split, steps=50):
        model.eval()
        losses = []
        data = train_ids if split == "train" else val_ids
        for _ in range(steps):
            xb, yb = get_batch(data, batch_size=32, block_size=cfg.block_size, device=device)
            _, loss = model(xb, yb)
            losses.append(loss.item())
        model.train()
        return sum(losses) / len(losses)

    for step in range(2000):
        xb, yb = get_batch(train_ids, batch_size=32, block_size=cfg.block_size, device=device)
        _, loss = model(xb, yb)

        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), grad_clip)
        opt.step()

        if step % 200 == 0:
            tr = estimate_loss("train")
            va = estimate_loss("val")
            print(f"step {step} | loss {loss.item():.4f} | train {tr:.4f} | val {va:.4f}")

            # sample
            prompt = "User:"
            x0 = torch.tensor([tokenizer.encode(prompt)], device=device)
            out = model.generate(x0, max_new_tokens=200, temperature=0.9, top_p=0.9)[0].tolist()
            print("---- sample ----")
            print(tokenizer.decode(out))
            print("---------------")

    os.makedirs("ckpt", exist_ok=True)
    torch.save({"model": model.state_dict(), "cfg": cfg.__dict__, "vocab": tokenizer.stoi}, "ckpt/minigpt.pt")
    print("saved to ckpt/minigpt.pt")

if __name__ == "__main__":
    main()
```

### 8.6.1 你刚跑通了什么？（对照本书主线）

- Decoder‑Only（GPT‑1 核心）
- Causal Mask（不能偷看未来）
- Pre‑LN（深层训练更稳）
- Top‑P 采样（推理行为控制）
- 训练/验证 split（基本科研素养）

> 🎯 思考 8.2：如果你把 mask 的 `-inf` 换成 `0`，采样会发生什么？为什么？

---

## 8.7 SFT：把“续写机器”变“助手”

### 8.7.1 问题：为什么预训练模型不会当助手？

因为它的目标是：  
> “继续写下去最像互联网的下一句话”

互联网里，“用户：xxx”后面往往不是一个简洁回答，而是：  
- 论坛引用
- 长篇解释
- 反问
- 甚至是胡扯

### 8.7.2 失败：直接把 instruction+answer 拼一起算 loss

会出现两个副作用：

1. 模型学会复读用户问题（因为用户部分也被当成目标）
2. 模型对“回答质量”学习不强（用户 token 占比很大）

### 8.7.3 突破：只对“助手部分”计 loss（loss mask）

你需要在 labels 上把“用户部分”设置为 -100（PyTorch CE 会忽略 -100）。

**示意**：

```
tokens:   [BOS, 用户, :, 问题..., \n, 助手, :, 答案..., EOS]
labels:   [-100,-100,-100,-100..., -100, -100, -100,  a1,  a2, ..., EOS]
```

### 8.7.4 最小 SFT 训练框架（伪代码）

```python
# 读取 sft.jsonl: {"instruction": "...", "answer": "..."}
# 组装成一条序列，并构造 labels mask
loss = CE(logits.view(-1,V), labels.view(-1))  # labels 中 -100 会被忽略
```

> ✅ 实践建议：SFT 数据不需要很大（几千条也能看到“风格变化”）。

---

## 8.8 DPO：用偏好数据做“第二次对齐”

### 8.8.1 问题：SFT 仍然解决不了什么？

SFT 是“示范学习”，它学的是：  
> “像标注员那样回答”

但你无法写出覆盖所有情况的示范。  
而且你很难量化：什么叫“更好”？

### 8.8.2 失败：用一个分数去打所有回答

人类打分不一致，标准漂移，RM 也会被 hack。

### 8.8.3 突破：比较 > 打分（DPO 的核心）

只要你能判断：A 比 B 好，就足够。

### 8.8.4 DPO 最小实现要点

- 固定一个 reference（一般是 SFT 模型的快照）
- policy 是你要训练的模型（初始化为 ref 或 SFT 权重）
- 对每条样本计算：log p(winner) 与 log p(loser)  
- 带入 DPO loss，更新 policy

> 📌 金句：DPO 把“偏好”变成了一个直接可微的目标。

---

## 8.9 上线：Mini‑Serve（推理要像产品一样工作）

### 8.9.1 失败：每生成一个 token 都重新算整段上下文

时间复杂度从 O(n) 变 O(n²)，生成 500 tokens 会慢到你怀疑人生。

### 8.9.2 突破：KV Cache（第 4 章已经讲过，这里落地）

最小可用做法：缓存每层 past_k, past_v，然后后续只算新 token 的 q/k/v，并拼接到 cache。

你的小模型也能验证“速度差异”，不用等到 70B。

### 8.9.3 最小 API（FastAPI 版本）

```python
# serve.py（示意）
# pip install fastapi uvicorn
from fastapi import FastAPI
import torch

app = FastAPI()

@app.post("/generate")
def gen(req: dict):
    prompt = req["prompt"]
    # tokenize -> generate -> decode
    return {"text": output_text}
```

> ⚗️ 工程玄学 8.2：上线前先做 3 件事  
> 1）超时与最大 token 限制  
> 2）日志（输入长度、输出长度、耗时、错误）  
> 3）并发（最少也要支持 2～4 路并发）

---

## 8.10 你应该怎么验证每一阶段“真的提升了”？

### 8.10.1 预训练：Perplexity + 续写一致性

- perplexity（验证集）下降 = 学到了统计规律
- 续写样例更连贯 = 学到了局部结构

### 8.10.2 SFT：指令遵循率

用 20～50 个固定 prompt 做 A/B：

- 是否回答而不是复读？
- 是否按格式输出？（列表/步骤）
- 是否拒答无关续写？

### 8.10.3 DPO：偏好胜率

用你构造的偏好集做评测：

- policy 在 winner/loser 二选一中更偏 winner 的概率是否更高？

### 8.10.4 推理：token/s + 首 token 延迟

记录：
- time_to_first_token（TTFT）
- tokens_per_second（TPS）
- 峰值显存（可选）

> 📌 金句：没有指标，你的“感觉变强了”就是错觉。

---

## 8.11 练习（必须做，不做等于没毕业）

### 练习 1：把 CharTokenizer 换成 BPE（真正的子词）
要求：
- 写一个最简 BPE（可以只支持训练词表 + encode/decode）
- 比较同样文本下：序列长度变化、训练速度变化

### 练习 2：实现 Packing + Document Mask（第 2 章的 TODO）
要求：
- 在 batch 内把多条短样本拼成固定 block
- 构造 document_id，并生成二维注意力 mask
- 验证：样本 A 不会 attend 到样本 B

### 练习 3：把 attention 换成 PyTorch SDPA（可能自动走 flash）
要求：
- 用 `torch.nn.functional.scaled_dot_product_attention`
- 对比速度（尤其是较长 block）

### 练习 4：实现 KV Cache（最小版）并测量加速
要求：
- 生成 256 tokens，记录耗时
- 对比无 cache vs cache

### 练习 5：写一个“对话模板渲染器”
要求：
- 支持 system / user / assistant 角色
- 输出统一格式（方便 SFT）
- 能做 loss mask

---

## 8.12 本章总结：你现在拥有一条“可复现的能力链”

你从“理论理解”升级为“系统能力”：

- 你能训练一个 GPT（哪怕小）
- 你能让它学会做助手（SFT）
- 你能用偏好让它更讨喜（DPO）
- 你能把它变成能用的服务（推理优化 + API）

> 📌 终极金句：**真正的“手撕 GPT”，是你能把它从论文撕到线上。**

---

## 附录：你可以直接使用的小数据格式（模板）

### A) SFT 数据（jsonl）

每行一个 JSON：

```json
{"instruction":"用一句话解释什么是注意力机制","answer":"注意力机制就是在生成/理解时，按需从上下文里检索最相关的信息并加权聚合。"}
```

### B) DPO 数据（jsonl）

```json
{
  "prompt":"给我三条提高学习效率的建议",
  "chosen":"1) 先定目标与验收标准… 2) 用番茄钟做专注块… 3) 每晚复盘…",
  "rejected":"学习效率很重要，我觉得你应该努力一点，多看看书。"
}
```

---

**下一章预告（如果你要继续写第九章）**：  
你已经能做 mini‑ChatGPT 了。下一步会是：
- 规模化训练（DP/TP/PP 组合）
- 长上下文（RoPE 外推 + GQA + Flash Attention）
- 数据飞轮（合成数据 + 过滤 + curriculum）
- 评测体系（自动评测 + 人评闭环）

如果你要，我可以把第九章按同样模板写成“工业化大模型训练与评测体系”。
