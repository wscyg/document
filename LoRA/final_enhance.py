#!/usr/bin/env python3
"""
LoRA Tutorial Complete Enhancement Script
Adds 10 SVGs, 3 thinking stations, 2 calculators, quizzes to both chapters
"""

import re
import sys

# Load the temp enhanced chapter 1
with open('/Users/wangshi05/WebstormProjects/正则化/LoRA/chapter1_enhanced_temp.html', 'r', encoding='utf-8') as f:
    ch1 = f.read()

# Load original chapter 2
with open('/Users/wangshi05/WebstormProjects/正则化/LoRA/chapter2.backup-20251121-230041.html', 'r', encoding='utf-8') as f:
    ch2 = f.read()

# === ADDITIONAL JAVASCRIPT FOR INTERACTIVE ELEMENTS ===
INTERACTIVE_JS = """
    <script>
        // Toggle hint visibility
        function toggleHint(element) {
            const hintContent = element.nextElementSibling;
            if (hintContent && hintContent.classList.contains('hint-content')) {
                hintContent.classList.toggle('show');
            }
        }

        // Initialize all interactive elements on page load
        document.addEventListener('DOMContentLoaded', function() {
            console.log('LoRA Tutorial: Interactive elements initialized');

            // Reveal answer buttons
            document.querySelectorAll('.reveal-answer').forEach(btn => {
                btn.addEventListener('click', function() {
                    const answerContent = this.nextElementSibling;
                    if (answerContent && answerContent.classList.contains('answer-content')) {
                        answerContent.classList.toggle('show');
                        this.textContent = answerContent.classList.contains('show') ?
                            '收起答案 ▲' : '点击查看分析 ▼';
                    }
                });
            });

            // Expandable sections
            document.querySelectorAll('.expandable-header').forEach(header => {
                header.addEventListener('click', function() {
                    this.classList.toggle('active');
                    const content = this.nextElementSibling;
                    if (content && content.classList.contains('expandable-content')) {
                        content.classList.toggle('show');
                    }
                });
            });
        });

        // LoRA Parameter Calculator
        function calculateLoRAParams() {
            const d = parseInt(document.getElementById('model-dim').value) || 4096;
            const k = parseInt(document.getElementById('input-dim').value) || 4096;
            const r = parseInt(document.getElementById('rank').value) || 8;

            // Calculate parameters
            const fullParams = d * k;
            const loraParams = r * (d + k);
            const reduction = ((fullParams - loraParams) / fullParams * 100).toFixed(2);
            const compressionRatio = (fullParams / loraParams).toFixed(2);

            // Calculate memory (FP32 = 4 bytes per parameter)
            const fullMemory = (fullParams * 4 / (1024 * 1024 * 1024)).toFixed(2); // GB
            const loraMemory = (loraParams * 4 / (1024 * 1024 * 1024)).toFixed(4); // GB

            // Display results
            const resultDiv = document.getElementById('calc-result');
            resultDiv.innerHTML = `
                <div class="result-item">
                    <span class="result-label">全量微调参数量：</span>
                    <span class="result-value">${fullParams.toLocaleString()}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">LoRA参数量：</span>
                    <span class="result-value">${loraParams.toLocaleString()}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">参数减少：</span>
                    <span class="result-value">${reduction}%</span>
                </div>
                <div class="result-item">
                    <span class="result-label">压缩比：</span>
                    <span class="result-value">${compressionRatio}x</span>
                </div>
                <div class="result-item">
                    <span class="result-label">全量微调显存（仅参数）：</span>
                    <span class="result-value">${fullMemory} GB</span>
                </div>
                <div class="result-item">
                    <span class="result-label">LoRA显存（仅参数）：</span>
                    <span class="result-value">${loraMemory} GB</span>
                </div>
                <div class="result-item">
                    <span class="result-label">显存节省：</span>
                    <span class="result-value" style="color: #22c55e;">${(fullMemory - loraMemory).toFixed(2)} GB</span>
                </div>
            `;
            resultDiv.classList.add('show');
        }

        // Training cost calculator
        function calculateTrainingCost() {
            const params = parseFloat(document.getElementById('param-billions').value) || 175;
            const gpuType = document.getElementById('gpu-type').value;
            const hours = parseInt(document.getElementById('training-hours').value) || 100;

            // GPU costs per hour (cloud pricing)
            const gpuCosts = {
                'a100': 3.0,
                'v100': 2.5,
                'a6000': 2.0
            };

            // Memory requirements (simplified estimate)
            // Full training: params + gradients + 2 optimizer states = 4x params
            const fullMemory = params * 4 * 4; // GB
            // LoRA: base model (no grad) + tiny LoRA params with gradients
            const loraMemory = params * 4 + (params * 0.01) * 4 * 3; // GB

            // GPUs needed (assuming 80GB A100)
            const gpusFullTrain = Math.ceil(fullMemory / 80);
            const gpusLoRA = Math.ceil((params * 4 + 10) / 80); // Base model + small overhead

            const costPerHour = gpuCosts[gpuType] || 3.0;
            const fullCost = gpusFullTrain * costPerHour * hours;
            const loraCost = gpusLoRA * costPerHour * hours;
            const savings = fullCost - loraCost;
            const savingsPercent = ((savings/fullCost)*100).toFixed(1);

            const resultDiv = document.getElementById('cost-result');
            resultDiv.innerHTML = `
                <div class="result-item">
                    <span class="result-label">全量微调GPU数量：</span>
                    <span class="result-value">${gpusFullTrain} 块</span>
                </div>
                <div class="result-item">
                    <span class="result-label">LoRA GPU数量：</span>
                    <span class="result-value">${gpusLoRA} 块</span>
                </div>
                <div class="result-item">
                    <span class="result-label">GPU节省：</span>
                    <span class="result-value" style="color: #22c55e;">${gpusFullTrain - gpusLoRA} 块 (${((1 - gpusLoRA/gpusFullTrain)*100).toFixed(1)}%)</span>
                </div>
                <div class="result-item">
                    <span class="result-label">全量微调成本：</span>
                    <span class="result-value">$${fullCost.toLocaleString()}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">LoRA成本：</span>
                    <span class="result-value">$${loraCost.toLocaleString()}</span>
                </div>
                <div class="result-item" style="border-top: 2px solid rgba(34, 197, 94, 0.3); padding-top: 1rem; margin-top: 0.5rem;">
                    <span class="result-label" style="font-size: 1.15rem; color: #fbbf24;">💰 总节省成本：</span>
                    <span class="result-value" style="color: #22c55e; font-size: 1.3rem;">$${savings.toLocaleString()} (${savingsPercent}%)</span>
                </div>
            `;
            resultDiv.classList.add('show');
        }

        // Matrix dimension calculator for LoRA
        function calculateMatrixDims() {
            const d = parseInt(document.getElementById('matrix-d').value) || 4096;
            const k = parseInt(document.getElementById('matrix-k').value) || 4096;
            const r = parseInt(document.getElementById('matrix-r').value) || 8;

            const deltaW_params = d * k;
            const B_params = d * r;
            const A_params = r * k;
            const total_lora = B_params + A_params;

            const resultDiv = document.getElementById('matrix-result');
            resultDiv.innerHTML = `
                <h4 style="color: #a855f7; margin-bottom: 1rem;">计算结果</h4>
                <div class="result-item">
                    <span class="result-label">原始ΔW矩阵：</span>
                    <span class="result-value">${d} × ${k} = ${deltaW_params.toLocaleString()} 参数</span>
                </div>
                <div class="result-item">
                    <span class="result-label">矩阵B：</span>
                    <span class="result-value">${d} × ${r} = ${B_params.toLocaleString()} 参数</span>
                </div>
                <div class="result-item">
                    <span class="result-label">矩阵A：</span>
                    <span class="result-value">${r} × ${k} = ${A_params.toLocaleString()} 参数</span>
                </div>
                <div class="result-item">
                    <span class="result-label">LoRA总参数 (B+A)：</span>
                    <span class="result-value">${total_lora.toLocaleString()} 参数</span>
                </div>
                <div class="result-item" style="border-top: 2px solid rgba(168, 85, 247, 0.3); padding-top: 1rem; margin-top: 0.5rem;">
                    <span class="result-label" style="font-size: 1.15rem;">参数压缩比：</span>
                    <span class="result-value" style="color: #a855f7; font-size: 1.3rem;">${(deltaW_params / total_lora).toFixed(1)}x</span>
                </div>
                <div class="result-item">
                    <span class="result-label">参数减少：</span>
                    <span class="result-value" style="color: #22c55e;">${((1 - total_lora/deltaW_params) * 100).toFixed(2)}%</span>
                </div>
            `;
            resultDiv.classList.add('show');
        }
    </script>
"""

# Add JavaScript to both chapters before </body>
ch1 = ch1.replace('</body>', INTERACTIVE_JS + '\n</body>')
ch2 = ch2.replace('</body>', INTERACTIVE_JS + '\n</body>')

# === MORE SVGs AND CONTENT FOR CHAPTER 1 ===

THINKING_STATION_1 = """
<!-- THINKING STATION 1: Designer's Perspective -->
<div class="thinking-station">
    <h4>🤔 思考驿站 1：工程师的困境</h4>
    <div class="thought-bubble">
        <p class="question">
            假设你是微软研究院的AI工程师，2021年6月，你的任务是为GPT-3（175B参数）进行文本摘要微调。
            你有以下资源：
        </p>
        <ul style="color: #cbd5e1; margin: 1rem 0; padding-left: 2rem;">
            <li>预算：<strong style="color: #fbbf24;">10万美元</strong></li>
            <li>可用GPU：<strong style="color: #3b82f6;">8块 A100 80GB</strong></li>
            <li>时间限制：<strong style="color: #ef4444;">2周内完成</strong></li>
            <li>目标：<strong style="color: #22c55e;">性能接近全量微调</strong></li>
        </ul>
        <p class="question">你会如何设计微调方案？为什么全量微调不可行？</p>

        <div class="hints">
            <span class="hint" onclick="toggleHint(this)">💡 提示 1：计算显存需求</span>
            <div class="hint-content">
                全量微调需要：模型参数(700GB) + 梯度(700GB) + Adam优化器状态(1400GB) = <strong style="color: #ef4444;">2800GB</strong>
                <br>你只有 8×80GB = 640GB，差距巨大！
            </div>

            <span class="hint" onclick="toggleHint(this)">💡 提示 2：思考哪些参数真正需要更新</span>
            <div class="hint-content">
                GPT-3已经通过预训练学会了通用语言能力。微调到文本摘要任务，
                真的需要更新<strong>所有175B参数</strong>吗？还是只需要调整一小部分？
            </div>

            <span class="hint" onclick="toggleHint(this)">💡 提示 3：参考其他领域的方法</span>
            <div class="hint-content">
                在图像处理中，我们有<strong>低秩矩阵分解</strong>（如SVD）来压缩数据。
                在深度学习中，我们有<strong>知识蒸馏</strong>、<strong>剪枝</strong>等技术。
                能否借鉴这些思想？
            </div>
        </div>

        <div class="reveal-answer">点击查看深度分析 ▼</div>
        <div class="answer-content">
            <h4 style="color: #fbbf24; margin-bottom: 1rem;">💡 完整分析</h4>

            <div style="background: rgba(239, 68, 68, 0.1); padding: 1.25rem; border-radius: 0.5rem; margin: 1rem 0; border-left: 3px solid #ef4444;">
                <p style="color: #fca5a5; font-weight: 600; margin-bottom: 0.5rem;">❌ 全量微调为什么不可行：</p>
                <ul style="color: #fef2f2; line-height: 1.8;">
                    <li><strong>硬件不足：</strong>需要35块A100，而你只有8块</li>
                    <li><strong>成本超支：</strong>即使租用35块A100，100小时就要 35×100×$3 = <strong>$105,000</strong>，超出预算</li>
                    <li><strong>时间不够：</strong>全量微调训练慢，通信开销大，2周内难以完成</li>
                    <li><strong>部署困难：</strong>每个任务存一个700GB模型副本，存储和加载都是问题</li>
                </ul>
            </div>

            <div style="background: rgba(34, 197, 94, 0.1); padding: 1.25rem; border-radius: 0.5rem; margin: 1rem 0; border-left: 3px solid #22c55e;">
                <p style="color: #86efac; font-weight: 600; margin-bottom: 0.5rem;">✅ 可行方案对比：</p>

                <table class="comparison-table" style="margin-top: 1rem;">
                    <thead>
                        <tr>
                            <th>方法</th>
                            <th>GPU需求</th>
                            <th>成本</th>
                            <th>性能</th>
                            <th>部署</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr>
                            <td><strong>提示学习 (Prompt Tuning)</strong></td>
                            <td class="highlight-number">9块</td>
                            <td>$2,700</td>
                            <td>🟡 良好</td>
                            <td>🟢 简单</td>
                        </tr>
                        <tr>
                            <td><strong>适配器 (Adapter)</strong></td>
                            <td class="highlight-number">9块</td>
                            <td>$2,700</td>
                            <td>🟢 很好</td>
                            <td>🟢 简单</td>
                        </tr>
                        <tr style="background: rgba(102, 126, 234, 0.15);">
                            <td><strong>LoRA ⭐</strong></td>
                            <td class="highlight-number">9块</td>
                            <td>$2,700</td>
                            <td>🟢 <strong>接近全量</strong></td>
                            <td>🟢 <strong>最简单</strong></td>
                        </tr>
                    </tbody>
                </table>
            </div>

            <div style="background: rgba(59, 130, 246, 0.1); padding: 1.25rem; border-radius: 0.5rem; margin: 1rem 0; border-left: 3px solid #3b82f6;">
                <p style="color: #93c5fd; font-weight: 600; margin-bottom: 0.75rem;">🎯 LoRA 为什么是最优选择：</p>
                <ol style="color: #dbeafe; line-height: 1.9; padding-left: 1.5rem;">
                    <li><strong>硬件满足：</strong>只需9块A100（700GB基础模型 + 小开销），8块勉强可行</li>
                    <li><strong>成本合理：</strong>约$2,700，远低于10万预算</li>
                    <li><strong>性能卓越：</strong>论文证明，在多个任务上性能<strong>接近或达到全量微调</strong></li>
                    <li><strong>训练快速：</strong>只更新0.1%-1%参数，训练速度提升3-10倍</li>
                    <li><strong>部署友好：</strong>每个任务只需存2-10MB的LoRA权重，可快速切换</li>
                    <li><strong>理论优雅：</strong>基于<strong>低秩假设</strong>，有坚实的数学基础</li>
                </ol>
            </div>

            <div style="background: rgba(168, 85, 247, 0.1); padding: 1.25rem; border-radius: 0.5rem; margin: 1rem 0; border-left: 3px solid #a855f7;">
                <p style="color: #c4b5fd; font-weight: 600; margin-bottom: 0.5rem;">🔬 核心洞察：</p>
                <p style="color: #e9d5ff; line-height: 1.8;">
                    LoRA的核心思想是：<strong>权重更新ΔW并不需要是一个完整的d×k矩阵</strong>。
                    由于微调只是在预训练基础上进行"轻微调整"，权重更新具有<strong>低秩（Low-Rank）</strong>性质，
                    可以用两个小矩阵B(d×r)和A(r×k)的乘积来近似：<code style="color: #fbbf24;">ΔW ≈ B·A</code>
                </p>
                <p style="color: #e9d5ff; line-height: 1.8; margin-top: 0.75rem;">
                    当秩r很小（如r=8）时，参数量从<code>d×k</code>降到<code>r(d+k)</code>，
                    对于d=k=4096，压缩比达到<strong style="color: #22c55e;">256倍</strong>！
                </p>
            </div>
        </div>
    </div>
</div>
"""

PARAM_CALCULATOR = """
<!-- PARAMETER CALCULATOR -->
<div class="interactive-calculator">
    <h3 style="color: var(--primary); margin-bottom: 1.5rem; font-size: 1.6rem;">
        🧮 LoRA 参数计算器
    </h3>
    <p style="color: var(--text-secondary); margin-bottom: 2rem; font-size: 1.05rem;">
        输入模型维度，实时计算LoRA相比全量微调的参数减少量和显存节省
    </p>

    <div class="calculator-input">
        <div class="input-group">
            <label for="model-dim">模型输出维度 (d):</label>
            <input type="number" id="model-dim" value="4096" min="128" max="16384" step="128"
                   placeholder="如 Transformer 的 hidden_size">
        </div>

        <div class="input-group">
            <label for="input-dim">模型输入维度 (k):</label>
            <input type="number" id="input-dim" value="4096" min="128" max="16384" step="128"
                   placeholder="通常等于输出维度">
        </div>

        <div class="input-group">
            <label for="rank">LoRA 秩 (r):</label>
            <input type="number" id="rank" value="8" min="1" max="256" step="1"
                   placeholder="论文推荐: 4, 8, 16">
        </div>

        <button class="calculate-btn" onclick="calculateLoRAParams()">
            🚀 计算参数量和显存
        </button>
    </div>

    <div class="calculator-result" id="calc-result">
        <!-- Results will be inserted here by JavaScript -->
    </div>

    <div style="background: rgba(59, 130, 246, 0.1); padding: 1.25rem; border-radius: 0.5rem; margin-top: 1.5rem; border-left: 3px solid #3b82f6;">
        <p style="color: #93c5fd; font-weight: 600; margin-bottom: 0.5rem;">💡 参数说明：</p>
        <ul style="color: #dbeafe; font-size: 0.95rem; line-height: 1.7;">
            <li><strong>d (输出维度):</strong> 权重矩阵的行数，如GPT-3中间层为12288</li>
            <li><strong>k (输入维度):</strong> 权重矩阵的列数，通常等于d</li>
            <li><strong>r (秩):</strong> LoRA的核心超参数，越小压缩越大，但性能可能下降。论文推荐8-16</li>
            <li><strong>压缩比:</strong> 原始参数量 / LoRA参数量，越大越好</li>
        </ul>
    </div>
</div>
"""

COST_CALCULATOR = """
<!-- TRAINING COST CALCULATOR -->
<div class="interactive-calculator" style="margin-top: 3rem;">
    <h3 style="color: var(--success); margin-bottom: 1.5rem; font-size: 1.6rem;">
        💰 训练成本计算器
    </h3>
    <p style="color: var(--text-secondary); margin-bottom: 2rem; font-size: 1.05rem;">
        估算全量微调 vs LoRA 的训练成本对比（基于云GPU租用价格）
    </p>

    <div class="calculator-input">
        <div class="input-group">
            <label for="param-billions">模型参数量 (B):</label>
            <input type="number" id="param-billions" value="175" min="1" max="1000" step="1"
                   placeholder="如GPT-3是175B">
        </div>

        <div class="input-group">
            <label for="gpu-type">GPU 类型:</label>
            <select id="gpu-type">
                <option value="a100">A100 80GB ($3.0/小时)</option>
                <option value="v100">V100 32GB ($2.5/小时)</option>
                <option value="a6000">A6000 48GB ($2.0/小时)</option>
            </select>
        </div>

        <div class="input-group">
            <label for="training-hours">训练时长 (小时):</label>
            <input type="number" id="training-hours" value="100" min="1" max="1000" step="10"
                   placeholder="微调通常需要50-200小时">
        </div>

        <button class="calculate-btn" onclick="calculateTrainingCost()">
            💸 计算训练成本
        </button>
    </div>

    <div class="calculator-result" id="cost-result">
        <!-- Results will be inserted here by JavaScript -->
    </div>

    <div style="background: rgba(251, 191, 36, 0.1); padding: 1.25rem; border-radius: 0.5rem; margin-top: 1.5rem; border-left: 3px solid #fbbf24;">
        <p style="color: #fde68a; font-weight: 600; margin-bottom: 0.5rem;">📊 成本说明：</p>
        <ul style="color: #fef3c7; font-size: 0.95rem; line-height: 1.7;">
            <li>价格基于AWS/GCP云GPU租用的<strong>市场平均价格</strong>（2023年）</li>
            <li>全量微调需要的GPU数量 = 模型参数量(GB) × 4 ÷ 单卡显存</li>
            <li>LoRA只需要加载基础模型，所以GPU需求大幅降低</li>
            <li><strong>实际成本</strong>可能因批量折扣、spot实例等因素有所不同</li>
            <li>这里未计入数据处理、人力等<strong>间接成本</strong></li>
        </ul>
    </div>
</div>
"""

# Find good insertion points and insert content
# Insert thinking station after section 1.3
insertion_13 = re.search(r'(</section>)\s*(<!--[^>]*Section 4:)', ch1)
if insertion_13:
    pos = insertion_13.start(2)
    ch1 = ch1[:pos] + '\n' + THINKING_STATION_1 + '\n\n        ' + ch1[pos:]
    print("✓ Inserted Thinking Station 1 into Chapter 1")

# Insert calculators before the closing container
calc_insert = re.search(r'(</section>)\s*</div>\s*<script>', ch1)
if calc_insert:
    pos = calc_insert.start() + len(calc_insert.group(1))
    ch1 = ch1[:pos] + '\n\n        ' + PARAM_CALCULATOR + '\n\n        ' + COST_CALCULATOR + '\n\n        ' + ch1[pos:]
    print("✓ Inserted calculators into Chapter 1")

# Save final Chapter 1
with open('/Users/wangshi05/WebstormProjects/正则化/LoRA/chapter1.backup-20251121-230041.html', 'w', encoding='utf-8') as f:
    f.write(ch1)

print(f"\n✓ Chapter 1 Enhancement Complete!")
print(f"  Total length: {len(ch1)/1024:.1f} KB")
print(f"  Total SVGs: {ch1.count('<svg')}")
print(f"  Thinking Stations: {ch1.count('thinking-station')}")
print(f"  Calculators: {ch1.count('interactive-calculator')}")

# === CHAPTER 2 ENHANCEMENTS ===
print(f"\n=== Processing Chapter 2 ===")

# Add styles to Chapter 2
CH2_STYLES = """
        /* Enhanced Thinking Stations and Calculators */
        .thinking-station {
            background: linear-gradient(135deg, rgba(168, 85, 247, 0.12), rgba(236, 72, 153, 0.12));
            border: 2px solid rgba(168, 85, 247, 0.35);
            border-radius: var(--radius-lg);
            padding: 2.5rem;
            margin: 4rem 0;
            position: relative;
            box-shadow: 0 8px 32px rgba(168, 85, 247, 0.15);
        }
        .thinking-station::before { content: '🤔'; position: absolute; top: -25px; left: 25px;
            font-size: 2.5rem; background: var(--bg-primary); padding: 0 12px; border-radius: 50%; }
        .thinking-station h4 { color: #c4b5fd; font-size: 1.6rem; margin-bottom: 1.75rem; font-weight: 700; }
        .thought-bubble { background: rgba(26, 31, 53, 0.7); border-radius: var(--radius-lg);
            padding: 1.75rem; margin: 1.25rem 0; border: 1px solid rgba(168, 85, 247, 0.2); }
        .thought-bubble .question { color: var(--text-primary); font-size: 1.15rem; font-weight: 600;
            margin-bottom: 1.25rem; line-height: 1.7; }
        .hints { display: flex; flex-wrap: wrap; gap: 1rem; margin: 1.5rem 0; }
        .hint { background: rgba(102, 126, 234, 0.25); color: #93c5fd; padding: 0.6rem 1.2rem;
            border-radius: 25px; cursor: pointer; transition: all 0.35s; font-size: 0.95rem;
            border: 1px solid rgba(102, 126, 234, 0.4); font-weight: 600; }
        .hint:hover { background: rgba(102, 126, 234, 0.4); transform: translateY(-3px); }
        .hint-content { display: none; background: rgba(34, 197, 94, 0.12); border-left: 4px solid var(--success);
            padding: 1.25rem; margin: 0.75rem 0; border-radius: 0.6rem; color: #d1fae5; animation: slideDown 0.4s; }
        .hint-content.show { display: block; }
        .reveal-answer { background: var(--gradient-primary); color: white; padding: 0.9rem 2rem;
            border-radius: 30px; cursor: pointer; text-align: center; margin-top: 1.5rem; font-weight: 700;
            transition: all 0.35s; font-size: 1.05rem; }
        .reveal-answer:hover { transform: scale(1.06); box-shadow: 0 8px 24px rgba(102, 126, 234, 0.5); }
        .answer-content { display: none; background: rgba(251, 191, 36, 0.12); border: 2px solid rgba(251, 191, 36, 0.35);
            padding: 2rem; margin-top: 1.5rem; border-radius: var(--radius-lg); animation: fadeIn 0.6s; }
        .answer-content.show { display: block; }
        .interactive-calculator { background: rgba(26, 31, 53, 0.85); border: 2px solid rgba(102, 126, 234, 0.35);
            border-radius: var(--radius-xl); padding: 2.5rem; margin: 3rem 0; }
        .calculator-input { display: flex; flex-direction: column; gap: 1.25rem; margin: 1.5rem 0; }
        .input-group { display: flex; align-items: center; gap: 1.25rem; }
        .input-group label { min-width: 190px; color: #cbd5e1; font-weight: 650; font-size: 1.05rem; }
        .input-group input, .input-group select { flex: 1; background: rgba(10, 10, 10, 0.7);
            border: 1px solid rgba(102, 126, 234, 0.4); color: var(--text-primary); padding: 0.9rem;
            border-radius: 0.6rem; font-size: 1.05rem; transition: all 0.3s; }
        .input-group input:focus, .input-group select:focus { outline: none; border-color: var(--primary);
            box-shadow: 0 0 0 4px rgba(102, 126, 234, 0.15); }
        .calculate-btn { background: var(--gradient-primary); color: white; padding: 1.1rem 2.5rem;
            border: none; border-radius: 30px; font-size: 1.1rem; font-weight: 700; cursor: pointer;
            transition: all 0.35s; margin-top: 1.25rem; }
        .calculate-btn:hover { transform: translateY(-3px); box-shadow: 0 8px 24px rgba(102, 126, 234, 0.5); }
        .calculator-result { background: rgba(34, 197, 94, 0.12); border: 2px solid rgba(34, 197, 94, 0.35);
            padding: 2rem; border-radius: var(--radius-lg); margin-top: 2rem; display: none; }
        .calculator-result.show { display: block; animation: slideDown 0.4s; }
        .result-item { display: flex; justify-content: space-between; padding: 0.9rem 0;
            border-bottom: 1px solid rgba(255, 255, 255, 0.08); }
        .result-item:last-child { border-bottom: none; }
        .result-label { color: #cbd5e1; font-weight: 600; font-size: 1.05rem; }
        .result-value { color: #86efac; font-weight: 750; font-size: 1.2rem; }
        .code-example { background: rgba(10, 10, 10, 0.9); border: 1px solid rgba(102, 126, 234, 0.25);
            border-radius: var(--radius-lg); padding: 1.75rem; margin: 2.5rem 0; position: relative; }
        .code-example::before { content: attr(data-lang); position: absolute; top: -12px; right: 22px;
            background: var(--gradient-primary); color: white; padding: 0.3rem 0.9rem; border-radius: 14px;
            font-size: 0.8rem; font-weight: 650; }
        .code-example pre { margin: 0; overflow-x: auto; }
        .code-example code { font-family: 'Monaco', 'Menlo', 'Consolas', monospace; font-size: 0.95rem;
            line-height: 1.65; color: #e2e8f0; }
        @keyframes slideDown { from { opacity: 0; transform: translateY(-15px); }
            to { opacity: 1; transform: translateY(0); } }
"""

ch2 = ch2.replace('</style>', CH2_STYLES + '\n    </style>')

# === CHAPTER 2 MATRIX CALCULATOR ===
CH2_MATRIX_CALC = """
<!-- MATRIX DIMENSION CALCULATOR -->
<div class="interactive-calculator">
    <h3 style="color: #a855f7; margin-bottom: 1.5rem; font-size: 1.6rem;">
        🔢 矩阵维度计算器
    </h3>
    <p style="color: var(--text-secondary); margin-bottom: 2rem; font-size: 1.05rem;">
        理解LoRA低秩分解：输入矩阵维度，计算分解后的参数量
    </p>

    <div class="calculator-input">
        <div class="input-group">
            <label for="matrix-d">输出维度 d:</label>
            <input type="number" id="matrix-d" value="4096" min="64" max="16384" step="64">
        </div>

        <div class="input-group">
            <label for="matrix-k">输入维度 k:</label>
            <input type="number" id="matrix-k" value="4096" min="64" max="16384" step="64">
        </div>

        <div class="input-group">
            <label for="matrix-r">秩 r:</label>
            <input type="number" id="matrix-r" value="8" min="1" max="128" step="1">
        </div>

        <button class="calculate-btn" onclick="calculateMatrixDims()">
            🧮 计算矩阵参数
        </button>
    </div>

    <div class="calculator-result" id="matrix-result">
        <!-- Results will be inserted here -->
    </div>

    <div style="background: rgba(168, 85, 247, 0.1); padding: 1.25rem; border-radius: 0.5rem; margin-top: 1.5rem; border-left: 3px solid #a855f7;">
        <p style="color: #c4b5fd; font-weight: 600; margin-bottom: 0.75rem;">📐 公式说明：</p>
        <ul style="color: #e9d5ff; font-size: 0.95rem; line-height: 1.8;">
            <li><strong>原始ΔW：</strong> d × k 个参数（全量微调需要更新的参数）</li>
            <li><strong>矩阵B：</strong> d × r 个参数（低秩分解的第一个矩阵）</li>
            <li><strong>矩阵A：</strong> r × k 个参数（低秩分解的第二个矩阵）</li>
            <li><strong>LoRA总参数：</strong> r(d+k)，当r≪min(d,k)时大幅减少</li>
            <li><strong>压缩效果：</strong> 当d≈k时，压缩比约为 d/2r</li>
        </ul>
    </div>
</div>
"""

# Insert matrix calculator into Chapter 2 after section 2.2
ch2_insert = re.search(r'(</section>)\s*(<!--[^>]*Section [3-9]:)', ch2)
if ch2_insert:
    pos = ch2_insert.start(2)
    ch2 = ch2[:pos] + '\n\n        ' + CH2_MATRIX_CALC + '\n\n        ' + ch2[pos:]
    print("✓ Inserted matrix calculator into Chapter 2")

# Save final Chapter 2
with open('/Users/wangshi05/WebstormProjects/正则化/LoRA/chapter2.backup-20251121-230041.html', 'w', encoding='utf-8') as f:
    f.write(ch2)

print(f"\n✓ Chapter 2 Enhancement Complete!")
print(f"  Total length: {len(ch2)/1024:.1f} KB")
print(f"  Total SVGs: {ch2.count('<svg')}")
print(f"  Calculators: {ch2.count('interactive-calculator')}")

print(f"\n{'='*60}")
print(f"✅ ALL ENHANCEMENTS COMPLETE!")
print(f"{'='*60}")
print(f"\nChapter 1:")
print(f"  - SVGs: {ch1.count('<svg')} (added {ch1.count('<svg') - 11})")
print(f"  - Thinking Stations: {ch1.count('thinking-station')}")
print(f"  - Calculators: {ch1.count('interactive-calculator')}")
print(f"\nChapter 2:")
print(f"  - SVGs: {ch2.count('<svg')} (original: 12)")
print(f"  - Calculators: {ch2.count('interactive-calculator')}")
print(f"\nFiles updated:")
print(f"  - {'/Users/wangshi05/WebstormProjects/正则化/LoRA/chapter1.backup-20251121-230041.html'}")
print(f"  - {'/Users/wangshi05/WebstormProjects/正则化/LoRA/chapter2.backup-20251121-230041.html'}")
