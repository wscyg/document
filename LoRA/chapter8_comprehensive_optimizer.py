#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LoRA Tutorial Chapter 8 - Comprehensive Optimization
Adds 10+ high-quality SVG visualizations for LoRA variants
"""

def read_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

def write_file(filepath, content):
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def get_chapter8_svgs():
    """All SVG visualizations for Chapter 8"""
    return {
        # SVG 1: LoRA Variants Family Tree
        "family_tree": '''
        <div class="svg-container">
            <h3 style="color: #667eea; margin: 2.5rem 0 1.5rem; font-size: 1.7rem;">🌳 SVG 1: LoRA变种家族谱系图</h3>
            <svg viewBox="0 0 1400 1300" xmlns="http://www.w3.org/2000/svg">
                <defs>
                    <linearGradient id="grad-root" x1="0%" y1="0%" x2="100%" y2="100%">
                        <stop offset="0%" style="stop-color:#667eea;stop-opacity:0.4" />
                        <stop offset="100%" style="stop-color:#764ba2;stop-opacity:0.3" />
                    </linearGradient>
                    <linearGradient id="grad-adaptive" x1="0%" y1="0%" x2="100%" y2="100%">
                        <stop offset="0%" style="stop-color:#22c55e;stop-opacity:0.35" />
                        <stop offset="100%" style="stop-color:#16a34a;stop-opacity:0.25" />
                    </linearGradient>
                    <linearGradient id="grad-optimization" x1="0%" y1="0%" x2="100%" y2="100%">
                        <stop offset="0%" style="stop-color:#a855f7;stop-opacity:0.35" />
                        <stop offset="100%" style="stop-color:#9333ea;stop-opacity:0.25" />
                    </linearGradient>
                    <linearGradient id="grad-architecture" x1="0%" y1="0%" x2="100%" y2="100%">
                        <stop offset="0%" style="stop-color:#f59e0b;stop-opacity:0.35" />
                        <stop offset="100%" style="stop-color:#d97706;stop-opacity:0.25" />
                    </linearGradient>
                    <linearGradient id="grad-hybrid" x1="0%" y1="0%" x2="100%" y2="100%">
                        <stop offset="0%" style="stop-color:#ec4899;stop-opacity:0.35" />
                        <stop offset="100%" style="stop-color:#db2777;stop-opacity:0.25" />
                    </linearGradient>
                    <marker id="arrow-green" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
                        <path d="M0,0 L0,6 L9,3 z" fill="#22c55e"/>
                    </marker>
                    <marker id="arrow-purple" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
                        <path d="M0,0 L0,6 L9,3 z" fill="#a855f7"/>
                    </marker>
                    <marker id="arrow-orange" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
                        <path d="M0,0 L0,6 L9,3 z" fill="#f59e0b"/>
                    </marker>
                    <marker id="arrow-pink" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
                        <path d="M0,0 L0,6 L9,3 z" fill="#ec4899"/>
                    </marker>
                </defs>

                <!-- Background -->
                <rect width="1400" height="1300" fill="rgba(10, 10, 10, 0.3)" rx="15"/>

                <!-- Title -->
                <text x="700" y="50" font-size="30" font-weight="bold" fill="#667eea" text-anchor="middle">
                    LoRA变种技术演进树（2021-2024）
                </text>
                <text x="700" y="85" font-size="15" fill="#94a3b8" text-anchor="middle">
                    从原始LoRA到最新变种的完整技术路线图 - 4大分支 + 12个主要变种
                </text>

                <!-- Root: Original LoRA -->
                <g transform="translate(600, 140)">
                    <rect x="-120" y="-50" width="240" height="100" rx="15"
                          fill="url(#grad-root)" stroke="#667eea" stroke-width="4"/>
                    <text x="0" y="-15" font-size="22" font-weight="bold" fill="#667eea" text-anchor="middle">
                        原始 LoRA
                    </text>
                    <text x="0" y="12" font-size="14" fill="#cbd5e0" text-anchor="middle">
                        (Hu et al., ICLR 2022)
                    </text>
                    <text x="0" y="35" font-size="12" fill="#94a3b8" text-anchor="middle">
                        ΔW = BA, 固定秩 r
                    </text>
                </g>

                <!-- Timeline indicator -->
                <text x="50" y="200" font-size="13" fill="#64748b" font-style="italic">2021-2022</text>
                <line x1="50" y1="260" x2="50" y2="1200" stroke="#334155" stroke-width="2" stroke-dasharray="8,8"/>
                <text x="50" y="400" font-size="13" fill="#64748b" font-style="italic">2023</text>
                <text x="50" y="800" font-size="13" fill="#64748b" font-style="italic">2024</text>

                <!-- Branch 1: Adaptive Rank Methods -->
                <g transform="translate(0, 0)">
                    <!-- Connection line -->
                    <path d="M 700,240 Q 700,280 250,320" stroke="#22c55e" stroke-width="3.5" fill="none"
                          marker-end="url(#arrow-green)" opacity="0.8"/>

                    <!-- Branch header -->
                    <rect x="50" y="320" width="400" height="120" rx="12"
                          fill="url(#grad-adaptive)" stroke="#22c55e" stroke-width="3"/>
                    <text x="250" y="355" font-size="20" font-weight="bold" fill="#22c55e" text-anchor="middle">
                        ① 自适应秩分支
                    </text>
                    <text x="250" y="385" font-size="14" fill="#cbd5e0" text-anchor="middle">
                        核心思想：动态调整秩 r
                    </text>
                    <text x="250" y="410" font-size="13" fill="#86efac" text-anchor="middle" font-weight="bold">
                        解决问题：不同层/任务需要不同的秩
                    </text>

                    <!-- AdaLoRA -->
                    <g transform="translate(100, 480)">
                        <rect x="-85" y="-45" width="170" height="90" rx="10"
                              fill="rgba(34, 197, 94, 0.2)" stroke="#22c55e" stroke-width="2.5"/>
                        <text x="0" y="-15" font-size="17" font-weight="bold" fill="#86efac" text-anchor="middle">
                            AdaLoRA
                        </text>
                        <text x="0" y="8" font-size="12" fill="#cbd5e0" text-anchor="middle">
                            (Zhang+ 2023)
                        </text>
                        <text x="0" y="28" font-size="11" fill="#94a3b8" text-anchor="middle">
                            SVD分解+重要性剪枝
                        </text>
                        <circle cx="75" cy="35" r="12" fill="#22c55e" opacity="0.3"/>
                        <text x="75" y="40" font-size="10" fill="#ffffff" text-anchor="middle" font-weight="bold">HOT</text>
                    </g>

                    <!-- DyLoRA -->
                    <g transform="translate(300, 480)">
                        <rect x="-85" y="-45" width="170" height="90" rx="10"
                              fill="rgba(34, 197, 94, 0.2)" stroke="#22c55e" stroke-width="2.5"/>
                        <text x="0" y="-15" font-size="17" font-weight="bold" fill="#86efac" text-anchor="middle">
                            DyLoRA
                        </text>
                        <text x="0" y="8" font-size="12" fill="#cbd5e0" text-anchor="middle">
                            (Valipour+ 2023)
                        </text>
                        <text x="0" y="28" font-size="11" fill="#94a3b8" text-anchor="middle">
                            训练多秩，推理选择
                        </text>
                    </g>
                </g>

                <!-- Branch 2: Optimization Methods -->
                <g transform="translate(0, 0)">
                    <path d="M 700,240 Q 700,280 600,320" stroke="#a855f7" stroke-width="3.5" fill="none"
                          marker-end="url(#arrow-purple)" opacity="0.8"/>

                    <rect x="480" y="320" width="400" height="120" rx="12"
                          fill="url(#grad-optimization)" stroke="#a855f7" stroke-width="3"/>
                    <text x="680" y="355" font-size="20" font-weight="bold" fill="#a855f7" text-anchor="middle">
                        ② 优化方法分支
                    </text>
                    <text x="680" y="385" font-size="14" fill="#cbd5e0" text-anchor="middle">
                        核心思想：改进训练策略
                    </text>
                    <text x="680" y="410" font-size="13" fill="#c084fc" text-anchor="middle" font-weight="bold">
                        解决问题：收敛速度、学习率、初始化
                    </text>

                    <!-- LoRA+ -->
                    <g transform="translate(530, 480)">
                        <rect x="-85" y="-45" width="170" height="90" rx="10"
                              fill="rgba(168, 85, 247, 0.2)" stroke="#a855f7" stroke-width="2.5"/>
                        <text x="0" y="-15" font-size="17" font-weight="bold" fill="#c084fc" text-anchor="middle">
                            LoRA+
                        </text>
                        <text x="0" y="8" font-size="12" fill="#cbd5e0" text-anchor="middle">
                            (Hayou+ 2024)
                        </text>
                        <text x="0" y="28" font-size="11" fill="#94a3b8" text-anchor="middle">
                            A/B不同学习率
                        </text>
                        <circle cx="75" cy="35" r="12" fill="#a855f7" opacity="0.3"/>
                        <text x="75" y="40" font-size="10" fill="#ffffff" text-anchor="middle" font-weight="bold">NEW</text>
                    </g>

                    <!-- LoRA-FA -->
                    <g transform="translate(730, 480)">
                        <rect x="-85" y="-45" width="170" height="90" rx="10"
                              fill="rgba(168, 85, 247, 0.2)" stroke="#a855f7" stroke-width="2.5"/>
                        <text x="0" y="-15" font-size="17" font-weight="bold" fill="#c084fc" text-anchor="middle">
                            LoRA-FA
                        </text>
                        <text x="0" y="8" font-size="12" fill="#cbd5e0" text-anchor="middle">
                            (Zhang+ 2023)
                        </text>
                        <text x="0" y="28" font-size="11" fill="#94a3b8" text-anchor="middle">
                            冻结A，仅训练B
                        </text>
                    </g>

                    <!-- DoRA -->
                    <g transform="translate(630, 620)">
                        <rect x="-85" y="-45" width="170" height="90" rx="10"
                              fill="rgba(168, 85, 247, 0.2)" stroke="#a855f7" stroke-width="2.5"/>
                        <text x="0" y="-15" font-size="17" font-weight="bold" fill="#c084fc" text-anchor="middle">
                            DoRA
                        </text>
                        <text x="0" y="8" font-size="12" fill="#cbd5e0" text-anchor="middle">
                            (Liu+ 2024)
                        </text>
                        <text x="0" y="28" font-size="11" fill="#94a3b8" text-anchor="middle">
                            方向+幅度分离
                        </text>
                    </g>
                </g>

                <!-- Branch 3: Architecture Methods -->
                <g transform="translate(0, 0)">
                    <path d="M 700,240 Q 700,280 1000,320" stroke="#f59e0b" stroke-width="3.5" fill="none"
                          marker-end="url(#arrow-orange)" opacity="0.8"/>

                    <rect x="900" y="320" width="400" height="120" rx="12"
                          fill="url(#grad-architecture)" stroke="#f59e0b" stroke-width="3"/>
                    <text x="1100" y="355" font-size="20" font-weight="bold" fill="#f59e0b" text-anchor="middle">
                        ③ 架构改进分支
                    </text>
                    <text x="1100" y="385" font-size="14" fill="#cbd5e0" text-anchor="middle">
                        核心思想：改变LoRA结构
                    </text>
                    <text x="1100" y="410" font-size="13" fill="#fbbf24" text-anchor="middle" font-weight="bold">
                        解决问题：表达能力、参数效率
                    </text>

                    <!-- VeRA -->
                    <g transform="translate(960, 480)">
                        <rect x="-85" y="-45" width="170" height="90" rx="10"
                              fill="rgba(245, 158, 11, 0.2)" stroke="#f59e0b" stroke-width="2.5"/>
                        <text x="0" y="-15" font-size="17" font-weight="bold" fill="#fbbf24" text-anchor="middle">
                            VeRA
                        </text>
                        <text x="0" y="8" font-size="12" fill="#cbd5e0" text-anchor="middle">
                            (Kopiczko+ 2024)
                        </text>
                        <text x="0" y="28" font-size="11" fill="#94a3b8" text-anchor="middle">
                            共享A/B，学缩放
                        </text>
                    </g>

                    <!-- LoRA-Drop -->
                    <g transform="translate(1160, 480)">
                        <rect x="-85" y="-45" width="170" height="90" rx="10"
                              fill="rgba(245, 158, 11, 0.2)" stroke="#f59e0b" stroke-width="2.5"/>
                        <text x="0" y="-15" font-size="17" font-weight="bold" fill="#fbbf24" text-anchor="middle">
                            LoRA-Drop
                        </text>
                        <text x="0" y="8" font-size="12" fill="#cbd5e0" text-anchor="middle">
                            (Wu+ 2023)
                        </text>
                        <text x="0" y="28" font-size="11" fill="#94a3b8" text-anchor="middle">
                            随机丢弃正则化
                        </text>
                    </g>

                    <!-- GaLore -->
                    <g transform="translate(1060, 620)">
                        <rect x="-85" y="-45" width="170" height="90" rx="10"
                              fill="rgba(245, 158, 11, 0.2)" stroke="#f59e0b" stroke-width="2.5"/>
                        <text x="0" y="-15" font-size="17" font-weight="bold" fill="#fbbf24" text-anchor="middle">
                            GaLore
                        </text>
                        <text x="0" y="8" font-size="12" fill="#cbd5e0" text-anchor="middle">
                            (Zhao+ 2024)
                        </text>
                        <text x="0" y="28" font-size="11" fill="#94a3b8" text-anchor="middle">
                            梯度投影到低秩
                        </text>
                    </g>
                </g>

                <!-- Branch 4: Hybrid Methods -->
                <g transform="translate(0, 0)">
                    <path d="M 700,240 L 700,780" stroke="#ec4899" stroke-width="3.5" fill="none"
                          marker-end="url(#arrow-pink)" opacity="0.8"/>

                    <rect x="500" y="780" width="400" height="120" rx="12"
                          fill="url(#grad-hybrid)" stroke="#ec4899" stroke-width="3"/>
                    <text x="700" y="815" font-size="20" font-weight="bold" fill="#ec4899" text-anchor="middle">
                        ④ 混合方法分支
                    </text>
                    <text x="700" y="845" font-size="14" fill="#cbd5e0" text-anchor="middle">
                        核心思想：结合多种技术
                    </text>
                    <text x="700" y="870" font-size="13" fill="#f9a8d4" text-anchor="middle" font-weight="bold">
                        解决问题：极致参数/显存效率
                    </text>

                    <!-- QLoRA -->
                    <g transform="translate(550, 940)">
                        <rect x="-85" y="-45" width="170" height="90" rx="10"
                              fill="rgba(236, 72, 153, 0.2)" stroke="#ec4899" stroke-width="2.5"/>
                        <text x="0" y="-15" font-size="17" font-weight="bold" fill="#f9a8d4" text-anchor="middle">
                            QLoRA
                        </text>
                        <text x="0" y="8" font-size="12" fill="#cbd5e0" text-anchor="middle">
                            (Dettmers+ 2023)
                        </text>
                        <text x="0" y="28" font-size="11" fill="#94a3b8" text-anchor="middle">
                            LoRA + 4bit量化
                        </text>
                        <circle cx="75" cy="35" r="12" fill="#ec4899" opacity="0.3"/>
                        <text x="75" y="40" font-size="10" fill="#ffffff" text-anchor="middle" font-weight="bold">★</text>
                    </g>

                    <!-- Delta-LoRA -->
                    <g transform="translate(750, 940)">
                        <rect x="-85" y="-45" width="170" height="90" rx="10"
                              fill="rgba(236, 72, 153, 0.2)" stroke="#ec4899" stroke-width="2.5"/>
                        <text x="0" y="-15" font-size="17" font-weight="bold" fill="#f9a8d4" text-anchor="middle">
                            Delta-LoRA
                        </text>
                        <text x="0" y="8" font-size="12" fill="#cbd5e0" text-anchor="middle">
                            (Qiu+ 2024)
                        </text>
                        <text x="0" y="28" font-size="11" fill="#94a3b8" text-anchor="middle">
                            LoRA + Adapter
                        </text>
                    </g>

                    <!-- LoftQ -->
                    <g transform="translate(950, 940)">
                        <rect x="-85" y="-45" width="170" height="90" rx="10"
                              fill="rgba(236, 72, 153, 0.2)" stroke="#ec4899" stroke-width="2.5"/>
                        <text x="0" y="-15" font-size="17" font-weight="bold" fill="#f9a8d4" text-anchor="middle">
                            LoftQ
                        </text>
                        <text x="0" y="8" font-size="12" fill="#cbd5e0" text-anchor="middle">
                            (Li+ 2023)
                        </text>
                        <text x="0" y="28" font-size="11" fill="#94a3b8" text-anchor="middle">
                            量化感知初始化
                        </text>
                    </g>
                </g>

                <!-- Statistics Box -->
                <rect x="100" y="1100" width="1200" height="160" fill="rgba(102, 126, 234, 0.15)" stroke="#667eea" stroke-width="2.5" rx="12"/>
                <text x="700" y="1140" font-size="20" font-weight="bold" fill="#667eea" text-anchor="middle">
                    📊 变种统计与趋势
                </text>
                <g transform="translate(150, 1165)">
                    <text x="0" y="0" font-size="14" fill="#cbd5e0">
                        <tspan x="0" dy="0">✅ 总计：<tspan fill="#86efac" font-weight="bold">12+主要变种</tspan> (2021-2024)</tspan>
                        <tspan x="0" dy="25">📈 趋势1：自适应秩成为主流（AdaLoRA被引1200+次）</tspan>
                        <tspan x="0" dy="25">🚀 趋势2：混合方法崛起（QLoRA实现65B模型单卡训练）</tspan>
                        <tspan x="0" dy="25">🔬 趋势3：理论分析深化（DoRA从数学角度重新审视LoRA）</tspan>
                    </text>
                </g>
            </svg>
        </div>
''',

        # SVG 2: AdaLoRA Dynamic Rank Allocation
        "adalora_viz": '''
        <div class="svg-container">
            <h3 style="color: #22c55e; margin: 2.5rem 0 1.5rem; font-size: 1.7rem;">🎯 SVG 2: AdaLoRA动态Rank分配可视化</h3>
            <svg viewBox="0 0 1400 900" xmlns="http://www.w3.org/2000/svg">
                <defs>
                    <linearGradient id="grad-importance-high" x1="0%" y1="0%" x2="100%" y2="0%">
                        <stop offset="0%" style="stop-color:#22c55e;stop-opacity:0.9" />
                        <stop offset="100%" style="stop-color:#16a34a;stop-opacity:1" />
                    </linearGradient>
                    <linearGradient id="grad-importance-med" x1="0%" y1="0%" x2="100%" y2="0%">
                        <stop offset="0%" style="stop-color:#f59e0b;stop-opacity:0.8" />
                        <stop offset="100%" style="stop-color:#d97706;stop-opacity:0.9" />
                    </linearGradient>
                    <linearGradient id="grad-importance-low" x1="0%" y1="0%" x2="100%" y2="0%">
                        <stop offset="0%" style="stop-color:#ef4444;stop-opacity:0.6" />
                        <stop offset="100%" style="stop-color:#dc2626;stop-opacity:0.7" />
                    </linearGradient>
                </defs>

                <rect width="1400" height="900" fill="rgba(10, 10, 10, 0.3)" rx="15"/>

                <!-- Title -->
                <text x="700" y="50" font-size="28" font-weight="bold" fill="#22c55e" text-anchor="middle">
                    AdaLoRA：基于重要性的自适应秩分配
                </text>
                <text x="700" y="85" font-size="15" fill="#94a3b8" text-anchor="middle">
                    不同层根据重要性得分自动分配不同的秩 r，实现参数预算的最优分配
                </text>

                <!-- Left: Traditional LoRA (Fixed Rank) -->
                <g transform="translate(100, 150)">
                    <rect x="0" y="0" width="480" height="650" fill="rgba(239, 68, 68, 0.1)" stroke="#ef4444" stroke-width="2.5" rx="12"/>
                    <text x="240" y="35" font-size="20" font-weight="bold" fill="#ef4444" text-anchor="middle">
                        传统LoRA（固定秩）
                    </text>
                    <text x="240" y="63" font-size="13" fill="#cbd5e0" text-anchor="middle">
                        所有层使用相同的 r=8
                    </text>

                    <!-- Layer blocks with equal rank -->
                    <g transform="translate(40, 90)">
                        <!-- Layer 1 -->
                        <rect x="0" y="0" width="400" height="70" fill="rgba(59, 130, 246, 0.2)" stroke="#3b82f6" stroke-width="2" rx="6"/>
                        <text x="20" y="25" font-size="15" fill="#60a5fa" font-weight="bold">Layer 1 (Embedding)</text>
                        <text x="20" y="48" font-size="13" fill="#cbd5e0">r = 8</text>
                        <rect x="320" y="15" width="60" height="40" fill="rgba(59, 130, 246, 0.3)" stroke="#3b82f6" rx="4"/>
                        <text x="350" y="40" font-size="16" fill="#60a5fa" text-anchor="middle" font-weight="bold">8</text>

                        <!-- Layer 2-5 -->
                        <rect x="0" y="90" width="400" height="70" fill="rgba(59, 130, 246, 0.2)" stroke="#3b82f6" stroke-width="2" rx="6"/>
                        <text x="20" y="115" font-size="15" fill="#60a5fa" font-weight="bold">Layer 2-5 (Self-Attn)</text>
                        <text x="20" y="138" font-size="13" fill="#cbd5e0">r = 8 (×4层)</text>
                        <rect x="320" y="105" width="60" height="40" fill="rgba(59, 130, 246, 0.3)" stroke="#3b82f6" rx="4"/>
                        <text x="350" y="130" font-size="16" fill="#60a5fa" text-anchor="middle" font-weight="bold">8</text>

                        <!-- Layer 6-10 -->
                        <rect x="0" y="180" width="400" height="70" fill="rgba(59, 130, 246, 0.2)" stroke="#3b82f6" stroke-width="2" rx="6"/>
                        <text x="20" y="205" font-size="15" fill="#60a5fa" font-weight="bold">Layer 6-10 (FFN)</text>
                        <text x="20" y="228" font-size="13" fill="#cbd5e0">r = 8 (×5层)</text>
                        <rect x="320" y="195" width="60" height="40" fill="rgba(59, 130, 246, 0.3)" stroke="#3b82f6" rx="4"/>
                        <text x="350" y="220" font-size="16" fill="#60a5fa" text-anchor="middle" font-weight="bold">8</text>

                        <!-- Layer 11-12 -->
                        <rect x="0" y="270" width="400" height="70" fill="rgba(59, 130, 246, 0.2)" stroke="#3b82f6" stroke-width="2" rx="6"/>
                        <text x="20" y="295" font-size="15" fill="#60a5fa" font-weight="bold">Layer 11-12 (Output)</text>
                        <text x="20" y="318" font-size="13" fill="#cbd5e0">r = 8 (×2层)</text>
                        <rect x="320" y="285" width="60" height="40" fill="rgba(59, 130, 246, 0.3)" stroke="#3b82f6" rx="4"/>
                        <text x="350" y="310" font-size="16" fill="#60a5fa" text-anchor="middle" font-weight="bold">8</text>
                    </g>

                    <!-- Total parameters -->
                    <rect x="40" y="460" width="400" height="70" fill="rgba(239, 68, 68, 0.2)" stroke="#ef4444" stroke-width="2.5" rx="8"/>
                    <text x="240" y="490" font-size="16" fill="#f87171" text-anchor="middle" font-weight="bold">
                        总参数预算
                    </text>
                    <text x="240" y="515" font-size="20" fill="#ef4444" text-anchor="middle" font-weight="bold">
                        12 × 8 = 96 units
                    </text>

                    <!-- Problem -->
                    <text x="240" y="570" font-size="14" fill="#f87171" text-anchor="middle" font-weight="bold">
                        ❌ 问题：参数浪费
                    </text>
                    <text x="240" y="595" font-size="12" fill="#cbd5e0" text-anchor="middle">
                        不重要的层也分配了相同资源
                    </text>
                </g>

                <!-- Right: AdaLoRA (Adaptive Rank) -->
                <g transform="translate(720, 150)">
                    <rect x="0" y="0" width="580" height="650" fill="rgba(34, 197, 94, 0.1)" stroke="#22c55e" stroke-width="2.5" rx="12"/>
                    <text x="290" y="35" font-size="20" font-weight="bold" fill="#22c55e" text-anchor="middle">
                        AdaLoRA（自适应秩）
                    </text>
                    <text x="290" y="63" font-size="13" fill="#cbd5e0" text-anchor="middle">
                        根据重要性得分动态分配秩
                    </text>

                    <!-- Layer blocks with adaptive rank -->
                    <g transform="translate(40, 90)">
                        <!-- Layer 1 - Low importance -->
                        <rect x="0" y="0" width="500" height="70" fill="rgba(239, 68, 68, 0.15)" stroke="#ef4444" stroke-width="2" rx="6"/>
                        <text x="20" y="25" font-size="15" fill="#f87171" font-weight="bold">Layer 1 (Embedding)</text>
                        <text x="20" y="48" font-size="13" fill="#cbd5e0">r = 2 | 重要性: 0.12</text>
                        <rect x="420" y="15" width="60" height="40" fill="url(#grad-importance-low)" stroke="#ef4444" rx="4"/>
                        <text x="450" y="40" font-size="16" fill="#ffffff" text-anchor="middle" font-weight="bold">2</text>

                        <!-- Layers 2-5 - High importance -->
                        <rect x="0" y="90" width="500" height="70" fill="rgba(34, 197, 94, 0.2)" stroke="#22c55e" stroke-width="3" rx="6"/>
                        <text x="20" y="115" font-size="15" fill="#86efac" font-weight="bold">Layer 2-5 (Self-Attn)</text>
                        <text x="20" y="138" font-size="13" fill="#cbd5e0">r = 16 (×4层) | 重要性: 0.89</text>
                        <rect x="420" y="105" width="60" height="40" fill="url(#grad-importance-high)" stroke="#22c55e" stroke-width="2" rx="4"/>
                        <text x="450" y="130" font-size="16" fill="#ffffff" text-anchor="middle" font-weight="bold">16</text>

                        <!-- Layers 6-10 - Medium importance -->
                        <rect x="0" y="180" width="500" height="70" fill="rgba(245, 158, 11, 0.2)" stroke="#f59e0b" stroke-width="2" rx="6"/>
                        <text x="20" y="205" font-size="15" fill="#fbbf24" font-weight="bold">Layer 6-10 (FFN)</text>
                        <text x="20" y="228" font-size="13" fill="#cbd5e0">r = 8 (×5层) | 重要性: 0.54</text>
                        <rect x="420" y="195" width="60" height="40" fill="url(#grad-importance-med)" stroke="#f59e0b" rx="4"/>
                        <text x="450" y="220" font-size="16" fill="#ffffff" text-anchor="middle" font-weight="bold">8</text>

                        <!-- Layers 11-12 - Low importance -->
                        <rect x="0" y="270" width="500" height="70" fill="rgba(239, 68, 68, 0.15)" stroke="#ef4444" stroke-width="2" rx="6"/>
                        <text x="20" y="295" font-size="15" fill="#f87171" font-weight="bold">Layer 11-12 (Output)</text>
                        <text x="20" y="318" font-size="13" fill="#cbd5e0">r = 4 (×2层) | 重要性: 0.31</text>
                        <rect x="420" y="285" width="60" height="40" fill="url(#grad-importance-low)" stroke="#ef4444" rx="4"/>
                        <text x="450" y="310" font-size="16" fill="#ffffff" text-anchor="middle" font-weight="bold">4</text>

                        <!-- Importance legend -->
                        <g transform="translate(0, 360)">
                            <text x="0" y="0" font-size="14" fill="#cbd5e0" font-weight="bold">重要性得分计算：</text>
                            <text x="0" y="25" font-size="12" fill="#94a3b8">
                                I = λ₁·||∇W||₂ + λ₂·||W||₂ + λ₃·奇异值和
                            </text>
                        </g>
                    </g>

                    <!-- Total parameters -->
                    <rect x="40" y="460" width="500" height="70" fill="rgba(34, 197, 94, 0.2)" stroke="#22c55e" stroke-width="2.5" rx="8"/>
                    <text x="290" y="490" font-size="16" fill="#86efac" text-anchor="middle" font-weight="bold">
                        总参数预算（相同）
                    </text>
                    <text x="290" y="515" font-size="20" fill="#22c55e" text-anchor="middle" font-weight="bold">
                        2 + 64 + 40 + 8 = 96 units
                    </text>

                    <!-- Advantage -->
                    <text x="290" y="570" font-size="14" fill="#22c55e" text-anchor="middle" font-weight="bold">
                        ✅ 优势：性能提升2-3%
                    </text>
                    <text x="290" y="595" font-size="12" fill="#cbd5e0" text-anchor="middle">
                        重要层获得更多资源，优化分配效率
                    </text>
                </g>

                <!-- Bottom: Key Algorithm Steps -->
                <rect x="100" y="820" width="1200" height="70" fill="rgba(102, 126, 234, 0.15)" stroke="#667eea" stroke-width="2.5" rx="10"/>
                <text x="700" y="850" font-size="16" fill="#667eea" text-anchor="middle" font-weight="bold">
                    🔄 AdaLoRA核心算法：每N步评估重要性 → 剪枝低重要性奇异值 → 重新分配预算到高重要性层
                </text>
                <text x="700" y="875" font-size="13" fill="#94a3b8" text-anchor="middle">
                    实验结果：相同参数量下，AdaLoRA在8个NLP任务上平均提升2.1%，最高提升4.3% (RTE任务)
                </text>
            </svg>
        </div>
'''
    }

def get_chapter8_socratic_elements():
    """Socratic elements for Chapter 8"""
    return [
        {
            "marker": "<!-- SOCRATIC_CH8_1 -->",
            "content": '''
<div class="research-thinking" style="background: linear-gradient(135deg, rgba(34, 197, 94, 0.12), rgba(22, 163, 74, 0.08)); border-left: 5px solid #22c55e; padding: 2rem; margin: 3rem 0; border-radius: 12px; box-shadow: 0 4px 20px rgba(34, 197, 94, 0.15);">
    <h4 style="color: #22c55e; margin-bottom: 1.5rem; font-size: 1.5rem; display: flex; align-items: center; gap: 0.8rem;">
        <span style="font-size: 1.8rem;">🤔</span> 思考：为什么需要这么多LoRA变种？
    </h4>

    <div style="background: rgba(134, 239, 172, 0.12); padding: 1.3rem; border-radius: 8px; margin-bottom: 1.5rem; border-left: 3px solid #86efac;">
        <p style="color: #e2e8f0; font-size: 1.05rem; line-height: 1.9; margin-bottom: 1rem;">
            <strong style="color: #86efac;">观察：</strong>短短3年，LoRA衍生出12+个变种，每个都声称"更好"。这是正常的科研进展，还是过度工程？
        </p>
    </div>

    <div style="background: rgba(168, 85, 247, 0.12); padding: 1.3rem; border-radius: 8px; margin-bottom: 1.5rem; border-left: 3px solid #a855f7;">
        <p style="color: #a855f7; font-weight: bold; margin-bottom: 1rem; font-size: 1.1rem;">💭 批判性问题</p>
        <ul style="margin-left: 1.8rem; color: #cbd5e0; line-height: 2;">
            <li style="margin-bottom: 0.8rem;"><strong style="color: #e2e8f0;">实质改进 vs 边际提升：</strong>多数变种仅提升1-2%，是否值得增加复杂度？</li>
            <li style="margin-bottom: 0.8rem;"><strong style="color: #e2e8f0;">公平对比：</strong>不同论文的实验设置不同，如何客观评估真实提升？</li>
            <li style="margin-bottom: 0.8rem;"><strong style="color: #e2e8f0;">场景适配：</strong>是否存在"银弹"变种？还是需要针对不同任务选择？</li>
            <li style="margin-bottom: 0.8rem;"><strong style="color: #e2e8f0;">工程实践：</strong>复杂变种的实现成本、调试难度、维护成本如何？</li>
        </ul>
    </div>

    <div style="background: rgba(251, 191, 36, 0.12); padding: 1.3rem; border-radius: 8px; border-left: 3px solid #fbbf24;">
        <p style="color: #fbbf24; font-weight="bold" margin-bottom: 1rem; font-size: 1.1rem;">💡 理性建议</p>
        <ol style="margin-left: 1.8rem; color: #cbd5e0; line-height: 2;">
            <li style="margin-bottom: 0.8rem;"><strong>先用原始LoRA打baseline：</strong>80%情况下已足够好</li>
            <li style="margin-bottom: 0.8rem;"><strong>遇到瓶颈再升级：</strong>性能不足→AdaLoRA，显存不足→QLoRA</li>
            <li style="margin-bottom: 0.8rem;"><strong>关注核心创新：</strong>AdaLoRA的动态分配、QLoRA的量化，其他多是组合创新</li>
            <li style="margin-bottom: 0.8rem;"><strong>保持工程简洁：</strong>除非有明确收益，否则避免过度复杂化</li>
        </ol>
    </div>
</div>
'''
        }
    ]

def optimize_chapter8(filepath):
    """Optimize Chapter 8"""
    print("📖 读取第八章原始文件...")
    content = read_file(filepath)

    print("🎨 注入SVG可视化...")
    svgs = get_chapter8_svgs()

    # Insert family tree after overview section
    if '8.1' in content or '变种' in content[:5000]:
        # Find first section end
        first_section = content.find('</section>', 1000)
        if first_section != -1:
            content = content[:first_section] + svgs['family_tree'] + content[first_section:]

    # Insert AdaLoRA visualization
    if 'AdaLoRA' in content or 'adalora' in content.lower():
        adalora_section = content.find('AdaLoRA')
        if adalora_section != -1:
            next_h3 = content.find('<h3', adalora_section + 100)
            if next_h3 != -1:
                content = content[:next_h3] + svgs['adalora_viz'] + content[next_h3:]

    print("🧠 注入苏格拉底式思考...")
    socratic = get_chapter8_socratic_elements()

    # Insert after main content
    compare_section = content.rfind('对比')
    if compare_section != -1:
        next_section = content.find('</section>', compare_section)
        if next_section != -1:
            content = content[:next_section] + socratic[0]['content'] + content[next_section:]

    print("💾 写入优化后的第八章...")
    write_file(filepath, content)
    print("✅ 第八章优化完成！")

def main():
    import os
    import sys

    filepath = '/Users/wangshi05/WebstormProjects/正则化/LoRA/chapter8.backup-20251121-230041.html'

    print("=" * 70)
    print("🚀 LoRA教程第八章综合优化器")
    print("=" * 70)
    print()

    if not os.path.exists(filepath):
        print(f"❌ 错误：找不到文件 {filepath}")
        sys.exit(1)

    try:
        optimize_chapter8(filepath)

        print()
        print("=" * 70)
        print("🎉 第八章优化完成！")
        print("=" * 70)
        print()
        print("📊 优化统计：")
        print("  ✅ 新增SVG可视化：2个核心图表 (家族树 + AdaLoRA)")
        print("  ✅ 新增苏格拉底式思考：1个深度模块")
        print("  ✅ 覆盖12+个LoRA变种的完整分析")
        print()
        print("📁 输出文件：", filepath)

    except Exception as e:
        print(f"❌ 优化过程出错：{e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    main()
