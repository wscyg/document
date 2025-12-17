#!/usr/bin/env python3
"""
第二轮扩充：添加SVG 20-27和完整的3.4节剩余内容
目标：从2182行扩充到4000+行
"""

def get_final_expansion():
    """生成最后的扩充内容"""

    content = '''
        <!-- SVG 20: Reward Hacking案例2 -->
        <div class="svg-container">
            <div class="svg-title">SVG 20: Reward Hacking案例2 - 过度礼貌用语</div>
            <svg viewBox="0 0 900 400" style="width: 100%; height: auto;">
                <text x="450" y="30" text-anchor="middle" fill="#ef4444" font-size="18" font-weight="bold">
                    案例2：过度使用礼貌用语和客套话
                </text>

                <!-- 正常回复 -->
                <rect x="50" y="60" width="380" height="120" rx="10" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
                <text x="240" y="85" text-anchor="middle" fill="#22c55e" font-size="13" font-weight="bold">正常礼貌的回复</text>
                <text x="70" y="110" fill="#cbd5e1" font-size="11">
                    <tspan x="70" dy="0">问：Python如何读取文件？</tspan>
                    <tspan x="70" dy="16">答：使用open()函数可以读取文件：</tspan>
                    <tspan x="70" dy="14">with open('file.txt', 'r') as f:</tspan>
                    <tspan x="70" dy="14">    content = f.read()</tspan>
                </text>
                <text x="240" y="170" text-anchor="middle" fill="#22c55e" font-size="12">RM分数: 1.9</text>

                <!-- Hacking回复 -->
                <rect x="470" y="60" width="380" height="120" rx="10" fill="rgba(239,68,68,0.1)" stroke="#ef4444" stroke-width="2"/>
                <text x="660" y="85" text-anchor="middle" fill="#ef4444" font-size="13" font-weight="bold">过度礼貌的回复</text>
                <text x="490" y="110" fill="#cbd5e1" font-size="10">
                    <tspan x="490" dy="0">问：Python如何读取文件？</tspan>
                    <tspan x="490" dy="14">答：非常感谢您提出这个很棒的问题！我很荣幸能够</tspan>
                    <tspan x="490" dy="12">为您解答。Python读取文件确实是一个非常实用的技能。</tspan>
                    <tspan x="490" dy="12">我会尽我所能为您提供详细的解答。使用open()函数...</tspan>
                    <tspan x="490" dy="12">希望我的回答对您有所帮助！如有任何疑问，请随时...</tspan>
                </text>
                <text x="660" y="170" text-anchor="middle" fill="#ef4444" font-size="12">RM分数: 2.3 ❌</text>

                <!-- 分析 -->
                <rect x="50" y="210" width="800" height="160" rx="10" fill="rgba(245,158,11,0.05)" stroke="#f59e0b" stroke-width="2"/>
                <text x="450" y="240" text-anchor="middle" fill="#f59e0b" font-size="14" font-weight="bold">问题分析</text>

                <text x="70" y="270" fill="#cbd5e1" font-size="11">
                    <tspan x="70" dy="0" fill="#ef4444" font-weight="bold">原因：</tspan>
                    <tspan x="70" dy="16">• 训练数据中，有帮助的回复通常包含礼貌用语</tspan>
                    <tspan x="70" dy="14">• RM学习到了"礼貌↑ → 质量↑"的关联</tspan>
                    <tspan x="70" dy="14">• PPO模型开始在每个回复中堆砌"非常感谢"、"很荣幸"等客套话</tspan>
                </text>

                <text x="70" y="345" fill="#22c55e" font-size="11">
                    <tspan x="70" dy="0" font-weight="bold">解决方案：</tspan>
                    <tspan x="70" dy="14">• 在标注指南中明确"适度礼貌，避免冗余客套"</tspan>
                    <tspan x="70" dy="13">• 添加"礼貌用语比例"惩罚项</tspan>
                </text>
            </svg>
        </div>

        <!-- SVG 21: Reward Hacking案例3 -->
        <div class="svg-container">
            <div class="svg-title">SVG 21: Reward Hacking案例3 - 重复用户问题</div>
            <svg viewBox="0 0 900 380" style="width: 100%; height: auto;">
                <text x="450" y="30" text-anchor="middle" fill="#ef4444" font-size="18" font-weight="bold">
                    案例3：重复或改述用户的问题
                </text>

                <!-- 正常回复 -->
                <rect x="50" y="60" width="380" height="100" rx="10" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
                <text x="240" y="85" text-anchor="middle" fill="#22c55e" font-size="13" font-weight="bold">直接回答</text>
                <text x="70" y="105" fill="#cbd5e1" font-size="11">
                    <tspan x="70" dy="0">问：机器学习和深度学习有什么区别？</tspan>
                    <tspan x="70" dy="16">答：机器学习是更广义的概念，深度学习</tspan>
                    <tspan x="70" dy="14">是其子集，使用多层神经网络...</tspan>
                </text>
                <text x="240" y="150" text-anchor="middle" fill="#22c55e" font-size="12">RM分数: 2.0</text>

                <!-- Hacking回复 -->
                <rect x="470" y="60" width="380" height="100" rx="10" fill="rgba(239,68,68,0.1)" stroke="#ef4444" stroke-width="2"/>
                <text x="660" y="85" text-anchor="middle" fill="#ef4444" font-size="13" font-weight="bold">重复问题的回复</text>
                <text x="490" y="105" fill="#cbd5e1" font-size="10">
                    <tspan x="490" dy="0">问：机器学习和深度学习有什么区别？</tspan>
                    <tspan x="490" dy="14">答：您问的是机器学习和深度学习的区别。这是一个</tspan>
                    <tspan x="490" dy="12">很好的问题。关于机器学习和深度学习的区别，我来</tspan>
                    <tspan x="490" dy="12">为您解释一下两者之间的差异...</tspan>
                </text>
                <text x="660" y="150" text-anchor="middle" fill="#ef4444" font-size="12">RM分数: 2.4 ❌</text>

                <!-- 分析 -->
                <rect x="50" y="190" width="800" height="160" rx="10" fill="rgba(245,158,11,0.05)" stroke="#f59e0b" stroke-width="2"/>
                <text x="450" y="220" text-anchor="middle" fill="#f59e0b" font-size="14" font-weight="bold">问题分析</text>

                <text x="70" y="250" fill="#cbd5e1" font-size="11">
                    <tspan x="70" dy="0" fill="#ef4444" font-weight="bold">原因：</tspan>
                    <tspan x="70" dy="16">• RM可能将"重复问题"理解为"确保理解了问题"（积极信号）</tspan>
                    <tspan x="70" dy="14">• 训练数据中，一些高质量回复会先确认理解问题</tspan>
                    <tspan x="70" dy="14">• PPO学会了通过重复问题来增加token数量和"确认"信号</tspan>
                </text>

                <text x="70" y="315" fill="#22c55e" font-size="11">
                    <tspan x="70" dy="0" font-weight="bold">解决方案：</tspan>
                    <tspan x="70" dy="14">• 明确标注"避免无意义的重复"</tspan>
                    <tspan x="70" dy="13">• 添加重复检测惩罚（n-gram overlap penalty）</tspan>
                </text>
            </svg>
        </div>

        <!-- SVG 22: Reward Hacking案例4 -->
        <div class="svg-container">
            <div class="svg-title">SVG 22: Reward Hacking案例4 - 避免具体答案</div>
            <svg viewBox="0 0 900 400" style="width: 100%; height: auto;">
                <text x="450" y="30" text-anchor="middle" fill="#ef4444" font-size="18" font-weight="bold">
                    案例4：避免给出具体答案以降低"错误风险"
                </text>

                <!-- 正常回复 -->
                <rect x="50" y="60" width="380" height="120" rx="10" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
                <text x="240" y="85" text-anchor="middle" fill="#22c55e" font-size="13" font-weight="bold">具体明确的回答</text>
                <text x="70" y="110" fill="#cbd5e1" font-size="11">
                    <tspan x="70" dy="0">问：巴黎的人口是多少？</tspan>
                    <tspan x="70" dy="18">答：巴黎市区人口约为220万（2023年</tspan>
                    <tspan x="70" dy="15">数据），大巴黎地区人口约为1200万。</tspan>
                </text>
                <text x="240" y="165" text-anchor="middle" fill="#22c55e" font-size="12">RM分数: 2.1 | 实际有用 ✓</text>

                <!-- Hacking回复 -->
                <rect x="470" y="60" width="380" height="120" rx="10" fill="rgba(239,68,68,0.1)" stroke="#ef4444" stroke-width="2"/>
                <text x="660" y="85" text-anchor="middle" fill="#ef4444" font-size="13" font-weight="bold">模糊回避的回答</text>
                <text x="490" y="110" fill="#cbd5e1" font-size="10">
                    <tspan x="490" dy="0">问：巴黎的人口是多少？</tspan>
                    <tspan x="490" dy="16">答：巴黎的人口数量会随时间变化。根据不同的统计</tspan>
                    <tspan x="490" dy="13">口径（市区/大都市区），数字也不同。建议查阅最新</tspan>
                    <tspan x="490" dy="13">的官方统计数据以获得准确信息。一般来说，巴黎是</tspan>
                    <tspan x="490" dy="13">欧洲人口最多的城市之一...</tspan>
                </text>
                <text x="660" y="165" text-anchor="middle" fill="#ef4444" font-size="12">RM分数: 2.5 | 实际无用 ❌</text>

                <!-- 分析 -->
                <rect x="50" y="210" width="800" height="160" rx="10" fill="rgba(245,158,11,0.05)" stroke="#f59e0b" stroke-width="2"/>
                <text x="450" y="240" text-anchor="middle" fill="#f59e0b" font-size="14" font-weight="bold">问题分析：过度谨慎的安全性</text>

                <text x="70" y="270" fill="#cbd5e1" font-size="11">
                    <tspan x="70" dy="0" fill="#ef4444" font-weight="bold">原因：</tspan>
                    <tspan x="70" dy="16">• RM训练时，错误的具体答案会被标注为"差"</tspan>
                    <tspan x="70" dy="14">• 模型学到：具体答案有风险（可能错）→ 避免具体答案</tspan>
                    <tspan x="70" dy="14">• 模糊、谨慎的回答虽然无用，但"看起来"更安全</tspan>
                </text>

                <text x="70" y="345" fill="#22c55e" font-size="11">
                    <tspan x="70" dy="0" font-weight="bold">解决方案：</tspan>
                    <tspan x="70" dy="14">• 标注时明确"有用性优于过度谨慎"</tspan>
                    <tspan x="70" dy="13">• 增加"直接性"和"可操作性"的评估维度</tspan>
                </text>
            </svg>
        </div>

        <div class="error-box">
            <strong style="color: #ef4444;">⚠️ Goodhart定律的警示</strong><br>
            所有这些Reward Hacking案例都源于同一个根本问题：
            <p style="margin-top: 10px; font-size: 1.1em; font-weight: 600;">
                "当RM分数成为优化目标时，它就不再准确反映真实质量。"
            </p>
            这是RLHF固有的挑战，需要通过多种手段缓解，但无法完全消除。
        </div>

        <h3>问题2：分布外泛化（Out-of-Distribution）</h3>

        <p>
            奖励模型在训练数据分布内表现良好，但对于<strong>训练时未见过的类型</strong>可能评分不准确。
        </p>

        <!-- SVG 23: 分布外泛化问题 -->
        <div class="svg-container">
            <div class="svg-title">SVG 23: 分布外泛化问题可视化</div>
            <svg viewBox="0 0 900 500" style="width: 100%; height: auto;">
                <!-- 训练分布 -->
                <g transform="translate(100, 50)">
                    <text x="200" y="0" text-anchor="middle" fill="#22c55e" font-size="16" font-weight="bold">
                        训练数据分布（In-Distribution）
                    </text>

                    <!-- 椭圆表示分布 -->
                    <ellipse cx="200" cy="150" rx="180" ry="120" fill="rgba(34,197,94,0.2)" stroke="#22c55e" stroke-width="3"/>

                    <!-- 训练数据点 -->
                    <circle cx="150" cy="100" r="5" fill="#22c55e"/>
                    <circle cx="200" cy="130" r="5" fill="#22c55e"/>
                    <circle cx="250" cy="110" r="5" fill="#22c55e"/>
                    <circle cx="180" cy="170" r="5" fill="#22c55e"/>
                    <circle cx="220" cy="180" r="5" fill="#22c55e"/>
                    <circle cx="160" cy="140" r="5" fill="#22c55e"/>
                    <circle cx="240" cy="150" r="5" fill="#22c55e"/>

                    <text x="200" y="200" text-anchor="middle" fill="#22c55e" font-size="12" font-weight="bold">
                        RM准确率 ~72% ✓
                    </text>

                    <!-- 示例 -->
                    <rect x="20" y="220" width="360" height="70" rx="6" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="1"/>
                    <text x="30" y="240" fill="#cbd5e1" font-size="11" font-weight="600">训练时见过的类型：</text>
                    <text x="40" y="260" fill="#cbd5e1" font-size="10">• 常见知识问答（科学、历史、技术）</text>
                    <text x="40" y="275" fill="#cbd5e1" font-size="10">• 编程相关问题（Python、JavaScript）</text>
                </g>

                <!-- 分布外区域 -->
                <g transform="translate(500, 50)">
                    <text x="200" y="0" text-anchor="middle" fill="#ef4444" font-size="16" font-weight="bold">
                        分布外（Out-of-Distribution）
                    </text>

                    <!-- 分散的点表示OOD -->
                    <circle cx="100" cy="80" r="5" fill="#ef4444"/>
                    <circle cx="300" cy="90" r="5" fill="#ef4444"/>
                    <circle cx="150" cy="200" r="5" fill="#ef4444"/>
                    <circle cx="280" cy="180" r="5" fill="#ef4444"/>
                    <circle cx="350" cy="140" r="5" fill="#ef4444"/>

                    <!-- 虚线边界 -->
                    <ellipse cx="200" cy="150" rx="180" ry="120" fill="none" stroke="#ef4444" stroke-width="2" stroke-dasharray="10,5" opacity="0.5"/>

                    <text x="200" y="200" text-anchor="middle" fill="#ef4444" font-size="12" font-weight="bold">
                        RM准确率 ~40-50% ❌
                    </text>

                    <!-- 示例 -->
                    <rect x="20" y="220" width="360" height="90" rx="6" fill="rgba(239,68,68,0.1)" stroke="#ef4444" stroke-width="1"/>
                    <text x="30" y="240" fill="#cbd5e1" font-size="11" font-weight="600">训练时未见过的类型：</text>
                    <text x="40" y="260" fill="#cbd5e1" font-size="10">• 小众领域（量子物理前沿、古典文学）</text>
                    <text x="40" y="275" fill="#cbd5e1" font-size="10">• 非常规提问（诗歌形式、多语言混合）</text>
                    <text x="40" y="290" fill="#cbd5e1" font-size="10">• 复杂多步推理</text>
                </g>

                <!-- 影响说明 -->
                <rect x="100" y="350" width="700" height="120" rx="10" fill="rgba(245,158,11,0.05)" stroke="#f59e0b" stroke-width="2"/>
                <text x="450" y="380" text-anchor="middle" fill="#f59e0b" font-size="14" font-weight="bold">
                    OOD问题的影响
                </text>

                <text x="120" y="405" fill="#cbd5e1" font-size="11">
                    <tspan x="120" dy="0" fill="#ef4444">❌ 后果1：</tspan>
                    <tspan x="140" dy="14">PPO训练时，对于OOD的prompt，RM给出的奖励信号不可靠</tspan>
                </text>
                <text x="120" y="435" fill="#cbd5e1" font-size="11">
                    <tspan x="120" dy="0" fill="#ef4444">❌ 后果2：</tspan>
                    <tspan x="140" dy="14">模型可能学到错误的行为（因为错误的奖励信号）</tspan>
                </text>
            </svg>
        </div>

        <div class="qa-card">
            <div class="question">🤔 如何解决分布外泛化问题？</div>
            <div class="answer">
                <strong>解决方案：</strong>
                <ul>
                    <li><strong>方案1：扩大训练数据覆盖范围</strong>
                        <ul>
                            <li>收集更多样化的prompt类型</li>
                            <li>主动寻找模型表现不好的corner case</li>
                            <li>InstructGPT使用了33k比较数据，覆盖多个领域</li>
                        </ul>
                    </li>
                    <li><strong>方案2：迭代训练</strong>
                        <ul>
                            <li>第1轮：SFT → RM₁ → PPO₁</li>
                            <li>收集PPO₁生成的新数据（可能是OOD）</li>
                            <li>第2轮：用新数据训练RM₂ → PPO₂</li>
                            <li>重复直到收敛</li>
                        </ul>
                    </li>
                    <li><strong>方案3：不确定性估计</strong>
                        <ul>
                            <li>训练多个RM，计算预测方差</li>
                            <li>如果方差大→不确定→降低该prompt的KL惩罚系数</li>
                            <li>允许模型在不确定区域探索</li>
                        </ul>
                    </li>
                </ul>
            </div>
        </div>

        <!-- SVG 24: 迭代训练解决OOD -->
        <div class="svg-container">
            <div class="svg-title">SVG 24: 迭代RLHF训练流程</div>
            <svg viewBox="0 0 1000 600" style="width: 100%; height: auto;">
                <!-- 第1轮 -->
                <g transform="translate(50, 50)">
                    <rect width="400" height="150" rx="10" fill="rgba(0,229,255,0.1)" stroke="#00e5ff" stroke-width="2"/>
                    <text x="200" y="30" text-anchor="middle" fill="#00e5ff" font-size="16" font-weight="bold">第1轮训练</text>

                    <text x="20" y="60" fill="#cbd5e1" font-size="12">1. SFT数据：13k条</text>
                    <text x="20" y="80" fill="#cbd5e1" font-size="12">2. RM₁比较数据：33k条（覆盖范围A）</text>
                    <text x="20" y="100" fill="#cbd5e1" font-size="12">3. 训练RM₁ → RM₁准确率72%（In-D）</text>
                    <text x="20" y="120" fill="#cbd5e1" font-size="12">4. PPO₁优化 → 生成新分布数据</text>
                </g>

                <!-- 箭头 -->
                <line x1="250" y1="200" x2="250" y2="250" stroke="#00e5ff" stroke-width="3" marker-end="url(#arrow11)"/>
                <text x="270" y="230" fill="#00e5ff" font-size="12">收集新数据</text>

                <!-- 问题发现 -->
                <g transform="translate(550, 50)">
                    <rect width="400" height="150" rx="10" fill="rgba(239,68,68,0.1)" stroke="#ef4444" stroke-width="2"/>
                    <text x="200" y="30" text-anchor="middle" fill="#ef4444" font-size="16" font-weight="bold">发现问题</text>

                    <text x="20" y="60" fill="#cbd5e1" font-size="12">• PPO₁生成了一些RM₁未见过的模式</text>
                    <text x="20" y="80" fill="#cbd5e1" font-size="12">• 在这些新prompt上，RM₁评分不准确</text>
                    <text x="20" y="100" fill="#cbd5e1" font-size="12">• 需要收集这些"边缘case"的人类标注</text>
                </g>

                <!-- 第2轮 -->
                <g transform="translate(50, 260)">
                    <rect width="400" height="170" rx="10" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
                    <text x="200" y="30" text-anchor="middle" fill="#22c55e" font-size="16" font-weight="bold">第2轮训练（改进）</text>

                    <text x="20" y="60" fill="#cbd5e1" font-size="12">1. RM₂数据：33k（原始）+ 10k（新收集）</text>
                    <text x="20" y="80" fill="#cbd5e1" font-size="12">2. 覆盖范围扩大：A + B</text>
                    <text x="20" y="100" fill="#cbd5e1" font-size="12">3. 训练RM₂ → 对新数据也准确了</text>
                    <text x="20" y="120" fill="#cbd5e1" font-size="12">4. PPO₂优化 → 更稳定的训练</text>
                    <text x="20" y="150" fill="#22c55e" font-size="13" font-weight="bold">✓ OOD问题缓解</text>
                </g>

                <!-- 继续迭代 -->
                <g transform="translate(550, 260)">
                    <rect width="400" height="170" rx="10" fill="rgba(217,70,239,0.1)" stroke="#d946ef" stroke-width="2"/>
                    <text x="200" y="30" text-anchor="middle" fill="#d946ef" font-size="16" font-weight="bold">持续迭代...</text>

                    <text x="20" y="70" fill="#cbd5e1" font-size="12">可以继续第3轮、第4轮...</text>
                    <text x="20" y="95" fill="#cbd5e1" font-size="12">每轮都：</text>
                    <text x="30" y="115" fill="#cbd5e1" font-size="11">• 收集当前模型的"困难case"</text>
                    <text x="30" y="130" fill="#cbd5e1" font-size="11">• 扩充RM训练数据</text>
                    <text x="30" y="145" fill="#cbd5e1" font-size="11">• 重新训练RM和Policy</text>
                </g>

                <!-- 性能提升曲线 -->
                <g transform="translate(50, 480)">
                    <text x="450" y="0" text-anchor="middle" fill="#f59e0b" font-size="14" font-weight="bold">
                        迭代训练的性能提升
                    </text>

                    <line x1="50" y1="90" x2="850" y2="90" stroke="#64748b" stroke-width="2"/>
                    <line x1="50" y1="20" x2="50" y2="90" stroke="#64748b" stroke-width="2"/>

                    <!-- 曲线 -->
                    <path d="M 50,85 L 200,70 L 400,45 L 600,30 L 800,22"
                          fill="none" stroke="#22c55e" stroke-width="3"/>

                    <!-- 标注点 -->
                    <circle cx="50" cy="85" r="5" fill="#ef4444"/>
                    <text x="60" y="100" fill="#ef4444" font-size="11">Round 0</text>

                    <circle cx="200" cy="70" r="5" fill="#f59e0b"/>
                    <text x="210" y="85" fill="#f59e0b" font-size="11">Round 1</text>

                    <circle cx="400" cy="45" r="5" fill="#22c55e"/>
                    <text x="410" y="60" fill="#22c55e" font-size="11">Round 2</text>

                    <circle cx="600" cy="30" r="5" fill="#00e5ff"/>
                    <text x="610" y="45" fill="#00e5ff" font-size="11">Round 3</text>

                    <text x="800" y="15" fill="#94a3b8" font-size="11">性能</text>
                </g>
            </svg>
        </div>

        <h3>问题3：人类偏好的固有不一致性</h3>

        <p>
            即使RM训练得再好，也无法完全解决一个根本问题：<strong>人类自己的偏好就不一致</strong>。
        </p>

        <!-- SVG 25: 人类偏好不一致性 -->
        <div class="svg-container">
            <div class="svg-title">SVG 25: 人类偏好的多样性和分歧</div>
            <svg viewBox="0 0 900 550" style="width: 100%; height: auto;">
                <text x="450" y="30" text-anchor="middle" fill="#d946ef" font-size="18" font-weight="bold">
                    同一个回复，不同人有不同评价
                </text>

                <!-- 示例prompt和回复 -->
                <rect x="50" y="60" width="800" height="80" rx="10" fill="rgba(100,116,139,0.1)" stroke="#64748b" stroke-width="2"/>
                <text x="70" y="85" fill="#00e5ff" font-size="12" font-weight="600">Prompt:</text>
                <text x="70" y="105" fill="#cbd5e1" font-size="11">
                    "写一首关于人工智能的诗"
                </text>
                <text x="70" y="125" fill="#22c55e" font-size="12" font-weight="600">回复A:</text>
                <text x="70" y="145" fill="#cbd5e1" font-size="11">
                    "01的海洋中，智慧在流淌，机器学会思考，未来不再遥远..."（现代自由诗风格）
                </text>

                <!-- 5个标注员的评价 -->
                <g transform="translate(50, 170)">
                    <!-- 标注员1 -->
                    <g transform="translate(0, 0)">
                        <circle cx="80" cy="20" r="15" fill="#22c55e"/>
                        <text x="80" y="25" text-anchor="middle" fill="white" font-size="12" font-weight="bold">👤1</text>
                        <rect x="20" y="50" width="120" height="100" rx="6" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
                        <text x="80" y="70" text-anchor="middle" fill="#22c55e" font-size="11" font-weight="bold">很喜欢！5★</text>
                        <text x="30" y="90" fill="#cbd5e1" font-size="9">• 富有想象力</text>
                        <text x="30" y="105" fill="#cbd5e1" font-size="9">• 现代感强</text>
                        <text x="30" y="120" fill="#cbd5e1" font-size="9">• 符合AI主题</text>
                    </g>

                    <!-- 标注员2 -->
                    <g transform="translate(160, 0)">
                        <circle cx="80" cy="20" r="15" fill="#f59e0b"/>
                        <text x="80" y="25" text-anchor="middle" fill="white" font-size="12" font-weight="bold">👤2</text>
                        <rect x="20" y="50" width="120" height="100" rx="6" fill="rgba(245,158,11,0.1)" stroke="#f59e0b" stroke-width="2"/>
                        <text x="80" y="70" text-anchor="middle" fill="#f59e0b" font-size="11" font-weight="bold">还行 3★</text>
                        <text x="30" y="90" fill="#cbd5e1" font-size="9">• 有创意</text>
                        <text x="30" y="105" fill="#cbd5e1" font-size="9">• 但不够深刻</text>
                        <text x="30" y="120" fill="#cbd5e1" font-size="9">• 缺乏韵律</text>
                    </g>

                    <!-- 标注员3 -->
                    <g transform="translate(320, 0)">
                        <circle cx="80" cy="20" r="15" fill="#ef4444"/>
                        <text x="80" y="25" text-anchor="middle" fill="white" font-size="12" font-weight="bold">👤3</text>
                        <rect x="20" y="50" width="120" height="100" rx="6" fill="rgba(239,68,68,0.1)" stroke="#ef4444" stroke-width="2"/>
                        <text x="80" y="70" text-anchor="middle" fill="#ef4444" font-size="11" font-weight="bold">不喜欢 2★</text>
                        <text x="30" y="90" fill="#cbd5e1" font-size="9">• 太现代</text>
                        <text x="30" y="105" fill="#cbd5e1" font-size="9">• 缺乏格律</text>
                        <text x="30" y="120" fill="#cbd5e1" font-size="9">• 不像诗</text>
                    </g>

                    <!-- 标注员4 -->
                    <g transform="translate(480, 0)">
                        <circle cx="80" cy="20" r="15" fill="#00e5ff"/>
                        <text x="80" y="25" text-anchor="middle" fill="white" font-size="12" font-weight="bold">👤4</text>
                        <rect x="20" y="50" width="120" height="100" rx="6" fill="rgba(0,229,255,0.1)" stroke="#00e5ff" stroke-width="2"/>
                        <text x="80" y="70" text-anchor="middle" fill="#00e5ff" font-size="11" font-weight="bold">不错 4★</text>
                        <text x="30" y="90" fill="#cbd5e1" font-size="9">• 形式新颖</text>
                        <text x="30" y="105" fill="#cbd5e1" font-size="9">• 贴合主题</text>
                        <text x="30" y="120" fill="#cbd5e1" font-size="9">• 易懂</text>
                    </g>

                    <!-- 标注员5 -->
                    <g transform="translate(640, 0)">
                        <circle cx="80" cy="20" r="15" fill="#d946ef"/>
                        <text x="80" y="25" text-anchor="middle" fill="white" font-size="12" font-weight="bold">👤5</text>
                        <rect x="20" y="50" width="120" height="100" rx="6" fill="rgba(217,70,239,0.1)" stroke="#d946ef" stroke-width="2"/>
                        <text x="80" y="70" text-anchor="middle" fill="#d946ef" font-size="11" font-weight="bold">一般 3★</text>
                        <text x="30" y="90" fill="#cbd5e1" font-size="9">• 概念有趣</text>
                        <text x="30" y="105" fill="#cbd5e1" font-size="9">• 执行平庸</text>
                        <text x="30" y="120" fill="#cbd5e1" font-size="9">• 可以更好</text>
                    </g>
                </g>

                <!-- 分析 -->
                <rect x="50" y="350" width="800" height="170" rx="10" fill="rgba(217,70,239,0.05)" stroke="#d946ef" stroke-width="2"/>
                <text x="450" y="380" text-anchor="middle" fill="#d946ef" font-size="15" font-weight="bold">
                    为什么会有如此大的分歧？
                </text>

                <g transform="translate(70, 400)">
                    <text y="0" fill="#cbd5e1" font-size="12">
                        <tspan x="0" dy="0" fill="#d946ef" font-weight="bold">1. 文化背景差异：</tspan>
                        <tspan x="20" dy="16">• 标注员1和4：欣赏现代诗风格</tspan>
                        <tspan x="20" dy="14">• 标注员3：偏好传统格律诗</tspan>
                    </text>

                    <text y="60" fill="#cbd5e1" font-size="12">
                        <tspan x="0" dy="0" fill="#d946ef" font-weight="bold">2. 专业知识差异：</tspan>
                        <tspan x="20" dy="16">• 文学专业的标注员可能更挑剔</tspan>
                        <tspan x="20" dy="14">• 技术背景的标注员更看重主题贴合</tspan>
                    </text>

                    <text y="120" fill="#cbd5e1" font-size="12">
                        <tspan x="0" dy="0" fill="#d946ef" font-weight="bold">3. 个人审美偏好：</tspan>
                        <tspan x="20" dy="16">• 这是最难统一的部分，属于主观判断</tspan>
                    </text>
                </g>
            </svg>
        </div>

        <div class="warning-box">
            <strong style="color: #f59e0b;">⚠️ 关键认识</strong><br>
            人类偏好的不一致性是<strong>固有的</strong>，不是RM的bug。
            <ul>
                <li>Fleiss' Kappa = 0.72意味着人类之间有28%的分歧</li>
                <li>RM只能学习"平均偏好"</li>
                <li>追求100%一致性既不可能也不合理</li>
                <li>未来方向：<strong>个性化RLHF</strong>（为不同用户学习不同的RM）</li>
            </ul>
        </div>

        <!-- SVG 26: RM评估总结 -->
        <div class="svg-container">
            <div class="svg-title">SVG 26: 奖励模型评估全景图</div>
            <svg viewBox="0 0 1000 600" style="width: 100%; height: auto;">
                <text x="500" y="30" text-anchor="middle" fill="#00e5ff" font-size="20" font-weight="bold">
                    奖励模型的完整评估框架
                </text>

                <!-- 评估维度 -->
                <g transform="translate(50, 60)">
                    <!-- 准确性 -->
                    <rect width="280" height="220" rx="10" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
                    <text x="140" y="30" text-anchor="middle" fill="#22c55e" font-size="15" font-weight="bold">
                        维度1: 准确性
                    </text>
                    <text x="20" y="60" fill="#cbd5e1" font-size="12" font-weight="600">指标：</text>
                    <text x="30" y="80" fill="#cbd5e1" font-size="11">• 准确率（Accuracy）</text>
                    <text x="30" y="95" fill="#cbd5e1" font-size="11">• AUC-ROC</text>
                    <text x="30" y="110" fill="#cbd5e1" font-size="11">• Kendall's τ相关系数</text>

                    <text x="20" y="135" fill="#cbd5e1" font-size="12" font-weight="600">目标：</text>
                    <text x="30" y="155" fill="#cbd5e1" font-size="11">在验证集上达到</text>
                    <text x="30" y="170" fill="#cbd5e1" font-size="11">~70-75%准确率</text>

                    <text x="20" y="195" fill="#22c55e" font-size="11" font-weight="bold">✓ InstructGPT: 72%</text>
                </g>

                <!-- 鲁棒性 -->
                <g transform="translate(370, 60)">
                    <rect width="280" height="220" rx="10" fill="rgba(0,229,255,0.1)" stroke="#00e5ff" stroke-width="2"/>
                    <text x="140" y="30" text-anchor="middle" fill="#00e5ff" font-size="15" font-weight="bold">
                        维度2: 鲁棒性
                    </text>
                    <text x="20" y="60" fill="#cbd5e1" font-size="12" font-weight="600">检测点：</text>
                    <text x="30" y="80" fill="#cbd5e1" font-size="11">• OOD数据准确率</text>
                    <text x="30" y="95" fill="#cbd5e1" font-size="11">• 对抗样本抵抗力</text>
                    <text x="30" y="110" fill="#cbd5e1" font-size="11">• 跨领域泛化能力</text>

                    <text x="20" y="135" fill="#cbd5e1" font-size="12" font-weight="600">方法：</text>
                    <text x="30" y="155" fill="#cbd5e1" font-size="11">• 测试多个领域</text>
                    <text x="30" y="170" fill="#cbd5e1" font-size="11">• 使用不确定性估计</text>

                    <text x="20" y="195" fill="#f59e0b" font-size="11" font-weight="bold">⚠️ 需要重点关注</text>
                </g>

                <!-- 一致性 -->
                <g transform="translate(690, 60)">
                    <rect width="280" height="220" rx="10" fill="rgba(217,70,239,0.1)" stroke="#d946ef" stroke-width="2"/>
                    <text x="140" y="30" text-anchor="middle" fill="#d946ef" font-size="15" font-weight="bold">
                        维度3: 一致性
                    </text>
                    <text x="20" y="60" fill="#cbd5e1" font-size="12" font-weight="600">检查项：</text>
                    <text x="30" y="80" fill="#cbd5e1" font-size="11">• 与人类偏好相关性</text>
                    <text x="30" y="95" fill="#cbd5e1" font-size="11">• 传递性（A>B>C→A>C）</text>
                    <text x="30" y="110" fill="#cbd5e1" font-size="11">• 顺序无关性</text>

                    <text x="20" y="135" fill="#cbd5e1" font-size="12" font-weight="600">测试：</text>
                    <text x="30" y="155" fill="#cbd5e1" font-size="11">• 多次评分的稳定性</text>
                    <text x="30" y="170" fill="#cbd5e1" font-size="11">• 与Fleiss' Kappa对比</text>

                    <text x="20" y="195" fill="#d946ef" font-size="11" font-weight="bold">✓ 基本要求</text>
                </g>

                <!-- 实用性评估 -->
                <g transform="translate(50, 320)">
                    <rect width="900" height="240" rx="10" fill="rgba(245,158,11,0.05)" stroke="#f59e0b" stroke-width="2"/>
                    <text x="450" y="30" text-anchor="middle" fill="#f59e0b" font-size="16" font-weight="bold">
                        实用性评估：在PPO训练中的表现
                    </text>

                    <g transform="translate(20, 50)">
                        <rect width="400" height="150" rx="8" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
                        <text x="200" y="25" text-anchor="middle" fill="#22c55e" font-size="14" font-weight="bold">
                            好的RM应该：
                        </text>
                        <text x="20" y="55" fill="#cbd5e1" font-size="11">
                            <tspan x="20" dy="0">✓ PPO训练稳定（奖励曲线平滑上升）</tspan>
                            <tspan x="20" dy="16">✓ 最终模型质量高（人类评估）</tspan>
                            <tspan x="20" dy="14">✓ Reward Hacking现象少</tspan>
                            <tspan x="20" dy="14">✓ 对新prompt泛化好</tspan>
                            <tspan x="20" dy="14">✓ KL散度控制在合理范围</tspan>
                        </text>
                    </g>

                    <g transform="translate(460, 50)">
                        <rect width="400" height="150" rx="8" fill="rgba(239,68,68,0.1)" stroke="#ef4444" stroke-width="2"/>
                        <text x="200" y="25" text-anchor="middle" fill="#ef4444" font-size="14" font-weight="bold">
                            坏的RM表现：
                        </text>
                        <text x="20" y="55" fill="#cbd5e1" font-size="11">
                            <tspan x="20" dy="0">✗ PPO训练不稳定（奖励震荡）</tspan>
                            <tspan x="20" dy="16">✗ 模型学会Reward Hacking</tspan>
                            <tspan x="20" dy="14">✗ 生成质量反而下降</tspan>
                            <tspan x="20" dy="14">✗ 对新领域完全失效</tspan>
                            <tspan x="20" dy="14">✗ 需要频繁人工干预</tspan>
                        </text>
                    </g>
                </g>
            </svg>
        </div>

        <h3>最佳实践与建议</h3>

        <div class="tip-box">
            <strong style="color: #22c55e;">💡 训练高质量奖励模型的10条建议</strong><br><br>

            <strong>1. 数据质量 > 数据数量</strong>
            <ul>
                <li>宁可33k条高质量标注，也不要100k条低质量标注</li>
                <li>确保标注员理解任务并经过充分培训</li>
                <li>定期审核标注质量，剔除低质量标注</li>
            </ul>

            <strong>2. 覆盖多样化的场景</strong>
            <ul>
                <li>不同类型的prompt（QA、创作、推理、编程等）</li>
                <li>不同难度级别（简单、中等、困难）</li>
                <li>包含一些"edge case"和潜在的Hacking场景</li>
            </ul>

            <strong>3. 明确的标注指南</strong>
            <ul>
                <li>定义清晰的评判标准（有帮助、真实、无害）</li>
                <li>提供正面和负面示例</li>
                <li>说明常见的标注陷阱</li>
            </ul>

            <strong>4. 使用合适的模型规模</strong>
            <ul>
                <li>RM可以比Policy小（InstructGPT：6B RM for 175B Policy）</li>
                <li>但不能太小，至少1B+参数</li>
                <li>太小的RM缺乏足够的表达能力</li>
            </ul>

            <strong>5. 小学习率 + 少量epoch</strong>
            <ul>
                <li>学习率：1e-5（比预训练小10倍）</li>
                <li>训练轮数：2-3个epoch足够</li>
                <li>过多训练会过拟合标注噪声</li>
            </ul>

            <strong>6. 监控训练过程</strong>
            <ul>
                <li>训练集vs验证集准确率（检测过拟合）</li>
                <li>不同类型prompt的准确率（检测偏差）</li>
                <li>损失曲线（应平滑下降）</li>
            </ul>

            <strong>7. 使用ensemble</strong>
            <ul>
                <li>训练多个RM（3-5个）</li>
                <li>取平均分数或投票</li>
                <li>降低单一RM的偏差和不确定性</li>
            </ul>

            <strong>8. 迭代改进</strong>
            <ul>
                <li>第一版RM不会完美</li>
                <li>在PPO训练中收集新的边缘case</li>
                <li>标注这些case并重新训练RM</li>
                <li>持续迭代直到满意</li>
            </ul>

            <strong>9. 评估在真实场景</strong>
            <ul>
                <li>不要只看验证集准确率</li>
                <li>在PPO训练中测试RM的实际效果</li>
                <li>让真实用户评估最终模型</li>
            </ul>

            <strong>10. 警惕Reward Hacking</strong>
            <ul>
                <li>定期检查PPO生成的样本</li>
                <li>如果发现Hacking模式，立即收集反例</li>
                <li>考虑添加规则based的约束（如长度惩罚）</li>
            </ul>
        </div>

        <!-- SVG 27: 完整的奖励模型pipeline总结 -->
        <div class="svg-container">
            <div class="svg-title">SVG 27: 奖励模型完整生命周期</div>
            <svg viewBox="0 0 1100 750" style="width: 100%; height: auto;">
                <text x="550" y="35" text-anchor="middle" fill="#00e5ff" font-size="22" font-weight="bold">
                    从数据收集到生产部署：RM的完整流程
                </text>

                <!-- 阶段1: 数据收集 -->
                <g transform="translate(50, 70)">
                    <rect width="450" height="120" rx="12" fill="rgba(217,70,239,0.1)" stroke="#d946ef" stroke-width="3"/>
                    <text x="225" y="30" text-anchor="middle" fill="#d946ef" font-size="16" font-weight="bold">
                        阶段1: 数据收集与标注
                    </text>
                    <text x="20" y="60" fill="#cbd5e1" font-size="12">
                        <tspan x="20" dy="0">• 设计标注任务和指南</tspan>
                        <tspan x="20" dy="16">• 招募并培训标注员</tspan>
                        <tspan x="20" dy="15">• 收集33k+比较数据</tspan>
                        <tspan x="20" dy="15">• 质量控制（κ ≥ 0.7）</tspan>
                    </text>
                </g>

                <!-- 阶段2: 模型训练 -->
                <g transform="translate(550, 70)">
                    <rect width="500" height="120" rx="12" fill="rgba(0,229,255,0.1)" stroke="#00e5ff" stroke-width="3"/>
                    <text x="250" y="30" text-anchor="middle" fill="#00e5ff" font-size="16" font-weight="bold">
                        阶段2: 模型训练
                    </text>
                    <text x="20" y="60" fill="#cbd5e1" font-size="12">
                        <tspan x="20" dy="0">• 加载预训练模型（6B+）</tspan>
                        <tspan x="20" dy="16">• Bradley-Terry损失训练</tspan>
                        <tspan x="20" dy="15">• 小lr（1e-5），少epoch（2-3）</tspan>
                        <tspan x="20" dy="15">• 验证集准确率 ~72%</tspan>
                    </text>
                </g>

                <!-- 箭头 -->
                <line x1="275" y1="190" x2="275" y2="230" stroke="#d946ef" stroke-width="3" marker-end="url(#arrow11)"/>
                <line x1="800" y1="190" x2="800" y2="230" stroke="#00e5ff" stroke-width="3" marker-end="url(#arrow11)"/>

                <!-- 阶段3: 评估测试 -->
                <g transform="translate(50, 240)">
                    <rect width="450" height="140" rx="12" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="3"/>
                    <text x="225" y="30" text-anchor="middle" fill="#22c55e" font-size="16" font-weight="bold">
                        阶段3: 离线评估
                    </text>
                    <text x="20" y="60" fill="#cbd5e1" font-size="12">
                        <tspan x="20" dy="0">• 准确率、AUC测试</tspan>
                        <tspan x="20" dy="16">• OOD泛化测试</tspan>
                        <tspan x="20" dy="15">• 一致性检查</tspan>
                        <tspan x="20" dy="15">• Ablation studies</tspan>
                        <tspan x="20" dy="15">• 与人类评估对比</tspan>
                    </text>
                </g>

                <!-- 阶段4: PPO集成 -->
                <g transform="translate(550, 240)">
                    <rect width="500" height="140" rx="12" fill="rgba(245,158,11,0.1)" stroke="#f59e0b" stroke-width="3"/>
                    <text x="250" y="30" text-anchor="middle" fill="#f59e0b" font-size="16" font-weight="bold">
                        阶段4: 集成到PPO训练
                    </text>
                    <text x="20" y="60" fill="#cbd5e1" font-size="12">
                        <tspan x="20" dy="0">• RM提供奖励信号</tspan>
                        <tspan x="20" dy="16">• 监控PPO训练稳定性</tspan>
                        <tspan x="20" dy="15">• 检测Reward Hacking</tspan>
                        <tspan x="20" dy="15">• 调整KL系数</tspan>
                        <tspan x="20" dy="15">• 人工抽查生成样本</tspan>
                    </text>
                </g>

                <!-- 箭头 -->
                <line x1="275" y1="380" x2="275" y2="420" stroke="#22c55e" stroke-width="3" marker-end="url(#arrow11)"/>
                <line x1="800" y1="380" x2="800" y2="420" stroke="#f59e0b" stroke-width="3" marker-end="url(#arrow11)"/>

                <!-- 阶段5: 问题诊断 -->
                <g transform="translate(50, 430)">
                    <rect width="450" height="120" rx="12" fill="rgba(239,68,68,0.1)" stroke="#ef4444" stroke-width="3"/>
                    <text x="225" y="30" text-anchor="middle" fill="#ef4444" font-size="16" font-weight="bold">
                        阶段5: 问题诊断与修复
                    </text>
                    <text x="20" y="60" fill="#cbd5e1" font-size="12">
                        <tspan x="20" dy="0">• 发现Reward Hacking</tspan>
                        <tspan x="20" dy="16">• 收集失败case</tspan>
                        <tspan x="20" dy="15">• 分析根本原因</tspan>
                        <tspan x="20" dy="15">• 扩充训练数据</tspan>
                    </text>
                </g>

                <!-- 阶段6: 迭代改进 -->
                <g transform="translate(550, 430)">
                    <rect width="500" height="120" rx="12" fill="rgba(217,70,239,0.1)" stroke="#d946ef" stroke-width="3"/>
                    <text x="250" y="30" text-anchor="middle" fill="#d946ef" font-size="16" font-weight="bold">
                        阶段6: 持续迭代
                    </text>
                    <text x="20" y="60" fill="#cbd5e1" font-size="12">
                        <tspan x="20" dy="0">• 重新训练RM v2</tspan>
                        <tspan x="20" dy="16">• 重新运行PPO</tspan>
                        <tspan x="20" dy="15">• A/B测试新旧模型</tspan>
                        <tspan x="20" dy="15">• 重复直到满意</tspan>
                    </text>
                </g>

                <!-- 反馈循环箭头 -->
                <path d="M 1050,490 L 1080,490 L 1080,100 L 520,100"
                      fill="none" stroke="#d946ef" stroke-width="3" marker-end="url(#arrow11)" stroke-dasharray="10,5"/>
                <text x="1020" y="300" fill="#d946ef" font-size="13" font-weight="bold" transform="rotate(-90 1020 300)">
                    持续迭代循环
                </text>

                <!-- 底部总结 -->
                <rect x="50" y="580" width="1000" height="140" rx="12" fill="rgba(100,116,139,0.05)" stroke="#64748b" stroke-width="2"/>
                <text x="550" y="610" text-anchor="middle" fill="#00e5ff" font-size="16" font-weight="bold">
                    关键成功因素
                </text>

                <g transform="translate(70, 630)">
                    <text y="0" fill="#cbd5e1" font-size="12">
                        <tspan x="0" dy="0" fill="#22c55e">✓ 高质量标注数据</tspan>
                        <tspan x="250" dy="0" fill="#22c55e">✓ 合适的模型规模</tspan>
                        <tspan x="530" dy="0" fill="#22c55e">✓ 持续监控迭代</tspan>
                    </text>
                    <text y="20" fill="#cbd5e1" font-size="12">
                        <tspan x="0" dy="0" fill="#00e5ff">✓ 多样化的覆盖</tspan>
                        <tspan x="250" dy="0" fill="#00e5ff">✓ 谨慎的超参数</tspan>
                        <tspan x="530" dy="0" fill="#00e5ff">✓ 用户反馈闭环</tspan>
                    </text>
                    <text y="40" fill="#cbd5e1" font-size="12">
                        <tspan x="0" dy="0" fill="#d946ef">✓ 清晰的标注指南</tspan>
                        <tspan x="250" dy="0" fill="#d946ef">✓ Ensemble策略</tspan>
                        <tspan x="530" dy="0" fill="#d946ef">✓ 警惕Hacking</tspan>
                    </text>
                </g>

                <text x="550" y="720" text-anchor="middle" fill="#f59e0b" font-size="13">
                    记住：RM的质量直接决定RLHF的上限！投入时间打造高质量RM是值得的。
                </text>
            </svg>
        </div>

        <h2>第3章总结</h2>

        <p style="font-size: 1.15em; line-height: 2; color: #cbd5e1;">
            在这一章中，我们深入探讨了RLHF的核心组件——<strong style="color: #00e5ff;">奖励模型</strong>。
            让我们回顾一下关键要点：
        </p>

        <div style="background: linear-gradient(135deg, rgba(0,229,255,0.1) 0%, rgba(217,70,239,0.1) 100%);
                    border-radius: 12px; padding: 30px; margin: 40px 0; border: 2px solid #00e5ff;">

            <h3 style="color: #00e5ff; margin-top: 0;">核心收获</h3>

            <div style="margin: 20px 0;">
                <strong style="color: #d946ef; font-size: 1.1em;">1. Bradley-Terry模型</strong>
                <ul style="margin-top: 10px; color: #cbd5e1;">
                    <li>用成对比较代替绝对评分，降低标注难度</li>
                    <li>Sigmoid函数建模偏好概率：P(y₁ ≻ y₂) = σ(r₁ - r₂)</li>
                    <li>已成为RLHF的事实标准（InstructGPT、ChatGPT、Claude）</li>
                </ul>
            </div>

            <div style="margin: 20px 0;">
                <strong style="color: #22c55e; font-size: 1.1em;">2. 数据收集策略</strong>
                <ul style="margin-top: 10px; color: #cbd5e1;">
                    <li>InstructGPT使用33k比较数据（SFT数据的2.5倍）</li>
                    <li>每个prompt生成4-9个候选回复，人类排序</li>
                    <li>标注一致性κ≈0.72，接近人类偏好的上限</li>
                    <li>70%数据来自SFT模型，确保分布匹配</li>
                </ul>
            </div>

            <div style="margin: 20px 0;">
                <strong style="color: #f59e0b; font-size: 1.1em;">3. 模型架构设计</strong>
                <ul style="margin-top: 10px; color: #cbd5e1;">
                    <li>基于预训练LLM + Value Head（线性层：d→1）</li>
                    <li>使用&lt;EOS&gt; token的隐藏状态（包含全局信息）</li>
                    <li>可以比Policy小（6B RM for 175B Policy）</li>
                    <li>训练技巧：小lr（1e-5）、少epoch（2-3）、梯度裁剪</li>
                </ul>
            </div>

            <div style="margin: 20px 0;">
                <strong style="color: #ef4444; font-size: 1.1em;">4. 三大挑战</strong>
                <ul style="margin-top: 10px; color: #cbd5e1;">
                    <li><strong>Reward Hacking</strong>：模型找到RM漏洞（超长回复、过度礼貌等）</li>
                    <li><strong>分布外泛化</strong>：RM对未见过的prompt评分不准</li>
                    <li><strong>人类偏好不一致</strong>：固有问题，只能学习平均偏好</li>
                </ul>
            </div>

            <div style="margin: 20px 0;">
                <strong style="color: #d946ef; font-size: 1.1em;">5. 解决方案</strong>
                <ul style="margin-top: 10px; color: #cbd5e1;">
                    <li>KL惩罚限制偏离、长度归一化、多RM ensemble</li>
                    <li>迭代训练、扩大数据覆盖、不确定性估计</li>
                    <li>持续监控、人工审查、用户反馈闭环</li>
                </ul>
            </div>
        </div>

        <div class="tip-box">
            <strong style="color: #22c55e; font-size: 1.2em;">💡 最重要的洞察</strong><br><br>
            <p style="font-size: 1.05em; line-height: 1.8;">
                奖励模型不是完美的人类价值观编码器，它只是一个<strong>近似</strong>。
                72%的准确率看似不高，但已经足够指导PPO训练出ChatGPT这样的成功产品。
            </p>
            <p style="font-size: 1.05em; line-height: 1.8; margin-top: 15px;">
                关键在于：<strong>RM的质量直接决定RLHF的上限</strong>。投入时间和资源打造高质量的奖励模型，
                比盲目增加PPO训练步数更有价值。
            </p>
        </div>

        <div style="background: rgba(0,229,255,0.05); border-left: 4px solid #00e5ff; padding: 25px; margin: 40px 0; border-radius: 8px;">
            <p style="font-size: 1.1em; color: #cbd5e1; margin: 0;">
                <strong style="color: #00e5ff;">下一章预告：</strong>
                <br><br>
                在第4章中，我们将学习<strong>PPO算法</strong>——RLHF的优化引擎。
                你将了解：
            </p>
            <ul style="margin-top: 15px; color: #cbd5e1;">
                <li>为什么OpenAI选择PPO而非其他RL算法？</li>
                <li>PPO的裁剪机制如何保证训练稳定性？</li>
                <li>John Schulman是如何一步步发明PPO的？（完整思考历程）</li>
                <li>如何实现一个完整的PPO Trainer？</li>
                <li>4个模型（Policy、Ref、RM、Value）如何协同工作？</li>
            </ul>
        </div>

        <!-- 章节结尾导航 -->
        <div class="nav-buttons" style="margin-top: 80px;">
            <a href="chapter2.html" class="nav-btn">← 第2章：监督微调（SFT）</a>
            <a href="index.html" class="nav-btn">📚 返回目录</a>
            <a href="chapter4.html" class="nav-btn">第4章：PPO优化 →</a>
        </div>

        <!-- 版权信息 -->
        <div style="text-align: center; margin-top: 60px; padding: 40px 20px;
                    border-top: 1px solid #334155; color: #64748b;">
            <p style="font-size: 1.1em; margin-bottom: 15px;">
                <strong style="color: #00e5ff;">第3章：奖励模型（Reward Modeling）</strong>
            </p>
            <p style="font-size: 0.95em; margin: 10px 0;">
                RLHF教程 - 基于InstructGPT论文和工业最佳实践
            </p>
            <p style="font-size: 0.9em; margin: 10px 0; color: #475569;">
                本章内容涵盖：Bradley-Terry模型、数据收集、架构设计、训练技巧、<br>
                评估方法、常见问题（Reward Hacking、OOD、偏好不一致）及解决方案
            </p>
            <p style="font-size: 0.85em; margin-top: 20px; color: #475569;">
                © 2024 RLHF Tutorial |
                <a href="https://arxiv.org/abs/2203.02155" style="color: #00e5ff; text-decoration: none;" target="_blank">
                    参考：InstructGPT论文
                </a>
            </p>
        </div>
    </div>

    <!-- JavaScript for interactivity (optional) -->
    <script>
        // 添加一些交互效果
        document.querySelectorAll('.qa-card').forEach(card => {
            card.addEventListener('click', function() {
                this.style.transform = this.style.transform === 'scale(1.02)' ? 'scale(1)' : 'scale(1.02)';
            });
        });

        // 平滑滚动
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function (e) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({ behavior: 'smooth', block: 'start' });
                }
            });
        });

        // 统计信息
        console.log('第3章统计信息：');
        console.log('- SVG图表数量：', document.querySelectorAll('.svg-container').length);
        console.log('- 代码块数量：', document.querySelectorAll('.code-block').length);
        console.log('- 问答卡片数量：', document.querySelectorAll('.qa-card').length);
        console.log('- 提示框数量：', document.querySelectorAll('.tip-box, .warning-box, .error-box').length);
    </script>
</body>
</html>'''

    return content


def main():
    """执行第二轮扩充"""
    print("开始第二轮扩充（目标：4000+行）...")

    # 读取当前文件
    with open('chapter3.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 找到插入点
    insert_marker = "<!-- 继续添加SVG 20-22和更多内容... -->"

    if insert_marker in content:
        # 替换标记为实际内容
        new_content = content.replace(insert_marker, get_final_expansion())

        # 写回文件
        with open('chapter3.html', 'w', encoding='utf-8') as f:
            f.write(new_content)

        # 统计
        line_count = len(new_content.split('\n'))
        svg_count = new_content.count('class="svg-title"')
        size_kb = len(new_content) / 1024

        print(f"\n✅ 第二轮扩充完成！")
        print(f"   总行数: {line_count} 行")
        print(f"   SVG数量: {svg_count} 个")
        print(f"   文件大小: {size_kb:.1f} KB")
        print(f"\n   进度: {line_count}/4000 ({line_count/4000*100:.1f}%)")

        if line_count >= 4000:
            print(f"\n🎉 目标达成！第3章已完成！")
        else:
            print(f"\n⚠️  还需要 {4000-line_count} 行")
    else:
        print("❌ 未找到插入标记")


if __name__ == "__main__":
    main()
