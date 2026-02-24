# 第一章：序列为什么难？以及 Transformer 为什么必然出现

> 目标：从 0 推导出 **RNN 为什么会忘、LSTM 为什么能记、注意力为什么能并行、Transformer 为什么需要位置/残差/LN/FFN/因果掩码**。  
> 读完你应该能：写出一个最小 `TransformerBlock`，并能解释每一行“为什么”。

---

## 目录
1. 引入问题：为什么“序列”对神经网络很特殊？
2. 证明问题存在：你不解决它，模型就会“胡”
3. 展示错误尝试：三条死路（你一定会先想到）
4. 给出突破：把“序列”建模成“状态随时间更新”
5. 推导与实现：先写最小 RNN，再看它为什么会崩
6. 可视化验证：最小实验让你亲眼看到 RNN 会忘
7. 错误尝试之后的真正突破：LSTM 用“加法高速路”救梯度
8. 但 LSTM 仍然不够：它解决“能记”，没解决“能并行”
9. 真正的第二次突破：注意力（Attention）= 直接检索
10. 推导与实现：最小自注意力 + 因果掩码（GPT 必备）
11. Transformer 的完整形态：还差 4 块拼图
12. 推导与实现：最小 TransformerBlock（Pre-LN + Causal）
13. 可视化验证：本章必须做的 3 张图
14. 测验与练习（必须答得出来才算会）
15. 总结与展望：你这一章真正“手撕”出来的逻辑链

---

## 1) 引入问题：为什么“序列”对神经网络很特殊？

### 1.1 新手先搞清楚：几个名词到底是什么意思？
- **序列（sequence）**：按顺序排列的一串元素。文本里就是一串词/字。
- **token**：模型处理的最小离散单位（可能是字、词、子词）。
- **变长（variable length）**：一句话可以 3 个 token，也可以 3000 个 token。
- **固定输入维度**：经典网络（MLP/CNN）希望输入维度固定，比如图片 `224×224`。
- **嵌入（embedding）**：把 token id（离散整数）映射成向量（连续浮点），例如 `token -> 768维向量`。
- **batch（批次）**：一次并行处理多条样本，`batch size = B`。

### 1.2 核心冲突
神经网络天然像一个函数：  
\[
f: \mathbb{R}^n \rightarrow \mathbb{R}^m
\]

但语言长度不固定：
- “我” → 1 token  
- “今天天气真好” → 5 tokens  
- 一篇文章 → 5000+ tokens

**核心问题**：怎么用“固定结构”的网络处理“任意长度”的序列？

---

## 2) 证明问题存在：你不解决它，模型就会“胡”

### 2.1 你希望模型学会的能力：长距离依赖
例子：
> “The cat, which was sitting on the mat that my grandmother bought, was sleeping.”

这里 **was 必须对应 cat（单数）**。如果模型忘了主语，就可能输出 **were** 等错误。

### 2.2 为什么这是硬问题？
因为中间隔了很多词。模型必须把 “cat 是单数” 这条信息跨越很长距离保存下来。

**一句话**：序列难在 **远处的信息也要影响当前决策**。

---

## 3) 展示错误尝试：三条死路（你一定会先想到）

### 3.1 错误尝试 A：Padding / Truncation（填充 / 截断）
- **Padding**：短句补 `[PAD]` 到固定长度（如 512）
- **Truncation**：长句超过 512 的部分直接剪掉

**为什么错：**
1) **浪费算力**：3 个 token 也要算 512 个位置  
2) **丢信息**：第 513 个 token 直接消失  
3) **污染统计**：PAD 不是自然语言，会干扰学习

> 新手记忆：**填充浪费，截断丢命**。

### 3.2 错误尝试 B：Bag of Words（词袋）
把句子当成“词集合”，不管顺序。  
**为什么错**：“人咬狗” 与 “狗咬人” 词袋一样，但含义相反。

### 3.3 错误尝试 C：N-gram
只看前 n 个词预测下一个。  
**为什么错**：n 只能很小（3~5），长距离依赖抓不到。

---

## 4) 给出突破：把“序列”建模成“状态随时间更新”

### 4.1 突破直觉：人类读书不是一次性“打包”
读一个词 → 更新理解 → 读下一个词 → 再更新

数学结构（递归更新）：
\[
h_t = f(h_{t-1}, x_t)
\]

### 4.2 名词解释
- \(x_t\)：第 t 个 token 的向量（embedding）
- \(h_t\)：**隐状态（hidden state）**，可理解为“读到 t 为止的理解摘要”
- \(f\)：可学习的神经网络（线性层+激活等）

> 金句：**RNN 的本质：把历史压缩进一个不断更新的状态 \(h_t\)**。

### 形状检查站 1.1
- 输入序列 embedding：`x: [B, L, D]`
  - `B=batch size, L=序列长度, D=embedding维度`
- 隐状态：`h_t: [B, H]`
  - `H=hidden size`

---

## 5) 推导与实现：先写最小 RNN，再看它为什么会崩

### 5.1 最小 RNNCell（PyTorch）
目标：看懂每一行，不靠魔法库。

```python
import torch
import torch.nn as nn
import torch.nn.functional as F

class RNNCell(nn.Module):
    \"\"\"
    最小RNN单步:
      h_t = tanh(Wx x_t + Wh h_{t-1} + b)
    \"\"\"
    def __init__(self, d_in: int, d_h: int):
        super().__init__()
        self.Wx = nn.Linear(d_in, d_h, bias=True)
        self.Wh = nn.Linear(d_h, d_h, bias=False)

    def forward(self, x_t, h_prev):
        # x_t: [B, D], h_prev: [B, H]
        return torch.tanh(self.Wx(x_t) + self.Wh(h_prev))

def rnn_forward(cell: RNNCell, x, h0=None):
    \"\"\"
    x: [B, L, D]
    returns:
      h_all: [B, L, H]
      h_last: [B, H]
    \"\"\"
    B, L, D = x.shape
    H = cell.Wx.out_features
    if h0 is None:
        h = x.new_zeros(B, H)
    else:
        h = h0

    hs = []
    for t in range(L):
        h = cell(x[:, t, :], h)
        hs.append(h)

    h_all = torch.stack(hs, dim=1)
    return h_all, h
```

### 5.2 证明“问题真的存在”：梯度消失/爆炸从哪来？
训练靠反向传播更新参数，但 RNN 的梯度出现连乘：

\[
\frac{\partial L}{\partial h_1} = \frac{\partial L}{\partial h_T} \cdot \prod_{t=2}^{T} \frac{\partial h_t}{\partial h_{t-1}}
\]

名词解释：
- **梯度（gradient）**：损失对参数的导数，告诉你往哪改能让 loss 变小
- **梯度消失**：连乘后趋近 0，参数几乎不更新
- **梯度爆炸**：连乘后巨大，数值溢出，loss 变 NaN

直觉化：若每步保留 90%（×0.9），12 步后：
\[
0.9^{12} \approx 0.28
\]
更长就更惨。

---

## 6) 可视化验证：最小实验让你亲眼看到 RNN 会忘

### 6.1 Toy Task：复制任务（copy task）
输入：`A ... A`（中间隔很多 token）  
目标：最后输出也要是 `A`  
如果模型忘了开头，就做不对。

### 6.2 你要画什么图？
- x 轴：序列长度 L  
- y 轴：训练后准确率 or loss  
对比：
- **RNN**：L 变大迅速崩  
- **LSTM**：能撑更长  

---

## 7) 错误尝试之后的真正突破：LSTM 用“加法高速路”救梯度

### 7.1 核心思想：避免纯连乘，让信息走“加法通道”
LSTM 引入 **细胞状态（cell state）** \(C_t\)：

\[
C_t = f_t \odot C_{t-1} + i_t \odot \tilde{C}_t
\]

名词解释：
- \(C_t\)：长期记忆的主干通道（高速公路）
- \(\odot\)：逐元素乘法
- **门（gate）**：0~1 开关，决定保留/写入/输出多少信息  
  - \(f_t\)：遗忘门（忘多少）
  - \(i_t\)：输入门（写多少）
  - \(o_t\)：输出门（输出多少）
  - \(\tilde{C}_t\)：候选写入内容

关键：梯度路径可控
\[
\frac{\partial C_t}{\partial C_{t-1}} = f_t
\]
当 \(f_t \approx 1\) 时，梯度不衰减。

### 工程玄学（必须记）
**forget gate bias 初始化为正（常用 1.0）**，让一开始 \(f_t\) 更接近 1，不然刚开始就全忘光。

---

## 8) 但 LSTM 仍然不够：它解决“能记”，没解决“能并行”

### 8.1 证明并行瓶颈存在
LSTM 必须按时间步串行：
\[
h_1 \rightarrow h_2 \rightarrow \cdots \rightarrow h_T
\]

GPU 有几千核心，但每一步依赖上一步，只能串行。

> 金句：**RNN/LSTM 把时间顺序写死进计算图，所以天生难并行**。

---

## 9) 真正的第二次突破：注意力（Attention）= 直接检索

### 9.1 直觉：人类不是“传递信息”，是“回看/跳读”
读到 it 时，会直接回看它指代的名词，而不是把信息一步步传过来。

### 9.2 注意力的三角色：Q / K / V
- **Query (Q)**：我现在想找什么？（检索条件）
- **Key (K)**：我能被什么方式找到？（索引）
- **Value (V)**：找到我之后拿走什么信息？（内容）

注意力公式（缩放点积注意力）：
\[
\text{Attn}(Q,K,V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V
\]

名词解释：
- **softmax**：把分数变成概率分布（和为 1）
- \(\sqrt{d_k}\) **缩放**：防止维度大导致 softmax 饱和，梯度接近 0

> 金句：注意力就是 **可微分的检索**：按相关性从全局抓信息。

---

## 10) 推导与实现：最小自注意力 + 因果掩码（GPT 必备）

### 10.1 自注意力（Self-Attention）
Q/K/V 都来自同一个序列。

#### 形状检查站 1.2
- 输入 `x: [B, L, D]`
- `Q,K,V: [B, L, D]`
- `scores: [B, L, L]`
- `out: [B, L, D]`

### 10.2 因果掩码（Causal Mask）
GPT 预测下一个 token，第 i 位不能看未来 j>i。  
掩码（下三角）：
```
1 0 0 0
1 1 0 0
1 1 1 0
1 1 1 1
```

**工程玄学**：mask 掉的位置填 `-inf`，不是 `0`（`softmax(0)` 不是 0）。

### 10.3 最小实现（单头注意力）
```python
import math
import torch
import torch.nn as nn
import torch.nn.functional as F

def causal_mask(L, device):
    return torch.tril(torch.ones(L, L, device=device, dtype=torch.bool))

class SelfAttention(nn.Module):
    def __init__(self, d_model: int):
        super().__init__()
        self.q = nn.Linear(d_model, d_model, bias=False)
        self.k = nn.Linear(d_model, d_model, bias=False)
        self.v = nn.Linear(d_model, d_model, bias=False)
        self.out = nn.Linear(d_model, d_model, bias=False)

    def forward(self, x):
        # x: [B, L, D]
        B, L, D = x.shape
        Q = self.q(x)              # [B, L, D]
        K = self.k(x)              # [B, L, D]
        V = self.v(x)              # [B, L, D]

        scores = (Q @ K.transpose(-2, -1)) / math.sqrt(D)   # [B, L, L]

        mask = causal_mask(L, x.device)  # [L, L]
        scores = scores.masked_fill(~mask, float('-inf'))

        w = F.softmax(scores, dim=-1)    # [B, L, L]
        out = w @ V                      # [B, L, D]
        return self.out(out), w
```

---

## 11) Transformer 的完整形态：还差 4 块拼图

你现在有注意力了，但 Transformer 还必须有：

1) **位置编码（Positional Encoding）**  
   - 注意力对顺序不敏感，需要告诉它“谁在第几位”

2) **残差连接（Residual Connection）**  
   - 让梯度有直通路：`x = x + f(x)`

3) **LayerNorm（层归一化）**  
   - 训练更稳定；现代主流 **Pre-LN**（先 LN 再子层）

4) **前馈网络（FFN）**  
   - 注意力负责路由，FFN 负责非线性加工：`Linear(D,4D)->GELU->Linear(4D,D)`

### 形状检查站 1.3（一个标准 Block）
- 输入输出保持 `[B, L, D]`
- FFN 中间是 `[B, L, 4D]`

---

## 12) 推导与实现：最小 TransformerBlock（Pre-LN + Causal）

```python
class FFN(nn.Module):
    def __init__(self, d_model: int, d_ff: int):
        super().__init__()
        self.fc1 = nn.Linear(d_model, d_ff)
        self.fc2 = nn.Linear(d_ff, d_model)

    def forward(self, x):
        return self.fc2(F.gelu(self.fc1(x)))

class TransformerBlock(nn.Module):
    def __init__(self, d_model: int, d_ff: int):
        super().__init__()
        self.ln1 = nn.LayerNorm(d_model)
        self.attn = SelfAttention(d_model)
        self.ln2 = nn.LayerNorm(d_model)
        self.ffn = FFN(d_model, d_ff)

    def forward(self, x):
        # Pre-LN
        a, w = self.attn(self.ln1(x))
        x = x + a
        x = x + self.ffn(self.ln2(x))
        return x, w
```

---

## 13) 可视化验证：本章必须做的 3 张图

1) **因果掩码热力图**  
   - 画出 `[L,L] mask`（下三角为 1，上三角为 0）  
   - 目的：确认没有偷看未来

2) **注意力权重热力图（w）**  
   - 输入短句，画 `w[0]`（batch=0）  
   - 目的：看到模型“在看哪里”

3) **RNN vs LSTM 长依赖崩溃曲线（toy task）**  
   - x：长度 L  
   - y：准确率 or loss  
   - 目的：用数据证明“问题存在 + 解决有效”

---

## 14) 测验与练习（必须答得出来才算会）

### 14.1 概念测验（不看答案你也要能解释）
1) token 和 embedding 的区别？  
2) 为什么 padding 浪费算力？  
3) 什么是梯度消失？为什么 RNN 容易发生？  
4) LSTM 的“加法通道”是哪条公式？为什么加法更稳？  
5) Q/K/V 各自是什么？为什么不能只用一个 x？  
6) 为什么 attention 要除以 √d？  
7) causal mask 为什么要填 -inf，不是 0？  
8) 位置编码解决了什么？没有会怎样？  
9) 残差连接为什么让深层更易训练？  
10) FFN 在 Transformer 里是什么角色？

### 14.2 动手练习（写代码，不要只想）
1) 给 `SelfAttention` 加 dropout（作用在 `w` 上）  
2) 把 `SelfAttention` 改成 Multi-Head（reshape 到 `[B,H,L,D/H]`）  
3) 写单元测试：随机挑 `i<j`，验证位置 `i` 对 `j` 的注意力权重为 0（因果）  
4) 用极小语料训练 2 层 Transformer LM，让它学会输出合理 bigram（如“我 爱 你”）

---

## 15) 总结与展望：你这一章真正“手撕”出来的逻辑链

你完成了什么推导？

- 变长序列 → 需要状态或全局访问  
- **RNN**：能处理变长，但梯度连乘导致遗忘  
- **LSTM**：加法通道缓解遗忘，但仍串行，难并行  
- **注意力**：全局检索，O(n²) 但可并行  
- **Transformer**：注意力 + 位置 + 残差 + LN + FFN + 因果掩码  
  → 组成可训练、可生成的基础积木

**本章金句**：Transformer 不是“发明出来的”，是被问题一步步“逼出来的”。

### 下一章展望
注意力虽强，但引出新问题：
1) **数据怎么喂才高效**（packing、mask、tokenizer）
2) **生成怎么加速**（KV Cache）

下一章把 Transformer 变成 GPT-1：无监督预训练 + decoder-only 的必然性，并把数据工程讲成主角。
