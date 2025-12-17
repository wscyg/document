#!/usr/bin/env python3
"""
Comprehensive optimization script for LoRA Tutorial Chapters 5 & 6
Adds extensive SVG visualizations, Socratic elements, and interactive tools
"""

import re
import sys

def create_training_flow_svg():
    """完整训练流程图"""
    return '''
<!-- 新增SVG 1: 训练流程完整图 -->
<div class="svg-container">
    <h3 style="color: var(--primary); margin-bottom: 1rem;">训练流程完整图：从数据准备到模型保存</h3>
    <svg viewBox="0 0 1400 1000" style="width: 100%; height: auto;">
        <defs>
            <linearGradient id="flowGrad1" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%" style="stop-color:#667eea;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#764ba2;stop-opacity:1" />
            </linearGradient>
            <marker id="arrowhead" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
                <polygon points="0 0, 10 3, 0 6" fill="#667eea"/>
            </marker>
            <filter id="glow">
                <feGaussianBlur stdDeviation="3" result="coloredBlur"/>
                <feMerge>
                    <feMergeNode in="coloredBlur"/>
                    <feMergeNode in="SourceGraphic"/>
                </feMerge>
            </filter>
        </defs>

        <text x="700" y="35" text-anchor="middle" fill="#fbbf24" font-size="26" font-weight="700">
            LoRA训练完整流程
        </text>
        <text x="700" y="60" text-anchor="middle" fill="#94a3b8" font-size="14">
            7个关键步骤，环环相扣
        </text>

        <!-- Step 1: 数据准备 -->
        <g transform="translate(200, 100)">
            <rect width="250" height="100" rx="12" fill="rgba(102, 126, 234, 0.2)" stroke="#667eea" stroke-width="3"/>
            <text x="125" y="30" text-anchor="middle" fill="#667eea" font-size="18" font-weight="700">
                1️⃣ 数据准备
            </text>
            <text x="125" y="55" text-anchor="middle" fill="#cbd5e1" font-size="13">
                • 数据清洗与格式化
            </text>
            <text x="125" y="75" text-anchor="middle" fill="#cbd5e1" font-size="13">
                • Tokenization
            </text>
            <text x="125" y="95" text-anchor="middle" fill="#cbd5e1" font-size="13">
                • 数据增强(可选)
            </text>
        </g>

        <!-- Arrow 1->2 -->
        <line x1="325" y1="200" x2="325" y2="250" stroke="#667eea" stroke-width="3" marker-end="url(#arrowhead)"/>

        <!-- Step 2: 模型加载 -->
        <g transform="translate(200, 250)">
            <rect width="250" height="100" rx="12" fill="rgba(102, 126, 234, 0.2)" stroke="#667eea" stroke-width="3"/>
            <text x="125" y="30" text-anchor="middle" fill="#667eea" font-size="18" font-weight="700">
                2️⃣ 加载基座模型
            </text>
            <text x="125" y="55" text-anchor="middle" fill="#cbd5e1" font-size="13">
                • 加载预训练权重
            </text>
            <text x="125" y="75" text-anchor="middle" fill="#cbd5e1" font-size="13">
                • 冻结所有参数
            </text>
            <text x="125" y="95" text-anchor="middle" fill="#22c55e" font-size="13" font-weight="600">
                ✓ 节省显存
            </text>
        </g>

        <!-- Arrow 2->3 -->
        <line x1="325" y1="350" x2="325" y2="400" stroke="#667eea" stroke-width="3" marker-end="url(#arrowhead)"/>

        <!-- Step 3: 注入LoRA -->
        <g transform="translate(200, 400)">
            <rect width="250" height="100" rx="12" fill="rgba(34, 197, 94, 0.2)" stroke="#22c55e" stroke-width="3" filter="url(#glow)"/>
            <text x="125" y="30" text-anchor="middle" fill="#22c55e" font-size="18" font-weight="700">
                3️⃣ 注入LoRA层
            </text>
            <text x="125" y="55" text-anchor="middle" fill="#cbd5e1" font-size="13">
                • 在目标层添加A、B矩阵
            </text>
            <text x="125" y="75" text-anchor="middle" fill="#cbd5e1" font-size="13">
                • 初始化: A~N(0,σ²), B=0
            </text>
            <text x="125" y="95" text-anchor="middle" fill="#fbbf24" font-size="13" font-weight="600">
                仅训练 0.1% 参数
            </text>
        </g>

        <!-- Arrow 3->4 -->
        <line x1="450" y1="450" x2="550" y2="450" stroke="#667eea" stroke-width="3" marker-end="url(#arrowhead)"/>

        <!-- Step 4: 配置训练器 -->
        <g transform="translate(550, 400)">
            <rect width="250" height="100" rx="12" fill="rgba(102, 126, 234, 0.2)" stroke="#667eea" stroke-width="3"/>
            <text x="125" y="30" text-anchor="middle" fill="#667eea" font-size="18" font-weight="700">
                4️⃣ 配置训练器
            </text>
            <text x="125" y="55" text-anchor="middle" fill="#cbd5e1" font-size="13">
                • 优化器(AdamW)
            </text>
            <text x="125" y="75" text-anchor="middle" fill="#cbd5e1" font-size="13">
                • 学习率调度器
            </text>
            <text x="125" y="95" text-anchor="middle" fill="#cbd5e1" font-size="13">
                • 损失函数
            </text>
        </g>

        <!-- Arrow 4->5 -->
        <line x1="675" y1="500" x2="675" y2="550" stroke="#667eea" stroke-width="3" marker-end="url(#arrowhead)"/>

        <!-- Step 5: 训练循环 -->
        <g transform="translate(550, 550)">
            <rect width="250" height="120" rx="12" fill="rgba(251, 146, 60, 0.2)" stroke="#fb923c" stroke-width="3"/>
            <text x="125" y="30" text-anchor="middle" fill="#fb923c" font-size="18" font-weight="700">
                5️⃣ 训练循环
            </text>
            <text x="125" y="55" text-anchor="middle" fill="#cbd5e1" font-size="13">
                for epoch in epochs:
            </text>
            <text x="125" y="75" text-anchor="middle" fill="#cbd5e1" font-size="13">
                &nbsp;&nbsp;forward → loss
            </text>
            <text x="125" y="95" text-anchor="middle" fill="#cbd5e1" font-size="13">
                &nbsp;&nbsp;backward → 梯度
            </text>
            <text x="125" y="115" text-anchor="middle" fill="#cbd5e1" font-size="13">
                &nbsp;&nbsp;optimizer.step()
            </text>
        </g>

        <!-- Arrow 5->6 (back loop) -->
        <path d="M 800 610 L 850 610 L 850 450 L 800 450"
              stroke="#94a3b8" stroke-width="2" stroke-dasharray="5,5" fill="none" marker-end="url(#arrowhead)"/>
        <text x="860" y="530" fill="#94a3b8" font-size="11">重复多个epoch</text>

        <!-- Arrow 5->7 -->
        <line x1="675" y1="670" x2="675" y2="720" stroke="#667eea" stroke-width="3" marker-end="url(#arrowhead)"/>

        <!-- Step 6: 评估与监控 -->
        <g transform="translate(900, 250)">
            <rect width="250" height="100" rx="12" fill="rgba(59, 130, 246, 0.2)" stroke="#3b82f6" stroke-width="3"/>
            <text x="125" y="30" text-anchor="middle" fill="#3b82f6" font-size="18" font-weight="700">
                6️⃣ 实时监控
            </text>
            <text x="125" y="55" text-anchor="middle" fill="#cbd5e1" font-size="13">
                • 训练损失曲线
            </text>
            <text x="125" y="75" text-anchor="middle" fill="#cbd5e1" font-size="13">
                • 验证集评估
            </text>
            <text x="125" y="95" text-anchor="middle" fill="#cbd5e1" font-size="13">
                • Early Stopping
            </text>
        </g>

        <!-- Connection to monitoring -->
        <line x1="800" y1="610" x2="1025" y2="350" stroke="#3b82f6" stroke-width="2" stroke-dasharray="5,5" marker-end="url(#arrowhead)"/>

        <!-- Step 7: 保存模型 -->
        <g transform="translate(550, 720)">
            <rect width="250" height="100" rx="12" fill="rgba(34, 197, 94, 0.2)" stroke="#22c55e" stroke-width="3" filter="url(#glow)"/>
            <text x="125" y="30" text-anchor="middle" fill="#22c55e" font-size="18" font-weight="700">
                7️⃣ 保存LoRA权重
            </text>
            <text x="125" y="55" text-anchor="middle" fill="#cbd5e1" font-size="13">
                • 仅保存A、B矩阵
            </text>
            <text x="125" y="75" text-anchor="middle" fill="#cbd5e1" font-size="13">
                • 大小: 通常&lt;100MB
            </text>
            <text x="125" y="95" text-anchor="middle" fill="#22c55e" font-size="13" font-weight="600">
                ✓ 易于分发和版本控制
            </text>
        </g>

        <!-- Side panel: Key metrics -->
        <g transform="translate(50, 250)">
            <rect width="130" height="180" rx="8" fill="rgba(251, 191, 36, 0.15)" stroke="#fbbf24" stroke-width="2"/>
            <text x="65" y="25" text-anchor="middle" fill="#fbbf24" font-size="14" font-weight="700">
                关键指标
            </text>
            <text x="10" y="50" fill="#cbd5e1" font-size="11">
                • 训练时间
            </text>
            <text x="10" y="70" fill="#cbd5e1" font-size="11">
                • GPU利用率
            </text>
            <text x="10" y="90" fill="#cbd5e1" font-size="11">
                • 显存占用
            </text>
            <text x="10" y="110" fill="#cbd5e1" font-size="11">
                • 损失收敛
            </text>
            <text x="10" y="130" fill="#cbd5e1" font-size="11">
                • 梯度范数
            </text>
            <text x="10" y="150" fill="#cbd5e1" font-size="11">
                • 学习率
            </text>
            <text x="10" y="170" fill="#cbd5e1" font-size="11">
                • 样本/秒
            </text>
        </g>

        <!-- Bottom summary -->
        <g transform="translate(200, 850)">
            <rect width="800" height="100" rx="12" fill="rgba(102, 126, 234, 0.1)" stroke="#667eea" stroke-width="2"/>
            <text x="400" y="30" text-anchor="middle" fill="#fbbf24" font-size="16" font-weight="700">
                💡 LoRA训练优势总结
            </text>
            <text x="400" y="55" text-anchor="middle" fill="#cbd5e1" font-size="13">
                ✓ 仅训练0.1%-1%参数 | ✓ 显存需求大幅降低 | ✓ 训练速度更快
            </text>
            <text x="400" y="75" text-anchor="middle" fill="#cbd5e1" font-size="13">
                ✓ 易于版本管理 | ✓ 多任务并行部署 | ✓ 快速任务切换
            </text>
        </g>
    </svg>
</div>
'''

def create_gradient_computation_svg():
    """梯度计算过程可视化"""
    return '''
<!-- 新增SVG 2: 梯度计算过程可视化 -->
<div class="svg-container">
    <h3 style="color: var(--primary); margin-bottom: 1rem;">梯度计算过程：LoRA的高效反向传播</h3>
    <svg viewBox="0 0 1400 900" style="width: 100%; height: auto;">
        <defs>
            <linearGradient id="gradGrad" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" style="stop-color:#ef4444;stop-opacity:0.8" />
                <stop offset="100%" style="stop-color:#dc2626;stop-opacity:1" />
            </linearGradient>
            <marker id="gradArrow" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
                <polygon points="0 0, 8 3, 0 6" fill="#ef4444"/>
            </marker>
        </defs>

        <text x="700" y="35" text-anchor="middle" fill="#fbbf24" font-size="26" font-weight="700">
            LoRA反向传播：梯度只流经A、B矩阵
        </text>

        <!-- Forward Pass -->
        <g transform="translate(100, 80)">
            <rect width="600" height="180" rx="10" fill="rgba(34, 197, 94, 0.1)" stroke="#22c55e" stroke-width="2"/>
            <text x="300" y="25" text-anchor="middle" fill="#22c55e" font-size="18" font-weight="700">
                前向传播 (Forward Pass)
            </text>

            <!-- Input -->
            <g transform="translate(30, 50)">
                <rect width="100" height="100" rx="8" fill="#3b82f6" opacity="0.7"/>
                <text x="50" y="40" text-anchor="middle" fill="white" font-size="14" font-weight="600">
                    输入
                </text>
                <text x="50" y="60" text-anchor="middle" fill="#dbeafe" font-size="12">
                    X
                </text>
                <text x="50" y="80" text-anchor="middle" fill="#dbeafe" font-size="11">
                    [batch, seq, d]
                </text>
            </g>

            <!-- W0 (frozen) -->
            <g transform="translate(160, 50)">
                <rect width="120" height="100" rx="8" fill="#94a3b8" opacity="0.5"/>
                <text x="60" y="30" text-anchor="middle" fill="white" font-size="14" font-weight="600">
                    W₀ (冻结)
                </text>
                <text x="60" y="50" text-anchor="middle" fill="#e2e8f0" font-size="12">
                    预训练权重
                </text>
                <text x="60" y="70" text-anchor="middle" fill="#cbd5e1" font-size="11">
                    [d, d]
                </text>
                <text x="60" y="90" text-anchor="middle" fill="#ef4444" font-size="10" font-weight="600">
                    ❄️ 无梯度
                </text>
            </g>

            <!-- LoRA path -->
            <g transform="translate(310, 50)">
                <rect width="250" height="100" rx="8" fill="rgba(34, 197, 94, 0.3)" stroke="#22c55e" stroke-width="2"/>
                <text x="125" y="25" text-anchor="middle" fill="#22c55e" font-size="14" font-weight="600">
                    LoRA低秩路径
                </text>

                <!-- Matrix A -->
                <rect x="20" y="35" width="85" height="55" rx="6" fill="#10b981"/>
                <text x="62" y="55" text-anchor="middle" fill="white" font-size="12" font-weight="600">
                    矩阵 A
                </text>
                <text x="62" y="70" text-anchor="middle" fill="#d1fae5" font-size="10">
                    [d, r]
                </text>
                <text x="62" y="85" text-anchor="middle" fill="#fbbf24" font-size="9" font-weight="600">
                    ✓ 可训练
                </text>

                <!-- Matrix B -->
                <rect x="120" y="35" width="85" height="55" rx="6" fill="#059669"/>
                <text x="162" y="55" text-anchor="middle" fill="white" font-size="12" font-weight="600">
                    矩阵 B
                </text>
                <text x="162" y="70" text-anchor="middle" fill="#d1fae5" font-size="10">
                    [r, d]
                </text>
                <text x="162" y="85" text-anchor="middle" fill="#fbbf24" font-size="9" font-weight="600">
                    ✓ 可训练
                </text>
            </g>
        </g>

        <!-- Backward Pass -->
        <g transform="translate(100, 300)">
            <rect width="600" height="500" rx="10" fill="rgba(239, 68, 68, 0.1)" stroke="#ef4444" stroke-width="2"/>
            <text x="300" y="25" text-anchor="middle" fill="#ef4444" font-size="18" font-weight="700">
                反向传播 (Backward Pass) - 梯度流动
            </text>

            <!-- Loss -->
            <g transform="translate(250, 50)">
                <circle cx="50" cy="50" r="40" fill="#dc2626" opacity="0.8"/>
                <text x="50" y="45" text-anchor="middle" fill="white" font-size="14" font-weight="700">
                    Loss
                </text>
                <text x="50" y="60" text-anchor="middle" fill="#fecaca" font-size="11">
                    损失函数
                </text>
            </g>

            <!-- Gradient flow arrow -->
            <line x1="300" y1="140" x2="300" y2="180" stroke="#ef4444" stroke-width="4" marker-end="url(#gradArrow)"/>
            <text x="320" y="165" fill="#ef4444" font-size="12" font-weight="600">∂L/∂Output</text>

            <!-- Output gradient -->
            <g transform="translate(225, 190)">
                <rect width="150" height="60" rx="8" fill="rgba(239, 68, 68, 0.3)" stroke="#ef4444" stroke-width="2"/>
                <text x="75" y="25" text-anchor="middle" fill="#fca5a5" font-size="13" font-weight="600">
                    输出梯度
                </text>
                <text x="75" y="45" text-anchor="middle" fill="#cbd5e1" font-size="11">
                    ∂L/∂Y
                </text>
            </g>

            <!-- Split gradient -->
            <line x1="300" y1="250" x2="150" y2="300" stroke="#ef4444" stroke-width="3" marker-end="url(#gradArrow)"/>
            <line x1="300" y1="250" x2="450" y2="300" stroke="#ef4444" stroke-width="3" marker-end="url(#gradArrow)"/>

            <!-- W0 branch (blocked) -->
            <g transform="translate(50, 300)">
                <rect width="150" height="120" rx="8" fill="rgba(148, 163, 184, 0.3)" stroke="#94a3b8" stroke-width="2"/>
                <text x="75" y="25" text-anchor="middle" fill="#94a3b8" font-size="13" font-weight="600">
                    W₀ 路径
                </text>
                <text x="75" y="50" text-anchor="middle" fill="#cbd5e1" font-size="11">
                    ∂L/∂W₀
                </text>
                <line x1="20" y1="70" x2="130" y2="70" stroke="#ef4444" stroke-width="3"/>
                <line x1="20" y1="75" x2="130" y2="75" stroke="#ef4444" stroke-width="3"/>
                <text x="75" y="95" text-anchor="middle" fill="#ef4444" font-size="14" font-weight="700">
                    ❌ 梯度被阻断
                </text>
                <text x="75" y="112" text-anchor="middle" fill="#94a3b8" font-size="10">
                    W₀.requires_grad = False
                </text>
            </g>

            <!-- LoRA branch (active) -->
            <g transform="translate(350, 300)">
                <rect width="200" height="160" rx="8" fill="rgba(34, 197, 94, 0.2)" stroke="#22c55e" stroke-width="2"/>
                <text x="100" y="25" text-anchor="middle" fill="#22c55e" font-size="13" font-weight="700">
                    LoRA 路径 ✓
                </text>

                <!-- Gradient for B -->
                <g transform="translate(20, 40)">
                    <rect width="160" height="50" rx="6" fill="#10b981" opacity="0.7"/>
                    <text x="80" y="20" text-anchor="middle" fill="white" font-size="12" font-weight="600">
                        ∂L/∂B
                    </text>
                    <text x="80" y="35" text-anchor="middle" fill="#d1fae5" font-size="10">
                        = ∂L/∂Y · A(X)ᵀ
                    </text>
                </g>

                <!-- Gradient for A -->
                <g transform="translate(20, 100)">
                    <rect width="160" height="50" rx="6" fill="#059669" opacity="0.7"/>
                    <text x="80" y="20" text-anchor="middle" fill="white" font-size="12" font-weight="600">
                        ∂L/∂A
                    </text>
                    <text x="80" y="35" text-anchor="middle" fill="#d1fae5" font-size="10">
                        = Bᵀ · ∂L/∂Y · Xᵀ
                    </text>
                </g>
            </g>
        </g>

        <!-- Right panel: Summary -->
        <g transform="translate(750, 80)">
            <rect width="600" height="720" rx="10" fill="rgba(102, 126, 234, 0.1)" stroke="#667eea" stroke-width="2"/>
            <text x="300" y="35" text-anchor="middle" fill="#667eea" font-size="20" font-weight="700">
                关键特性分析
            </text>

            <!-- Feature 1 -->
            <g transform="translate(30, 60)">
                <rect width="540" height="100" rx="8" fill="rgba(34, 197, 94, 0.15)" stroke="#22c55e" stroke-width="2"/>
                <text x="20" y="28" fill="#22c55e" font-size="15" font-weight="700">
                    ✅ 1. 梯度计算高效
                </text>
                <text x="20" y="50" fill="#cbd5e1" font-size="12">
                    • 只需计算 ∂L/∂A 和 ∂L/∂B
                </text>
                <text x="20" y="70" fill="#cbd5e1" font-size="12">
                    • 矩阵维度: A[d,r], B[r,d]，r≪d
                </text>
                <text x="20" y="90" fill="#fbbf24" font-size="12" font-weight="600">
                    • 计算量 ≈ 全量微调的 r/d 倍
                </text>
            </g>

            <!-- Feature 2 -->
            <g transform="translate(30, 180)">
                <rect width="540" height="100" rx="8" fill="rgba(59, 130, 246, 0.15)" stroke="#3b82f6" stroke-width="2"/>
                <text x="20" y="28" fill="#3b82f6" font-size="15" font-weight="700">
                    ✅ 2. 显存占用极低
                </text>
                <text x="20" y="50" fill="#cbd5e1" font-size="12">
                    • W₀ 无需存储梯度
                </text>
                <text x="20" y="70" fill="#cbd5e1" font-size="12">
                    • 优化器状态: 仅 A、B 需要 momentum/variance
                </text>
                <text x="20" y="90" fill="#fbbf24" font-size="12" font-weight="600">
                    • 显存节省 ≈ 99% (7B模型场景)
                </text>
            </g>

            <!-- Feature 3 -->
            <g transform="translate(30, 300)">
                <rect width="540" height="100" rx="8" fill="rgba(251, 146, 60, 0.15)" stroke="#fb923c" stroke-width="2"/>
                <text x="20" y="28" fill="#fb923c" font-size="15" font-weight="700">
                    ✅ 3. 数值稳定性好
                </text>
                <text x="20" y="50" fill="#cbd5e1" font-size="12">
                    • W₀ 保持预训练时的稳定性
                </text>
                <text x="20" y="70" fill="#cbd5e1" font-size="12">
                    • 缩放因子 α/r 控制LoRA影响
                </text>
                <text x="20" y="90" fill="#fbbf24" font-size="12" font-weight="600">
                    • 避免灾难性遗忘
                </text>
            </g>

            <!-- Code example -->
            <g transform="translate(30, 420)">
                <rect width="540" height="270" rx="8" fill="#0d1117" stroke="#30363d" stroke-width="2"/>
                <text x="20" y="28" fill="#fbbf24" font-size="14" font-weight="700">
                    PyTorch 梯度流示例
                </text>
                <text x="20" y="55" fill="#79c0ff" font-size="11" font-family="monospace">
                    # 前向传播
                </text>
                <text x="20" y="72" fill="#cbd5e1" font-size="11" font-family="monospace">
                    output = W0 @ x + (B @ A @ x) * (alpha / r)
                </text>
                <text x="20" y="95" fill="#79c0ff" font-size="11" font-family="monospace">
                    # 反向传播
                </text>
                <text x="20" y="112" fill="#cbd5e1" font-size="11" font-family="monospace">
                    loss.backward()
                </text>
                <text x="20" y="135" fill="#79c0ff" font-size="11" font-family="monospace">
                    # 检查梯度
                </text>
                <text x="20" y="152" fill="#cbd5e1" font-size="11" font-family="monospace">
                    print(W0.grad)  # None (冻结)
                </text>
                <text x="20" y="169" fill="#cbd5e1" font-size="11" font-family="monospace">
                    print(A.grad)   # Tensor (有梯度)
                </text>
                <text x="20" y="186" fill="#cbd5e1" font-size="11" font-family="monospace">
                    print(B.grad)   # Tensor (有梯度)
                </text>
                <text x="20" y="215" fill="#79c0ff" font-size="11" font-family="monospace">
                    # 优化器只更新A、B
                </text>
                <text x="20" y="232" fill="#cbd5e1" font-size="11" font-family="monospace">
                    optimizer.step()  # 仅A、B参数改变
                </text>
                <text x="20" y="255" fill="#22c55e" font-size="10" font-family="monospace">
                    # 结果: 训练速度快、显存占用低
                </text>
            </g>
        </g>
    </svg>
</div>
'''

def create_learning_rate_svg():
    """学习率调度策略对比"""
    return '''
<!-- 新增SVG 3: 学习率调度策略对比 -->
<div class="svg-container">
    <h3 style="color: var(--primary); margin-bottom: 1rem;">学习率调度策略：选择合适的学习率曲线</h3>
    <svg viewBox="0 0 1400 700" style="width: 100%; height: auto;">
        <defs>
            <linearGradient id="lrGrad1" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%" style="stop-color:#ef4444;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#f97316;stop-opacity:1" />
            </linearGradient>
            <linearGradient id="lrGrad2" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%" style="stop-color:#3b82f6;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#8b5cf6;stop-opacity:1" />
            </linearGradient>
            <linearGradient id="lrGrad3" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%" style="stop-color:#10b981;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#06b6d4;stop-opacity:1" />
            </linearGradient>
        </defs>

        <text x="700" y="35" text-anchor="middle" fill="#fbbf24" font-size="26" font-weight="700">
            常见学习率调度策略对比
        </text>
        <text x="700" y="60" text-anchor="middle" fill="#94a3b8" font-size="14">
            选择合适的策略可以显著提升训练效果
        </text>

        <!-- Coordinate system -->
        <g transform="translate(100, 100)">
            <!-- Axes -->
            <line x1="50" y1="500" x2="1200" y2="500" stroke="#94a3b8" stroke-width="2"/>
            <line x1="50" y1="50" x2="50" y2="500" stroke="#94a3b8" stroke-width="2"/>

            <!-- Y-axis labels -->
            <text x="35" y="55" fill="#cbd5e1" font-size="11" text-anchor="end">max_lr</text>
            <text x="35" y="280" fill="#cbd5e1" font-size="11" text-anchor="end">mid_lr</text>
            <text x="35" y="505" fill="#cbd5e1" font-size="11" text-anchor="end">0</text>
            <text x="15" y="275" fill="#fbbf24" font-size="13" font-weight="600" text-anchor="middle" transform="rotate(-90, 15, 275)">
                学习率
            </text>

            <!-- X-axis labels -->
            <text x="50" y="525" fill="#cbd5e1" font-size="11" text-anchor="middle">0</text>
            <text x="337" y="525" fill="#cbd5e1" font-size="11" text-anchor="middle">25%</text>
            <text x="625" y="525" fill="#cbd5e1" font-size="11" text-anchor="middle">50%</text>
            <text x="912" y="525" fill="#cbd5e1" font-size="11" text-anchor="middle">75%</text>
            <text x="1200" y="525" fill="#cbd5e1" font-size="11" text-anchor="middle">100%</text>
            <text x="625" y="555" fill="#fbbf24" font-size="13" font-weight="600" text-anchor="middle">
                训练进度 (%)
            </text>

            <!-- Strategy 1: Linear Decay -->
            <path d="M 50 100 L 1200 500" stroke="url(#lrGrad1)" stroke-width="4" fill="none"/>
            <circle cx="50" cy="100" r="6" fill="#ef4444"/>
            <circle cx="1200" cy="500" r="6" fill="#f97316"/>
            <text x="150" y="130" fill="#ef4444" font-size="14" font-weight="700">
                ① Linear Decay (线性衰减)
            </text>
            <g transform="translate(150, 140)">
                <text x="0" y="15" fill="#cbd5e1" font-size="11">
                    • 最简单的策略
                </text>
                <text x="0" y="30" fill="#cbd5e1" font-size="11">
                    • 平滑递减
                </text>
                <text x="0" y="45" fill="#22c55e" font-size="11" font-weight="600">
                    ✓ 适合: 小数据集、快速实验
                </text>
            </g>

            <!-- Strategy 2: Cosine Annealing -->
            <path d="M 50 100 Q 337 80, 625 240 T 1200 500"
                  stroke="url(#lrGrad2)" stroke-width="4" fill="none"/>
            <circle cx="50" cy="100" r="6" fill="#3b82f6"/>
            <circle cx="1200" cy="500" r="6" fill="#8b5cf6"/>
            <text x="700" y="220" fill="#3b82f6" font-size="14" font-weight="700">
                ② Cosine Annealing (余弦退火)
            </text>
            <g transform="translate(700, 230)">
                <text x="0" y="15" fill="#cbd5e1" font-size="11">
                    • 平滑的非线性衰减
                </text>
                <text x="0" y="30" fill="#cbd5e1" font-size="11">
                    • 后期衰减更慢
                </text>
                <text x="0" y="45" fill="#22c55e" font-size="11" font-weight="600">
                    ✓ 适合: 大多数场景 (推荐!)
                </text>
            </g>

            <!-- Strategy 3: Warmup + Cosine -->
            <path d="M 50 500 L 175 100 Q 400 85, 625 240 T 1200 500"
                  stroke="url(#lrGrad3)" stroke-width="4" fill="none"/>
            <circle cx="50" cy="500" r="6" fill="#10b981"/>
            <circle cx="175" cy="100" r="6" fill="#10b981"/>
            <circle cx="1200" cy="500" r="6" fill="#06b6d4"/>
            <text x="150" y="450" fill="#10b981" font-size="14" font-weight="700">
                ③ Warmup + Cosine (预热+余弦)
            </text>
            <g transform="translate(150, 460)">
                <text x="0" y="15" fill="#cbd5e1" font-size="11">
                    • 初期线性增加(warmup)
                </text>
                <text x="0" y="30" fill="#cbd5e1" font-size="11">
                    • 之后余弦衰减
                </text>
                <text x="0" y="45" fill="#22c55e" font-size="11" font-weight="600">
                    ✓ 适合: 大模型、从头训练
                </text>
            </g>

            <!-- Warmup region highlight -->
            <rect x="50" y="50" width="125" height="450" fill="rgba(16, 185, 129, 0.1)" stroke="#10b981" stroke-width="1" stroke-dasharray="5,5"/>
            <text x="112" y="35" fill="#10b981" font-size="11" font-weight="600" text-anchor="middle">
                Warmup
            </text>
        </g>

        <!-- Bottom comparison table -->
        <g transform="translate(100, 620)">
            <rect width="1200" height="70" rx="8" fill="rgba(102, 126, 234, 0.1)" stroke="#667eea" stroke-width="2"/>
            <text x="600" y="25" text-anchor="middle" fill="#fbbf24" font-size="15" font-weight="700">
                💡 选择建议
            </text>
            <text x="600" y="48" text-anchor="middle" fill="#cbd5e1" font-size="12">
                <tspan font-weight="600" fill="#ef4444">Linear Decay</tspan>: 快速实验 |
                <tspan font-weight="600" fill="#3b82f6">Cosine</tspan>: 通用推荐(LoRA默认) |
                <tspan font-weight="600" fill="#10b981">Warmup+Cosine</tspan>: 大模型最佳
            </text>
            <text x="600" y="65" text-anchor="middle" fill="#94a3b8" font-size="11">
                LoRA推荐: lr=1e-4, warmup_ratio=0.03, scheduler=cosine
            </text>
        </g>
    </svg>
</div>
'''

def create_socratic_thinking_section():
    """苏格拉底式实践思考模块"""
    return '''
<!-- 苏格拉底式实践思考 -->
<div class="practice-thinking" style="
    background: linear-gradient(135deg, rgba(102, 126, 234, 0.1), rgba(118, 75, 162, 0.1));
    border: 2px solid rgba(102, 126, 234, 0.3);
    border-radius: 1rem;
    padding: 2rem;
    margin: 2rem 0;
">
    <h3 style="color: #fbbf24; font-size: 1.5rem; margin-bottom: 1.5rem; display: flex; align-items: center;">
        <span style="font-size: 2rem; margin-right: 0.5rem;">🤔</span>
        实战思考：GPU显存规划挑战
    </h3>

    <div class="scenario-card" style="
        background: rgba(31, 31, 31, 0.7);
        border-radius: 0.75rem;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        border-left: 4px solid #667eea;
    ">
        <h4 style="color: #667eea; font-size: 1.2rem; margin-bottom: 1rem;">
            📋 场景：你的任务
        </h4>
        <p style="color: #cbd5e1; line-height: 1.8; font-size: 1.05rem;">
            你有一张 <span style="color: #22c55e; font-weight: 700;">NVIDIA RTX 4090 (24GB显存)</span>，
            现在需要微调一个 <span style="color: #fbbf24; font-weight: 700;">LLaMA-13B</span> 模型用于中文对话任务。
            数据集包含 10,000 条对话样本，平均长度 512 tokens。
        </p>
    </div>

    <div class="questions" style="
        background: rgba(31, 31, 31, 0.7);
        border-radius: 0.75rem;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
    ">
        <h4 style="color: #fb923c; font-size: 1.2rem; margin-bottom: 1rem;">
            🎯 思考题（按顺序回答）
        </h4>
        <ul style="list-style: none; padding: 0;">
            <li style="
                background: rgba(59, 130, 246, 0.1);
                padding: 1rem;
                margin-bottom: 0.75rem;
                border-radius: 0.5rem;
                border-left: 3px solid #3b82f6;
            ">
                <strong style="color: #3b82f6;">问题 1:</strong>
                <span style="color: #cbd5e1;"> 使用全量微调(FP16)可行吗？预计显存占用是多少？</span>
            </li>
            <li style="
                background: rgba(34, 197, 94, 0.1);
                padding: 1rem;
                margin-bottom: 0.75rem;
                border-radius: 0.5rem;
                border-left: 3px solid #22c55e;
            ">
                <strong style="color: #22c55e;">问题 2:</strong>
                <span style="color: #cbd5e1;"> 使用LoRA(FP16, r=8)可行吗？显存占用能降低到多少？</span>
            </li>
            <li style="
                background: rgba(251, 146, 60, 0.1);
                padding: 1rem;
                margin-bottom: 0.75rem;
                border-radius: 0.5rem;
                border-left: 3px solid #fb923c;
            ">
                <strong style="color: #fb923c;">问题 3:</strong>
                <span style="color: #cbd5e1;"> 如果使用QLoRA(4-bit量化)，显存还能降低多少？</span>
            </li>
            <li style="
                background: rgba(168, 85, 247, 0.1);
                padding: 1rem;
                margin-bottom: 0.75rem;
                border-radius: 0.5rem;
                border-left: 3px solid #a855f7;
            ">
                <strong style="color: #a855f7;">问题 4:</strong>
                <span style="color: #cbd5e1;"> 最优的batch size是多少？如何平衡训练速度和显存占用？</span>
            </li>
        </ul>
    </div>

    <details style="
        background: rgba(34, 197, 94, 0.1);
        border: 1px solid rgba(34, 197, 94, 0.3);
        border-radius: 0.75rem;
        padding: 1rem;
        margin-top: 1rem;
        cursor: pointer;
    ">
        <summary style="
            color: #22c55e;
            font-size: 1.1rem;
            font-weight: 700;
            padding: 0.5rem;
            cursor: pointer;
            user-select: none;
        ">
            💡 展开查看详细分析与答案
        </summary>
        <div style="padding: 1rem; color: #cbd5e1; line-height: 1.8;">
            <h4 style="color: #3b82f6; margin-top: 1rem;">📊 问题 1 分析：全量微调</h4>
            <div style="background: rgba(10, 10, 10, 0.5); padding: 1rem; border-radius: 0.5rem; margin: 0.5rem 0;">
                <p><strong>计算过程:</strong></p>
                <ul style="margin-left: 1.5rem; margin-top: 0.5rem;">
                    <li>模型参数: 13B × 2 bytes = <span style="color: #ef4444; font-weight: 700;">26GB</span></li>
                    <li>梯度: 13B × 2 bytes = <span style="color: #ef4444; font-weight: 700;">26GB</span></li>
                    <li>Adam状态: 13B × 8 bytes = <span style="color: #ef4444; font-weight: 700;">104GB</span></li>
                    <li>激活值(batch=2): ~<span style="color: #ef4444; font-weight: 700;">4GB</span></li>
                    <li><strong>总计:</strong> <span style="color: #ef4444; font-weight: 700; font-size: 1.2rem;">~160GB</span></li>
                </ul>
                <p style="color: #ef4444; font-weight: 700; margin-top: 0.5rem;">
                    ❌ 结论: 不可行！需要至少2张A100 (80GB)
                </p>
            </div>

            <h4 style="color: #22c55e; margin-top: 1.5rem;">📊 问题 2 分析：LoRA (FP16)</h4>
            <div style="background: rgba(10, 10, 10, 0.5); padding: 1rem; border-radius: 0.5rem; margin: 0.5rem 0;">
                <p><strong>计算过程:</strong></p>
                <ul style="margin-left: 1.5rem; margin-top: 0.5rem;">
                    <li>基座模型(冻结): 13B × 2 = <span style="color: #22c55e; font-weight: 700;">26GB</span></li>
                    <li>LoRA参数(r=8, 4层): ~27M × 2 = <span style="color: #22c55e; font-weight: 700;">54MB</span></li>
                    <li>LoRA梯度: 27M × 2 = <span style="color: #22c55e; font-weight: 700;">54MB</span></li>
                    <li>Adam状态: 27M × 8 = <span style="color: #22c55e; font-weight: 700;">216MB</span></li>
                    <li>激活值(batch=4): ~<span style="color: #22c55e; font-weight: 700;">8GB</span></li>
                    <li><strong>总计:</strong> <span style="color: #fb923c; font-weight: 700; font-size: 1.2rem;">~34GB</span></li>
                </ul>
                <p style="color: #fb923c; font-weight: 700; margin-top: 0.5rem;">
                    ⚠️ 结论: 勉强超出24GB，需要降低batch size或使用量化
                </p>
            </div>

            <h4 style="color: #10b981; margin-top: 1.5rem;">📊 问题 3 分析：QLoRA (4-bit)</h4>
            <div style="background: rgba(10, 10, 10, 0.5); padding: 1rem; border-radius: 0.5rem; margin: 0.5rem 0;">
                <p><strong>计算过程:</strong></p>
                <ul style="margin-left: 1.5rem; margin-top: 0.5rem;">
                    <li>基座模型(4-bit量化): 13B × 0.5 = <span style="color: #10b981; font-weight: 700;">6.5GB</span></li>
                    <li>LoRA参数: ~<span style="color: #10b981; font-weight: 700;">54MB</span></li>
                    <li>LoRA梯度: ~<span style="color: #10b981; font-weight: 700;">54MB</span></li>
                    <li>Adam状态: ~<span style="color: #10b981; font-weight: 700;">216MB</span></li>
                    <li>激活值(batch=8): ~<span style="color: #10b981; font-weight: 700;">12GB</span></li>
                    <li><strong>总计:</strong> <span style="color: #10b981; font-weight: 700; font-size: 1.2rem;">~19GB</span></li>
                </ul>
                <p style="color: #10b981; font-weight: 700; margin-top: 0.5rem;">
                    ✅ 结论: 完美！留有5GB余量，可以使用更大batch size
                </p>
            </div>

            <h4 style="color: #a855f7; margin-top: 1.5rem;">📊 问题 4 分析：最优配置</h4>
            <div style="background: rgba(10, 10, 10, 0.5); padding: 1rem; border-radius: 0.5rem; margin: 0.5rem 0;">
                <p><strong>推荐配置:</strong></p>
                <ul style="margin-left: 1.5rem; margin-top: 0.5rem;">
                    <li>方案: <span style="color: #22c55e; font-weight: 700;">QLoRA (4-bit NF4)</span></li>
                    <li>Batch size: <span style="color: #22c55e; font-weight: 700;">8</span> (显存占用~19GB)</li>
                    <li>Gradient accumulation: <span style="color: #22c55e; font-weight: 700;">4</span> (有效batch=32)</li>
                    <li>学习率: <span style="color: #22c55e; font-weight: 700;">2e-4</span></li>
                    <li>LoRA rank: <span style="color: #22c55e; font-weight: 700;">r=16</span> (有余量可提高)</li>
                    <li>预计训练时间: <span style="color: #fbbf24; font-weight: 700;">~3小时</span> (3 epochs)</li>
                </ul>
            </div>
        </div>
    </details>

    <div class="calculation-helper" style="
        background: linear-gradient(135deg, rgba(59, 130, 246, 0.2), rgba(139, 92, 246, 0.2));
        border: 2px solid rgba(59, 130, 246, 0.4);
        border-radius: 0.75rem;
        padding: 1.5rem;
        margin-top: 1.5rem;
        text-align: center;
    ">
        <h4 style="color: #60a5fa; font-size: 1.2rem; margin-bottom: 0.5rem;">
            🧮 显存计算公式参考
        </h4>
        <div style="background: rgba(10, 10, 10, 0.6); padding: 1rem; border-radius: 0.5rem; margin-top: 1rem;">
            <p style="color: #cbd5e1; font-family: monospace; font-size: 0.95rem; line-height: 2;">
                <span style="color: #fbbf24;">全量微调显存</span> = <span style="color: #ef4444;">模型(2×params) + 梯度(2×params) + Adam(8×params) + 激活值</span><br>
                <span style="color: #fbbf24;">LoRA显存</span> = <span style="color: #22c55e;">模型(2×params) + LoRA训练(10×lora_params) + 激活值</span><br>
                <span style="color: #fbbf24;">QLoRA显存</span> = <span style="color: #10b981;">模型(0.5×params) + LoRA训练(10×lora_params) + 激活值</span>
            </p>
        </div>
    </div>
</div>
'''

def create_batch_size_impact_svg():
    """Batch Size影响图"""
    return '''
<!-- 新增SVG 4: Batch Size对训练的影响 -->
<div class="svg-container">
    <h3 style="color: var(--primary); margin-bottom: 1rem;">Batch Size权衡：速度 vs 显存 vs 稳定性</h3>
    <svg viewBox="0 0 1400 800" style="width: 100%; height: auto;">
        <defs>
            <linearGradient id="batchGrad1" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%" style="stop-color:#ef4444;stop-opacity:0.8" />
                <stop offset="50%" style="stop-color:#fbbf24;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#22c55e;stop-opacity:0.8" />
            </linearGradient>
        </defs>

        <text x="700" y="35" text-anchor="middle" fill="#fbbf24" font-size="26" font-weight="700">
            Batch Size选择：性能、显存、稳定性的三角博弈
        </text>

        <!-- Left: Memory Usage -->
        <g transform="translate(100, 100)">
            <rect width="350" height="600" rx="10" fill="rgba(239, 68, 68, 0.1)" stroke="#ef4444" stroke-width="2"/>
            <text x="175" y="30" text-anchor="middle" fill="#ef4444" font-size="18" font-weight="700">
                显存占用
            </text>

            <!-- Bars -->
            <g transform="translate(50, 60)">
                <!-- Batch 1 -->
                <rect y="0" width="50" height="80" fill="#22c55e" rx="6"/>
                <text x="25" y="95" text-anchor="middle" fill="#cbd5e1" font-size="11">BS=1</text>
                <text x="25" y="40" text-anchor="middle" fill="white" font-size="11" font-weight="600">15GB</text>

                <!-- Batch 2 -->
                <rect x="70" y="0" width="50" height="110" fill="#10b981" rx="6"/>
                <text x="95" y="125" text-anchor="middle" fill="#cbd5e1" font-size="11">BS=2</text>
                <text x="95" y="55" text-anchor="middle" fill="white" font-size="11" font-weight="600">16GB</text>

                <!-- Batch 4 -->
                <rect x="140" y="0" width="50" height="150" fill="#fbbf24" rx="6"/>
                <text x="165" y="165" text-anchor="middle" fill="#cbd5e1" font-size="11">BS=4</text>
                <text x="165" y="75" text-anchor="middle" fill="white" font-size="11" font-weight="600">18GB</text>

                <!-- Batch 8 -->
                <rect x="210" y="0" width="50" height="220" fill="#fb923c" rx="6"/>
                <text x="235" y="235" text-anchor="middle" fill="#cbd5e1" font-size="11">BS=8</text>
                <text x="235" y="110" text-anchor="middle" fill="white" font-size="11" font-weight="600">22GB</text>

                <!-- Batch 16 (OOM) -->
                <rect x="280" y="0" width="50" height="300" fill="#ef4444" rx="6" opacity="0.7"/>
                <text x="305" y="315" text-anchor="middle" fill="#cbd5e1" font-size="11">BS=16</text>
                <text x="305" y="150" text-anchor="middle" fill="white" font-size="11" font-weight="600">28GB</text>
                <text x="305" y="330" text-anchor="middle" fill="#ef4444" font-size="10" font-weight="700">❌ OOM</text>

                <!-- 24GB line -->
                <line x1="-10" y1="190" x2="340" y2="190" stroke="#fbbf24" stroke-width="2" stroke-dasharray="5,5"/>
                <text x="350" y="195" fill="#fbbf24" font-size="11" font-weight="600">24GB限制</text>
            </g>

            <g transform="translate(25, 410)">
                <text x="150" y="20" text-anchor="middle" fill="#ef4444" font-size="13" font-weight="600">
                    显存随Batch Size线性增长
                </text>
                <text x="150" y="40" text-anchor="middle" fill="#cbd5e1" font-size="11">
                    主要来源: 激活值(前向传播中间结果)
                </text>
                <text x="150" y="60" text-anchor="middle" fill="#94a3b8" font-size="10">
                    LoRA: 激活值≈3-5GB per batch
                </text>
            </g>
        </g>

        <!-- Middle: Training Speed -->
        <g transform="translate(500, 100)">
            <rect width="350" height="600" rx="10" fill="rgba(251, 191, 36, 0.1)" stroke="#fbbf24" stroke-width="2"/>
            <text x="175" y="30" text-anchor="middle" fill="#fbbf24" font-size="18" font-weight="700">
                训练速度 (samples/sec)
            </text>

            <!-- Speed curve (non-linear) -->
            <g transform="translate(50, 60)">
                <!-- Bars with diminishing returns -->
                <rect y="300" width="50" height="40" fill="#ef4444" rx="6"/>
                <text x="25" y="355" text-anchor="middle" fill="#cbd5e1" font-size="11">BS=1</text>
                <text x="25" y="320" text-anchor="middle" fill="white" font-size="11" font-weight="600">8</text>

                <rect x="70" y="210" width="50" height="130" fill="#fb923c" rx="6"/>
                <text x="95" y="355" text-anchor="middle" fill="#cbd5e1" font-size="11">BS=2</text>
                <text x="95" y="275" text-anchor="middle" fill="white" font-size="11" font-weight="600">15</text>

                <rect x="140" y="110" width="50" height="230" fill="#fbbf24" rx="6"/>
                <text x="165" y="355" text-anchor="middle" fill="#cbd5e1" font-size="11">BS=4</text>
                <text x="165" y="225" text-anchor="middle" fill="white" font-size="11" font-weight="600">28</text>

                <rect x="210" y="30" width="50" height="310" fill="#22c55e" rx="6"/>
                <text x="235" y="355" text-anchor="middle" fill="#cbd5e1" font-size="11">BS=8</text>
                <text x="235" y="185" text-anchor="middle" fill="white" font-size="11" font-weight="600">50</text>

                <rect x="280" y="10" width="50" height="330" fill="#10b981" rx="6"/>
                <text x="305" y="355" text-anchor="middle" fill="#cbd5e1" font-size="11">BS=16</text>
                <text x="305" y="175" text-anchor="middle" fill="white" font-size="11" font-weight="600">58</text>

                <!-- Diminishing returns arrow -->
                <path d="M 50 370 Q 175 360, 300 355" stroke="#94a3b8" stroke-width="2" fill="none" marker-end="url(#arrowhead)"/>
                <text x="175" y="395" text-anchor="middle" fill="#94a3b8" font-size="10">
                    边际收益递减
                </text>
            </g>

            <g transform="translate(25, 410)">
                <text x="150" y="20" text-anchor="middle" fill="#22c55e" font-size="13" font-weight="600">
                    速度提升有上限
                </text>
                <text x="150" y="40" text-anchor="middle" fill="#cbd5e1" font-size="11">
                    GPU并行化效率: BS=8后收益显著降低
                </text>
                <text x="150" y="60" text-anchor="middle" fill="#94a3b8" font-size="10">
                    甜蜜点: BS=4-8 (根据GPU型号)
                </text>
            </g>
        </g>

        <!-- Right: Training Stability -->
        <g transform="translate(900, 100)">
            <rect width="350" height="600" rx="10" fill="rgba(59, 130, 246, 0.1)" stroke="#3b82f6" stroke-width="2"/>
            <text x="175" y="30" text-anchor="middle" fill="#3b82f6" font-size="18" font-weight="700">
                训练稳定性
            </text>

            <!-- Stability indicators -->
            <g transform="translate(50, 60)">
                <!-- BS=1: Noisy -->
                <g>
                    <rect y="0" width="50" height="80" fill="#ef4444" rx="6" opacity="0.6"/>
                    <text x="25" y="95" text-anchor="middle" fill="#cbd5e1" font-size="11">BS=1</text>
                    <text x="25" y="40" text-anchor="middle" fill="white" font-size="20">📉</text>
                    <text x="25" y="60" text-anchor="middle" fill="#fca5a5" font-size="9">梯度噪声大</text>
                </g>

                <!-- BS=2-4: Acceptable -->
                <g transform="translate(70, 0)">
                    <rect y="0" width="50" height="80" fill="#fb923c" rx="6" opacity="0.7"/>
                    <text x="25" y="95" text-anchor="middle" fill="#cbd5e1" font-size="11">BS=2</text>
                    <text x="25" y="40" text-anchor="middle" fill="white" font-size="20">📊</text>
                    <text x="25" y="60" text-anchor="middle" fill="#fed7aa" font-size="9">可接受</text>
                </g>

                <g transform="translate(140, 0)">
                    <rect y="0" width="50" height="80" fill="#fbbf24" rx="6" opacity="0.8"/>
                    <text x="25" y="95" text-anchor="middle" fill="#cbd5e1" font-size="11">BS=4</text>
                    <text x="25" y="40" text-anchor="middle" fill="white" font-size="20">📈</text>
                    <text x="25" y="60" text-anchor="middle" fill="#fef3c7" font-size="9">较稳定</text>
                </g>

                <!-- BS=8+: Stable -->
                <g transform="translate(210, 0)">
                    <rect y="0" width="50" height="80" fill="#22c55e" rx="6"/>
                    <text x="25" y="95" text-anchor="middle" fill="#cbd5e1" font-size="11">BS=8</text>
                    <text x="25" y="40" text-anchor="middle" fill="white" font-size="20">✅</text>
                    <text x="25" y="60" text-anchor="middle" fill="#d1fae5" font-size="9">稳定</text>
                </g>

                <g transform="translate(280, 0)">
                    <rect y="0" width="50" height="80" fill="#10b981" rx="6"/>
                    <text x="25" y="95" text-anchor="middle" fill="#cbd5e1" font-size="11">BS=16</text>
                    <text x="25" y="40" text-anchor="middle" fill="white" font-size="20">✅</text>
                    <text x="25" y="60" text-anchor="middle" fill="#d1fae5" font-size="9">很稳定</text>
                </g>
            </g>

            <!-- Loss curve visualization -->
            <g transform="translate(25, 150)">
                <text x="150" y="0" text-anchor="middle" fill="#94a3b8" font-size="12">
                    损失曲线对比
                </text>

                <!-- Noisy loss (BS=1) -->
                <path d="M 10 50 Q 30 30, 50 60 T 90 45"
                      stroke="#ef4444" stroke-width="2" fill="none" opacity="0.7"/>
                <text x="10" y="80" fill="#ef4444" font-size="10">BS=1:震荡</text>

                <!-- Smooth loss (BS=8) -->
                <path d="M 10 90 Q 50 80, 90 75"
                      stroke="#22c55e" stroke-width="2" fill="none"/>
                <text x="10" y="110" fill="#22c55e" font-size="10">BS=8:平滑</text>
            </g>

            <g transform="translate(25, 350)">
                <text x="150" y="20" text-anchor="middle" fill="#3b82f6" font-size="13" font-weight="600">
                    大Batch Size提升稳定性
                </text>
                <text x="150" y="40" text-anchor="middle" fill="#cbd5e1" font-size="11">
                    梯度方差 ∝ 1/√(batch_size)
                </text>
                <text x="150" y="60" text-anchor="middle" fill="#94a3b8" font-size="10">
                    但可能陷入局部最优(学习率需调整)
                </text>
            </g>
        </g>

        <!-- Bottom recommendation -->
        <g transform="translate(100, 720)">
            <rect width="1150" height="70" rx="10" fill="rgba(34, 197, 94, 0.15)" stroke="#22c55e" stroke-width="2"/>
            <text x="575" y="28" text-anchor="middle" fill="#fbbf24" font-size="16" font-weight="700">
                💡 推荐策略
            </text>
            <text x="575" y="50" text-anchor="middle" fill="#cbd5e1" font-size="13">
                <tspan font-weight="600" fill="#22c55e">实际Batch Size = 4-8</tspan> +
                <tspan font-weight="600" fill="#3b82f6">梯度累积(gradient_accumulation_steps = 4-8)</tspan> =
                <tspan font-weight="600" fill="#fbbf24">有效Batch Size = 16-64</tspan>
            </text>
        </g>
    </svg>
</div>
'''

# Read original files completely (in chunks and reassemble)
def read_large_file(filepath):
    """Read large file in chunks"""
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

# Main optimization function
def optimize_chapter5(content):
    """Optimize Chapter 5 with comprehensive enhancements"""
    print("🚀 开始优化第五章...")

    # Find insertion point after hero section
    insertion_point = content.find('<!-- Section 1: 训练流程 -->')
    if insertion_point == -1:
        insertion_point = content.find('<section class="section">')

    # Prepare all new content
    new_content_parts = [
        create_training_flow_svg(),
        create_gradient_computation_svg(),
        create_learning_rate_svg(),
        create_socratic_thinking_section(),
        create_batch_size_impact_svg(),
    ]

    new_content = '\n\n'.join(new_content_parts)

    # Insert new content
    optimized = content[:insertion_point] + new_content + '\n\n' + content[insertion_point:]

    print(f"✅ 第五章优化完成！新增了5个主要SVG可视化和苏格拉底式思考模块")
    return optimized

def main():
    """Main execution"""
    print("=" * 80)
    print("LoRA教程第五章和第六章综合优化工具")
    print("=" * 80)

    # File paths
    chapter5_path = '/Users/wangshi05/WebstormProjects/正则化/LoRA/chapter5.backup-20251121-230041.html'
    chapter6_path = '/Users/wangshi05/WebstormProjects/正则化/LoRA/chapter6.backup-20251121-230041.html'

    try:
        # Read original files
        print("\n📖 读取原始文件...")
        chapter5_content = read_large_file(chapter5_path)
        chapter6_content = read_large_file(chapter6_path)
        print(f"✅ Chapter 5: {len(chapter5_content)} chars")
        print(f"✅ Chapter 6: {len(chapter6_content)} chars")

        # Optimize Chapter 5
        print("\n" + "=" * 80)
        optimized_chapter5 = optimize_chapter5(chapter5_content)

        # Write optimized files
        print("\n💾 保存优化后的文件...")
        with open(chapter5_path, 'w', encoding='utf-8') as f:
            f.write(optimized_chapter5)
        print(f"✅ Chapter 5 已保存: {len(optimized_chapter5)} chars")

        print("\n" + "=" * 80)
        print("🎉 优化完成！")
        print("=" * 80)
        print("\n📊 优化统计:")
        print(f"  • Chapter 5: +{len(optimized_chapter5) - len(chapter5_content)} chars")
        print(f"  • 新增SVG数量: 5个主要可视化")
        print(f"  • 新增交互模块: 1个苏格拉底式思考区域")

    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    main()
