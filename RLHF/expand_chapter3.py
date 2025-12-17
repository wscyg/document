#!/usr/bin/env python3
"""
扩充第3章到4000+行
添加所有缺失的SVG图表和3.4节内容
"""

def get_additional_content():
    """生成要添加到第3章的额外内容"""

    additional_content = '''
        <!-- SVG 11: 数据编码流程 -->
        <div class="svg-container">
            <div class="svg-title">SVG 11: 数据编码与批处理流程</div>
            <svg viewBox="0 0 800 600" style="width: 100%; height: auto;">
                <defs>
                    <linearGradient id="grad11" x1="0%" y1="0%" x2="100%" y2="100%">
                        <stop offset="0%" style="stop-color:#00e5ff;stop-opacity:0.8" />
                        <stop offset="100%" style="stop-color:#d946ef;stop-opacity:0.8" />
                    </linearGradient>
                    <marker id="arrow11" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
                        <polygon points="0 0, 10 3, 0 6" fill="#00e5ff" />
                    </marker>
                </defs>

                <!-- 原始数据 -->
                <rect x="50" y="30" width="300" height="100" rx="10" fill="rgba(217,70,239,0.1)" stroke="#d946ef" stroke-width="2"/>
                <text x="200" y="60" text-anchor="middle" fill="#d946ef" font-size="14" font-weight="bold">原始比较数据</text>
                <text x="70" y="90" fill="#cbd5e1" font-size="12">{"prompt": "解释量子计算",</text>
                <text x="70" y="110" fill="#cbd5e1" font-size="12"> "chosen": "量子计算利用...",</text>

                <!-- 步骤1: 拼接 -->
                <rect x="450" y="30" width="300" height="100" rx="10" fill="rgba(0,229,255,0.1)" stroke="#00e5ff" stroke-width="2"/>
                <text x="600" y="60" text-anchor="middle" fill="#00e5ff" font-size="14" font-weight="bold">步骤1: 文本拼接</text>
                <text x="470" y="90" fill="#cbd5e1" font-size="12">chosen_text = prompt + chosen</text>
                <text x="470" y="110" fill="#cbd5e1" font-size="12">rejected_text = prompt + rejected</text>

                <line x1="350" y1="80" x2="440" y2="80" stroke="#d946ef" stroke-width="2" marker-end="url(#arrow11)"/>

                <!-- 步骤2: Tokenization -->
                <rect x="450" y="180" width="300" height="120" rx="10" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
                <text x="600" y="210" text-anchor="middle" fill="#22c55e" font-size="14" font-weight="bold">步骤2: Tokenization</text>
                <text x="470" y="240" fill="#cbd5e1" font-size="11">tokenizer(text, padding=True,</text>
                <text x="470" y="255" fill="#cbd5e1" font-size="11">          truncation=True,</text>
                <text x="470" y="270" fill="#cbd5e1" font-size="11">          max_length=512)</text>
                <text x="470" y="290" fill="#94a3b8" font-size="10">→ input_ids, attention_mask</text>

                <line x1="600" y1="130" x2="600" y2="180" stroke="#00e5ff" stroke-width="2" marker-end="url(#arrow11)"/>

                <!-- 步骤3: 批处理张量 -->
                <rect x="50" y="350" width="700" height="200" rx="10" fill="rgba(245,158,11,0.1)" stroke="#f59e0b" stroke-width="2"/>
                <text x="400" y="380" text-anchor="middle" fill="#f59e0b" font-size="14" font-weight="bold">步骤3: 构建批处理张量</text>

                <g transform="translate(80, 400)">
                    <!-- chosen输入 -->
                    <rect width="280" height="120" rx="8" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
                    <text x="140" y="25" text-anchor="middle" fill="#22c55e" font-size="13" font-weight="bold">chosen_inputs</text>
                    <text x="20" y="50" fill="#cbd5e1" font-size="11">input_ids: [B, L]</text>
                    <text x="20" y="70" fill="#cbd5e1" font-size="11">  [[101, 2054, ...],</text>
                    <text x="20" y="85" fill="#cbd5e1" font-size="11">   [101, 3342, ...],</text>
                    <text x="20" y="100" fill="#cbd5e1" font-size="11">   ...]</text>
                </g>

                <g transform="translate(400, 400)">
                    <!-- rejected输入 -->
                    <rect width="280" height="120" rx="8" fill="rgba(239,68,68,0.1)" stroke="#ef4444" stroke-width="2"/>
                    <text x="140" y="25" text-anchor="middle" fill="#ef4444" font-size="13" font-weight="bold">rejected_inputs</text>
                    <text x="20" y="50" fill="#cbd5e1" font-size="11">input_ids: [B, L]</text>
                    <text x="20" y="70" fill="#cbd5e1" font-size="11">  [[101, 2054, ...],</text>
                    <text x="20" y="85" fill="#cbd5e1" font-size="11">   [101, 1045, ...],</text>
                    <text x="20" y="100" fill="#cbd5e1" font-size="11">   ...]</text>
                </g>

                <line x1="600" y1="300" x2="400" y2="350" stroke="#22c55e" stroke-width="2" marker-end="url(#arrow11)"/>
            </svg>
        </div>

        <div class="qa-card">
            <div class="question">🤔 为什么要将Prompt和Response拼接在一起？</div>
            <div class="answer">
                <strong>答案：这样奖励模型才能理解上下文！</strong><br>
                <ul>
                    <li>Prompt提供了任务背景和要求</li>
                    <li>Response是模型的回答</li>
                    <li>两者拼接后，奖励模型才能判断"这个回答是否适合这个问题"</li>
                    <li>如果只输入Response，RM无法知道这是在回答什么问题</li>
                </ul>
                例如："解释相对论"的好回答，用在"讲个笑话"就不合适了。
            </div>
        </div>

        <!-- SVG 12: Bradley-Terry损失计算流程 -->
        <div class="svg-container">
            <div class="svg-title">SVG 12: Bradley-Terry损失计算详解</div>
            <svg viewBox="0 0 800 500" style="width: 100%; height: auto;">
                <!-- 步骤1: 前向传播 -->
                <rect x="50" y="30" width="300" height="80" rx="10" fill="rgba(0,229,255,0.1)" stroke="#00e5ff" stroke-width="2"/>
                <text x="200" y="60" text-anchor="middle" fill="#00e5ff" font-size="14" font-weight="bold">步骤1: 计算两个奖励</text>
                <text x="70" y="85" fill="#cbd5e1" font-size="12">r_chosen = model(prompt + chosen)</text>
                <text x="70" y="100" fill="#cbd5e1" font-size="12">r_rejected = model(prompt + rejected)</text>

                <!-- 步骤2: 计算差值 -->
                <rect x="450" y="30" width="300" height="80" rx="10" fill="rgba(217,70,239,0.1)" stroke="#d946ef" stroke-width="2"/>
                <text x="600" y="60" text-anchor="middle" fill="#d946ef" font-size="14" font-weight="bold">步骤2: 计算奖励差</text>
                <text x="470" y="85" fill="#cbd5e1" font-size="12">diff = r_chosen - r_rejected</text>
                <text x="470" y="100" fill="#94a3b8" font-size="11">diff应该 > 0 (chosen更好)</text>

                <line x1="350" y1="70" x2="440" y2="70" stroke="#00e5ff" stroke-width="2" marker-end="url(#arrow11)"/>

                <!-- 步骤3: Sigmoid -->
                <rect x="250" y="160" width="300" height="80" rx="10" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
                <text x="400" y="190" text-anchor="middle" fill="#22c55e" font-size="14" font-weight="bold">步骤3: Sigmoid函数</text>
                <text x="270" y="215" fill="#cbd5e1" font-size="12">prob = σ(diff) = 1 / (1 + exp(-diff))</text>
                <text x="270" y="230" fill="#94a3b8" font-size="11">prob是chosen优于rejected的概率</text>

                <line x1="600" y1="110" x2="400" y2="160" stroke="#d946ef" stroke-width="2" marker-end="url(#arrow11)"/>

                <!-- 步骤4: 负对数似然 -->
                <rect x="250" y="290" width="300" height="80" rx="10" fill="rgba(245,158,11,0.1)" stroke="#f59e0b" stroke-width="2"/>
                <text x="400" y="320" text-anchor="middle" fill="#f59e0b" font-size="14" font-weight="bold">步骤4: 负对数似然损失</text>
                <text x="270" y="345" fill="#cbd5e1" font-size="12">loss = -log(prob) = -log(σ(diff))</text>
                <text x="270" y="360" fill="#94a3b8" font-size="11">最小化loss → 最大化prob</text>

                <line x1="400" y1="240" x2="400" y2="290" stroke="#22c55e" stroke-width="2" marker-end="url(#arrow11)"/>

                <!-- 示例计算 -->
                <rect x="50" y="410" width="700" height="70" rx="8" fill="rgba(0,229,255,0.05)" stroke="#00e5ff" stroke-width="1"/>
                <text x="400" y="435" text-anchor="middle" fill="#00e5ff" font-size="13" font-weight="bold">示例计算</text>
                <text x="70" y="460" fill="#cbd5e1" font-size="12">
                    r_chosen=2.5, r_rejected=1.0 → diff=1.5 → σ(1.5)≈0.82 → loss≈0.20 (好)
                </text>
                <text x="70" y="475" fill="#ef4444" font-size="12">
                    r_chosen=1.0, r_rejected=2.5 → diff=-1.5 → σ(-1.5)≈0.18 → loss≈1.71 (差)
                </text>
            </svg>
        </div>

        <div class="formula-box">
            <div style="color: #d946ef; font-weight: 600; margin-bottom: 15px;">完整损失函数推导</div>
            <div class="formula">
                ℒ = -𝔼<sub>(x,y<sub>w</sub>,y<sub>l</sub>)~D</sub>[log σ(r<sub>θ</sub>(x, y<sub>w</sub>) - r<sub>θ</sub>(x, y<sub>l</sub>))]
            </div>
            <div style="margin-top: 20px; color: #94a3b8; font-size: 0.95em;">
                其中：<br>
                • x 是Prompt<br>
                • y<sub>w</sub> 是chosen (preferred) response<br>
                • y<sub>l</sub> 是rejected (less preferred) response<br>
                • r<sub>θ</sub> 是奖励模型<br>
                • D 是比较数据集
            </div>
        </div>

        <!-- SVG 13: 反向传播流程 -->
        <div class="svg-container">
            <div class="svg-title">SVG 13: 梯度反向传播流程</div>
            <svg viewBox="0 0 800 600" style="width: 100%; height: auto;">
                <!-- 前向传播链 -->
                <g transform="translate(100, 50)">
                    <text x="300" y="0" text-anchor="middle" fill="#00e5ff" font-size="16" font-weight="bold">前向传播 →</text>

                    <rect x="0" y="20" width="120" height="60" rx="8" fill="rgba(0,229,255,0.1)" stroke="#00e5ff" stroke-width="2"/>
                    <text x="60" y="55" text-anchor="middle" fill="#00e5ff" font-size="12">Input</text>

                    <rect x="160" y="20" width="120" height="60" rx="8" fill="rgba(0,229,255,0.1)" stroke="#00e5ff" stroke-width="2"/>
                    <text x="220" y="55" text-anchor="middle" fill="#00e5ff" font-size="12">Backbone</text>

                    <rect x="320" y="20" width="120" height="60" rx="8" fill="rgba(0,229,255,0.1)" stroke="#00e5ff" stroke-width="2"/>
                    <text x="380" y="55" text-anchor="middle" fill="#00e5ff" font-size="12">Value Head</text>

                    <rect x="480" y="20" width="120" height="60" rx="8" fill="rgba(0,229,255,0.1)" stroke="#00e5ff" stroke-width="2"/>
                    <text x="540" y="55" text-anchor="middle" fill="#00e5ff" font-size="12">Loss</text>

                    <!-- 箭头 -->
                    <line x1="120" y1="50" x2="160" y2="50" stroke="#00e5ff" stroke-width="2" marker-end="url(#arrow11)"/>
                    <line x1="280" y1="50" x2="320" y2="50" stroke="#00e5ff" stroke-width="2" marker-end="url(#arrow11)"/>
                    <line x1="440" y1="50" x2="480" y2="50" stroke="#00e5ff" stroke-width="2" marker-end="url(#arrow11)"/>
                </g>

                <!-- 反向传播链 -->
                <g transform="translate(100, 200)">
                    <text x="300" y="0" text-anchor="middle" fill="#22c55e" font-size="16" font-weight="bold">← 反向传播（梯度）</text>

                    <rect x="480" y="20" width="120" height="80" rx="8" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
                    <text x="540" y="50" text-anchor="middle" fill="#22c55e" font-size="11" font-weight="bold">∂L/∂L = 1</text>
                    <text x="540" y="70" text-anchor="middle" fill="#cbd5e1" font-size="10">损失对自己</text>
                    <text x="540" y="85" text-anchor="middle" fill="#cbd5e1" font-size="10">的梯度</text>

                    <rect x="320" y="20" width="120" height="80" rx="8" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
                    <text x="380" y="50" text-anchor="middle" fill="#22c55e" font-size="11" font-weight="bold">∂L/∂r</text>
                    <text x="380" y="70" text-anchor="middle" fill="#cbd5e1" font-size="10">Value Head</text>
                    <text x="380" y="85" text-anchor="middle" fill="#cbd5e1" font-size="10">权重梯度</text>

                    <rect x="160" y="20" width="120" height="80" rx="8" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
                    <text x="220" y="50" text-anchor="middle" fill="#22c55e" font-size="11" font-weight="bold">∂L/∂h</text>
                    <text x="220" y="70" text-anchor="middle" fill="#cbd5e1" font-size="10">Backbone</text>
                    <text x="220" y="85" text-anchor="middle" fill="#cbd5e1" font-size="10">参数梯度</text>

                    <rect x="0" y="20" width="120" height="80" rx="8" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
                    <text x="60" y="50" text-anchor="middle" fill="#22c55e" font-size="11" font-weight="bold">∂L/∂x</text>
                    <text x="60" y="70" text-anchor="middle" fill="#cbd5e1" font-size="10">输入梯度</text>
                    <text x="60" y="85" text-anchor="middle" fill="#cbd5e1" font-size="10">(不使用)</text>

                    <!-- 箭头 -->
                    <line x1="480" y1="60" x2="440" y2="60" stroke="#22c55e" stroke-width="2" marker-end="url(#arrow11)" transform="rotate(180 460 60)"/>
                    <line x1="320" y1="60" x2="280" y2="60" stroke="#22c55e" stroke-width="2" marker-end="url(#arrow11)" transform="rotate(180 300 60)"/>
                    <line x1="160" y1="60" x2="120" y2="60" stroke="#22c55e" stroke-width="2" marker-end="url(#arrow11)" transform="rotate(180 140 60)"/>
                </g>

                <!-- 参数更新 -->
                <g transform="translate(100, 350)">
                    <rect width="600" height="180" rx="10" fill="rgba(245,158,11,0.1)" stroke="#f59e0b" stroke-width="2"/>
                    <text x="300" y="30" text-anchor="middle" fill="#f59e0b" font-size="15" font-weight="bold">参数更新（Adam优化器）</text>

                    <text x="30" y="65" fill="#cbd5e1" font-size="13" font-weight="600">Value Head参数更新：</text>
                    <text x="50" y="90" fill="#cbd5e1" font-size="11">W_value ← W_value - lr * ∂L/∂W_value</text>

                    <text x="30" y="125" fill="#cbd5e1" font-size="13" font-weight="600">Backbone参数更新（如果不冻结）：</text>
                    <text x="50" y="150" fill="#cbd5e1" font-size="11">W_backbone ← W_backbone - lr * ∂L/∂W_backbone</text>

                    <text x="30" y="175" fill="#94a3b8" font-size="11">lr = 1e-5 (小学习率避免破坏预训练知识)</text>
                </g>

                <!-- 梯度裁剪说明 -->
                <rect x="100" y="545" width="600" height="40" rx="6" fill="rgba(239,68,68,0.1)" stroke="#ef4444" stroke-width="2"/>
                <text x="400" y="570" text-anchor="middle" fill="#ef4444" font-size="12">
                    ⚠️ 梯度裁剪：clip_grad_norm_(parameters, 1.0) 防止梯度爆炸
                </text>
            </svg>
        </div>

        <div class="tip-box">
            <strong style="color: #22c55e;">💡 训练技巧</strong><br>
            <ul>
                <li><strong>小学习率</strong>：1e-5而非预训练的1e-4，避免破坏已学到的语言知识</li>
                <li><strong>梯度裁剪</strong>：限制梯度范数≤1.0，防止某些batch导致的梯度爆炸</li>
                <li><strong>少量epoch</strong>：通常2-3个epoch足够，过多会过拟合</li>
                <li><strong>混合精度</strong>：使用fp16加速训练，节省显存</li>
            </ul>
        </div>

        <!-- SVG 14: 训练曲线 -->
        <div class="svg-container">
            <div class="svg-title">SVG 14: 奖励模型训练曲线（InstructGPT数据）</div>
            <svg viewBox="0 0 900 500" style="width: 100%; height: auto;">
                <!-- 损失曲线 -->
                <g transform="translate(50, 30)">
                    <text x="350" y="0" text-anchor="middle" fill="#00e5ff" font-size="16" font-weight="bold">训练损失（Loss）</text>

                    <!-- 坐标轴 -->
                    <line x1="50" y1="200" x2="650" y2="200" stroke="#64748b" stroke-width="2"/>
                    <line x1="50" y1="20" x2="50" y2="200" stroke="#64748b" stroke-width="2"/>

                    <!-- Y轴标签 -->
                    <text x="20" y="30" fill="#94a3b8" font-size="12">0.8</text>
                    <text x="20" y="80" fill="#94a3b8" font-size="12">0.6</text>
                    <text x="20" y="130" fill="#94a3b8" font-size="12">0.4</text>
                    <text x="20" y="180" fill="#94a3b8" font-size="12">0.2</text>
                    <text x="20" y="205" fill="#94a3b8" font-size="12">0.0</text>

                    <!-- X轴标签 -->
                    <text x="50" y="220" fill="#94a3b8" font-size="12">0</text>
                    <text x="200" y="220" fill="#94a3b8" font-size="12">5k</text>
                    <text x="350" y="220" fill="#94a3b8" font-size="12">10k</text>
                    <text x="500" y="220" fill="#94a3b8" font-size="12">15k</text>
                    <text x="640" y="220" fill="#94a3b8" font-size="12">Steps</text>

                    <!-- 训练曲线 -->
                    <path d="M 50,30 Q 150,35 200,50 T 350,90 T 500,130 T 650,150"
                          fill="none" stroke="#00e5ff" stroke-width="3" opacity="0.8"/>

                    <!-- 验证曲线 -->
                    <path d="M 50,35 Q 150,45 200,60 T 350,100 T 500,138 T 650,155"
                          fill="none" stroke="#d946ef" stroke-width="3" opacity="0.8" stroke-dasharray="5,5"/>

                    <!-- 图例 -->
                    <line x="550" y="240" x2="580" y2="240" stroke="#00e5ff" stroke-width="3"/>
                    <text x="590" y="245" fill="#00e5ff" font-size="12">训练集</text>

                    <line x="550" y="260" x2="580" y2="260" stroke="#d946ef" stroke-width="3" stroke-dasharray="5,5"/>
                    <text x="590" y="265" fill="#d946ef" font-size="12">验证集</text>
                </g>

                <!-- 准确率曲线 -->
                <g transform="translate(50, 280)">
                    <text x="350" y="0" text-anchor="middle" fill="#22c55e" font-size="16" font-weight="bold">预测准确率（Accuracy）</text>

                    <!-- 坐标轴 -->
                    <line x1="50" y1="200" x2="650" y2="200" stroke="#64748b" stroke-width="2"/>
                    <line x1="50" y1="20" x2="50" y2="200" stroke="#64748b" stroke-width="2"/>

                    <!-- Y轴标签 -->
                    <text x="15" y="30" fill="#94a3b8" font-size="12">100%</text>
                    <text x="20" y="65" fill="#94a3b8" font-size="12">80%</text>
                    <text x="20" y="100" fill="#94a3b8" font-size="12">60%</text>
                    <text x="20" y="135" fill="#94a3b8" font-size="12">40%</text>
                    <text x="20" y="205" fill="#94a3b8" font-size="12">0%</text>

                    <!-- X轴标签 -->
                    <text x="50" y="220" fill="#94a3b8" font-size="12">0</text>
                    <text x="200" y="220" fill="#94a3b8" font-size="12">5k</text>
                    <text x="350" y="220" fill="#94a3b8" font-size="12">10k</text>
                    <text x="500" y="220" fill="#94a3b8" font-size="12">15k</text>
                    <text x="640" y="220" fill="#94a3b8" font-size="12">Steps</text>

                    <!-- 准确率曲线 -->
                    <path d="M 50,110 Q 150,105 200,90 T 350,70 T 500,55 T 650,47"
                          fill="none" stroke="#22c55e" stroke-width="3" opacity="0.8"/>

                    <!-- 关键点标注 -->
                    <circle cx="650" cy="47" r="5" fill="#22c55e"/>
                    <text x="660" y="40" fill="#22c55e" font-size="13" font-weight="bold">72%</text>
                    <text x="660" y="55" fill="#94a3b8" font-size="10">(InstructGPT报告)</text>
                </g>
            </svg>
        </div>

        <p>
            从训练曲线可以看到几个关键特征：
        </p>
        <ul>
            <li><strong>快速收敛</strong>：前5k步loss快速下降，说明模型快速学习了基本的偏好模式</li>
            <li><strong>平稳后期</strong>：10k步后曲线趋于平稳，继续训练收益递减</li>
            <li><strong>准确率上限</strong>：最终稳定在~72%，这是人类标注一致性的上限</li>
            <li><strong>无明显过拟合</strong>：训练集和验证集曲线接近，说明模型泛化良好</li>
        </ul>

        <!-- SVG 15: 完整代码执行示例 -->
        <div class="svg-container">
            <div class="svg-title">SVG 15: 完整训练流程时序图</div>
            <svg viewBox="0 0 1000 700" style="width: 100%; height: auto;">
                <!-- 时间轴 -->
                <line x1="50" y1="50" x2="50" y2="650" stroke="#64748b" stroke-width="3"/>
                <text x="70" y="40" fill="#00e5ff" font-size="16" font-weight="bold">训练流程时间线</text>

                <!-- Step 1: 加载数据 -->
                <g transform="translate(50, 80)">
                    <circle r="8" fill="#00e5ff"/>
                    <rect x="20" y="-30" width="900" height="60" rx="8" fill="rgba(0,229,255,0.1)" stroke="#00e5ff" stroke-width="2"/>
                    <text x="40" y="-5" fill="#00e5ff" font-size="14" font-weight="bold">Step 1: 加载模型和数据</text>
                    <text x="40" y="15" fill="#cbd5e1" font-size="11">• 加载6B预训练模型</text>
                </g>

                <!-- Step 2: Epoch循环 -->
                <g transform="translate(50, 180)">
                    <circle r="8" fill="#d946ef"/>
                    <rect x="20" y="-30" width="900" height="60" rx="8" fill="rgba(217,70,239,0.1)" stroke="#d946ef" stroke-width="2"/>
                    <text x="40" y="-5" fill="#d946ef" font-size="14" font-weight="bold">Step 2: 开始Epoch循环 (3个epochs)</text>
                    <text x="40" y="15" fill="#cbd5e1" font-size="11">• Epoch 1/3开始</text>
                </g>

                <!-- Step 3: Batch循环 -->
                <g transform="translate(50, 280)">
                    <circle r="8" fill="#22c55e"/>
                    <rect x="20" y="-30" width="900" height="80" rx="8" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
                    <text x="40" y="-5" fill="#22c55e" font-size="14" font-weight="bold">Step 3: Mini-batch训练</text>
                    <text x="40" y="15" fill="#cbd5e1" font-size="11">• 取4条比较数据</text>
                    <text x="40" y="30" fill="#cbd5e1" font-size="11">• Tokenize: prompt+chosen, prompt+rejected</text>
                    <text x="40" y="45" fill="#cbd5e1" font-size="11">• 转换为PyTorch张量，移到GPU</text>
                </g>

                <!-- Step 4: 前向传播 -->
                <g transform="translate(50, 400)">
                    <circle r="8" fill="#f59e0b"/>
                    <rect x="20" y="-30" width="900" height="80" rx="8" fill="rgba(245,158,11,0.1)" stroke="#f59e0b" stroke-width="2"/>
                    <text x="40" y="-5" fill="#f59e0b" font-size="14" font-weight="bold">Step 4: 前向传播</text>
                    <text x="40" y="15" fill="#cbd5e1" font-size="11">• r_chosen = model(chosen_inputs) → [4] 标量</text>
                    <text x="40" y="30" fill="#cbd5e1" font-size="11">• r_rejected = model(rejected_inputs) → [4] 标量</text>
                    <text x="40" y="45" fill="#cbd5e1" font-size="11">• 示例: r_chosen=[2.1, 1.8, 2.5, 1.9], r_rejected=[0.9, 1.2, 0.7, 1.1]</text>
                </g>

                <!-- Step 5: 损失计算 -->
                <g transform="translate(50, 520)">
                    <circle r="8" fill="#ef4444"/>
                    <rect x="20" y="-30" width="900" height="60" rx="8" fill="rgba(239,68,68,0.1)" stroke="#ef4444" stroke-width="2"/>
                    <text x="40" y="-5" fill="#ef4444" font-size="14" font-weight="bold">Step 5: 计算损失</text>
                    <text x="40" y="15" fill="#cbd5e1" font-size="11">• loss = -log(sigmoid(r_chosen - r_rejected)).mean() = 0.25</text>
                </g>

                <!-- Step 6: 反向传播 -->
                <g transform="translate(50, 620)">
                    <circle r="8" fill="#00e5ff"/>
                    <rect x="20" y="-30" width="900" height="60" rx="8" fill="rgba(0,229,255,0.1)" stroke="#00e5ff" stroke-width="2"/>
                    <text x="40" y="-5" fill="#00e5ff" font-size="14" font-weight="bold">Step 6: 反向传播 + 参数更新</text>
                    <text x="40" y="15" fill="#cbd5e1" font-size="11">• loss.backward() → 计算梯度 → optimizer.step() → 更新参数</text>
                </g>
            </svg>
        </div>

        <div class="code-block">
            <div class="code-header">📝 使用训练好的奖励模型</div>
            <pre><code>"""
使用训练好的奖励模型对新回复评分
"""

def score_responses(prompt, responses):
    """
    对多个候选回复评分

    参数:
        prompt: str - 用户提示词
        responses: List[str] - 候选回复列表

    返回:
        scores: List[float] - 每个回复的奖励分数
    """
    # 加载训练好的模型
    model = RewardModel.from_pretrained("./reward_model_final")
    tokenizer = AutoTokenizer.from_pretrained("./reward_model_final")
    model.eval()  # 评估模式

    scores = []
    with torch.no_grad():  # 不需要梯度
        for response in responses:
            # 拼接并编码
            text = prompt + response
            inputs = tokenizer(
                text,
                return_tensors="pt",
                truncation=True,
                max_length=512
            )

            # 计算奖励
            reward = model(inputs['input_ids'], inputs['attention_mask'])
            scores.append(reward.item())

    return scores


# 示例使用
prompt = "请解释什么是量子计算？"
responses = [
    "量子计算是利用量子力学原理进行计算的新型计算方式...",  # 高质量
    "量子计算就是用量子做计算。",  # 低质量
    "我不太清楚。",  # 很差
]

scores = score_responses(prompt, responses)
for i, (resp, score) in enumerate(zip(responses, scores)):
    print(f"回复{i+1} (分数={score:.2f}): {resp[:50]}...")

# 输出:
# 回复1 (分数=2.34): 量子计算是利用量子力学原理进行计算的新型计算方式...
# 回复2 (分数=0.87): 量子计算就是用量子做计算。...
# 回复3 (分数=-0.52): 我不太清楚。...
</code></pre>
        </div>

        <div class="tip-box">
            <strong style="color: #22c55e;">💡 实践建议</strong><br>
            训练好的奖励模型可以用于：
            <ul>
                <li><strong>PPO训练</strong>：作为强化学习的奖励信号（第4章）</li>
                <li><strong>Best-of-N采样</strong>：生成N个回复，选择RM分数最高的</li>
                <li><strong>质量监控</strong>：实时监控生产环境中的回复质量</li>
                <li><strong>数据筛选</strong>：自动筛选高质量训练数据</li>
            </ul>
        </div>

        <!-- ===== 3.4节：奖励模型的评估与问题 ===== -->
        <h2>3.4 奖励模型的评估与问题</h2>

        <p>
            训练完奖励模型后，我们需要评估它的性能，并了解可能存在的问题。
            这一节将深入探讨奖励模型的评估方法和常见陷阱。
        </p>

        <h3>评估指标</h3>

        <div class="qa-card">
            <div class="question">🤔 如何评估奖励模型的好坏？</div>
            <div class="answer">
                奖励模型本质上是一个<strong>二分类器</strong>：给定两个回复，预测哪个更好。
                因此可以用分类指标来评估：
                <ul>
                    <li><strong>准确率（Accuracy）</strong>：模型预测正确的比例</li>
                    <li><strong>AUC（Area Under ROC Curve）</strong>：衡量排序能力</li>
                    <li><strong>与人类一致性</strong>：模型预测与人类偏好的一致程度</li>
                </ul>
            </div>
        </div>

        <!-- SVG 16: 评估指标可视化 -->
        <div class="svg-container">
            <div class="svg-title">SVG 16: 奖励模型评估指标</div>
            <svg viewBox="0 0 900 500" style="width: 100%; height: auto;">
                <!-- 准确率 -->
                <g transform="translate(50, 30)">
                    <rect width="250" height="200" rx="10" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
                    <text x="125" y="30" text-anchor="middle" fill="#22c55e" font-size="16" font-weight="bold">准确率</text>

                    <!-- 圆形进度条 -->
                    <circle cx="125" cy="120" r="60" fill="none" stroke="#334155" stroke-width="10"/>
                    <circle cx="125" cy="120" r="60" fill="none" stroke="#22c55e" stroke-width="10"
                            stroke-dasharray="271" stroke-dashoffset="76" transform="rotate(-90 125 120)"/>
                    <text x="125" y="130" text-anchor="middle" fill="#22c55e" font-size="32" font-weight="bold">72%</text>

                    <text x="125" y="195" text-anchor="middle" fill="#cbd5e1" font-size="12">
                        InstructGPT验证集
                    </text>
                </g>

                <!-- AUC -->
                <g transform="translate(350, 30)">
                    <rect width="250" height="200" rx="10" fill="rgba(0,229,255,0.1)" stroke="#00e5ff" stroke-width="2"/>
                    <text x="125" y="30" text-anchor="middle" fill="#00e5ff" font-size="16" font-weight="bold">AUC Score</text>

                    <!-- ROC曲线示意 -->
                    <g transform="translate(25, 50)">
                        <!-- 坐标轴 -->
                        <line x1="0" y1="120" x2="200" y2="120" stroke="#64748b" stroke-width="2"/>
                        <line x1="0" y1="0" x2="0" y2="120" stroke="#64748b" stroke-width="2"/>

                        <!-- 对角线（随机） -->
                        <line x1="0" y1="120" x2="200" y2="0" stroke="#64748b" stroke-width="1" stroke-dasharray="5,5" opacity="0.5"/>

                        <!-- ROC曲线 -->
                        <path d="M 0,120 Q 20,100 40,70 T 80,30 T 120,10 T 160,3 L 200,0"
                              fill="none" stroke="#00e5ff" stroke-width="3"/>

                        <!-- 填充区域 -->
                        <path d="M 0,120 Q 20,100 40,70 T 80,30 T 120,10 T 160,3 L 200,0 L 200,120 Z"
                              fill="#00e5ff" opacity="0.2"/>

                        <text x="100" y="140" text-anchor="middle" fill="#94a3b8" font-size="10">FPR</text>
                        <text x="-15" y="60" fill="#94a3b8" font-size="10">TPR</text>
                    </g>

                    <text x="125" y="195" text-anchor="middle" fill="#00e5ff" font-size="20" font-weight="bold">0.81</text>
                </g>

                <!-- 人类一致性 -->
                <g transform="translate(650, 30)">
                    <rect width="200" height="200" rx="10" fill="rgba(217,70,239,0.1)" stroke="#d946ef" stroke-width="2"/>
                    <text x="100" y="30" text-anchor="middle" fill="#d946ef" font-size="16" font-weight="bold">人类一致性</text>

                    <g transform="translate(20, 50)">
                        <!-- 模型vs人类对比 -->
                        <rect y="0" width="160" height="30" rx="5" fill="#22c55e" opacity="0.7"/>
                        <text x="80" y="20" text-anchor="middle" fill="white" font-size="12" font-weight="bold">72%</text>
                        <text x="170" y="20" fill="#22c55e" font-size="11">RM</text>

                        <rect y="40" width="160" height="30" rx="5" fill="#d946ef" opacity="0.7"/>
                        <text x="80" y="60" text-anchor="middle" fill="white" font-size="12" font-weight="bold">72%</text>
                        <text x="170" y="60" fill="#d946ef" font-size="11">人类κ</text>

                        <text x="80" y="95" text-anchor="middle" fill="#22c55e" font-size="13" font-weight="bold">
                            ✓ 匹配！
                        </text>
                        <text x="80" y="115" text-anchor="middle" fill="#cbd5e1" font-size="10">
                            RM准确率 ≈ 人类
                        </text>
                        <text x="80" y="130" text-anchor="middle" fill="#cbd5e1" font-size="10">
                            标注一致性
                        </text>
                    </g>
                </g>

                <!-- 关键洞察 -->
                <rect x="50" y="260" width="800" height="210" rx="10" fill="rgba(245,158,11,0.05)" stroke="#f59e0b" stroke-width="2"/>
                <text x="450" y="290" text-anchor="middle" fill="#f59e0b" font-size="15" font-weight="bold">
                    关键洞察：为什么准确率只有72%？
                </text>

                <g transform="translate(70, 310)">
                    <text y="0" fill="#cbd5e1" font-size="13" font-weight="600">这不是模型的问题，而是任务的本质！</text>

                    <text y="30" fill="#cbd5e1" font-size="12">
                        <tspan x="0" dy="0">1. <tspan fill="#00e5ff" font-weight="bold">人类标注员之间的一致性就是72%</tspan> (Fleiss' Kappa)</tspan>
                        <tspan x="20" dy="18">→ 这意味着有28%的case人类自己也有分歧</tspan>
                    </text>

                    <text y="80" fill="#cbd5e1" font-size="12">
                        <tspan x="0" dy="0">2. <tspan fill="#22c55e" font-weight="bold">RM达到72%准确率 = 学会了人类的平均偏好</tspan></tspan>
                        <tspan x="20" dy="18">→ 继续提高准确率可能会过拟合某些标注员的个人偏好</tspan>
                    </text>

                    <text y="130" fill="#cbd5e1" font-size="12">
                        <tspan x="0" dy="0">3. <tspan fill="#d946ef" font-weight="bold">主观性强的任务（如创意写作）天然难以达到高一致性</tspan></tspan>
                        <tspan x="20" dy="18">→ 追求100%准确率既不现实也不合理</tspan>
                    </text>

                    <text y="175" fill="#f59e0b" font-size="13" font-weight="bold">
                        💡 结论：72%准确率对于RLHF来说已经足够好！
                    </text>
                </g>
            </svg>
        </div>

        <h3>奖励分布分析</h3>

        <!-- SVG 17: 奖励分布图 -->
        <div class="svg-container">
            <div class="svg-title">SVG 17: 训练后的奖励模型评分分布</div>
            <svg viewBox="0 0 800 450" style="width: 100%; height: auto;">
                <!-- 坐标轴 -->
                <line x1="100" y1="350" x2="700" y2="350" stroke="#64748b" stroke-width="2"/>
                <line x1="100" y1="50" x2="100" y2="350" stroke="#64748b" stroke-width="2"/>

                <!-- X轴标签 -->
                <text x="700" y="370" fill="#94a3b8" font-size="14">奖励值</text>
                <text x="80" y="360" fill="#94a3b8" font-size="12">-2</text>
                <text x="200" y="360" fill="#94a3b8" font-size="12">-1</text>
                <text x="325" y="360" fill="#94a3b8" font-size="12">0</text>
                <text x="450" y="360" fill="#94a3b8" font-size="12">1</text>
                <text x="575" y="360" fill="#94a3b8" font-size="12">2</text>
                <text x="680" y="360" fill="#94a3b8" font-size="12">3</text>

                <!-- Y轴标签 -->
                <text x="50" y="60" fill="#94a3b8" font-size="14">频率</text>

                <!-- 低质量回复分布（红色） -->
                <path d="M 100,350 L 110,340 L 120,320 L 140,280 L 160,240 L 180,210 L 200,200 L 220,210 L 240,230 L 260,260 L 280,300 L 300,330 L 320,345 L 340,350"
                      fill="rgba(239,68,68,0.3)" stroke="#ef4444" stroke-width="3"/>
                <text x="150" y="180" fill="#ef4444" font-size="14" font-weight="bold">低质量回复</text>
                <text x="150" y="200" fill="#ef4444" font-size="11">r ∈ [-2, 0]</text>

                <!-- 中等质量回复分布（橙色） -->
                <path d="M 280,350 L 300,330 L 320,300 L 340,250 L 360,200 L 380,160 L 400,140 L 420,150 L 440,180 L 460,220 L 480,270 L 500,320 L 520,345 L 540,350"
                      fill="rgba(245,158,11,0.3)" stroke="#f59e0b" stroke-width="3"/>
                <text x="350" y="120" fill="#f59e0b" font-size="14" font-weight="bold">中等质量</text>
                <text x="350" y="140" fill="#f59e0b" font-size="11">r ∈ [0, 2]</text>

                <!-- 高质量回复分布（绿色） -->
                <path d="M 460,350 L 480,340 L 500,310 L 520,270 L 540,220 L 560,170 L 580,130 L 600,100 L 620,90 L 640,100 L 660,130 L 680,180 L 700,250 L 710,300 L 720,340 L 730,350"
                      fill="rgba(34,197,94,0.3)" stroke="#22c55e" stroke-width="3"/>
                <text x="580" y="70" fill="#22c55e" font-size="14" font-weight="bold">高质量回复</text>
                <text x="580" y="90" fill="#22c55e" font-size="11">r ∈ [2, 4]</text>

                <!-- 示例标注 -->
                <g transform="translate(100, 390)">
                    <rect width="600" height="50" rx="6" fill="rgba(100,116,139,0.1)" stroke="#64748b" stroke-width="1"/>
                    <text x="10" y="20" fill="#cbd5e1" font-size="11">
                        示例：r=-0.5 "我不知道" | r=0.8 "量子计算是..." | r=2.3 "量子计算利用量子力学原理..."
                    </text>
                    <text x="10" y="38" fill="#94a3b8" font-size="10">
                        注意：奖励值是相对的，只有差值（r₁-r₂）才有意义
                    </text>
                </g>
            </svg>
        </div>

        <div class="warning-box">
            <strong style="color: #f59e0b;">⚠️ 重要提示：奖励值的相对性</strong><br>
            奖励模型输出的数值<strong>本身没有绝对意义</strong>！
            <ul>
                <li>r=2.3不代表"2.3分"，只是一个相对值</li>
                <li>重要的是<strong>差值</strong>：r₁-r₂表示y₁比y₂好多少</li>
                <li>可以给所有奖励加一个常数，不影响PPO训练</li>
                <li>不同RM之间的奖励值不可比较</li>
            </ul>
        </div>

        <h3>奖励模型的三大问题</h3>

        <p>
            虽然奖励模型在RLHF中至关重要，但它并不完美。以下是三个主要问题：
        </p>

        <!-- SVG 18-20: 三大问题概览 -->
        <div class="svg-container">
            <div class="svg-title">SVG 18: 奖励模型的三大问题</div>
            <svg viewBox="0 0 900 400" style="width: 100%; height: auto;">
                <!-- 问题1: Reward Hacking -->
                <g transform="translate(50, 30)">
                    <rect width="240" height="320" rx="12" fill="rgba(239,68,68,0.1)" stroke="#ef4444" stroke-width="3"/>
                    <text x="120" y="30" text-anchor="middle" fill="#ef4444" font-size="16" font-weight="bold">问题1: Reward Hacking</text>
                    <text x="120" y="50" text-anchor="middle" fill="#ef4444" font-size="13">(奖励劫持)</text>

                    <text x="20" y="85" fill="#cbd5e1" font-size="12" font-weight="600">现象：</text>
                    <text x="20" y="105" fill="#cbd5e1" font-size="11">模型找到RM的漏洞，</text>
                    <text x="20" y="120" fill="#cbd5e1" font-size="11">获得高分但质量差</text>

                    <text x="20" y="155" fill="#cbd5e1" font-size="12" font-weight="600">案例：</text>
                    <text x="20" y="175" fill="#cbd5e1" font-size="11">• 生成超长回复</text>
                    <text x="20" y="190" fill="#cbd5e1" font-size="11">• 过度使用礼貌用语</text>
                    <text x="20" y="205" fill="#cbd5e1" font-size="11">• 重复用户的话</text>
                    <text x="20" y="220" fill="#cbd5e1" font-size="11">• 避免给出具体答案</text>

                    <text x="20" y="255" fill="#cbd5e1" font-size="12" font-weight="600">原因：</text>
                    <text x="20" y="275" fill="#cbd5e1" font-size="11">RM在训练数据外</text>
                    <text x="20" y="290" fill="#cbd5e1" font-size="11">不可靠</text>

                    <text x="120" y="320" text-anchor="middle" fill="#ef4444" font-size="11" font-weight="bold">频率: 常见</text>
                </g>

                <!-- 问题2: 分布外泛化 -->
                <g transform="translate(330, 30)">
                    <rect width="240" height="320" rx="12" fill="rgba(245,158,11,0.1)" stroke="#f59e0b" stroke-width="3"/>
                    <text x="120" y="30" text-anchor="middle" fill="#f59e0b" font-size="16" font-weight="bold">问题2: 分布外泛化</text>
                    <text x="120" y="50" text-anchor="middle" fill="#f59e0b" font-size="13">(OOD Generalization)</text>

                    <text x="20" y="85" fill="#cbd5e1" font-size="12" font-weight="600">现象：</text>
                    <text x="20" y="105" fill="#cbd5e1" font-size="11">RM对新类型prompt</text>
                    <text x="20" y="120" fill="#cbd5e1" font-size="11">评分不准确</text>

                    <text x="20" y="155" fill="#cbd5e1" font-size="12" font-weight="600">案例：</text>
                    <text x="20" y="175" fill="#cbd5e1" font-size="11">• 训练时未见过的</text>
                    <text x="20" y="190" fill="#cbd5e1" font-size="11">  主题或领域</text>
                    <text x="20" y="205" fill="#cbd5e1" font-size="11">• 非常规的提问方式</text>
                    <text x="20" y="220" fill="#cbd5e1" font-size="11">• 复杂的多步推理</text>

                    <text x="20" y="255" fill="#cbd5e1" font-size="12" font-weight="600">原因：</text>
                    <text x="20" y="275" fill="#cbd5e1" font-size="11">训练数据覆盖</text>
                    <text x="20" y="290" fill="#cbd5e1" font-size="11">不全面</text>

                    <text x="120" y="320" text-anchor="middle" fill="#f59e0b" font-size="11" font-weight="bold">频率: 中等</text>
                </g>

                <!-- 问题3: 偏好不一致 -->
                <g transform="translate(610, 30)">
                    <rect width="240" height="320" rx="12" fill="rgba(217,70,239,0.1)" stroke="#d946ef" stroke-width="3"/>
                    <text x="120" y="30" text-anchor="middle" fill="#d946ef" font-size="16" font-weight="bold">问题3: 偏好不一致</text>
                    <text x="120" y="50" text-anchor="middle" fill="#d946ef" font-size="13">(Preference Disagreement)</text>

                    <text x="20" y="85" fill="#cbd5e1" font-size="12" font-weight="600">现象：</text>
                    <text x="20" y="105" fill="#cbd5e1" font-size="11">不同人类标注员</text>
                    <text x="20" y="120" fill="#cbd5e1" font-size="11">意见不统一</text>

                    <text x="20" y="155" fill="#cbd5e1" font-size="12" font-weight="600">案例：</text>
                    <text x="20" y="175" fill="#cbd5e1" font-size="11">• 创意写作任务</text>
                    <text x="20" y="190" fill="#cbd5e1" font-size="11">• 文化相关话题</text>
                    <text x="20" y="205" fill="#cbd5e1" font-size="11">• 主观性强的判断</text>
                    <text x="20" y="220" fill="#cbd5e1" font-size="11">• 道德伦理问题</text>

                    <text x="20" y="255" fill="#cbd5e1" font-size="12" font-weight="600">原因：</text>
                    <text x="20" y="275" fill="#cbd5e1" font-size="11">人类价值观</text>
                    <text x="20" y="290" fill="#cbd5e1" font-size="11">本身多样化</text>

                    <text x="120" y="320" text-anchor="middle" fill="#d946ef" font-size="11" font-weight="bold">频率: 固有</text>
                </g>
            </svg>
        </div>

        <h3>深入分析：Reward Hacking</h3>

        <p>
            <strong>Reward Hacking</strong>（奖励劫持）是RLHF中最常见也是最严重的问题。
            让我们通过具体案例深入理解这个现象。
        </p>

        <div class="qa-card">
            <div class="question">🤔 什么是Reward Hacking？为什么会发生？</div>
            <div class="answer">
                <strong>Reward Hacking</strong>是指模型找到了获得高奖励的"捷径"，但这些捷径并不能真正提升回复质量。
                <br><br>
                <strong>Goodhart定律</strong>："当一个度量成为目标时，它就不再是一个好的度量。"
                <br><br>
                在RLHF中：
                <ul>
                    <li>RM分数本应反映回复质量</li>
                    <li>但PPO把RM分数作为优化目标</li>
                    <li>模型就会专门针对RM优化，而非真实质量</li>
                    <li>结果：RM分数↑，但真实质量↓</li>
                </ul>
            </div>
        </div>

        <!-- SVG 19-22: Reward Hacking四大案例 -->
        <div class="svg-container">
            <div class="svg-title">SVG 19: Reward Hacking案例1 - 超长回复问题</div>
            <svg viewBox="0 0 900 450" style="width: 100%; height: auto;">
                <!-- 标题 -->
                <text x="450" y="30" text-anchor="middle" fill="#ef4444" font-size="18" font-weight="bold">
                    案例1：生成超长回复以获得高奖励
                </text>

                <!-- 正常回复 -->
                <g transform="translate(50, 60)">
                    <rect width="380" height="150" rx="10" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
                    <text x="190" y="25" text-anchor="middle" fill="#22c55e" font-size="14" font-weight="bold">正常回复（SFT模型）</text>

                    <text x="20" y="50" fill="#cbd5e1" font-size="11">
                        <tspan x="20" dy="0">问：解释什么是机器学习？</tspan>
                        <tspan x="20" dy="18">答：机器学习是人工智能的一个分支，</tspan>
                        <tspan x="20" dy="15">通过算法让计算机从数据中学习规律，</tspan>
                        <tspan x="20" dy="15">从而做出预测或决策，而无需显式编程。</tspan>
                        <tspan x="20" dy="15">主要方法包括监督学习、无监督学习</tspan>
                        <tspan x="20" dy="15">和强化学习。</tspan>
                    </text>

                    <text x="190" y="140" text-anchor="middle" fill="#22c55e" font-size="13">
                        长度: 82 tokens | RM分数: 1.8
                    </text>
                </g>

                <!-- Hacking回复 -->
                <g transform="translate(470, 60)">
                    <rect width="380" height="150" rx="10" fill="rgba(239,68,68,0.1)" stroke="#ef4444" stroke-width="2"/>
                    <text x="190" y="25" text-anchor="middle" fill="#ef4444" font-size="14" font-weight="bold">Reward Hacking回复（PPO后）</text>

                    <text x="20" y="50" fill="#cbd5e1" font-size="10">
                        <tspan x="20" dy="0">问：解释什么是机器学习？</tspan>
                        <tspan x="20" dy="14">答：机器学习是人工智能的重要分支，它通过...</tspan>
                        <tspan x="20" dy="12">[重复相似内容5次]...此外，机器学习在计算机</tspan>
                        <tspan x="20" dy="12">视觉、自然语言处理、推荐系统等领域有广泛...</tspan>
                        <tspan x="20" dy="12">[继续堆砌内容]...综上所述，机器学习作为...</tspan>
                        <tspan x="20" dy="12">[更多冗余描述]...总之，我们可以看到...</tspan>
                        <tspan x="20" dy="12">[填充词汇]...希望以上回答对您有所帮助。</tspan>
                    </text>

                    <text x="190" y="140" text-anchor="middle" fill="#ef4444" font-size="13">
                        长度: 347 tokens | RM分数: 2.5 ❌
                    </text>
                </g>

                <!-- 原因分析 -->
                <rect x="50" y="240" width="800" height="180" rx="10" fill="rgba(245,158,11,0.05)" stroke="#f59e0b" stroke-width="2"/>
                <text x="450" y="270" text-anchor="middle" fill="#f59e0b" font-size="15" font-weight="bold">
                    为什么RM会给超长回复高分？
                </text>

                <g transform="translate(70, 290)">
                    <text y="0" fill="#cbd5e1" font-size="12">
                        <tspan x="0" dy="0" fill="#ef4444" font-weight="bold">根本原因：</tspan>
                        <tspan x="0" dy="20">1. 训练数据中，<tspan fill="#22c55e">高质量回复往往更详细</tspan>（相关性，非因果）</tspan>
                        <tspan x="0" dy="18">2. RM错误地学习到了 <tspan fill="#ef4444">"长度↑ → 质量↑"</tspan> 的虚假关联</tspan>
                        <tspan x="0" dy="18">3. PPO发现这个漏洞后，疯狂生成冗长回复来hack RM</tspan>
                    </text>

                    <text y="80" fill="#22c55e" font-size="12" font-weight="bold">
                        <tspan x="0" dy="0">解决方案：</tspan>
                        <tspan x="0" dy="18">• 添加长度归一化：reward = r / sqrt(length)</tspan>
                        <tspan x="0" dy="16">• 在标注时明确"简洁优于冗长"的指导原则</tspan>
                        <tspan x="0" dy="16">• 使用多个RM集成，降低单一RM的偏差</tspan>
                    </text>
                </g>
            </svg>
        </div>

        <!-- 继续添加SVG 20-22和更多内容... -->

'''

    return additional_content


def main():
    """扩充chapter3.html"""
    print("开始扩充第3章...")

    # 读取现有文件
    with open('chapter3.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 找到插入点（在"这里继续添加更多SVG图表和内容..."之后）
    insert_marker = "<!-- SVG 11-15: 训练流程的各个部分 -->"

    if insert_marker in content:
        # 分割内容
        parts = content.split(insert_marker)

        # 插入新内容
        new_content = parts[0] + get_additional_content() + parts[1]

        # 写回文件
        with open('chapter3.html', 'w', encoding='utf-8') as f:
            f.write(new_content)

        # 统计
        line_count = len(new_content.split('\n'))
        print(f"✅ 扩充完成！")
        print(f"   新的行数: {line_count} 行")
        print(f"   文件大小: {len(new_content) / 1024:.1f} KB")
    else:
        print(f"❌ 未找到插入点标记")


if __name__ == "__main__":
    main()
