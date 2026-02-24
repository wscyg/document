# 第三章（第三幕）：GPT‑2 —— 规模的涌现与稳定性（完整版）
> 目标：你不只是“知道”GPT‑2 做了什么，而是能从第一性原理推导出：**为什么一放大就容易炸、为什么 Pre‑LN 几乎是深层训练的必选项、为什么权重初始化/数值格式/数据质量能决定成败、以及 zero‑shot 为什么会在某个规模突然出现**。

---

## 本章导航（问题 → 失败 → 突破 → 推导 → 实验 → 练习）

- **问题**：把 GPT‑1 的 decoder‑only Transformer 放大（更深更宽）会发生什么？为什么经常出现 **loss=NaN / grad=inf**？
- **失败**：沿用早期常见结构（尤其 **Post‑LN**）+ “不改初始化/不改精度/不管数据” → **深层训练崩溃**。
- **突破**：
  1) **Pre‑LN**（把 LayerNorm 放到子层前）  
  2) **ln_f**（最后再做一次 LayerNorm）  
  3) **Residual 分支输出投影的缩放初始化**（降低早期残差扰动）  
  4) **BF16 / FP16+LossScaling / 梯度裁剪**（数值稳定）  
  5) **数据质量/去重/过滤**（避免“垃圾能力”和“背诵”）
- **推导**：从“梯度高速路”“残差方差累积”“softmax 极端化”“浮点下溢/上溢”推出来。
- **实验**：写一个 toy GPT，复现 **Post‑LN 更易炸、Pre‑LN 更稳**；做消融：ln_f / resid init / fp16 vs bf16。
- **练习**：你要亲手写出可复用的 Pre‑LN GPT Block、初始化、AMP 训练脚本骨架、数据清洗去重管线，以及一套 zero‑shot prompt 测试集。

---

## 3.0 回顾：GPT‑1 已经确定了“正确方向”
GPT‑1 的关键贡献是范式：

- 预训练目标：**Causal LM（预测下一个 token）**  
- 结构：**Decoder‑only Transformer**（因果 mask）  
- 使用方式：**预训练 + 微调**（或少量 prompt 适配）

GPT‑2 的关键不是“换结构”，而是把这套范式推到更大规模，并在过程中发现：

> 📌 **金句**：规模不是“改个超参”，而是一整套**稳定性工程 + 数据工程**。

---

## 3.1 规模假说：更大 = 更强？（以及更容易炸）
当你把模型变深、变宽：

- 表达能力 ↑：能拟合更复杂的分布
- 优化难度 ↑：梯度路径更长、统计更漂
- 数值风险 ↑：softmax 极端、LN 统计不稳、激活/梯度溢出
- 数据风险 ↑：更容易记忆、重复数据更致命

> 🎯 思考 3.1  
> 你觉得“加深网络”主要会在哪三处出问题？  
> 1) 梯度传播（vanish/explode）  
> 2) 激活/softmax 数值稳定（inf/nan）  
> 3) 数据质量（重复/垃圾导致背诵/偏置）  
> 选择你认为最核心的一项，并说出“为什么是它”。

---

## 3.2 💀 深层训练为什么会崩（NaN / Inf）？
### 3.2.1 典型崩溃表现（你一定见过）
训练日志常见信号：

- loss 先正常下降，随后突然变 `nan`
- grad_norm 从几十飙到 `inf`
- 某些层的 LN/attention 输出出现 `inf`，softmax 输出 `nan`
- AMP 场景下 scaler 不断降低直到失效

> 💀 绝望时刻  
> “我只是把层数从 12 改到 48，怎么模型直接爆炸？”

---

### 3.2.2 失败路线：Post‑LN（早期常见写法）
Post‑LN（许多早期 Transformer 的常见形式）：

\[
x \leftarrow \mathrm{LN}(x + \mathrm{Sublayer}(x))
\]

一个 block 里两次（Attention + FFN）：

\[
x \leftarrow \mathrm{LN}(x + \mathrm{Attn}(x)) \\
x \leftarrow \mathrm{LN}(x + \mathrm{FFN}(x))
\]

#### 为什么它在深层更脆？
你可以把“训练稳定”理解为两个要求：

1) **梯度要能顺畅回传**（别被一堆操作扭曲/阻断）  
2) **前向的尺度要稳定**（别逐层放大到溢出，也别缩到下溢）

Post‑LN 的直觉是“每层都 LN，应该稳”，但深层时有两个坑：

- **坑 A：梯度没有“干净高速路”**  
  你很难得到一条几乎不受干扰的残差直通路径（很多实现里梯度会频繁穿过 LN 的归一化统计与缩放）。  
- **坑 B：统计的“自洽性”变差**  
  LN 每层都会基于当前激活的均值/方差进行缩放；当层数很深 + 激活分布不断变化时，这种反复“重标定”会让训练更敏感。

> 🎯 思考 3.2（画路径）  
> 画出从 loss 到最底层输入的反向路径：  
> - Post‑LN 的路径要穿过多少个 LN？  
> - 哪条路径最“直”、最不受扰动？  
> 你会发现：**直通路径更少、更不干净**。

---

### 3.2.3 突破 1：Pre‑LN（把 LN 放到子层前）
Pre‑LN 的 block：

\[
x \leftarrow x + \mathrm{Sublayer}(\mathrm{LN}(x))
\]

Attention/FFN：

\[
x \leftarrow x + \mathrm{Attn}(\mathrm{LN}(x)) \\
x \leftarrow x + \mathrm{FFN}(\mathrm{LN}(x))
\]

#### 核心差异是什么？
Pre‑LN 给了你一条清晰的梯度高速路：

- 残差分支：`x -> x + something`
- 其中 `x` 这条路不穿 LN、不穿 softmax、不穿大矩阵乘法  
- 即使子层学得很差，这条路仍能稳定传梯度

> 📌 金句  
> Pre‑LN 的本质不是“换位置”，而是：**保证残差通道是干净直通**。

---

### 3.2.4 突破 2：ln_f（最后再做一次 LayerNorm）
即使每个 block 用 Pre‑LN，很多 GPT 实现仍会在最后加：

\[
x \leftarrow \mathrm{LN}(x)
\]

原因很朴素：  
深层残差叠加后，最终表示的尺度可能漂移；最后再 LN 一次，让 logits 的尺度更可控，softmax 更不易极端。

> ⚗️ 工程玄学 3.1  
> **Pre‑LN + ln_f** 是深层 GPT 训练“能不能稳”的关键组合之一。  
> 少了 ln_f，有时不会立刻炸，但会更容易出现 softmax 极端化、收敛差、对学习率更敏感。

---

### 3.2.5 推导：残差方差为什么会累积？为什么要缩放初始化？
考虑一个抽象的残差网络：

\[
x_{l+1} = x_l + f_l(x_l)
\]

如果我们粗略把 \(x_l\) 和 \(f_l(x_l)\) 看成近似独立的随机变量（真实并非完全独立，但足够给直觉），则：

\[
\mathrm{Var}(x_{l+1}) = \mathrm{Var}(x_l) + \mathrm{Var}(f_l(x_l))
\]

也就是说，随着层数增加，方差可能**逐层加大**（尤其在训练初期，f 的输出尺度未受控）。

#### 经验对策：Residual 分支输出投影的缩放初始化
一个经验式但极好用的做法：

- 对每个 block 的 **Attention 输出投影**、**FFN 输出线性层**，使用更小的初始化标准差  
- 常见经验：  
  \[
  \sigma = \frac{0.02}{\sqrt{2N}}
  \]
  其中 \(N\) 是 block 层数，2 是因为一个 block 有两条残差子层（attn + ffn）。

直觉：让初期每层的“扰动”很小，先保证不炸；随着训练推进，模型会自己学到合理尺度。

> ⚗️ 工程玄学 3.2  
> 这不是“数学定理”，但在工程上非常稳健：  
> **先不炸，再变强**。

---

## 3.3 ⚗️ 数值稳定性：FP16 为什么会炸？BF16 为什么更稳？
### 3.3.1 大模型训练的现实：FP32 太慢太贵
- 模型参数 + 激活 + optimizer states（AdamW 还要存 m/v）会吃爆显存
- FP32 训练吞吐低，成本爆炸

所以几乎必然用混合精度（BF16/FP16）。

---

### 3.3.2 失败：FP16 的指数范围太窄（下溢/上溢）
FP16 的指数位少，导致：

- 很小的数（例如某些梯度/二阶矩）会**下溢到 0**
- 很大的激活/梯度会**上溢成 inf**

尤其深层网络 + attention softmax 更容易产生极端数值。

#### softmax 的数值灾难（你必须真的理解）
softmax 输入是 logits：

\[
p_i=\frac{e^{z_i}}{\sum_j e^{z_j}}
\]

当 \(z\) 的范围很大（例如几十甚至上百），就会出现：

- 最大项 \(e^{z_{max}}\) 极大 → 溢出  
- 或者其它项 \(e^{z_i}\) 极小 → 下溢  
- 结果：`nan` / one‑hot，梯度近乎 0

经典稳定 trick：减去最大值（log‑sum‑exp 技巧）：

\[
\mathrm{softmax}(z)=\mathrm{softmax}(z-\max(z))
\]

PyTorch 内部已经做了，但当上游已经产生 inf 时也救不了。

---

### 3.3.3 突破：BF16（更大的指数范围）
BF16 的指数位和 FP32 一样多（尾数少一些），意味着：

- 范围接近 FP32  
- 很多“下溢/上溢”风险比 FP16 小很多  
- 训练更稳

> ⚗️ 工程玄学 3.3  
> 能用 BF16 就优先 BF16。  
> 不能用 BF16（老卡）就用 FP16 + **Loss Scaling（GradScaler）**。

---

### 3.3.4 你必须掌握的三个稳定性开关
1) **Gradient clipping**：限制梯度范数，避免某一步爆炸把权重推飞  
2) **Loss scaling（FP16）**：把 loss 放大再反传，避免梯度下溢  
3) **更保守的学习率/β2**：AdamW 的 β2 常用 0.95/0.98，配合 warmup

---

## 3.4 🔬 数据工程：规模上来后，数据质量会决定上限
当模型足够大，它会更擅长“记忆”。于是数据问题会被放大：

- 重复内容 → 模型背诵、泛化差、泄露风险  
- 垃圾文本（SEO、模板、乱码）→ 学到垃圾模式  
- 低质量对话/论坛吵架 → 学到攻击性/偏见风格  
- 训练目标还是 next‑token → 模型会忠实拟合分布

### 3.4.1 GPT‑2 数据思路的要点（工程抽象）
（这里不给你“历史叙述”，直接抽象成你能用的工程策略）

**策略：用弱信号做质量过滤**  
例如社区评分（karma）、域名白名单/黑名单、文本质量打分等。

> 🔬 数据视角 3.1：最小可行数据清洗清单（你做小模型也建议做）
- **去重**：Exact + Near‑dup（MinHash/SimHash）  
- **语言过滤**：目标语言占比阈值（char/word 分布）  
- **长度过滤**：太短信息密度低；太长可能是重复粘贴  
- **字符质量**：乱码比例、重复字符比例、URL 密度  
- **PII 过滤**：邮箱/手机号/地址/证件号等  
- **毒性/成人/暴力**：按你的产品需求做过滤或打标

---

### 3.4.2 去重为什么是“必需品”而不是“锦上添花”？
你可以把预训练想成：模型在压缩数据分布。

- 如果 10% 数据是重复的，模型会对那 10% **过拟合**  
- 如果重复集中在某些模板（SEO、爬虫页），模型的输出就会“模板化”

> 📌 金句  
> 在大模型里，去重不是为了“干净”，而是为了**防止模型把容量浪费在背诵上**。

---

## 3.5 涌现：Zero‑shot 为什么会在某个规模突然出现？
### 3.5.1 现象：你只给格式，它就会做任务
你给它一个模式：

```
Translate English to French:
sea otter => loutre de mer
cheese =>
```

模型会“像懂了翻译”一样继续补全。

关键不是“它是否永远正确”，而是：

- 它识别出了任务边界
- 它把这个任务当作一种“文本 continuation 模式”来执行

---

### 3.5.2 本质解释：格式就是任务的“软程序”
互联网充满模式：

- 词典条目：`A: ... B: ...`
- 练习题：`Q: ... A: ...`
- 教程：`Input -> Output`
- 代码：`>>>` / `Expected:` / 单元测试

模型学到的是：

> “当看到这种 prefix/pattern 时，后面通常跟着对应的输出模式。”

这就是 zero‑shot 的“任务开关”。

> 📌 金句  
> Zero‑shot 的关键不是模型突然有了“天赋”，而是它终于有足够容量去存下**大量‘格式→行为’映射**。

---

### 3.5.3 为什么 GPT‑1 更难出现这种能力？
三个非常现实的原因：

1) **容量不够**：映射装不下  
2) **训练覆盖不够**：没见过足够多“任务格式”  
3) **优化更弱**：小模型对复杂模式拟合差

---

## 3.6 实验：复现“Post‑LN 更容易炸，Pre‑LN 更稳”（并加强细节）
下面给你一个更工程化的实验脚本说明。

### 3.6.1 实验目标
- 控制变量：同样的模型规模、数据、学习率、优化器
- 只改：
  - Block：Post‑LN vs Pre‑LN  
  - 是否 ln_f  
  - 是否 residual init scale  
  - precision：FP16 vs BF16

你要观察：

- 哪个更容易 NaN/Inf
- grad_norm 曲线是否更平滑
- 收敛速度差异（loss 下降速度）

---

### 3.6.2 关键观测点（建议你加这些日志）
- 每 N 步打印：
  - loss
  - grad_norm
  - max|activation|
  - max|logits|
  - AMP scaler（FP16 时）
- 一旦出现 nan：
  - 打印是哪一层先出现 inf
  - 检查 attention scores / LN 输出

下面这段代码给你一个最小可跑的 demo（**可复制、可改、可消融**）。  
> 注意：这是 toy 数据，不是要训出好模型，只是复现稳定性现象。

```python
# chapter3_stability_demo.py
import math
import torch
import torch.nn as nn
import torch.nn.functional as F

def causal_mask(L, device):
    return torch.tril(torch.ones(L, L, device=device)).bool()

class MHA(nn.Module):
    def __init__(self, d_model, n_heads, dropout=0.0):
        super().__init__()
        assert d_model % n_heads == 0
        self.h = n_heads
        self.dh = d_model // n_heads
        self.qkv = nn.Linear(d_model, 3*d_model, bias=False)
        self.proj = nn.Linear(d_model, d_model, bias=False)
        self.drop = nn.Dropout(dropout)

    def forward(self, x, mask):
        B, L, D = x.shape
        q, k, v = self.qkv(x).chunk(3, dim=-1)
        q = q.view(B, L, self.h, self.dh).transpose(1, 2)
        k = k.view(B, L, self.h, self.dh).transpose(1, 2)
        v = v.view(B, L, self.h, self.dh).transpose(1, 2)

        scores = (q @ k.transpose(-2, -1)) / math.sqrt(self.dh)
        scores = scores.masked_fill(~mask.view(1,1,L,L), float("-inf"))
        probs = F.softmax(scores, dim=-1)
        probs = self.drop(probs)

        out = probs @ v
        out = out.transpose(1,2).contiguous().view(B, L, D)
        out = self.proj(out)
        return out, scores

class FFN(nn.Module):
    def __init__(self, d_model, mult=4, dropout=0.0):
        super().__init__()
        self.fc1 = nn.Linear(d_model, mult*d_model)
        self.fc2 = nn.Linear(mult*d_model, d_model)
        self.drop = nn.Dropout(dropout)
    def forward(self, x):
        return self.fc2(self.drop(F.gelu(self.fc1(x))))

class BlockPostLN(nn.Module):
    def __init__(self, d_model, n_heads, dropout=0.0):
        super().__init__()
        self.attn = MHA(d_model, n_heads, dropout)
        self.ffn = FFN(d_model, 4, dropout)
        self.ln1 = nn.LayerNorm(d_model)
        self.ln2 = nn.LayerNorm(d_model)
        self.drop = nn.Dropout(dropout)

    def forward(self, x, mask):
        a, scores = self.attn(x, mask)
        x = self.ln1(x + self.drop(a))
        x = self.ln2(x + self.drop(self.ffn(x)))
        return x, scores

class BlockPreLN(nn.Module):
    def __init__(self, d_model, n_heads, dropout=0.0):
        super().__init__()
        self.attn = MHA(d_model, n_heads, dropout)
        self.ffn = FFN(d_model, 4, dropout)
        self.ln1 = nn.LayerNorm(d_model)
        self.ln2 = nn.LayerNorm(d_model)
        self.drop = nn.Dropout(dropout)

    def forward(self, x, mask):
        a, scores = self.attn(self.ln1(x), mask)
        x = x + self.drop(a)
        x = x + self.drop(self.ffn(self.ln2(x)))
        return x, scores

class TinyGPT(nn.Module):
    def __init__(self, vocab=5000, d_model=256, n_heads=8, n_layers=48,
                 block="preln", use_ln_f=True, resid_init_scale=True):
        super().__init__()
        self.vocab = vocab
        self.d_model = d_model
        self.tok = nn.Embedding(vocab, d_model)
        self.pos = nn.Embedding(2048, d_model)
        Block = BlockPreLN if block=="preln" else BlockPostLN
        self.blocks = nn.ModuleList([Block(d_model, n_heads) for _ in range(n_layers)])
        self.ln_f = nn.LayerNorm(d_model) if use_ln_f else nn.Identity()
        self.head = nn.Linear(d_model, vocab, bias=False)

        if resid_init_scale:
            std = 0.02 / math.sqrt(2*n_layers)
            for b in self.blocks:
                nn.init.normal_(b.attn.proj.weight, mean=0.0, std=std)
                nn.init.normal_(b.ffn.fc2.weight, mean=0.0, std=std)

    def forward(self, idx):
        B, L = idx.shape
        pos = torch.arange(L, device=idx.device).unsqueeze(0).expand(B, L)
        x = self.tok(idx) + self.pos(pos)
        mask = causal_mask(L, idx.device)
        last_scores = None
        for b in self.blocks:
            x, last_scores = b(x, mask)
        x = self.ln_f(x)
        logits = self.head(x)
        return logits, last_scores

def make_batch(bs, L, vocab, device):
    x = torch.randint(0, vocab, (bs, L), device=device)
    y = x.clone()
    y[:,:-1] = x[:,1:]
    y[:,-1] = 0
    return x, y

def grad_norm(model):
    s = 0.0
    for p in model.parameters():
        if p.grad is not None:
            s += p.grad.detach().float().norm(2).item()**2
    return math.sqrt(s)

def train_once(block="postln", use_ln_f=True, resid_init_scale=False,
               precision="fp16", lr=3e-3, steps=300):
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = TinyGPT(block=block, use_ln_f=use_ln_f, resid_init_scale=resid_init_scale).to(device)
    opt = torch.optim.AdamW(model.parameters(), lr=lr, betas=(0.9, 0.95), weight_decay=0.1)

    use_amp = (device=="cuda" and precision in ["fp16","bf16"])
    scaler = torch.cuda.amp.GradScaler(enabled=(precision=="fp16"))
    dtype = torch.bfloat16 if precision=="bf16" else torch.float16

    model.train()
    for step in range(1, steps+1):
        x, y = make_batch(8, 128, model.vocab, device)
        opt.zero_grad(set_to_none=True)

        if use_amp:
            with torch.cuda.amp.autocast(dtype=dtype):
                logits, scores = model(x)
                loss = torch.nn.functional.cross_entropy(logits.view(-1, model.vocab), y.view(-1))
            if precision=="fp16":
                scaler.scale(loss).backward()
                scaler.unscale_(opt)
                torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
                scaler.step(opt)
                scaler.update()
            else:
                loss.backward()
                torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
                opt.step()
        else:
            logits, scores = model(x)
            loss = torch.nn.functional.cross_entropy(logits.view(-1, model.vocab), y.view(-1))
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step()

        gn = grad_norm(model)
        if step % 20 == 0 or not torch.isfinite(loss).item():
            mx_logit = logits.detach().float().abs().max().item()
            mx_score = scores.detach().float().abs().max().item() if scores is not None else float("nan")
            print(f"[{block:6s}] step={step:4d} loss={loss.item():.4f} grad_norm={gn:.2f} "
                  f"max|logit|={mx_logit:.1f} max|score|={mx_score:.1f} "
                  f"scaler={(scaler.get_scale() if precision=='fp16' else 'NA')}")
        if not torch.isfinite(loss).item():
            print(">>> collapsed (NaN/Inf)")
            break

if __name__ == "__main__":
    print("Case A: Post-LN, no resid scale, FP16 (likely unstable)")
    train_once(block="postln", use_ln_f=True, resid_init_scale=False, precision="fp16", lr=3e-3)

    print("\nCase B: Pre-LN + ln_f + resid scale, BF16 (more stable)")
    train_once(block="preln", use_ln_f=True, resid_init_scale=True, precision="bf16", lr=3e-3)
```

---

## 3.7 本章练习（加强版：每题都能验收）
> 你做完这些，第三章才算“掌握”。

### 练习 1：写出 Pre‑LN GPT Block（验收：可跑 + 形状全对）
要求：
- 输入输出形状保持 `[B, L, D]`
- Attention 使用 causal mask（下三角）
- 残差：`x = x + attn(LN(x))`，`x = x + ffn(LN(x))`

验收点：
- 任何 `L` 都能跑
- 打印中间张量维度（📐形状检查站）

---

### 练习 2：做消融实验（验收：你能解释“为什么”）
在同样层数（例如 48 层）下做四组：

1) Pre‑LN + ln_f + resid_init_scale  
2) Pre‑LN + ln_f（去掉 resid_init_scale）  
3) Pre‑LN（去掉 ln_f）  
4) Post‑LN

记录：
- 是否 NaN/Inf
- loss 曲线是否更抖
- max|logit|、max|score| 是否更极端

你要写出结论：**哪个组件最影响“是否会炸”，哪个最影响“收敛质量”。**

---

### 练习 3：FP16 的 Loss Scaling（验收：你能解释 scaler 的行为）
用 FP16 跑同一配置：

- 打印 scaler 值随时间的变化
- 观察在不稳定阶段 scaler 是否会下降
- 观察 clip_grad 开关对稳定性的影响

写出解释：  
- 为什么 scaler 会下降？  
- 为什么 clip 能救命？它在数学上改变了什么？

---

### 练习 4：写一个“最小数据清洗去重管线”（验收：结构完整）
写出一个 pipeline（可以伪代码），必须包含：

- clean_text（清 HTML、空白归一、控制字符）
- quality filter（长度、重复字符、URL 密度）
- language filter（简单版：ASCII/中文比例等）
- PII filter（邮箱、手机号、身份证）
- near-dup dedup（MinHash/SimHash 的接口）

模板（你必须补全规则）：

```python
import re

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE = re.compile(r"\b1[3-9]\d{9}\b")

def clean_text(s: str) -> str:
    s = s.replace("\u0000", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s

def has_pii(s: str) -> bool:
    return bool(EMAIL.search(s) or PHONE.search(s))

def quality_ok(s: str) -> bool:
    if len(s) < 200: return False
    url_ratio = s.count("http") / max(1, len(s))
    if url_ratio > 0.02: return False
    # 重复字符/重复行等规则你来补
    return True

def pipeline(stream):
    for s in stream:
        s = clean_text(s)
        if not quality_ok(s): 
            continue
        if has_pii(s):
            continue
        yield s
```

---

### 练习 5：Zero‑shot Prompt 测试集（验收：10 个 prompt + 结果分析）
你要写 10 个不同格式的 prompt（翻译/QA/列表补全/代码/表格），每个都包含：
- 任务说明（或隐式格式）
- 1~3 个示例
- 一个待完成项

然后记录：
- 格式越明确，表现是否更稳定？
- 示例数量变化，对输出有什么影响？

---

## 3.8 本章你必须能复述的“六句真理”
1) 模型一变深，**稳定性问题会先于性能问题爆发**。  
2) Pre‑LN 的价值是：**残差通道提供干净梯度高速路**。  
3) ln_f 的价值是：**把最终表示尺度拉回可控区间**。  
4) Residual 输出投影缩放初始化的价值是：**先不炸再学**。  
5) BF16 的价值是：**保范围，少溢出/下溢**；FP16 常要 Loss Scaling。  
6) 规模越大，数据越重要：**去重 + 过滤 = 性能与安全的基础**；zero‑shot 来自“格式→行为”的模式学习。

---

## 3.9 下一章预告（第四章 / GPT‑3）
- In‑context learning：为什么“上下文示例”像软编程？
- 长上下文的 \(O(n^2)\) 危机：FlashAttention 如何绕过内存墙？
- KV Cache：生成如何从平方复杂度变线性？代价是什么？如何用 GQA 降显存？
