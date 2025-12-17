#!/usr/bin/env python3
"""
为章节3-10添加苏格拉底式HTML内容（通用版）
支持多种章节结构
"""

import re
import os

# 每个章节的苏格拉底式内容
CHAPTER_CONTENT = {
    3: {
        "title": "秩(Rank)的选择",
        "opening_questions": [
            "秩r=4和r=64，性能差距真的很大吗？怎么判断？",
            "不同任务需要的秩一样吗？翻译任务和情感分类呢？",
            "有没有一种方法可以自动找到最优的秩？",
            "秩越大一定越好吗？会有过拟合的风险吗？"
        ],
        "conflict_intuition": "直觉上，更复杂的任务应该需要更高的秩来捕获更多的变化模式。",
        "conflict_reality": "实验发现，很多任务用r=8就够了，r=64反而可能过拟合！",
        "self_check": [
            {
                "question": "为什么低秩(如r=4)在某些任务上也能工作得很好？",
                "options": ["A. 因为计算更快", "B. 因为任务本身的\"真实\"复杂度可能很低", "C. 因为低秩可以防止过拟合", "D. 纯粹是运气"],
                "correct": 1,
                "explanation": "任务的\"内在维度\"决定了需要多少秩。简单任务可能只需要调整几个关键方向。"
            },
            {
                "question": "选择秩时，以下哪个策略最合理？",
                "options": ["A. 总是选最大的秩", "B. 从小秩开始，逐步增加直到性能满意", "C. 随机选择", "D. 总是用r=8"],
                "correct": 1,
                "explanation": "从小秩开始的策略既节省资源，又能帮你理解任务的真实复杂度。"
            }
        ],
        "reflection": [
            "秩的选择本质上是在\"表达能力\"和\"泛化能力\"之间寻找平衡。",
            "不同的任务有不同的\"内在维度\"，这决定了最优秩的范围。",
            "实践中，r=8是一个很好的起点，大多数任务不需要超过r=16。"
        ]
    },
    4: {
        "title": "应用到Transformer",
        "opening_questions": [
            "Transformer的哪些层最\"值得\"应用LoRA？",
            "Query、Key、Value、Output——应该对哪些矩阵加LoRA？",
            "注意力机制和FFN层，哪个更重要？",
            "能不能只对最后几层应用LoRA？"
        ],
        "conflict_intuition": "FFN层参数量更大，应该是LoRA的主要目标。",
        "conflict_reality": "研究发现，对注意力层的Q、V矩阵应用LoRA往往效果更好！",
        "self_check": [
            {
                "question": "为什么通常推荐对Q和V应用LoRA，而不是K？",
                "options": ["A. K的维度太小", "B. Q和V直接影响注意力的\"查询\"和\"输出\"，对任务适配更关键", "C. K的梯度不稳定", "D. 只是传统习惯"],
                "correct": 1,
                "explanation": "Q决定\"要查询什么\"，V决定\"输出什么内容\"，这两者对任务特定的适配最为关键。"
            }
        ],
        "reflection": [
            "LoRA的应用位置选择体现了对Transformer架构的深入理解。",
            "不是所有层都同等重要——资源有限时，优先考虑注意力层的Q、V。",
            "未来可以探索自动化的层选择策略（如AdaLoRA）。"
        ]
    },
    5: {
        "title": "训练与推理",
        "opening_questions": [
            "LoRA训练时，原始权重W₀完全不更新吗？梯度怎么流动？",
            "推理时，能不能把LoRA权重\"合并\"回主模型？有什么好处？",
            "多个LoRA适配器能同时使用吗？怎么切换？",
            "LoRA的检查点应该怎么保存？需要保存什么？"
        ],
        "conflict_intuition": "推理时需要分别计算W₀x和BAx，会增加延迟。",
        "conflict_reality": "可以预先计算W' = W₀ + BA，推理时零额外开销！",
        "self_check": [
            {
                "question": "LoRA权重合并的主要好处是什么？",
                "options": ["A. 节省存储空间", "B. 推理时无额外计算开销，与原模型速度相同", "C. 防止权重泄露", "D. 提高精度"],
                "correct": 1,
                "explanation": "合并后的模型与全量微调的模型在结构上完全相同，推理速度也相同。"
            }
        ],
        "reflection": [
            "LoRA的训练-推理流程设计体现了工程实用性的考量。",
            "\"可合并性\"是LoRA相比Adapter等方法的重要优势。",
            "多LoRA切换能力使得个性化服务变得可行。"
        ]
    },
    6: {
        "title": "QLoRA量化技术",
        "opening_questions": [
            "4-bit量化会损失多少精度？为什么还能有效训练？",
            "NF4（Normal Float 4）和普通4-bit量化有什么区别？",
            "双重量化(Double Quantization)是什么？为什么需要它？",
            "QLoRA能在单张消费级显卡上微调多大的模型？"
        ],
        "conflict_intuition": "4-bit量化会严重损害模型性能，不可能用于训练。",
        "conflict_reality": "QLoRA可以用4-bit量化微调65B模型，性能接近全量微调！单张RTX 3090即可！",
        "self_check": [
            {
                "question": "NF4量化为什么比均匀量化更好？",
                "options": ["A. 计算更快", "B. NF4根据权重的正态分布特性优化量化点，信息损失更小", "C. NF4使用更少的比特", "D. NF4不需要校准"],
                "correct": 1,
                "explanation": "神经网络权重通常呈正态分布，NF4将量化点放在分布密集的区域，最大化信息保留。"
            }
        ],
        "reflection": [
            "QLoRA展示了量化和PEFT方法可以协同工作，互相增强。",
            "4-bit能工作的原因：训练的是高精度的LoRA，而非量化后的权重。",
            "这开启了\"消费级硬件训练大模型\"的可能性。"
        ]
    },
    7: {
        "title": "实验分析",
        "opening_questions": [
            "LoRA和全量微调的性能差距到底有多大？",
            "在什么情况下LoRA可能不如全量微调？",
            "不同PEFT方法（LoRA、Adapter、Prefix Tuning）各有什么优劣？",
            "消融实验告诉我们哪些超参数最重要？"
        ],
        "conflict_intuition": "参数量减少99%，性能一定会大幅下降。",
        "conflict_reality": "在大多数NLU任务上，LoRA的性能达到全量微调的95-100%！",
        "self_check": [
            {
                "question": "根据实验结果，LoRA最重要的超参数是什么？",
                "options": ["A. 学习率", "B. 秩r和应用位置的组合", "C. 训练轮数", "D. 批量大小"],
                "correct": 1,
                "explanation": "秩r决定表达能力，应用位置决定适配哪些层，两者的组合对性能影响最大。"
            }
        ],
        "reflection": [
            "实验数据是理论的最终检验——LoRA的有效性已被大量实验验证。",
            "没有\"最好\"的方法，只有\"最适合当前任务\"的方法。",
            "理解实验设计比记住具体数字更重要。"
        ]
    },
    8: {
        "title": "LoRA的变种",
        "opening_questions": [
            "能不能让秩r在训练过程中自动调整？",
            "LoRA+的\"不对称学习率\"是什么意思？为什么有效？",
            "DoRA的\"方向-幅度分解\"解决了什么问题？",
            "这些变种之间如何选择？"
        ],
        "conflict_intuition": "LoRA已经很简单有效了，变种可能只是微小改进。",
        "conflict_reality": "AdaLoRA可以自动剪枝冗余秩，LoRA+通过简单的学习率调整就能提升2%性能！",
        "self_check": [
            {
                "question": "AdaLoRA的核心创新是什么？",
                "options": ["A. 使用更大的秩", "B. 根据重要性自动分配不同层的秩，裁剪不重要的", "C. 使用不同的初始化", "D. 改变优化器"],
                "correct": 1,
                "explanation": "AdaLoRA认识到不同层需要的秩不同，通过重要性评分动态调整。"
            }
        ],
        "reflection": [
            "LoRA变种体现了\"在简单方法基础上持续优化\"的研究思路。",
            "每个变种都是针对特定问题的解决方案，理解问题比记住方法更重要。",
            "未来还会出现更多变种，但核心思想——低秩适配——会一直延续。"
        ]
    },
    9: {
        "title": "工程实践",
        "opening_questions": [
            "如何用PEFT库快速实现LoRA？需要几行代码？",
            "生产环境中如何管理多个LoRA适配器？",
            "LoRA模型如何部署？和普通模型有什么不同？",
            "常见的坑有哪些？如何避免？"
        ],
        "conflict_intuition": "将LoRA应用到实际项目会很复杂。",
        "conflict_reality": "使用PEFT库，只需3行代码就能将任何HuggingFace模型转换为LoRA版本！",
        "self_check": [
            {
                "question": "使用PEFT库时，哪个参数最重要？",
                "options": ["A. lora_alpha", "B. target_modules（决定对哪些层应用LoRA）", "C. task_type", "D. inference_mode"],
                "correct": 1,
                "explanation": "target_modules决定了LoRA应用到哪些层，这直接影响性能和资源消耗。"
            }
        ],
        "reflection": [
            "好的工具可以极大降低技术门槛——PEFT库让LoRA变得触手可及。",
            "工程实践中，\"简单可靠\"比\"复杂高效\"更重要。",
            "多LoRA管理是一个仍在发展的领域，值得关注。"
        ]
    },
    10: {
        "title": "理论深化",
        "opening_questions": [
            "为什么低秩近似在深度学习中普遍有效？",
            "LoRA和\"彩票假设\"有什么关系？",
            "从优化景观的角度，LoRA做了什么？",
            "LoRA的泛化性能为什么可能比全量微调更好？"
        ],
        "conflict_intuition": "减少参数会限制模型的表达能力，导致欠拟合。",
        "conflict_reality": "从泛化理论看，参数约束反而可能提高泛化能力，减少过拟合！",
        "self_check": [
            {
                "question": "\"内在维度假设\"对LoRA意味着什么？",
                "options": ["A. 模型参数可以任意压缩", "B. 任务适配的\"真实\"复杂度远低于参数空间维度", "C. 高维空间更好", "D. 所有任务的内在维度相同"],
                "correct": 1,
                "explanation": "即使参数空间是百万维的，任务适配可能只需要在几十维的子空间中进行。"
            }
        ],
        "reflection": [
            "理论理解帮助我们建立直觉，知道为什么方法有效，而不只是知道怎么用。",
            "LoRA的成功不是偶然——它与多个深度学习的基础理论相契合。",
            "最好的实践者是那些既懂理论又懂实践的人。"
        ]
    }
}

def generate_opening_html(chapter_num):
    """生成开篇苏格拉底内容"""
    content = CHAPTER_CONTENT.get(chapter_num, {})
    if not content:
        return ""

    questions_html = "\n".join([
        f'                <li class="question-item">{q}</li>'
        for q in content.get("opening_questions", [])
    ])

    return f'''
        <!-- 开篇思考：苏格拉底式引导 -->
        <div class="socratic-box">
            <div class="thinking-header">在学习本章之前，先思考这些问题...</div>
            <ul class="question-list">
{questions_html}
            </ul>
            <p style="margin-top: 1.5rem; color: var(--text-tertiary); font-size: 0.95rem; font-style: italic;">
                带着这些问题阅读，理解会更深刻...
            </p>
        </div>

        <!-- 认知冲突 -->
        <div class="cognitive-conflict">
            <div class="conflict-header">一个反直觉的现象</div>
            <div class="paradox">
                <p style="color: var(--text-primary); font-size: 1.05rem; margin-bottom: 0.75rem;">
                    <strong>直觉告诉我们：</strong>{content.get("conflict_intuition", "")}
                </p>
                <p style="color: #fb923c; font-size: 1.05rem;">
                    <strong>但实际上：</strong>{content.get("conflict_reality", "")}
                </p>
            </div>
            <p style="color: var(--text-secondary); margin-top: 1rem;">
                让我们来理解为什么...
            </p>
        </div>

'''

def generate_ending_html(chapter_num):
    """生成章节末尾的自我检验和反思内容"""
    content = CHAPTER_CONTENT.get(chapter_num, {})
    if not content:
        return ""

    # 生成自我检验题目
    check_html = ""
    for i, q in enumerate(content.get("self_check", []), 1):
        options_html = "\n".join([
            f'                        <div class="check-option" onclick="checkAnswer(this, {str(j == q["correct"]).lower()})">{opt}</div>'
            for j, opt in enumerate(q["options"])
        ])
        check_html += f'''
                <div class="check-question">
                    <div class="q-text">{i}. {q["question"]}</div>
                    <div class="check-options">
{options_html}
                    </div>
                    <div class="reveal-answer">
                        <strong>解析：</strong>{q["explanation"]}
                    </div>
                </div>
'''

    # 生成反思要点
    reflection_html = "\n".join([
        f'''                <div class="reflection-point">
                    {point}
                </div>'''
        for point in content.get("reflection", [])
    ])

    return f'''
            <!-- 苏格拉底式自我检验 -->
            <div class="self-check">
                <div class="check-header">自我检验：你真的理解了吗？</div>
{check_html}
            </div>

            <!-- 反思角落 -->
            <div class="reflection-corner">
                <div class="reflection-header">本章反思</div>
{reflection_html}
            </div>

'''

def find_opening_insertion_point(content):
    """查找开篇内容插入点（支持多种结构）"""
    # 模式1: </div>\n\n        <!-- Section
    pattern1 = r'(</div>\n\n)(        <!-- Section)'
    match = re.search(pattern1, content)
    if match:
        return match.start(1) + len(match.group(1)), match.group(2)

    # 模式2: </section>\n\n        <!-- Section
    pattern2 = r'(</section>\n\n)(        <!-- Section)'
    match = re.search(pattern2, content)
    if match:
        return match.start(1) + len(match.group(1)), match.group(2)

    # 模式3: hero结束后的第一个section注释（更灵活）
    pattern3 = r'(hero[\s\S]*?</(?:div|section)>)\s*\n\s*\n(\s*<!-- Section)'
    match = re.search(pattern3, content)
    if match:
        return match.end(1) + 2, match.group(2)

    return None, None

def find_ending_insertion_point(content):
    """查找末尾内容插入点（支持多种结构）"""
    # 模式1: 恭喜完成
    pattern1 = r'(\n\s*)(<div class="callout[^>]*>\s*<h3[^>]*>[^<]*恭喜)'
    match = re.search(pattern1, content)
    if match:
        return match.start()

    # 模式2: 下一步学习
    pattern2 = r'(\n\s*)(<div class="callout[^>]*>\s*<h3[^>]*>[^<]*下一步)'
    match = re.search(pattern2, content)
    if match:
        return match.start()

    # 模式3: 本章总结后的callout
    pattern3 = r'(\n\s*)(<div class="callout callout-tip"[^>]*>\s*\n\s*<h3)'
    matches = list(re.finditer(pattern3, content))
    if matches:
        # 返回最后一个匹配
        return matches[-1].start()

    # 模式4: Navigation前
    pattern4 = r'(\n\s*)(<!-- Navigation -->)'
    match = re.search(pattern4, content)
    if match:
        return match.start()

    # 模式5: nav-buttons前
    pattern5 = r'(\n\s*)(<div class="nav-buttons")'
    match = re.search(pattern5, content)
    if match:
        return match.start()

    return None

def process_chapter(chapter_num):
    """处理单个章节文件"""
    filepath = f"/Users/wangshi05/WebstormProjects/正则化/LoRA/chapter{chapter_num}.html"

    if not os.path.exists(filepath):
        print(f"文件不存在: {filepath}")
        return False

    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    modified = False

    # 检查是否已添加开篇苏格拉底内容
    if '<div class="socratic-box">' not in content:
        pos, next_text = find_opening_insertion_point(content)
        opening_html = generate_opening_html(chapter_num)
        if pos and opening_html:
            content = content[:pos] + opening_html + content[pos:]
            modified = True
            print(f"  ✅ 添加开篇内容 (位置: {pos})")
        else:
            print(f"  ⚠️ 未找到开篇插入点")

    # 检查是否已添加末尾内容
    if '<div class="self-check">' not in content:
        pos = find_ending_insertion_point(content)
        ending_html = generate_ending_html(chapter_num)
        if pos and ending_html:
            content = content[:pos] + ending_html + content[pos:]
            modified = True
            print(f"  ✅ 添加末尾内容 (位置: {pos})")
        else:
            print(f"  ⚠️ 未找到末尾插入点")

    if modified:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    else:
        print(f"  ⚠️ 未修改（可能已存在或未找到插入点）")
        return False

def main():
    print("开始添加苏格拉底式HTML内容（通用版）...")
    for chapter_num in range(3, 11):
        print(f"\n处理 Chapter {chapter_num}:")
        try:
            process_chapter(chapter_num)
        except Exception as e:
            print(f"  ❌ 处理失败: {e}")
            import traceback
            traceback.print_exc()
    print("\n完成！")

if __name__ == "__main__":
    main()
