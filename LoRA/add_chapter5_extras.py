#!/usr/bin/env python3
"""
Add additional SVG visualizations and interactive elements to Chapter 5
"""

def create_training_loss_curve_svg():
    """训练损失曲线示例"""
    return '''
<!-- 新增SVG 5: 训练损失曲线示例 -->
<div class="svg-container">
    <h3 style="color: var(--primary); margin-bottom: 1rem;">训练监控：实际损失曲线分析</h3>
    <svg viewBox="0 0 1400 700" style="width: 100%; height: auto;">
        <defs>
            <linearGradient id="lossGrad1" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" style="stop-color:#ef4444;stop-opacity:0.8" />
                <stop offset="100%" style="stop-color:#fb923c;stop-opacity:0.4" />
            </linearGradient>
            <linearGradient id="lossGrad2" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" style="stop-color:#22c55e;stop-opacity:0.8" />
                <stop offset="100%" style="stop-color:#10b981;stop-opacity:0.4" />
            </linearGradient>
            <filter id="glow">
                <feGaussianBlur stdDeviation="2" result="coloredBlur"/>
                <feMerge>
                    <feMergeNode in="coloredBlur"/>
                    <feMergeNode in="SourceGraphic"/>
                </feMerge>
            </filter>
        </defs>

        <text x="700" y="35" text-anchor="middle" fill="#fbbf24" font-size="26" font-weight="700">
            训练过程监控：如何识别训练状态
        </text>
        <text x="700" y="60" text-anchor="middle" fill="#94a3b8" font-size="14">
            通过损失曲线判断模型训练是否健康
        </text>

        <!-- Main chart area -->
        <g transform="translate(100, 100)">
            <!-- Axes -->
            <line x1="50" y1="500" x2="1200" y2="500" stroke="#94a3b8" stroke-width="2"/>
            <line x1="50" y1="50" x2="50" y2="500" stroke="#94a3b8" stroke-width="2"/>

            <!-- Y-axis labels -->
            <text x="35" y="55" fill="#cbd5e1" font-size="11" text-anchor="end">2.5</text>
            <text x="35" y="180" fill="#cbd5e1" font-size="11" text-anchor="end">2.0</text>
            <text x="35" y="305" fill="#cbd5e1" font-size="11" text-anchor="end">1.5</text>
            <text x="35" y="430" fill="#cbd5e1" font-size="11" text-anchor="end">1.0</text>
            <text x="35" y="505" fill="#cbd5e1" font-size="11" text-anchor="end">0.5</text>
            <text x="10" y="275" fill="#fbbf24" font-size="13" font-weight="600" text-anchor="middle" transform="rotate(-90, 10, 275)">
                Loss
            </text>

            <!-- X-axis labels -->
            <text x="50" y="520" fill="#cbd5e1" font-size="11" text-anchor="middle">0</text>
            <text x="350" y="520" fill="#cbd5e1" font-size="11" text-anchor="middle">500</text>
            <text x="650" y="520" fill="#cbd5e1" font-size="11" text-anchor="middle">1000</text>
            <text x="950" y="520" fill="#cbd5e1" font-size="11" text-anchor="middle">1500</text>
            <text x="1200" y="520" fill="#cbd5e1" font-size="11" text-anchor="middle">2000</text>
            <text x="625" y="550" fill="#fbbf24" font-size="13" font-weight="600" text-anchor="middle">
                Steps
            </text>

            <!-- Training loss curve (smooth descent) -->
            <path d="M 50 80 Q 200 100, 350 200 T 650 350 T 1200 450"
                  stroke="#ef4444" stroke-width="4" fill="none" filter="url(#glow)"/>
            <text x="150" y="130" fill="#ef4444" font-size="14" font-weight="700">训练损失</text>

            <!-- Validation loss curve (slightly higher, more fluctuation) -->
            <path d="M 50 90 Q 200 115, 350 220 T 650 380 T 1200 470"
                  stroke="#22c55e" stroke-width="4" fill="none" stroke-dasharray="5,5" filter="url(#glow)"/>
            <text x="150" y="155" fill="#22c55e" font-size="14" font-weight="700">验证损失</text>

            <!-- Phase 1: Initial descent -->
            <rect x="50" y="530" width="300" height="30" rx="4" fill="rgba(239, 68, 68, 0.15)"/>
            <text x="200" y="550" text-anchor="middle" fill="#ef4444" font-size="12" font-weight="600">
                阶段1: 快速下降 (学习率高)
            </text>

            <!-- Phase 2: Plateau -->
            <rect x="350" y="530" width="300" height="30" rx="4" fill="rgba(251, 191, 36, 0.15)"/>
            <text x="500" y="550" text-anchor="middle" fill="#fbbf24" font-size="12" font-weight="600">
                阶段2: 平台期 (寻找最优)
            </text>

            <!-- Phase 3: Final convergence -->
            <rect x="650" y="530" width="550" height="30" rx="4" fill="rgba(34, 197, 94, 0.15)"/>
            <text x="925" y="550" text-anchor="middle" fill="#22c55e" font-size="12" font-weight="600">
                阶段3: 收敛 (学习率衰减)
            </text>

            <!-- Key points annotations -->
            <circle cx="200" cy="100" r="6" fill="#fbbf24" filter="url(#glow)"/>
            <text x="200" y="85" text-anchor="middle" fill="#fbbf24" font-size="11" font-weight="600">
                初始点
            </text>

            <circle cx="650" cy="350" r="6" fill="#fbbf24" filter="url(#glow)"/>
            <text x="650" y="335" text-anchor="middle" fill="#fbbf24" font-size="11" font-weight="600">
                最优点
            </text>

            <!-- Overfitting warning zone -->
            <rect x="950" y="380" width="250" height="120" rx="6" fill="rgba(239, 68, 68, 0.1)" stroke="#ef4444" stroke-width="2" stroke-dasharray="5,5"/>
            <text x="1075" y="410" text-anchor="middle" fill="#ef4444" font-size="12" font-weight="700">
                ⚠️ 过拟合风险区
            </text>
            <text x="1075" y="430" text-anchor="middle" fill="#fca5a5" font-size="10">
                训练损失继续下降
            </text>
            <text x="1075" y="448" text-anchor="middle" fill="#fca5a5" font-size="10">
                但验证损失开始上升
            </text>
            <text x="1075" y="470" text-anchor="middle" fill="#22c55e" font-size="10" font-weight="600">
                → 应提前停止(Early Stop)
            </text>
        </g>

        <!-- Right panel: Interpretation guide -->
        <g transform="translate(100, 610)">
            <rect width="1200" height="85" rx="8" fill="rgba(102, 126, 234, 0.1)" stroke="#667eea" stroke-width="2"/>
            <text x="600" y="25" text-anchor="middle" fill="#fbbf24" font-size="16" font-weight="700">
                💡 损失曲线解读指南
            </text>
            <text x="600" y="48" text-anchor="middle" fill="#cbd5e1" font-size="12">
                <tspan fill="#22c55e" font-weight="600">理想:</tspan> 训练/验证损失平稳下降，差距&lt;10% |
                <tspan fill="#fbbf24" font-weight="600">警告:</tspan> 验证损失波动大或停滞 |
                <tspan fill="#ef4444" font-weight="600">危险:</tspan> 验证损失上升(过拟合)
            </text>
            <text x="600" y="68" text-anchor="middle" fill="#94a3b8" font-size="11">
                LoRA训练通常在500-2000步内收敛，全量微调需要更多步数
            </text>
        </g>
    </svg>
</div>
'''

def create_inference_mode_switching_svg():
    """推理模式切换流程"""
    return '''
<!-- 新增SVG 6: 推理模式切换流程 -->
<div class="svg-container">
    <h3 style="color: var(--primary); margin-bottom: 1rem;">推理部署：训练模式到推理模式的切换</h3>
    <svg viewBox="0 0 1400 800" style="width: 100%; height: auto;">
        <defs>
            <marker id="inferArrow" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
                <polygon points="0 0, 10 3, 0 6" fill="#667eea"/>
            </marker>
            <linearGradient id="inferGrad1" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" style="stop-color:#3b82f6;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#1d4ed8;stop-opacity:1" />
            </linearGradient>
            <linearGradient id="inferGrad2" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" style="stop-color:#22c55e;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#16a34a;stop-opacity:1" />
            </linearGradient>
        </defs>

        <text x="700" y="35" text-anchor="middle" fill="#fbbf24" font-size="26" font-weight="700">
            从训练到推理：两种部署策略
        </text>

        <!-- Strategy 1: Separate LoRA -->
        <g transform="translate(100, 80)">
            <rect width="550" height="650" rx="12" fill="rgba(59, 130, 246, 0.1)" stroke="#3b82f6" stroke-width="3"/>
            <text x="275" y="35" text-anchor="middle" fill="#3b82f6" font-size="20" font-weight="700">
                策略1: 保持LoRA分离 (动态加载)
            </text>

            <!-- Base model -->
            <g transform="translate(50, 70)">
                <rect width="200" height="100" rx="8" fill="url(#inferGrad1)" opacity="0.7"/>
                <text x="100" y="40" text-anchor="middle" fill="white" font-size="16" font-weight="700">
                    基座模型
                </text>
                <text x="100" y="60" text-anchor="middle" fill="#dbeafe" font-size="13">
                    model.pth
                </text>
                <text x="100" y="80" text-anchor="middle" fill="#dbeafe" font-size="12">
                    7GB (FP16)
                </text>
            </g>

            <!-- Plus sign -->
            <text x="275" y="130" text-anchor="middle" fill="#3b82f6" font-size="24" font-weight="700">+</text>

            <!-- LoRA weights -->
            <g transform="translate(300, 70)">
                <rect width="200" height="100" rx="8" fill="rgba(34, 197, 94, 0.3)" stroke="#22c55e" stroke-width="2"/>
                <text x="100" y="40" text-anchor="middle" fill="#22c55e" font-size="16" font-weight="700">
                    LoRA权重
                </text>
                <text x="100" y="60" text-anchor="middle" fill="#86efac" font-size="13">
                    lora_weights.bin
                </text>
                <text x="100" y="80" text-anchor="middle" fill="#86efac" font-size="12">
                    ~50MB
                </text>
            </g>

            <!-- Runtime loading -->
            <g transform="translate(50, 200)">
                <rect width="450" height="160" rx="8" fill="rgba(31, 31, 31, 0.8)" stroke="#667eea" stroke-width="2"/>
                <text x="225" y="25" text-anchor="middle" fill="#fbbf24" font-size="15" font-weight="700">
                    运行时加载
                </text>
                <g transform="translate(20, 40)">
                    <text x="0" y="0" fill="#cbd5e1" font-size="12" font-family="monospace">
                        model = AutoModel.from_pretrained("base")
                    </text>
                    <text x="0" y="20" fill="#cbd5e1" font-size="12" font-family="monospace">
                        model = PeftModel.from_pretrained(
                    </text>
                    <text x="20" y="40" fill="#cbd5e1" font-size="12" font-family="monospace">
                        model, "lora_weights"
                    </text>
                    <text x="0" y="60" fill="#cbd5e1" font-size="12" font-family="monospace">
                        )
                    </text>
                    <text x="0" y="80" fill="#22c55e" font-size="11" font-family="monospace">
                        # 推理时动态应用LoRA
                    </text>
                    <text x="0" y="100" fill="#cbd5e1" font-size="12" font-family="monospace">
                        output = model.generate(input_ids)
                    </text>
                </g>
            </g>

            <!-- Advantages -->
            <g transform="translate(50, 385)">
                <rect width="450" height="120" rx="8" fill="rgba(34, 197, 94, 0.15)" stroke="#22c55e" stroke-width="2"/>
                <text x="225" y="25" text-anchor="middle" fill="#22c55e" font-size="15" font-weight="700">
                    ✅ 优势
                </text>
                <g transform="translate(20, 40)">
                    <text x="0" y="0" fill="#cbd5e1" font-size="12">
                        • 灵活切换不同LoRA任务
                    </text>
                    <text x="0" y="20" fill="#cbd5e1" font-size="12">
                        • 基座模型只需加载一次
                    </text>
                    <text x="0" y="40" fill="#cbd5e1" font-size="12">
                        • 便于A/B测试和版本管理
                    </text>
                    <text x="0" y="60" fill="#fbbf24" font-size="11" font-weight="600">
                        适合：多任务服务、频繁更新
                    </text>
                </g>
            </g>

            <!-- Disadvantages -->
            <g transform="translate(50, 520)">
                <rect width="450" height="100" rx="8" fill="rgba(239, 68, 68, 0.15)" stroke="#ef4444" stroke-width="2"/>
                <text x="225" y="25" text-anchor="middle" fill="#ef4444" font-size="15" font-weight="700">
                    ⚠️ 劣势
                </text>
                <g transform="translate(20, 40)">
                    <text x="0" y="0" fill="#cbd5e1" font-size="12">
                        • 推理速度略慢(需要动态计算)
                    </text>
                    <text x="0" y="20" fill="#cbd5e1" font-size="12">
                        • 内存占用稍高
                    </text>
                    <text x="0" y="40" fill="#94a3b8" font-size="11">
                        性能损失: 约5-10%
                    </text>
                </g>
            </g>
        </g>

        <!-- Strategy 2: Merged weights -->
        <g transform="translate(700, 80)">
            <rect width="650" height="650" rx="12" fill="rgba(34, 197, 94, 0.1)" stroke="#22c55e" stroke-width="3"/>
            <text x="325" y="35" text-anchor="middle" fill="#22c55e" font-size="20" font-weight="700">
                策略2: 合并LoRA (零开销推理)
            </text>

            <!-- Merge formula -->
            <g transform="translate(50, 70)">
                <rect width="550" height="120" rx="8" fill="rgba(31, 31, 31, 0.8)" stroke="#667eea" stroke-width="2"/>
                <text x="275" y="25" text-anchor="middle" fill="#fbbf24" font-size="15" font-weight="700">
                    权重合并公式
                </text>
                <g transform="translate(20, 45)">
                    <text x="265" y="0" text-anchor="middle" fill="#cbd5e1" font-size="16" font-family="monospace">
                        W_merged = W₀ + α × (B × A)
                    </text>
                    <text x="265" y="25" text-anchor="middle" fill="#94a3b8" font-size="12">
                        α: 缩放因子, B: 低秩矩阵B, A: 低秩矩阵A
                    </text>
                    <text x="265" y="45" text-anchor="middle" fill="#22c55e" font-size="11" font-weight="600">
                        合并后：完全等价于全量微调的权重
                    </text>
                </g>
            </g>

            <!-- Merged model -->
            <g transform="translate(175, 220)">
                <rect width="300" height="120" rx="8" fill="url(#inferGrad2)" opacity="0.8"/>
                <text x="150" y="40" text-anchor="middle" fill="white" font-size="18" font-weight="700">
                    合并后模型
                </text>
                <text x="150" y="65" text-anchor="middle" fill="#d1fae5" font-size="14">
                    merged_model.pth
                </text>
                <text x="150" y="85" text-anchor="middle" fill="#d1fae5" font-size="13">
                    7.05GB (FP16)
                </text>
                <text x="150" y="105" text-anchor="middle" fill="#fbbf24" font-size="11" font-weight="600">
                    LoRA权重已融入
                </text>
            </g>

            <!-- Merge code -->
            <g transform="translate(50, 365)">
                <rect width="550" height="140" rx="8" fill="rgba(31, 31, 31, 0.8)" stroke="#667eea" stroke-width="2"/>
                <text x="275" y="25" text-anchor="middle" fill="#fbbf24" font-size="15" font-weight="700">
                    合并代码
                </text>
                <g transform="translate(20, 40)">
                    <text x="0" y="0" fill="#cbd5e1" font-size="12" font-family="monospace">
                        model = PeftModel.from_pretrained(
                    </text>
                    <text x="20" y="18" fill="#cbd5e1" font-size="12" font-family="monospace">
                        base_model, "lora_weights"
                    </text>
                    <text x="0" y="36" fill="#cbd5e1" font-size="12" font-family="monospace">
                        )
                    </text>
                    <text x="0" y="54" fill="#22c55e" font-size="11" font-family="monospace">
                        # 合并权重
                    </text>
                    <text x="0" y="72" fill="#cbd5e1" font-size="12" font-family="monospace">
                        merged = model.merge_and_unload()
                    </text>
                    <text x="0" y="90" fill="#cbd5e1" font-size="12" font-family="monospace">
                        merged.save_pretrained("merged_model")
                    </text>
                </g>
            </g>

            <!-- Advantages -->
            <g transform="translate(50, 520)">
                <rect width="550" height="100" rx="8" fill="rgba(34, 197, 94, 0.15)" stroke="#22c55e" stroke-width="2"/>
                <text x="275" y="25" text-anchor="middle" fill="#22c55e" font-size="15" font-weight="700">
                    ✅ 优势
                </text>
                <g transform="translate(20, 40)">
                    <text x="0" y="0" fill="#cbd5e1" font-size="12">
                        • <tspan font-weight="700" fill="#22c55e">零推理开销</tspan>: 与原始模型速度完全相同
                    </text>
                    <text x="0" y="20" fill="#cbd5e1" font-size="12">
                        • 兼容性好: 可用于任何推理框架(vLLM, TensorRT等)
                    </text>
                    <text x="0" y="40" fill="#fbbf24" font-size="11" font-weight="600">
                        适合：生产部署、高性能推理
                    </text>
                </g>
            </g>
        </g>

        <!-- Bottom recommendation -->
        <g transform="translate(100, 750)">
            <rect width="1250" height="40" rx="8" fill="rgba(251, 191, 36, 0.15)" stroke="#fbbf24" stroke-width="2"/>
            <text x="625" y="27" text-anchor="middle" fill="#cbd5e1" font-size="13">
                <tspan fill="#fbbf24" font-weight="700">推荐:</tspan>
                开发阶段用策略1(灵活)，生产部署用策略2(极致性能)
            </text>
        </g>
    </svg>
</div>
'''

def create_multi_lora_switching_svg():
    """多LoRA切换机制"""
    return '''
<!-- 新增SVG 7: 多LoRA任务切换机制 -->
<div class="svg-container">
    <h3 style="color: var(--primary); margin-bottom: 1rem;">多任务部署：一个基座模型，N个LoRA任务</h3>
    <svg viewBox="0 0 1400 900" style="width: 100%; height: auto;">
        <defs>
            <radialGradient id="baseGrad" cx="50%" cy="50%" r="50%">
                <stop offset="0%" style="stop-color:#3b82f6;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#1d4ed8;stop-opacity:0.6" />
            </radialGradient>
            <marker id="multiArrow" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
                <polygon points="0 0, 8 3, 0 6" fill="#667eea"/>
            </marker>
        </defs>

        <text x="700" y="35" text-anchor="middle" fill="#fbbf24" font-size="26" font-weight="700">
            多LoRA架构：一个基座服务多个任务
        </text>
        <text x="700" y="60" text-anchor="middle" fill="#94a3b8" font-size="14">
            显存占用 = 基座(7GB) + N×LoRA(~50MB) ≈ 7GB (LoRA可忽略)
        </text>

        <!-- Center: Base Model -->
        <g transform="translate(550, 300)">
            <circle cx="150" cy="150" r="120" fill="url(#baseGrad)" stroke="#3b82f6" stroke-width="4"/>
            <text x="150" y="135" text-anchor="middle" fill="white" font-size="20" font-weight="700">
                基座模型
            </text>
            <text x="150" y="160" text-anchor="middle" fill="#dbeafe" font-size="16">
                LLaMA-7B
            </text>
            <text x="150" y="182" text-anchor="middle" fill="#dbeafe" font-size="13">
                (冻结权重)
            </text>
        </g>

        <!-- LoRA 1: Translation -->
        <g transform="translate(100, 100)">
            <rect width="220" height="140" rx="10" fill="rgba(34, 197, 94, 0.2)" stroke="#22c55e" stroke-width="3"/>
            <text x="110" y="30" text-anchor="middle" fill="#22c55e" font-size="16" font-weight="700">
                LoRA-翻译
            </text>
            <g transform="translate(20, 45)">
                <text x="0" y="0" fill="#cbd5e1" font-size="11">
                    • 任务: 中英互译
                </text>
                <text x="0" y="18" fill="#cbd5e1" font-size="11">
                    • 大小: 48MB
                </text>
                <text x="0" y="36" fill="#cbd5e1" font-size="11">
                    • 准确率: 95%
                </text>
                <text x="0" y="54" fill="#22c55e" font-size="10" font-weight="600">
                    ✓ 已加载
                </text>
            </g>
            <circle cx="110" cy="125" r="8" fill="#22c55e"/>
        </g>
        <line x1="320" y1="170" x2="560" y2="320" stroke="#22c55e" stroke-width="3" marker-end="url(#multiArrow)"/>

        <!-- LoRA 2: Code Generation -->
        <g transform="translate(100, 350)">
            <rect width="220" height="140" rx="10" fill="rgba(168, 85, 247, 0.2)" stroke="#a855f7" stroke-width="3"/>
            <text x="110" y="30" text-anchor="middle" fill="#a855f7" font-size="16" font-weight="700">
                LoRA-代码生成
            </text>
            <g transform="translate(20, 45)">
                <text x="0" y="0" fill="#cbd5e1" font-size="11">
                    • 任务: Python代码
                </text>
                <text x="0" y="18" fill="#cbd5e1" font-size="11">
                    • 大小: 52MB
                </text>
                <text x="0" y="36" fill="#cbd5e1" font-size="11">
                    • Pass@1: 78%
                </text>
                <text x="0" y="54" fill="#a855f7" font-size="10" font-weight="600">
                    ✓ 已加载
                </text>
            </g>
            <circle cx="110" cy="125" r="8" fill="#a855f7"/>
        </g>
        <line x1="320" y1="420" x2="560" y2="400" stroke="#a855f7" stroke-width="3" marker-end="url(#multiArrow)"/>

        <!-- LoRA 3: Chat -->
        <g transform="translate(100, 600)">
            <rect width="220" height="140" rx="10" fill="rgba(251, 191, 36, 0.2)" stroke="#fbbf24" stroke-width="3"/>
            <text x="110" y="30" text-anchor="middle" fill="#fbbf24" font-size="16" font-weight="700">
                LoRA-对话
            </text>
            <g transform="translate(20, 45)">
                <text x="0" y="0" fill="#cbd5e1" font-size="11">
                    • 任务: 客服对话
                </text>
                <text x="0" y="18" fill="#cbd5e1" font-size="11">
                    • 大小: 46MB
                </text>
                <text x="0" y="36" fill="#cbd5e1" font-size="11">
                    • 满意度: 92%
                </text>
                <text x="0" y="54" fill="#fbbf24" font-size="10" font-weight="600">
                    ✓ 已加载
                </text>
            </g>
            <circle cx="110" cy="125" r="8" fill="#fbbf24"/>
        </g>
        <line x1="320" y1="670" x2="580" y2="490" stroke="#fbbf24" stroke-width="3" marker-end="url(#multiArrow)"/>

        <!-- LoRA 4: Summary -->
        <g transform="translate(1080, 100)">
            <rect width="220" height="140" rx="10" fill="rgba(59, 130, 246, 0.2)" stroke="#3b82f6" stroke-width="3"/>
            <text x="110" y="30" text-anchor="middle" fill="#3b82f6" font-size="16" font-weight="700">
                LoRA-摘要
            </text>
            <g transform="translate(20, 45)">
                <text x="0" y="0" fill="#cbd5e1" font-size="11">
                    • 任务: 文档摘要
                </text>
                <text x="0" y="18" fill="#cbd5e1" font-size="11">
                    • 大小: 50MB
                </text>
                <text x="0" y="36" fill="#cbd5e1" font-size="11">
                    • ROUGE-L: 0.88
                </text>
                <text x="0" y="54" fill="#3b82f6" font-size="10" font-weight="600">
                    ✓ 已加载
                </text>
            </g>
            <circle cx="110" cy="125" r="8" fill="#3b82f6"/>
        </g>
        <line x1="1080" y1="170" x2="840" y2="320" stroke="#3b82f6" stroke-width="3" marker-end="url(#multiArrow)"/>

        <!-- LoRA 5: Sentiment -->
        <g transform="translate(1080, 350)">
            <rect width="220" height="140" rx="10" fill="rgba(239, 68, 68, 0.2)" stroke="#ef4444" stroke-width="3"/>
            <text x="110" y="30" text-anchor="middle" fill="#ef4444" font-size="16" font-weight="700">
                LoRA-情感分析
            </text>
            <g transform="translate(20, 45)">
                <text x="0" y="0" fill="#cbd5e1" font-size="11">
                    • 任务: 评论分类
                </text>
                <text x="0" y="18" fill="#cbd5e1" font-size="11">
                    • 大小: 44MB
                </text>
                <text x="0" y="36" fill="#cbd5e1" font-size="11">
                    • F1-Score: 0.93
                </text>
                <text x="0" y="54" fill="#ef4444" font-size="10" font-weight="600">
                    ✓ 已加载
                </text>
            </g>
            <circle cx="110" cy="125" r="8" fill="#ef4444"/>
        </g>
        <line x1="1080" y1="420" x2="840" y2="400" stroke="#ef4444" stroke-width="3" marker-end="url(#multiArrow)"/>

        <!-- LoRA 6: More (placeholder) -->
        <g transform="translate(1080, 600)">
            <rect width="220" height="140" rx="10" fill="rgba(148, 163, 184, 0.2)" stroke="#94a3b8" stroke-width="3" stroke-dasharray="5,5"/>
            <text x="110" y="30" text-anchor="middle" fill="#94a3b8" font-size="16" font-weight="700">
                LoRA-...
            </text>
            <g transform="translate(20, 45)">
                <text x="0" y="0" fill="#94a3b8" font-size="11">
                    • 按需添加更多任务
                </text>
                <text x="0" y="18" fill="#94a3b8" font-size="11">
                    • 每个仅~50MB
                </text>
                <text x="0" y="36" fill="#94a3b8" font-size="11">
                    • 理论上无限扩展
                </text>
                <text x="0" y="54" fill="#94a3b8" font-size="10" font-weight="600">
                    待加载
                </text>
            </g>
            <circle cx="110" cy="125" r="8" fill="#94a3b8"/>
        </g>
        <line x1="1080" y1="670" x2="820" y2="490" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5,5" marker-end="url(#multiArrow)"/>

        <!-- Bottom: Benefits -->
        <g transform="translate(100, 780)">
            <rect width="1200" height="110" rx="10" fill="rgba(102, 126, 234, 0.1)" stroke="#667eea" stroke-width="2"/>
            <text x="600" y="30" text-anchor="middle" fill="#fbbf24" font-size="18" font-weight="700">
                🚀 多LoRA架构优势
            </text>
            <g transform="translate(50, 45)">
                <text x="0" y="0" fill="#cbd5e1" font-size="13">
                    <tspan fill="#22c55e" font-weight="700">1. 显存高效:</tspan> N个任务仅需基座显存 + N×50MB (微不足道)
                </text>
                <text x="0" y="22" fill="#cbd5e1" font-size="13">
                    <tspan fill="#3b82f6" font-weight="700">2. 快速切换:</tspan> 卸载旧LoRA + 加载新LoRA &lt; 0.1秒
                </text>
                <text x="0" y="44" fill="#cbd5e1" font-size="13">
                    <tspan fill="#a855f7" font-weight="700">3. 灵活部署:</tspan> 同时服务多个客户/场景，每个独立优化
                </text>
            </g>
        </g>
    </svg>
</div>
'''

def create_monitoring_dashboard_svg():
    """训练监控仪表盘"""
    return '''
<!-- 新增SVG 8: 训练监控仪表盘 -->
<div class="svg-container">
    <h3 style="color: var(--primary); margin-bottom: 1rem;">实时监控仪表盘：关键指标全览</h3>
    <svg viewBox="0 0 1400 1000" style="width: 100%; height: auto;">
        <defs>
            <linearGradient id="dashGrad1" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%" style="stop-color:#22c55e;stop-opacity:1" />
                <stop offset="50%" style="stop-color:#fbbf24;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#ef4444;stop-opacity:1" />
            </linearGradient>
            <filter id="dashGlow">
                <feGaussianBlur stdDeviation="2" result="coloredBlur"/>
                <feMerge>
                    <feMergeNode in="coloredBlur"/>
                    <feMergeNode in="SourceGraphic"/>
                </feMerge>
            </filter>
        </defs>

        <text x="700" y="35" text-anchor="middle" fill="#fbbf24" font-size="26" font-weight="700">
            训练监控仪表盘 (Training Dashboard)
        </text>
        <text x="700" y="60" text-anchor="middle" fill="#94a3b8" font-size="14">
            实时追踪训练健康状态的8大核心指标
        </text>

        <!-- Row 1: GPU & Loss -->
        <g transform="translate(100, 100)">
            <!-- GPU Utilization -->
            <g>
                <rect width="280" height="200" rx="10" fill="rgba(34, 197, 94, 0.15)" stroke="#22c55e" stroke-width="2"/>
                <text x="140" y="28" text-anchor="middle" fill="#22c55e" font-size="16" font-weight="700">
                    GPU利用率
                </text>
                <!-- Gauge -->
                <g transform="translate(140, 100)">
                    <circle cx="0" cy="0" r="60" fill="none" stroke="rgba(148, 163, 184, 0.2)" stroke-width="12"/>
                    <circle cx="0" cy="0" r="60" fill="none" stroke="#22c55e" stroke-width="12"
                            stroke-dasharray="339" stroke-dashoffset="51" transform="rotate(-90)" filter="url(#dashGlow)"/>
                    <text x="0" y="10" text-anchor="middle" fill="#22c55e" font-size="32" font-weight="700">
                        85%
                    </text>
                </g>
                <text x="140" y="180" text-anchor="middle" fill="#86efac" font-size="11">
                    ✓ 健康 (目标: 80-95%)
                </text>
            </g>

            <!-- Training Loss -->
            <g transform="translate(320, 0)">
                <rect width="280" height="200" rx="10" fill="rgba(59, 130, 246, 0.15)" stroke="#3b82f6" stroke-width="2"/>
                <text x="140" y="28" text-anchor="middle" fill="#3b82f6" font-size="16" font-weight="700">
                    训练损失
                </text>
                <g transform="translate(140, 100)">
                    <text x="0" y="0" text-anchor="middle" fill="#3b82f6" font-size="36" font-weight="700">
                        1.234
                    </text>
                    <text x="0" y="30" text-anchor="middle" fill="#60a5fa" font-size="13">
                        ↓ -0.045 from last
                    </text>
                </g>
                <g transform="translate(20, 140)">
                    <!-- Mini line chart -->
                    <path d="M 0 30 L 50 25 L 100 18 L 150 12 L 200 8 L 240 5"
                          stroke="#3b82f6" stroke-width="2" fill="none"/>
                </g>
            </g>

            <!-- Validation Loss -->
            <g transform="translate(640, 0)">
                <rect width="280" height="200" rx="10" fill="rgba(168, 85, 247, 0.15)" stroke="#a855f7" stroke-width="2"/>
                <text x="140" y="28" text-anchor="middle" fill="#a855f7" font-size="16" font-weight="700">
                    验证损失
                </text>
                <g transform="translate(140, 100)">
                    <text x="0" y="0" text-anchor="middle" fill="#a855f7" font-size="36" font-weight="700">
                        1.289
                    </text>
                    <text x="0" y="30" text-anchor="middle" fill="#c084fc" font-size="13">
                        ↓ -0.038 from last
                    </text>
                </g>
                <g transform="translate(20, 140)">
                    <!-- Mini line chart -->
                    <path d="M 0 32 L 50 28 L 100 22 L 150 16 L 200 12 L 240 10"
                          stroke="#a855f7" stroke-width="2" fill="none"/>
                </g>
            </g>

            <!-- Learning Rate -->
            <g transform="translate(960, 0)">
                <rect width="280" height="200" rx="10" fill="rgba(251, 191, 36, 0.15)" stroke="#fbbf24" stroke-width="2"/>
                <text x="140" y="28" text-anchor="middle" fill="#fbbf24" font-size="16" font-weight="700">
                    学习率
                </text>
                <g transform="translate(140, 100)">
                    <text x="0" y="0" text-anchor="middle" fill="#fbbf24" font-size="30" font-weight="700">
                        2.5e-4
                    </text>
                    <text x="0" y="30" text-anchor="middle" fill="#fde68a" font-size="13">
                        Cosine schedule
                    </text>
                </g>
                <g transform="translate(20, 140)">
                    <!-- Cosine curve -->
                    <path d="M 0 5 Q 60 8, 120 20 T 240 40"
                          stroke="#fbbf24" stroke-width="2" fill="none"/>
                </g>
            </g>
        </g>

        <!-- Row 2: Memory & Speed -->
        <g transform="translate(100, 340)">
            <!-- GPU Memory -->
            <g>
                <rect width="380" height="180" rx="10" fill="rgba(239, 68, 68, 0.15)" stroke="#ef4444" stroke-width="2"/>
                <text x="190" y="28" text-anchor="middle" fill="#ef4444" font-size="16" font-weight="700">
                    GPU显存占用
                </text>
                <g transform="translate(30, 55)">
                    <!-- Memory bar -->
                    <rect width="320" height="40" rx="6" fill="rgba(148, 163, 184, 0.2)"/>
                    <rect width="256" height="40" rx="6" fill="url(#dashGrad1)"/>
                    <text x="160" y="27" text-anchor="middle" fill="white" font-size="16" font-weight="700">
                        19.2 / 24.0 GB (80%)
                    </text>
                </g>
                <g transform="translate(30, 110)">
                    <text x="0" y="0" fill="#cbd5e1" font-size="11">
                        基座模型: 14.0 GB
                    </text>
                    <text x="0" y="18" fill="#cbd5e1" font-size="11">
                        LoRA参数: 0.05 GB
                    </text>
                    <text x="0" y="36" fill="#cbd5e1" font-size="11">
                        激活值: 5.15 GB
                    </text>
                </g>
            </g>

            <!-- Training Speed -->
            <g transform="translate(420, 0)">
                <rect width="380" height="180" rx="10" fill="rgba(34, 197, 94, 0.15)" stroke="#22c55e" stroke-width="2"/>
                <text x="190" y="28" text-anchor="middle" fill="#22c55e" font-size="16" font-weight="700">
                    训练速度
                </text>
                <g transform="translate(190, 85)">
                    <text x="0" y="0" text-anchor="middle" fill="#22c55e" font-size="32" font-weight="700">
                        32 samples/sec
                    </text>
                    <text x="0" y="30" text-anchor="middle" fill="#86efac" font-size="13">
                        ETA: 1h 23m
                    </text>
                </g>
                <g transform="translate(30, 130)">
                    <text x="0" y="0" fill="#cbd5e1" font-size="11">
                        步数: 1245 / 2000
                    </text>
                    <text x="160" y="0" fill="#cbd5e1" font-size="11">
                        Epoch: 2 / 3
                    </text>
                </g>
            </g>

            <!-- Gradient Norm -->
            <g transform="translate(840, 0)">
                <rect width="360" height="180" rx="10" fill="rgba(59, 130, 246, 0.15)" stroke="#3b82f6" stroke-width="2"/>
                <text x="180" y="28" text-anchor="middle" fill="#3b82f6" font-size="16" font-weight="700">
                    梯度范数
                </text>
                <g transform="translate(180, 85)">
                    <text x="0" y="0" text-anchor="middle" fill="#3b82f6" font-size="32" font-weight="700">
                        2.34
                    </text>
                    <text x="0" y="30" text-anchor="middle" fill="#60a5fa" font-size="13">
                        ✓ 正常 (&lt;10)
                    </text>
                </g>
                <g transform="translate(30, 130)">
                    <text x="0" y="0" fill="#cbd5e1" font-size="10">
                        梯度裁剪阈值: 1.0
                    </text>
                    <text x="150" y="0" fill="#cbd5e1" font-size="10">
                        已触发: 12次
                    </text>
                </g>
            </g>
        </g>

        <!-- Row 3: Status indicators -->
        <g transform="translate(100, 560)">
            <!-- Epoch Progress -->
            <g>
                <rect width="590" height="120" rx="10" fill="rgba(102, 126, 234, 0.15)" stroke="#667eea" stroke-width="2"/>
                <text x="295" y="28" text-anchor="middle" fill="#667eea" font-size="16" font-weight="700">
                    训练进度
                </text>
                <g transform="translate(30, 50)">
                    <!-- Progress bar -->
                    <rect width="530" height="30" rx="6" fill="rgba(148, 163, 184, 0.2)"/>
                    <rect width="331" height="30" rx="6" fill="#667eea"/>
                    <text x="265" y="21" text-anchor="middle" fill="white" font-size="14" font-weight="700">
                        62.5% (1250/2000 steps)
                    </text>
                </g>
            </g>

            <!-- Status Messages -->
            <g transform="translate(630, 0)">
                <rect width="610" height="120" rx="10" fill="rgba(31, 31, 31, 0.8)" stroke="#667eea" stroke-width="2"/>
                <text x="305" y="28" text-anchor="middle" fill="#fbbf24" font-size="16" font-weight="700">
                    系统状态
                </text>
                <g transform="translate(20, 45)">
                    <text x="0" y="0" fill="#22c55e" font-size="12">
                        ✓ [14:23:45] Checkpoint saved: step_1200
                    </text>
                    <text x="0" y="20" fill="#3b82f6" font-size="12">
                        ℹ [14:23:30] Validation completed, loss: 1.289
                    </text>
                    <text x="0" y="40" fill="#fbbf24" font-size="12">
                        ⚠ [14:22:15] Gradient norm spike detected: 8.34
                    </text>
                    <text x="0" y="60" fill="#94a3b8" font-size="12">
                        ⟳ [14:20:00] Learning rate adjusted: 2.5e-4
                    </text>
                </g>
            </g>
        </g>

        <!-- Bottom: Alert & Recommendations -->
        <g transform="translate(100, 720)">
            <rect width="1200" height="260" rx="10" fill="rgba(31, 31, 31, 0.9)" stroke="#667eea" stroke-width="2"/>
            <text x="600" y="30" text-anchor="middle" fill="#fbbf24" font-size="18" font-weight="700">
                🎯 实时建议与警报
            </text>

            <!-- Alert box 1 -->
            <g transform="translate(30, 50)">
                <rect width="360" height="90" rx="8" fill="rgba(34, 197, 94, 0.15)" stroke="#22c55e" stroke-width="2"/>
                <text x="180" y="25" text-anchor="middle" fill="#22c55e" font-size="14" font-weight="700">
                    ✅ 训练状态健康
                </text>
                <g transform="translate(20, 40)">
                    <text x="0" y="0" fill="#cbd5e1" font-size="11">
                        • 损失平稳下降
                    </text>
                    <text x="0" y="18" fill="#cbd5e1" font-size="11">
                        • 验证/训练 gap &lt; 5%
                    </text>
                    <text x="0" y="36" fill="#cbd5e1" font-size="11">
                        • GPU利用率适中
                    </text>
                </g>
            </g>

            <!-- Alert box 2 -->
            <g transform="translate(420, 50)">
                <rect width="360" height="90" rx="8" fill="rgba(251, 191, 36, 0.15)" stroke="#fbbf24" stroke-width="2"/>
                <text x="180" y="25" text-anchor="middle" fill="#fbbf24" font-size="14" font-weight="700">
                    ⚠️ 可优化项
                </text>
                <g transform="translate(20, 40)">
                    <text x="0" y="0" fill="#cbd5e1" font-size="11">
                        • 可提高batch size至6
                    </text>
                    <text x="0" y="18" fill="#cbd5e1" font-size="11">
                        • 显存仍有余量(4.8GB)
                    </text>
                    <text x="0" y="36" fill="#cbd5e1" font-size="11">
                        • 预计加速20%
                    </text>
                </g>
            </g>

            <!-- Alert box 3 -->
            <g transform="translate(810, 50)">
                <rect width="360" height="90" rx="8" fill="rgba(59, 130, 246, 0.15)" stroke="#3b82f6" stroke-width="2"/>
                <text x="180" y="25" text-anchor="middle" fill="#3b82f6" font-size="14" font-weight="700">
                    💡 建议设置
                </text>
                <g transform="translate(20, 40)">
                    <text x="0" y="0" fill="#cbd5e1" font-size="11">
                        • 建议在step 1500时评估
                    </text>
                    <text x="0" y="18" fill="#cbd5e1" font-size="11">
                        • 考虑提前停止(loss稳定)
                    </text>
                    <text x="0" y="36" fill="#cbd5e1" font-size="11">
                        • 保存当前最佳checkpoint
                    </text>
                </g>
            </g>

            <!-- Command box -->
            <g transform="translate(30, 160)">
                <rect width="1140" height="80" rx="8" fill="#0d1117" stroke="#30363d" stroke-width="2"/>
                <text x="20" y="25" fill="#fbbf24" font-size="13" font-weight="700">
                    监控命令 (实时查看)
                </text>
                <g transform="translate(20, 35)">
                    <text x="0" y="0" fill="#79c0ff" font-size="11" font-family="monospace">
                        # TensorBoard
                    </text>
                    <text x="0" y="16" fill="#cbd5e1" font-size="11" font-family="monospace">
                        tensorboard --logdir=./logs --port=6006
                    </text>
                </g>
            </g>
        </g>
    </svg>
</div>
'''

def read_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

def main():
    print("=" * 80)
    print("为第五章添加额外的SVG可视化")
    print("=" * 80)

    chapter5_path = '/Users/wangshi05/WebstormProjects/正则化/LoRA/chapter5.backup-20251121-230041.html'

    try:
        print("\n📖 读取当前文件...")
        content = read_file(chapter5_path)
        print(f"✅ 当前大小: {len(content)} chars")

        # Find a good insertion point (after existing SVGs)
        insertion_point = content.find('<!-- Section 1: 训练流程 -->')
        if insertion_point != -1:
            # Find end of first section
            insertion_point = content.find('</section>', insertion_point)
            if insertion_point != -1:
                insertion_point += len('</section>')

        if insertion_point == -1:
            print("⚠️ 未找到插入点，将在末尾添加")
            insertion_point = content.rfind('</body>')

        # Add new SVGs
        new_content = '\n\n'.join([
            create_training_loss_curve_svg(),
            create_inference_mode_switching_svg(),
            create_multi_lora_switching_svg(),
            create_monitoring_dashboard_svg(),
        ])

        optimized = content[:insertion_point] + '\n\n' + new_content + '\n\n' + content[insertion_point:]

        print("\n💾 保存更新...")
        with open(chapter5_path, 'w', encoding='utf-8') as f:
            f.write(optimized)

        print(f"✅ 完成！新大小: {len(optimized)} chars (+{len(optimized) - len(content)} chars)")
        print(f"✅ 新增4个SVG可视化")
        print("\n第五章现在总共有9个主要SVG可视化！")

    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()
