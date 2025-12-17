#!/usr/bin/env python3
"""
Comprehensive optimization for Chapter 6: QLoRA
Adds quantization visualizations, NF4 analysis, and practical examples
"""

import re

def create_quantization_principle_svg():
    """量化原理深度图解: FP32→FP16→INT8→NF4"""
    return '''
<!-- 新增SVG 1: 量化原理深度图解 -->
<div class="svg-container">
    <h3 style="color: var(--primary); margin-bottom: 1rem;">量化原理：从FP32到4-bit NF4的演化</h3>
    <svg viewBox="0 0 1400 1100" style="width: 100%; height: auto;">
        <defs>
            <linearGradient id="quantGrad1" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%" style="stop-color:#3b82f6;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#1d4ed8;stop-opacity:1" />
            </linearGradient>
            <linearGradient id="quantGrad2" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%" style="stop-color:#22c55e;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#16a34a;stop-opacity:1" />
            </linearGradient>
            <linearGradient id="quantGrad3" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%" style="stop-color:#fbbf24;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#f59e0b;stop-opacity:1" />
            </linearGradient>
            <linearGradient id="quantGrad4" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%" style="stop-color:#a855f7;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#7c3aed;stop-opacity:1" />
            </linearGradient>
            <marker id="quantArrow" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
                <polygon points="0 0, 10 3, 0 6" fill="#667eea"/>
            </marker>
        </defs>

        <text x="700" y="35" text-anchor="middle" fill="#fbbf24" font-size="28" font-weight="700">
            量化演化史：精度与效率的权衡
        </text>

        <!-- FP32: The Standard -->
        <g transform="translate(50, 80)">
            <rect width="650" height="220" rx="12" fill="rgba(59, 130, 246, 0.15)" stroke="#3b82f6" stroke-width="3"/>
            <text x="325" y="30" text-anchor="middle" fill="#3b82f6" font-size="20" font-weight="700">
                FP32 (单精度浮点) - 基准
            </text>

            <!-- Bit representation -->
            <g transform="translate(50, 50)">
                <rect x="0" y="0" width="40" height="45" fill="#3b82f6" rx="4"/>
                <text x="20" y="28" text-anchor="middle" fill="white" font-size="11" font-weight="600">S</text>
                <text x="20" y="60" text-anchor="middle" fill="#94a3b8" font-size="9">1 bit</text>

                <rect x="50" y="0" width="160" height="45" fill="#6366f1" rx="4"/>
                <text x="130" y="28" text-anchor="middle" fill="white" font-size="11" font-weight="600">Exponent</text>
                <text x="130" y="60" text-anchor="middle" fill="#94a3b8" font-size="9">8 bits</text>

                <rect x="220" y="0" width="350" height="45" fill="#8b5cf6" rx="4"/>
                <text x="395" y="28" text-anchor="middle" fill="white" font-size="11" font-weight="600">Mantissa (尾数)</text>
                <text x="395" y="60" text-anchor="middle" fill="#94a3b8" font-size="9">23 bits</text>
            </g>

            <!-- Stats -->
            <g transform="translate(50, 125)">
                <text x="0" y="0" fill="#cbd5e1" font-size="13">
                    <tspan font-weight="600" fill="#3b82f6">精度:</tspan> 极高 (6-9位有效数字)
                </text>
                <text x="0" y="22" fill="#cbd5e1" font-size="13">
                    <tspan font-weight="600" fill="#3b82f6">表示范围:</tspan> ±1.4×10⁻⁴⁵ ~ ±3.4×10³⁸
                </text>
                <text x="0" y="44" fill="#cbd5e1" font-size="13">
                    <tspan font-weight="600" fill="#3b82f6">内存占用:</tspan> 4 bytes/参数
                </text>
                <text x="0" y="66" fill="#22c55e" font-size="12" font-weight="600">
                    ✓ 训练标准 | ✓ 数值稳定
                </text>
                <text x="0" y="84" fill="#ef4444" font-size="12" font-weight="600">
                    ✗ 推理时浪费资源
                </text>
            </g>
        </g>

        <!-- Arrow 1 -->
        <line x1="375" y1="300" x2="375" y2="340" stroke="#667eea" stroke-width="3" marker-end="url(#quantArrow)"/>
        <text x="390" y="325" fill="#667eea" font-size="12" font-weight="600">降低50%</text>

        <!-- FP16: Half Precision -->
        <g transform="translate(50, 340)">
            <rect width="650" height="220" rx="12" fill="rgba(34, 197, 94, 0.15)" stroke="#22c55e" stroke-width="3"/>
            <text x="325" y="30" text-anchor="middle" fill="#22c55e" font-size="20" font-weight="700">
                FP16 (半精度浮点) - LoRA默认
            </text>

            <!-- Bit representation -->
            <g transform="translate(100, 50)">
                <rect x="0" y="0" width="35" height="45" fill="#22c55e" rx="4"/>
                <text x="17" y="28" text-anchor="middle" fill="white" font-size="11" font-weight="600">S</text>
                <text x="17" y="60" text-anchor="middle" fill="#94a3b8" font-size="9">1 bit</text>

                <rect x="45" y="0" width="100" height="45" fill="#10b981" rx="4"/>
                <text x="95" y="28" text-anchor="middle" fill="white" font-size="11" font-weight="600">Exp</text>
                <text x="95" y="60" text-anchor="middle" fill="#94a3b8" font-size="9">5 bits</text>

                <rect x="155" y="0" width="190" height="45" fill="#059669" rx="4"/>
                <text x="250" y="28" text-anchor="middle" fill="white" font-size="11" font-weight="600">Mantissa</text>
                <text x="250" y="60" text-anchor="middle" fill="#94a3b8" font-size="9">10 bits</text>
            </g>

            <!-- Stats -->
            <g transform="translate(50, 125)">
                <text x="0" y="0" fill="#cbd5e1" font-size="13">
                    <tspan font-weight="600" fill="#22c55e">精度:</tspan> 较高 (3-4位有效数字)
                </text>
                <text x="0" y="22" fill="#cbd5e1" font-size="13">
                    <tspan font-weight="600" fill="#22c55e">表示范围:</tspan> ±6.0×10⁻⁸ ~ ±6.5×10⁴
                </text>
                <text x="0" y="44" fill="#cbd5e1" font-size="13">
                    <tspan font-weight="600" fill="#22c55e">内存占用:</tspan> 2 bytes/参数 (节省50%)
                </text>
                <text x="0" y="66" fill="#22c55e" font-size="12" font-weight="600">
                    ✓ 训练/推理平衡 | ✓ GPU加速好
                </text>
                <text x="0" y="84" fill="#fb923c" font-size="12" font-weight="600">
                    ⚠️ 大模型仍需大量显存
                </text>
            </g>
        </g>

        <!-- Arrow 2 -->
        <line x1="375" y1="560" x2="1025" y2="620" stroke="#667eea" stroke-width="3" marker-end="url(#quantArrow)"/>
        <text x="700" y="585" fill="#667eea" font-size="12" font-weight="600">再降低75%</text>

        <!-- INT8: Quantization -->
        <g transform="translate(750, 620)">
            <rect width="600" height="220" rx="12" fill="rgba(251, 191, 36, 0.15)" stroke="#fbbf24" stroke-width="3"/>
            <text x="300" y="30" text-anchor="middle" fill="#fbbf24" font-size="20" font-weight="700">
                INT8 (8位整数) - 传统量化
            </text>

            <!-- Bit representation -->
            <g transform="translate(130, 50)">
                <rect x="0" y="0" width="50" height="45" fill="#fbbf24" rx="4"/>
                <text x="25" y="28" text-anchor="middle" fill="white" font-size="11" font-weight="600">Sign</text>
                <text x="25" y="60" text-anchor="middle" fill="#94a3b8" font-size="9">1 bit</text>

                <rect x="60" y="0" width="250" height="45" fill="#f59e0b" rx="4"/>
                <text x="185" y="28" text-anchor="middle" fill="white" font-size="11" font-weight="600">Integer Value</text>
                <text x="185" y="60" text-anchor="middle" fill="#94a3b8" font-size="9">7 bits (0-127)</text>
            </g>

            <!-- Stats -->
            <g transform="translate(30, 125)">
                <text x="0" y="0" fill="#cbd5e1" font-size="13">
                    <tspan font-weight="600" fill="#fbbf24">精度:</tspan> 低 (仅256个离散值)
                </text>
                <text x="0" y="22" fill="#cbd5e1" font-size="13">
                    <tspan font-weight="600" fill="#fbbf24">表示范围:</tspan> -128 ~ 127 (需scaling)
                </text>
                <text x="0" y="44" fill="#cbd5e1" font-size="13">
                    <tspan font-weight="600" fill="#fbbf24">内存占用:</tspan> 1 byte/参数 (节省75%)
                </text>
                <text x="0" y="66" fill="#22c55e" font-size="12" font-weight="600">
                    ✓ 大幅节省内存 | ✓ 推理快
                </text>
                <text x="0" y="84" fill="#ef4444" font-size="12" font-weight="600">
                    ✗ 精度损失明显 | ✗ 难以训练
                </text>
            </g>
        </g>

        <!-- Arrow 3 -->
        <line x1="1050" y1="840" x2="375" y2="900" stroke="#667eea" stroke-width="3" marker-end="url(#quantArrow)"/>
        <text x="700" y="865" fill="#667eea" font-size="12" font-weight="600">QLoRA突破: NF4</text>

        <!-- NF4: QLoRA Innovation -->
        <g transform="translate(50, 900)">
            <rect width="650" height="190" rx="12" fill="rgba(168, 85, 247, 0.15)" stroke="#a855f7" stroke-width="3"/>
            <text x="325" y="30" text-anchor="middle" fill="#a855f7" font-size="20" font-weight="700">
                NF4 (4位正态浮点) - QLoRA创新 🚀
            </text>

            <!-- Bit representation -->
            <g transform="translate(150, 50)">
                <rect x="0" y="0" width="350" height="45" fill="#a855f7" rx="4"/>
                <text x="175" y="28" text-anchor="middle" fill="white" font-size="11" font-weight="600">
                    4-bit NormalFloat (16个值，优化分布)
                </text>
                <text x="175" y="60" text-anchor="middle" fill="#94a3b8" font-size="9">
                    仅4 bits，但专为神经网络设计
                </text>
            </g>

            <!-- Stats -->
            <g transform="translate(50, 115)">
                <text x="0" y="0" fill="#cbd5e1" font-size="13">
                    <tspan font-weight="600" fill="#a855f7">精度:</tspan> 接近FP16 (针对正态分布优化)
                </text>
                <text x="0" y="22" fill="#cbd5e1" font-size="13">
                    <tspan font-weight="600" fill="#a855f7">内存占用:</tspan> 0.5 bytes/参数 (节省87.5%)
                </text>
                <text x="0" y="44" fill="#22c55e" font-size="12" font-weight="600">
                    ✓ 极致压缩 | ✓ 精度保持好 | ✓ 可训练
                </text>
            </g>
        </g>

        <!-- Right panel: Comparison table -->
        <g transform="translate(750, 80)">
            <rect width="600" height="500" rx="12" fill="rgba(31, 31, 31, 0.8)" stroke="#667eea" stroke-width="2"/>
            <text x="300" y="35" text-anchor="middle" fill="#fbbf24" font-size="20" font-weight="700">
                量化对比表
            </text>

            <!-- Table header -->
            <g transform="translate(30, 60)">
                <rect width="540" height="40" fill="rgba(102, 126, 234, 0.3)" rx="6"/>
                <text x="90" y="25" text-anchor="middle" fill="#cbd5e1" font-size="13" font-weight="600">精度</text>
                <text x="210" y="25" text-anchor="middle" fill="#cbd5e1" font-size="13" font-weight="600">大小(7B)</text>
                <text x="330" y="25" text-anchor="middle" fill="#cbd5e1" font-size="13" font-weight="600">节省</text>
                <text x="450" y="25" text-anchor="middle" fill="#cbd5e1" font-size="13" font-weight="600">质量</text>
            </g>

            <!-- FP32 row -->
            <g transform="translate(30, 110)">
                <rect width="540" height="45" fill="rgba(59, 130, 246, 0.1)" rx="6"/>
                <text x="15" y="28" fill="#3b82f6" font-size="13" font-weight="600">FP32</text>
                <text x="210" y="28" text-anchor="middle" fill="#cbd5e1" font-size="12">28 GB</text>
                <text x="330" y="28" text-anchor="middle" fill="#cbd5e1" font-size="12">0%</text>
                <text x="450" y="28" text-anchor="middle" fill="#22c55e" font-size="12">100%</text>
            </g>

            <!-- FP16 row -->
            <g transform="translate(30, 165)">
                <rect width="540" height="45" fill="rgba(34, 197, 94, 0.1)" rx="6"/>
                <text x="15" y="28" fill="#22c55e" font-size="13" font-weight="600">FP16</text>
                <text x="210" y="28" text-anchor="middle" fill="#cbd5e1" font-size="12">14 GB</text>
                <text x="330" y="28" text-anchor="middle" fill="#fbbf24" font-size="12">50%</text>
                <text x="450" y="28" text-anchor="middle" fill="#22c55e" font-size="12">99.5%</text>
            </g>

            <!-- INT8 row -->
            <g transform="translate(30, 220)">
                <rect width="540" height="45" fill="rgba(251, 191, 36, 0.1)" rx="6"/>
                <text x="15" y="28" fill="#fbbf24" font-size="13" font-weight="600">INT8</text>
                <text x="210" y="28" text-anchor="middle" fill="#cbd5e1" font-size="12">7 GB</text>
                <text x="330" y="28" text-anchor="middle" fill="#fbbf24" font-size="12">75%</text>
                <text x="450" y="28" text-anchor="middle" fill="#fb923c" font-size="12">95-98%</text>
            </g>

            <!-- NF4 row (highlight) -->
            <g transform="translate(30, 275)">
                <rect width="540" height="45" fill="rgba(168, 85, 247, 0.2)" rx="6" stroke="#a855f7" stroke-width="2"/>
                <text x="15" y="28" fill="#a855f7" font-size="13" font-weight="700">NF4</text>
                <text x="210" y="28" text-anchor="middle" fill="#cbd5e1" font-size="12" font-weight="600">3.5 GB</text>
                <text x="330" y="28" text-anchor="middle" fill="#22c55e" font-size="12" font-weight="600">87.5%</text>
                <text x="450" y="28" text-anchor="middle" fill="#22c55e" font-size="12" font-weight="600">99%</text>
            </g>

            <!-- Key insights -->
            <g transform="translate(30, 350)">
                <rect width="540" height="130" rx="8" fill="rgba(102, 126, 234, 0.1)" stroke="#667eea" stroke-width="1"/>
                <text x="270" y="25" text-anchor="middle" fill="#fbbf24" font-size="15" font-weight="700">
                    🔑 关键洞察
                </text>
                <text x="270" y="50" text-anchor="middle" fill="#cbd5e1" font-size="12">
                    NF4利用神经网络权重的<tspan fill="#a855f7" font-weight="600">正态分布特性</tspan>
                </text>
                <text x="270" y="70" text-anchor="middle" fill="#cbd5e1" font-size="12">
                    16个量化点<tspan fill="#22c55e" font-weight="600">不均匀分布</tspan>，更密集覆盖接近0的区域
                </text>
                <text x="270" y="90" text-anchor="middle" fill="#cbd5e1" font-size="12">
                    结合<tspan fill="#fbbf24" font-weight="600">Double Quantization</tspan>进一步压缩
                </text>
                <text x="270" y="110" text-anchor="middle" fill="#cbd5e1" font-size="12">
                    实现<tspan fill="#22c55e" font-weight="600">极致压缩 + 高精度保持</tspan>的完美平衡
                </text>
            </g>
        </g>
    </svg>
</div>
'''

def create_nf4_distribution_svg():
    """NF4量化分布可视化"""
    return '''
<!-- 新增SVG 2: NF4量化分布深度解析 -->
<div class="svg-container">
    <h3 style="color: var(--primary); margin-bottom: 1rem;">NF4的秘密：针对正态分布优化的量化点</h3>
    <svg viewBox="0 0 1400 900" style="width: 100%; height: auto;">
        <defs>
            <linearGradient id="normalGrad" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" style="stop-color:#a855f7;stop-opacity:0.8" />
                <stop offset="100%" style="stop-color:#6366f1;stop-opacity:0.4" />
            </linearGradient>
            <filter id="softGlow">
                <feGaussianBlur stdDeviation="2" result="coloredBlur"/>
                <feMerge>
                    <feMergeNode in="coloredBlur"/>
                    <feMergeNode in="SourceGraphic"/>
                </feMerge>
            </filter>
        </defs>

        <text x="700" y="35" text-anchor="middle" fill="#fbbf24" font-size="26" font-weight="700">
            为什么NF4比INT4更适合神经网络？
        </text>
        <text x="700" y="60" text-anchor="middle" fill="#94a3b8" font-size="14">
            秘密在于：权重分布接近正态分布，NF4专门为此优化
        </text>

        <!-- Normal distribution curve -->
        <g transform="translate(100, 100)">
            <!-- Axes -->
            <line x1="600" y1="450" x2="600" y2="50" stroke="#94a3b8" stroke-width="2"/>
            <line x1="50" y1="450" x2="1150" y2="450" stroke="#94a3b8" stroke-width="2"/>

            <!-- Normal curve -->
            <path d="M 50 450 Q 150 400, 250 300 T 450 120 T 600 50 T 750 120 T 950 300 T 1150 450"
                  stroke="#a855f7" stroke-width="4" fill="url(#normalGrad)" opacity="0.7"/>

            <!-- NF4 quantization points (non-uniform) -->
            <g>
                <!-- Dense points near center (where most weights are) -->
                <circle cx="600" cy="50" r="8" fill="#22c55e" filter="url(#softGlow)"/>
                <text x="600" y="35" text-anchor="middle" fill="#22c55e" font-size="10" font-weight="700">0.0</text>

                <circle cx="550" cy="80" r="7" fill="#22c55e" filter="url(#softGlow)"/>
                <text x="550" y="65" text-anchor="middle" fill="#22c55e" font-size="9">-0.2</text>

                <circle cx="650" cy="80" r="7" fill="#22c55e" filter="url(#softGlow)"/>
                <text x="650" y="65" text-anchor="middle" fill="#22c55e" font-size="9">0.2</text>

                <circle cx="500" cy="140" r="7" fill="#22c55e" filter="url(#softGlow)"/>
                <text x="500" y="125" text-anchor="middle" fill="#22c55e" font-size="9">-0.4</text>

                <circle cx="700" cy="140" r="7" fill="#22c55e" filter="url(#softGlow)"/>
                <text x="700" y="125" text-anchor="middle" fill="#22c55e" font-size="9">0.4</text>

                <circle cx="450" cy="210" r="6" fill="#22c55e"/>
                <text x="450" y="195" text-anchor="middle" fill="#22c55e" font-size="9">-0.6</text>

                <circle cx="750" cy="210" r="6" fill="#22c55e"/>
                <text x="750" y="195" text-anchor="middle" fill="#22c55e" font-size="9">0.6</text>

                <!-- Sparse points at extremes -->
                <circle cx="350" cy="320" r="5" fill="#fbbf24"/>
                <text x="350" y="305" text-anchor="middle" fill="#fbbf24" font-size="8">-0.8</text>

                <circle cx="850" cy="320" r="5" fill="#fbbf24"/>
                <text x="850" y="305" text-anchor="middle" fill="#fbbf24" font-size="8">0.8</text>

                <circle cx="250" cy="380" r="5" fill="#ef4444"/>
                <text x="250" y="365" text-anchor="middle" fill="#ef4444" font-size="8">-1.0</text>

                <circle cx="950" cy="380" r="5" fill="#ef4444"/>
                <text x="950" y="365" text-anchor="middle" fill="#ef4444" font-size="8">1.0</text>

                <circle cx="150" cy="420" r="4" fill="#ef4444"/>
                <text x="150" y="405" text-anchor="middle" fill="#ef4444" font-size="8">-1.2</text>

                <circle cx="1050" cy="420" r="4" fill="#ef4444"/>
                <text x="1050" y="405" text-anchor="middle" fill="#ef4444" font-size="8">1.2</text>
            </g>

            <!-- Annotations -->
            <g transform="translate(0, 480)">
                <rect x="200" y="0" width="800" height="80" rx="8" fill="rgba(168, 85, 247, 0.15)" stroke="#a855f7" stroke-width="2"/>
                <text x="600" y="25" text-anchor="middle" fill="#a855f7" font-size="15" font-weight="700">
                    NF4量化策略
                </text>
                <text x="600" y="48" text-anchor="middle" fill="#cbd5e1" font-size="12">
                    <tspan fill="#22c55e" font-weight="600">中心密集</tspan>: 0附近有7个点 (覆盖50%权重) |
                    <tspan fill="#fbbf24" font-weight="600">中间适中</tspan>: ±0.6-1.0 (覆盖40%权重) |
                    <tspan fill="#ef4444" font-weight="600">边缘稀疏</tspan>: >1.0 (仅10%权重)
                </text>
                <text x="600" y="68" text-anchor="middle" fill="#94a3b8" font-size="11">
                    总共16个量化点，精确覆盖正态分布的高概率区域
                </text>
            </g>
        </g>

        <!-- Comparison with uniform INT4 -->
        <g transform="translate(100, 680)">
            <rect width="1200" height="190" rx="10" fill="rgba(31, 31, 31, 0.8)" stroke="#667eea" stroke-width="2"/>
            <text x="600" y="30" text-anchor="middle" fill="#fbbf24" font-size="18" font-weight="700">
                对比: NF4 vs 传统均匀量化INT4
            </text>

            <!-- INT4 (Uniform) -->
            <g transform="translate(50, 60)">
                <text x="250" y="0" text-anchor="middle" fill="#ef4444" font-size="14" font-weight="600">
                    ❌ INT4 (均匀分布)
                </text>
                <g transform="translate(0, 20)">
                    <!-- Uniform points -->
                    <circle cx="0" cy="15" r="5" fill="#ef4444"/>
                    <circle cx="60" cy="15" r="5" fill="#ef4444"/>
                    <circle cx="120" cy="15" r="5" fill="#ef4444"/>
                    <circle cx="180" cy="15" r="5" fill="#ef4444"/>
                    <circle cx="240" cy="15" r="5" fill="#ef4444"/>
                    <circle cx="300" cy="15" r="5" fill="#ef4444"/>
                    <circle cx="360" cy="15" r="5" fill="#ef4444"/>
                    <circle cx="420" cy="15" r="5" fill="#ef4444"/>
                    <circle cx="480" cy="15" r="5" fill="#ef4444"/>
                    <line x1="0" y1="15" x2="480" y2="15" stroke="#ef4444" stroke-width="2"/>
                    <text x="240" y="50" text-anchor="middle" fill="#fca5a5" font-size="11">
                        均匀间隔，浪费边缘点，中心精度不足
                    </text>
                </g>
            </g>

            <!-- NF4 (Non-uniform) -->
            <g transform="translate(650, 60)">
                <text x="250" y="0" text-anchor="middle" fill="#22c55e" font-size="14" font-weight="600">
                    ✅ NF4 (自适应分布)
                </text>
                <g transform="translate(0, 20)">
                    <!-- Non-uniform points (denser in center) -->
                    <circle cx="210" cy="15" r="7" fill="#22c55e"/>
                    <circle cx="230" cy="15" r="7" fill="#22c55e"/>
                    <circle cx="250" cy="15" r="7" fill="#22c55e"/>
                    <circle cx="270" cy="15" r="7" fill="#22c55e"/>
                    <circle cx="180" cy="15" r="6" fill="#22c55e"/>
                    <circle cx="300" cy="15" r="6" fill="#22c55e"/>
                    <circle cx="130" cy="15" r="5" fill="#fbbf24"/>
                    <circle cx="350" cy="15" r="5" fill="#fbbf24"/>
                    <circle cx="70" cy="15" r="4" fill="#ef4444"/>
                    <circle cx="410" cy="15" r="4" fill="#ef4444"/>
                    <line x1="70" y1="15" x2="410" y2="15" stroke="#667eea" stroke-width="2"/>
                    <text x="240" y="50" text-anchor="middle" fill="#86efac" font-size="11">
                        中心密集，匹配权重分布，精度最优
                    </text>
                </g>
            </g>

            <!-- Bottom stats -->
            <g transform="translate(50, 120)">
                <text x="550" y="0" text-anchor="middle" fill="#cbd5e1" font-size="12">
                    <tspan fill="#ef4444" font-weight="600">INT4误差:</tspan> ~5-10% |
                    <tspan fill="#22c55e" font-weight="600">NF4误差:</tspan> &lt;1% |
                    <tspan fill="#fbbf24" font-weight="600">结论:</tspan> NF4在相同比特数下精度提升<tspan fill="#22c55e" font-weight="700">10倍!</tspan>
                </text>
            </g>
        </g>
    </svg>
</div>
'''

def create_double_quantization_svg():
    """双重量化流程图"""
    return '''
<!-- 新增SVG 3: Double Quantization深度解析 -->
<div class="svg-container">
    <h3 style="color: var(--primary); margin-bottom: 1rem;">Double Quantization: 连量化参数也要量化！</h3>
    <svg viewBox="0 0 1400 1000" style="width: 100%; height: auto;">
        <defs>
            <linearGradient id="dqGrad1" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" style="stop-color:#3b82f6;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#1d4ed8;stop-opacity:1" />
            </linearGradient>
            <linearGradient id="dqGrad2" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" style="stop-color:#22c55e;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#16a34a;stop-opacity:1" />
            </linearGradient>
            <marker id="dqArrow" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
                <polygon points="0 0, 10 3, 0 6" fill="#667eea"/>
            </marker>
        </defs>

        <text x="700" y="35" text-anchor="middle" fill="#fbbf24" font-size="26" font-weight="700">
            Double Quantization: 极致压缩的秘密武器
        </text>
        <text x="700" y="60" text-anchor="middle" fill="#94a3b8" font-size="14">
            不仅量化权重，连量化所需的缩放因子(scale)和零点(zero-point)也量化
        </text>

        <!-- Stage 1: Original Weight Matrix -->
        <g transform="translate(100, 100)">
            <rect width="350" height="200" rx="10" fill="rgba(59, 130, 246, 0.15)" stroke="#3b82f6" stroke-width="3"/>
            <text x="175" y="30" text-anchor="middle" fill="#3b82f6" font-size="18" font-weight="700">
                阶段1: 原始权重矩阵 (FP16)
            </text>

            <!-- Weight matrix visualization -->
            <g transform="translate(50, 50)">
                <rect width="250" height="120" rx="6" fill="url(#dqGrad1)" opacity="0.6"/>
                <text x="125" y="50" text-anchor="middle" fill="white" font-size="16" font-weight="700">
                    W ∈ ℝ^(4096×4096)
                </text>
                <text x="125" y="75" text-anchor="middle" fill="#dbeafe" font-size="13">
                    7B模型一层: ~33MB
                </text>
                <text x="125" y="95" text-anchor="middle" fill="#dbeafe" font-size="13">
                    32层总计: ~1GB
                </text>
            </g>
        </g>

        <!-- Arrow 1 -->
        <line x1="275" y1="300" x2="275" y2="360" stroke="#667eea" stroke-width="4" marker-end="url(#dqArrow)"/>
        <text x="290" y="335" fill="#fbbf24" font-size="13" font-weight="600">第一次量化</text>

        <!-- Stage 2: First Quantization -->
        <g transform="translate(100, 360)">
            <rect width="350" height="280" rx="10" fill="rgba(168, 85, 247, 0.15)" stroke="#a855f7" stroke-width="3"/>
            <text x="175" y="30" text-anchor="middle" fill="#a855f7" font-size="18" font-weight="700">
                阶段2: 第一次量化 (FP16→NF4)
            </text>

            <!-- Quantized weights -->
            <g transform="translate(30, 50)">
                <rect width="290" height="80" rx="6" fill="rgba(168, 85, 247, 0.3)" stroke="#a855f7" stroke-width="2"/>
                <text x="145" y="30" text-anchor="middle" fill="#e9d5ff" font-size="14" font-weight="600">
                    量化后权重: W_q (NF4)
                </text>
                <text x="145" y="50" text-anchor="middle" fill="#cbd5e1" font-size="12">
                    4-bit × 4096² ≈ 8MB
                </text>
                <text x="145" y="68" text-anchor="middle" fill="#22c55e" font-size="11" font-weight="600">
                    ✓ 压缩至原来的 1/4
                </text>
            </g>

            <!-- Quantization parameters (FP16) -->
            <g transform="translate(30, 145)">
                <rect width="290" height="115" rx="6" fill="rgba(239, 68, 68, 0.2)" stroke="#ef4444" stroke-width="2"/>
                <text x="145" y="25" text-anchor="middle" fill="#fca5a5" font-size="14" font-weight="600">
                    ⚠️ 量化参数 (FP16)
                </text>
                <text x="145" y="48" text-anchor="middle" fill="#cbd5e1" font-size="11">
                    • Scale (缩放因子): s ∈ FP16
                </text>
                <text x="145" y="66" text-anchor="middle" fill="#cbd5e1" font-size="11">
                    • Zero-point (零点): z ∈ FP16
                </text>
                <text x="145" y="84" text-anchor="middle" fill="#cbd5e1" font-size="11">
                    每个block(64个权重)需要 2×2 bytes
                </text>
                <text x="145" y="102" text-anchor="middle" fill="#ef4444" font-size="11" font-weight="600">
                    占用: (4096²/64)×4 bytes ≈ 1MB
                </text>
            </g>
        </g>

        <!-- Arrow 2 -->
        <line x1="450" y1="540" x2="550" y2="540" stroke="#667eea" stroke-width="4" marker-end="url(#dqArrow)"/>
        <text x="500" y="525" fill="#fbbf24" font-size="13" font-weight="600">第二次量化</text>

        <!-- Stage 3: Double Quantization -->
        <g transform="translate(550, 360)">
            <rect width="800" height="280" rx="10" fill="rgba(34, 197, 94, 0.15)" stroke="#22c55e" stroke-width="3"/>
            <text x="400" y="30" text-anchor="middle" fill="#22c55e" font-size="18" font-weight="700">
                阶段3: Double Quantization (极致压缩)
            </text>

            <!-- Quantized weights (unchanged) -->
            <g transform="translate(30, 50)">
                <rect width="240" height="80" rx="6" fill="rgba(168, 85, 247, 0.3)" stroke="#a855f7" stroke-width="2"/>
                <text x="120" y="30" text-anchor="middle" fill="#e9d5ff" font-size="14" font-weight="600">
                    W_q (NF4)
                </text>
                <text x="120" y="50" text-anchor="middle" fill="#cbd5e1" font-size="12">
                    8MB (不变)
                </text>
            </g>

            <!-- Quantized parameters (INT8) -->
            <g transform="translate(290, 50)">
                <rect width="240" height="80" rx="6" fill="rgba(34, 197, 94, 0.3)" stroke="#22c55e" stroke-width="2"/>
                <text x="120" y="25" text-anchor="middle" fill="#86efac" font-size="14" font-weight="600">
                    量化参数_q (INT8)
                </text>
                <text x="120" y="45" text-anchor="middle" fill="#cbd5e1" font-size="11">
                    Scale & Zero-point
                </text>
                <text x="120" y="63" text-anchor="middle" fill="#22c55e" font-size="11" font-weight="600">
                    FP16→INT8: 1MB→0.25MB
                </text>
            </g>

            <!-- Second-level quantization params -->
            <g transform="translate(550, 50)">
                <rect width="220" height="80" rx="6" fill="rgba(251, 191, 36, 0.3)" stroke="#fbbf24" stroke-width="2"/>
                <text x="110" y="25" text-anchor="middle" fill="#fde68a" font-size="13" font-weight="600">
                    二级量化参数
                </text>
                <text x="110" y="45" text-anchor="middle" fill="#cbd5e1" font-size="10">
                    Scale for scales: FP32
                </text>
                <text x="110" y="63" text-anchor="middle" fill="#cbd5e1" font-size="10">
                    占用: 可忽略 (~KB级)
                </text>
            </g>

            <!-- Decompression formula -->
            <g transform="translate(30, 145)">
                <rect width="740" height="115" rx="8" fill="rgba(59, 130, 246, 0.1)" stroke="#3b82f6" stroke-width="2"/>
                <text x="370" y="25" text-anchor="middle" fill="#3b82f6" font-size="15" font-weight="700">
                    反量化公式 (推理时动态解压)
                </text>
                <g transform="translate(20, 40)">
                    <text x="0" y="0" fill="#cbd5e1" font-size="12">
                        <tspan font-weight="600" fill="#fbbf24">步骤1:</tspan> 解压二级参数
                    </text>
                    <text x="20" y="20" fill="#94a3b8" font-size="11" font-family="monospace">
                        scale_fp16 = dequant(scale_int8, scale_of_scale_fp32)
                    </text>

                    <text x="0" y="42" fill="#cbd5e1" font-size="12">
                        <tspan font-weight="600" fill="#fbbf24">步骤2:</tspan> 解压权重
                    </text>
                    <text x="20" y="62" fill="#94a3b8" font-size="11" font-family="monospace">
                        W_fp16 = W_nf4 * scale_fp16 + zero_point_fp16
                    </text>
                </g>
            </g>
        </g>

        <!-- Bottom comparison -->
        <g transform="translate(100, 680)">
            <rect width="1250" height="290" rx="10" fill="rgba(31, 31, 31, 0.9)" stroke="#667eea" stroke-width="2"/>
            <text x="625" y="30" text-anchor="middle" fill="#fbbf24" font-size="20" font-weight="700">
                压缩效果对比 (7B模型单层)
            </text>

            <!-- Comparison table -->
            <g transform="translate(50, 60)">
                <!-- Headers -->
                <rect width="1150" height="45" rx="6" fill="rgba(102, 126, 234, 0.3)"/>
                <text x="200" y="28" text-anchor="middle" fill="#cbd5e1" font-size="14" font-weight="600">方案</text>
                <text x="450" y="28" text-anchor="middle" fill="#cbd5e1" font-size="14" font-weight="600">权重大小</text>
                <text x="700" y="28" text-anchor="middle" fill="#cbd5e1" font-size="14" font-weight="600">量化参数大小</text>
                <text x="950" y="28" text-anchor="middle" fill="#cbd5e1" font-size="14" font-weight="600">总大小</text>

                <!-- Row 1: FP16 -->
                <g transform="translate(0, 55)">
                    <rect width="1150" height="40" rx="6" fill="rgba(59, 130, 246, 0.1)"/>
                    <text x="200" y="25" text-anchor="middle" fill="#3b82f6" font-size="13" font-weight="600">FP16 (原始)</text>
                    <text x="450" y="25" text-anchor="middle" fill="#cbd5e1" font-size="12">33 MB</text>
                    <text x="700" y="25" text-anchor="middle" fill="#cbd5e1" font-size="12">0 MB</text>
                    <text x="950" y="25" text-anchor="middle" fill="#cbd5e1" font-size="13" font-weight="600">33 MB</text>
                </g>

                <!-- Row 2: NF4 (Single Quantization) -->
                <g transform="translate(0, 105)">
                    <rect width="1150" height="40" rx="6" fill="rgba(168, 85, 247, 0.1)"/>
                    <text x="200" y="25" text-anchor="middle" fill="#a855f7" font-size="13" font-weight="600">NF4 (单次量化)</text>
                    <text x="450" y="25" text-anchor="middle" fill="#cbd5e1" font-size="12">8 MB</text>
                    <text x="700" y="25" text-anchor="middle" fill="#ef4444" font-size="12">1 MB (FP16)</text>
                    <text x="950" y="25" text-anchor="middle" fill="#fbbf24" font-size="13" font-weight="600">9 MB</text>
                </g>

                <!-- Row 3: NF4 + Double Quantization (highlight) -->
                <g transform="translate(0, 155)">
                    <rect width="1150" height="40" rx="6" fill="rgba(34, 197, 94, 0.2)" stroke="#22c55e" stroke-width="2"/>
                    <text x="200" y="25" text-anchor="middle" fill="#22c55e" font-size="13" font-weight="700">NF4 + DQ</text>
                    <text x="450" y="25" text-anchor="middle" fill="#cbd5e1" font-size="12">8 MB</text>
                    <text x="700" y="25" text-anchor="middle" fill="#22c55e" font-size="12">0.25 MB (INT8)</text>
                    <text x="950" y="25" text-anchor="middle" fill="#22c55e" font-size="13" font-weight="700">8.25 MB ✨</text>
                </g>
            </g>

            <!-- Key insight -->
            <g transform="translate(50, 250)">
                <rect width="1150" height="30" rx="6" fill="rgba(34, 197, 94, 0.15)"/>
                <text x="575" y="20" text-anchor="middle" fill="#cbd5e1" font-size="13">
                    <tspan fill="#fbbf24" font-weight="700">关键:</tspan>
                    Double Quantization额外节省了<tspan fill="#22c55e" font-weight="700">0.75MB/层</tspan>，
                    32层总计节省<tspan fill="#22c55e" font-weight="700">~24MB</tspan>，
                    相当于<tspan fill="#22c55e" font-weight="700">8%</tspan>的额外压缩！
                </text>
            </g>
        </g>
    </svg>
</div>
'''

def create_qlora_memory_comparison_svg():
    """QLoRA内存占用对比(超详细)"""
    return '''
<!-- 新增SVG 4: QLoRA vs LoRA vs 全量微调 - 终极内存对比 -->
<div class="svg-container">
    <h3 style="color: var(--primary); margin-bottom: 1rem;">显存占用终极对比：为什么QLoRA是消费级GPU的救星</h3>
    <svg viewBox="0 0 1400 1000" style="width: 100%; height: auto;">
        <defs>
            <linearGradient id="memGrad1" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" style="stop-color:#ef4444;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#dc2626;stop-opacity:1" />
            </linearGradient>
            <linearGradient id="memGrad2" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" style="stop-color:#fbbf24;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#f59e0b;stop-opacity:1" />
            </linearGradient>
            <linearGradient id="memGrad3" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" style="stop-color:#22c55e;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#16a34a;stop-opacity:1" />
            </linearGradient>
        </defs>

        <text x="700" y="35" text-anchor="middle" fill="#fbbf24" font-size="28" font-weight="700">
            LLaMA-13B微调显存对比：从160GB到19GB的革命
        </text>

        <!-- GPU capacity reference -->
        <g transform="translate(100, 80)">
            <!-- RTX 4090 line -->
            <line x1="0" y1="750" x2="1200" y2="750" stroke="#fbbf24" stroke-width="3" stroke-dasharray="10,5"/>
            <text x="1210" y="755" fill="#fbbf24" font-size="13" font-weight="700">24GB (RTX 4090)</text>

            <!-- A100 line -->
            <line x1="0" y1="400" x2="1200" y2="400" stroke="#22c55e" stroke-width="3" stroke-dasharray="10,5"/>
            <text x="1210" y="405" fill="#22c55e" font-size="13" font-weight="700">80GB (A100)</text>

            <!-- Y-axis -->
            <line x1="0" y1="0" x2="0" y2="850" stroke="#94a3b8" stroke-width="2"/>
            <text x="-15" y="5" text-anchor="end" fill="#cbd5e1" font-size="11">160GB</text>
            <text x="-15" y="213" text-anchor="end" fill="#cbd5e1" font-size="11">120GB</text>
            <text x="-15" y="425" text-anchor="end" fill="#cbd5e1" font-size="11">80GB</text>
            <text x="-15" y="638" text-anchor="end" fill="#cbd5e1" font-size="11">40GB</text>
            <text x="-15" y="850" text-anchor="end" fill="#cbd5e1" font-size="11">0GB</text>

            <!-- Bar 1: Full Fine-Tuning -->
            <g transform="translate(100, 0)">
                <rect width="200" height="840" rx="10" fill="url(#memGrad1)" opacity="0.9"/>
                <text x="100" y="420" text-anchor="middle" fill="white" font-size="18" font-weight="700">
                    全量微调
                </text>
                <text x="100" y="450" text-anchor="middle" fill="white" font-size="22" font-weight="700">
                    160 GB
                </text>

                <!-- Breakdown -->
                <g transform="translate(20, 500)">
                    <text x="80" y="0" text-anchor="middle" fill="#fecaca" font-size="11">模型: 26GB</text>
                    <text x="80" y="18" text-anchor="middle" fill="#fecaca" font-size="11">梯度: 26GB</text>
                    <text x="80" y="36" text-anchor="middle" fill="#fecaca" font-size="11">Adam: 104GB</text>
                    <text x="80" y="54" text-anchor="middle" fill="#fecaca" font-size="11">激活: 4GB</text>
                </g>

                <!-- Status -->
                <g transform="translate(20, 600)">
                    <rect width="160" height="60" rx="6" fill="rgba(0,0,0,0.4)"/>
                    <text x="80" y="22" text-anchor="middle" fill="#ef4444" font-size="12" font-weight="700">
                        ❌ 不可行
                    </text>
                    <text x="80" y="40" text-anchor="middle" fill="#fca5a5" font-size="10">
                        需要2×A100
                    </text>
                    <text x="80" y="55" text-anchor="middle" fill="#fca5a5" font-size="10">
                        或4×A6000
                    </text>
                </g>
            </g>

            <!-- Bar 2: LoRA (FP16) -->
            <g transform="translate(400, 150)">
                <rect width="200" height="690" rx="10" fill="url(#memGrad2)" opacity="0.9"/>
                <text x="100" y="345" text-anchor="middle" fill="white" font-size="18" font-weight="700">
                    LoRA
                </text>
                <text x="100" y="370" text-anchor="middle" fill="white" font-size="16">(FP16)</text>
                <text x="100" y="400" text-anchor="middle" fill="white" font-size="22" font-weight="700">
                    34 GB
                </text>

                <!-- Breakdown -->
                <g transform="translate(20, 450)">
                    <text x="80" y="0" text-anchor="middle" fill="#fef3c7" font-size="11">基座: 26GB</text>
                    <text x="80" y="18" text-anchor="middle" fill="#fef3c7" font-size="11">LoRA参数: 54MB</text>
                    <text x="80" y="36" text-anchor="middle" fill="#fef3c7" font-size="11">LoRA梯度: 54MB</text>
                    <text x="80" y="54" text-anchor="middle" fill="#fef3c7" font-size="11">Adam状态: 216MB</text>
                    <text x="80" y="72" text-anchor="middle" fill="#fef3c7" font-size="11">激活: 8GB</text>
                </g>

                <!-- Status -->
                <g transform="translate(20, 565)">
                    <rect width="160" height="60" rx="6" fill="rgba(0,0,0,0.4)"/>
                    <text x="80" y="22" text-anchor="middle" fill="#fb923c" font-size="12" font-weight="700">
                        ⚠️ 勉强可行
                    </text>
                    <text x="80" y="40" text-anchor="middle" fill="#fed7aa" font-size="10">
                        超出24GB
                    </text>
                    <text x="80" y="55" text-anchor="middle" fill="#fed7aa" font-size="10">
                        需A100或降batch
                    </text>
                </g>
            </g>

            <!-- Bar 3: QLoRA (4-bit) - WINNER -->
            <g transform="translate(700, 450)">
                <rect width="200" height="390" rx="10" fill="url(#memGrad3)" opacity="0.9" stroke="#22c55e" stroke-width="4"/>
                <text x="100" y="195" text-anchor="middle" fill="white" font-size="18" font-weight="700">
                    QLoRA
                </text>
                <text x="100" y="220" text-anchor="middle" fill="white" font-size="16">(4-bit NF4)</text>
                <text x="100" y="250" text-anchor="middle" fill="white" font-size="24" font-weight="700">
                    19 GB
                </text>
                <text x="100" y="275" text-anchor="middle" fill="#d1fae5" font-size="13">
                    ⭐ 最优方案 ⭐
                </text>

                <!-- Breakdown -->
                <g transform="translate(20, 295)">
                    <text x="80" y="0" text-anchor="middle" fill="#d1fae5" font-size="11" font-weight="600">基座(4bit): 6.5GB</text>
                    <text x="80" y="18" text-anchor="middle" fill="#d1fae5" font-size="11">LoRA参数: 54MB</text>
                    <text x="80" y="36" text-anchor="middle" fill="#d1fae5" font-size="11">LoRA梯度: 54MB</text>
                    <text x="80" y="54" text-anchor="middle" fill="#d1fae5" font-size="11">Adam状态: 216MB</text>
                    <text x="80" y="72" text-anchor="middle" fill="#d1fae5" font-size="11">激活(BS=8): 12GB</text>
                </g>

                <!-- Status -->
                <g transform="translate(1050, 0)">
                    <rect width="160" height="80" rx="8" fill="rgba(34, 197, 94, 0.2)" stroke="#22c55e" stroke-width="2"/>
                    <text x="80" y="25" text-anchor="middle" fill="#22c55e" font-size="13" font-weight="700">
                        ✅ 完美适配
                    </text>
                    <text x="80" y="45" text-anchor="middle" fill="#86efac" font-size="11">
                        RTX 4090可用
                    </text>
                    <text x="80" y="62" text-anchor="middle" fill="#86efac" font-size="11">
                        还有5GB余量
                    </text>
                </g>
            </g>

            <!-- Bottom summary -->
            <g transform="translate(0, 880)">
                <rect width="1200" height="90" rx="10" fill="rgba(102, 126, 234, 0.15)" stroke="#667eea" stroke-width="2"/>
                <text x="600" y="28" text-anchor="middle" fill="#fbbf24" font-size="18" font-weight="700">
                    压缩比总结
                </text>
                <text x="600" y="52" text-anchor="middle" fill="#cbd5e1" font-size="13">
                    <tspan fill="#ef4444" font-weight="600">全量微调 160GB</tspan> →
                    <tspan fill="#fbbf24" font-weight="600">LoRA 34GB (节省79%)</tspan> →
                    <tspan fill="#22c55e" font-weight="700">QLoRA 19GB (节省88%!)</tspan>
                </text>
                <text x="600" y="72" text-anchor="middle" fill="#94a3b8" font-size="12">
                    QLoRA让消费级GPU(24GB)也能微调13B+模型，民主化大模型训练！
                </text>
            </g>
        </g>
    </svg>
</div>
'''

def create_qlora_socratic_thinking():
    """QLoRA专属苏格拉底式思考"""
    return '''
<!-- QLoRA苏格拉底式实践思考 -->
<div class="practice-thinking" style="
    background: linear-gradient(135deg, rgba(168, 85, 247, 0.1), rgba(139, 92, 246, 0.1));
    border: 2px solid rgba(168, 85, 247, 0.3);
    border-radius: 1rem;
    padding: 2rem;
    margin: 2rem 0;
">
    <h3 style="color: #fbbf24; font-size: 1.5rem; margin-bottom: 1.5rem; display: flex; align-items: center;">
        <span style="font-size: 2rem; margin-right: 0.5rem;">🤔</span>
        实战思考：QLoRA量化方案选择
    </h3>

    <div class="scenario-card" style="
        background: rgba(31, 31, 31, 0.7);
        border-radius: 0.75rem;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        border-left: 4px solid #a855f7;
    ">
        <h4 style="color: #a855f7; font-size: 1.2rem; margin-bottom: 1rem;">
            📋 场景：多GPU配置下的量化策略
        </h4>
        <p style="color: #cbd5e1; line-height: 1.8; font-size: 1.05rem;">
            你的团队有以下GPU资源：<br>
            • 工作站A: <span style="color: #22c55e; font-weight: 700;">2×RTX 4090 (48GB总计)</span><br>
            • 工作站B: <span style="color: #3b82f6; font-weight: 700;">1×A100 80GB</span><br>
            • 云服务器: <span style="color: #fbbf24; font-weight: 700;">按需A100租用($3/小时)</span><br><br>
            任务：微调<span style="color: #ef4444; font-weight: 700;">LLaMA-33B</span>用于法律文本分析，数据集15,000条，平均长度1024 tokens
        </p>
    </div>

    <div class="questions" style="
        background: rgba(31, 31, 31, 0.7);
        border-radius: 0.75rem;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
    ">
        <h4 style="color: #fb923c; font-size: 1.2rem; margin-bottom: 1rem;">
            🎯 思考题
        </h4>
        <ul style="list-style: none; padding: 0;">
            <li style="
                background: rgba(168, 85, 247, 0.1);
                padding: 1rem;
                margin-bottom: 0.75rem;
                border-radius: 0.5rem;
                border-left: 3px solid #a855f7;
            ">
                <strong style="color: #a855f7;">问题 1:</strong>
                <span style="color: #cbd5e1;"> 对比NF4、INT8、INT4量化，哪个最适合33B模型？为什么？</span>
            </li>
            <li style="
                background: rgba(59, 130, 246, 0.1);
                padding: 1rem;
                margin-bottom: 0.75rem;
                border-radius: 0.5rem;
                border-left: 3px solid #3b82f6;
            ">
                <strong style="color: #3b82f6;">问题 2:</strong>
                <span style="color: #cbd5e1;"> 是否需要开启Double Quantization？额外节省多少显存？</span>
            </li>
            <li style="
                background: rgba(34, 197, 94, 0.1);
                padding: 1rem;
                margin-bottom: 0.75rem;
                border-radius: 0.5rem;
                border-left: 3px solid #22c55e;
            ">
                <strong style="color: #22c55e;">问题 3:</strong>
                <span style="color: #cbd5e1;"> 在工作站A(2×4090)上能跑QLoRA吗？需要什么策略？</span>
            </li>
            <li style="
                background: rgba(251, 146, 60, 0.1);
                padding: 1rem;
                margin-bottom: 0.75rem;
                border-radius: 0.5rem;
                border-left: 3px solid #fb923c;
            ">
                <strong style="color: #fb923c;">问题 4:</strong>
                <span style="color: #cbd5e1;"> 如何在成本、速度、精度之间找到最优平衡？</span>
            </li>
            <li style="
                background: rgba(239, 68, 68, 0.1);
                padding: 1rem;
                margin-bottom: 0.75rem;
                border-radius: 0.5rem;
                border-left: 3px solid #ef4444;
            ">
                <strong style="color: #ef4444;">问题 5:</strong>
                <span style="color: #cbd5e1;"> QLoRA训练后，推理阶段应该用什么精度？</span>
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
            💡 展开查看深度分析与推荐方案
        </summary>
        <div style="padding: 1rem; color: #cbd5e1; line-height: 1.8;">
            <h4 style="color: #a855f7; margin-top: 1rem;">📊 问题 1: 量化方案对比</h4>
            <div style="background: rgba(10, 10, 10, 0.5); padding: 1rem; border-radius: 0.5rem; margin: 0.5rem 0;">
                <table style="width: 100%; border-collapse: collapse;">
                    <tr style="background: rgba(102, 126, 234, 0.2);">
                        <th style="padding: 0.5rem; text-align: left; color: #cbd5e1;">方案</th>
                        <th style="padding: 0.5rem; text-align: center; color: #cbd5e1;">显存(33B)</th>
                        <th style="padding: 0.5rem; text-align: center; color: #cbd5e1;">精度损失</th>
                        <th style="padding: 0.5rem; text-align: center; color: #cbd5e1;">推荐度</th>
                    </tr>
                    <tr style="background: rgba(239, 68, 68, 0.1);">
                        <td style="padding: 0.5rem; color: #ef4444; font-weight: 600;">INT4 (均匀)</td>
                        <td style="padding: 0.5rem; text-align: center;">~17GB</td>
                        <td style="padding: 0.5rem; text-align: center; color: #ef4444;">5-10%</td>
                        <td style="padding: 0.5rem; text-align: center;">❌ 不推荐</td>
                    </tr>
                    <tr style="background: rgba(251, 146, 60, 0.1);">
                        <td style="padding: 0.5rem; color: #fbbf24; font-weight: 600;">INT8</td>
                        <td style="padding: 0.5rem; text-align: center;">~33GB</td>
                        <td style="padding: 0.5rem; text-align: center; color: #fbbf24;">2-5%</td>
                        <td style="padding: 0.5rem; text-align: center;">⚠️ 可用但显存不够优</td>
                    </tr>
                    <tr style="background: rgba(34, 197, 94, 0.1); border: 2px solid #22c55e;">
                        <td style="padding: 0.5rem; color: #22c55e; font-weight: 700;">NF4 (QLoRA)</td>
                        <td style="padding: 0.5rem; text-align: center; font-weight: 700;">~16GB</td>
                        <td style="padding: 0.5rem; text-align: center; color: #22c55e; font-weight: 700;">&lt;1%</td>
                        <td style="padding: 0.5rem; text-align: center;">✅ 最优</td>
                    </tr>
                </table>
                <p style="color: #22c55e; font-weight: 700; margin-top: 1rem;">
                    ✅ 结论: NF4最优，精度损失最小且显存占用最低
                </p>
            </div>

            <h4 style="color: #3b82f6; margin-top: 1.5rem;">📊 问题 2: Double Quantization收益</h4>
            <div style="background: rgba(10, 10, 10, 0.5); padding: 1rem; border-radius: 0.5rem; margin: 0.5rem 0;">
                <p><strong>计算:</strong></p>
                <ul style="margin-left: 1.5rem; margin-top: 0.5rem;">
                    <li>NF4单次量化: 量化参数(FP16) ≈ 0.5GB</li>
                    <li>NF4+双重量化: 量化参数(INT8) ≈ 0.125GB</li>
                    <li><span style="color: #22c55e; font-weight: 700;">节省: 0.375GB</span></li>
                    <li>开销: 极小的推理时解压开销(&lt;5%)</li>
                </ul>
                <p style="color: #22c55e; font-weight: 700; margin-top: 0.5rem;">
                    ✅ 推荐开启: 节省虽不大但无明显副作用，bitsandbytes默认启用
                </p>
            </div>

            <h4 style="color: #22c55e; margin-top: 1.5rem;">📊 问题 3: 2×4090方案</h4>
            <div style="background: rgba(10, 10, 10, 0.5); padding: 1rem; border-radius: 0.5rem; margin: 0.5rem 0;">
                <p><strong>可行性分析:</strong></p>
                <ul style="margin-left: 1.5rem; margin-top: 0.5rem;">
                    <li>QLoRA(NF4) 33B总需求: ~<span style="color: #fbbf24; font-weight: 700;">45GB</span></li>
                    <li>2×4090总显存: <span style="color: #22c55e; font-weight: 700;">48GB</span></li>
                    <li>余量: <span style="color: #22c55e; font-weight: 700;">3GB</span> ✅</li>
                </ul>
                <p style="color: #22c55e; font-weight: 700; margin-top: 0.5rem;">
                    ✅ 可行！配置建议:
                </p>
                <pre style="background: #0d1117; padding: 0.75rem; border-radius: 0.5rem; margin-top: 0.5rem; overflow-x: auto; font-size: 0.9rem;">
<span style="color: #79c0ff;"># 推荐配置</span>
load_in_4bit=True
bnb_4bit_compute_dtype=torch.bfloat16
bnb_4bit_use_double_quant=True
device_map="auto"  <span style="color: #79c0ff;"># 自动分配到2张卡</span>
per_device_train_batch_size=1
gradient_accumulation_steps=8  <span style="color: #79c0ff;"># 有效batch=16</span></pre>
            </div>

            <h4 style="color: #fb923c; margin-top: 1.5rem;">📊 问题 4: 成本优化策略</h4>
            <div style="background: rgba(10, 10, 10, 0.5); padding: 1rem; border-radius: 0.5rem; margin: 0.5rem 0;">
                <table style="width: 100%; border-collapse: collapse;">
                    <tr style="background: rgba(102, 126, 234, 0.2);">
                        <th style="padding: 0.5rem; text-align: left; color: #cbd5e1;">方案</th>
                        <th style="padding: 0.5rem; text-align: center; color: #cbd5e1;">成本</th>
                        <th style="padding: 0.5rem; text-align: center; color: #cbd5e1;">速度</th>
                        <th style="padding: 0.5rem; text-align: center; color: #cbd5e1;">推荐场景</th>
                    </tr>
                    <tr>
                        <td style="padding: 0.5rem; color: #22c55e; font-weight: 600;">2×4090本地</td>
                        <td style="padding: 0.5rem; text-align: center;">$0 (已有)</td>
                        <td style="padding: 0.5rem; text-align: center;">6小时</td>
                        <td style="padding: 0.5rem;">实验快速迭代</td>
                    </tr>
                    <tr>
                        <td style="padding: 0.5rem; color: #3b82f6; font-weight: 600;">A100 80GB本地</td>
                        <td style="padding: 0.5rem; text-align: center;">$0 (已有)</td>
                        <td style="padding: 0.5rem; text-align: center;">3小时</td>
                        <td style="padding: 0.5rem;">最终训练</td>
                    </tr>
                    <tr>
                        <td style="padding: 0.5rem; color: #fbbf24; font-weight: 600;">云A100租用</td>
                        <td style="padding: 0.5rem; text-align: center;">$9 (3h)</td>
                        <td style="padding: 0.5rem; text-align: center;">3小时</td>
                        <td style="padding: 0.5rem;">紧急扩容</td>
                    </tr>
                </table>
                <p style="color: #22c55e; font-weight: 700; margin-top: 1rem;">
                    ✅ 推荐: 先在2×4090上快速实验(找最佳超参)，最终在A100上训练
                </p>
            </div>

            <h4 style="color: #ef4444; margin-top: 1.5rem;">📊 问题 5: 推理精度选择</h4>
            <div style="background: rgba(10, 10, 10, 0.5); padding: 1rem; border-radius: 0.5rem; margin: 0.5rem 0;">
                <p><strong>关键洞察:</strong> QLoRA训练用4-bit，但推理可以升级！</p>
                <ul style="margin-left: 1.5rem; margin-top: 0.5rem;">
                    <li><span style="color: #ef4444; font-weight: 600;">❌ 不推荐:</span> 保持4-bit推理 (速度快但精度损失)</li>
                    <li><span style="color: #fbbf24; font-weight: 600;">⚠️ 折中:</span> 基座4-bit + LoRA FP16 (平衡)</li>
                    <li><span style="color: #22c55e; font-weight: 700;">✅ 推荐:</span> 合并LoRA后升级到FP16 (精度最高)</li>
                    <li><span style="color: #3b82f6; font-weight: 600;">🚀 极致:</span> INT8推理 (速度3×，精度99%)</li>
                </ul>
                <p style="color: #22c55e; font-weight: 700; margin-top: 0.5rem;">
                    最佳实践: 训练用QLoRA(4-bit)，部署用INT8推理
                </p>
            </div>
        </div>
    </details>

    <div class="calculation-helper" style="
        background: linear-gradient(135deg, rgba(168, 85, 247, 0.2), rgba(139, 92, 246, 0.2));
        border: 2px solid rgba(168, 85, 247, 0.4);
        border-radius: 0.75rem;
        padding: 1.5rem;
        margin-top: 1.5rem;
        text-align: center;
    ">
        <h4 style="color: #a855f7; font-size: 1.2rem; margin-bottom: 0.5rem;">
            🧮 QLoRA显存速算公式
        </h4>
        <div style="background: rgba(10, 10, 10, 0.6); padding: 1rem; border-radius: 0.5rem; margin-top: 1rem;">
            <p style="color: #cbd5e1; font-family: monospace; font-size: 0.95rem; line-height: 2;">
                <span style="color: #fbbf24;">基座模型(4-bit)</span> = <span style="color: #a855f7;">params_B × 0.5 bytes</span><br>
                <span style="color: #fbbf24;">LoRA训练开销</span> = <span style="color: #22c55e;">lora_params × 10 bytes</span><br>
                <span style="color: #fbbf24;">激活值</span> = <span style="color: #3b82f6;">batch_size × seq_len × hidden_dim × layers × 2 bytes</span><br>
                <span style="color: #fbbf24;">总显存</span> = <span style="color: #ef4444;">上述三者之和</span>
            </p>
            <p style="color: #94a3b8; margin-top: 0.75rem; font-size: 0.9rem;">
                例：33B模型，r=16，BS=4，seq=1024 → ~45GB
            </p>
        </div>
    </div>
</div>
'''

def read_large_file(filepath):
    """Read large file"""
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

def optimize_chapter6(content):
    """Optimize Chapter 6 with QLoRA enhancements"""
    print("🚀 开始优化第六章...")

    # Find insertion point
    insertion_point = content.find('<!-- Section 2: Quantization Basics -->')
    if insertion_point == -1:
        insertion_point = content.find('<section class="section">')
        if insertion_point != -1:
            # Find second section
            insertion_point = content.find('<section class="section">', insertion_point + 1)

    if insertion_point == -1:
        print("⚠️ 未找到合适的插入点，将在文件末尾添加")
        insertion_point = content.rfind('</body>')

    # Prepare all new content
    new_content_parts = [
        create_quantization_principle_svg(),
        create_nf4_distribution_svg(),
        create_double_quantization_svg(),
        create_qlora_memory_comparison_svg(),
        create_qlora_socratic_thinking(),
    ]

    new_content = '\n\n'.join(new_content_parts)

    # Insert new content
    optimized = content[:insertion_point] + new_content + '\n\n' + content[insertion_point:]

    print(f"✅ 第六章优化完成！新增了5个主要SVG可视化和苏格拉底式思考模块")
    return optimized

def main():
    """Main execution"""
    print("=" * 80)
    print("LoRA教程第六章(QLoRA)综合优化工具")
    print("=" * 80)

    chapter6_path = '/Users/wangshi05/WebstormProjects/正则化/LoRA/chapter6.backup-20251121-230041.html'

    try:
        print("\n📖 读取原始文件...")
        chapter6_content = read_large_file(chapter6_path)
        print(f"✅ Chapter 6: {len(chapter6_content)} chars")

        print("\n" + "=" * 80)
        optimized_chapter6 = optimize_chapter6(chapter6_content)

        print("\n💾 保存优化后的文件...")
        with open(chapter6_path, 'w', encoding='utf-8') as f:
            f.write(optimized_chapter6)
        print(f"✅ Chapter 6 已保存: {len(optimized_chapter6)} chars")

        print("\n" + "=" * 80)
        print("🎉 第六章优化完成！")
        print("=" * 80)
        print("\n📊 优化统计:")
        print(f"  • Chapter 6: +{len(optimized_chapter6) - len(chapter6_content)} chars")
        print(f"  • 新增SVG数量: 5个QLoRA专属可视化")
        print(f"  • 新增交互模块: 1个深度思考区域")

    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    main()
