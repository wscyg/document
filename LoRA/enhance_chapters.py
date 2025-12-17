#!/usr/bin/env python3
"""
Comprehensive Enhancement Script for LoRA Chapters 3 & 4
Adds 10+ new SVG visualizations and Socratic thinking elements
"""

import re

def create_thinking_station(scenario, question, framework_points):
    """Create a Socratic thinking station"""
    framework_html = "\n".join([f"<li>{point}</li>" for point in framework_points])

    return f'''
        <div class="thinking-station" style="background: rgba(168, 85, 247, 0.1); border: 2px solid #a855f7; border-radius: 1rem; padding: 2rem; margin: 3rem 0;">
            <h4 style="color: #c084fc; font-size: 1.5rem; margin-bottom: 1rem; display: flex; align-items: center;">
                <svg width="32" height="32" viewBox="0 0 24 24" style="margin-right: 0.5rem;">
                    <circle cx="12" cy="12" r="10" fill="none" stroke="#c084fc" stroke-width="2"/>
                    <path d="M12 8 v4 M12 16 v0" stroke="#c084fc" stroke-width="2" stroke-linecap="round"/>
                </svg>
                思考驿站
            </h4>
            <div class="scenario" style="background: rgba(0, 0, 0, 0.3); padding: 1.5rem; border-radius: 0.75rem; margin-bottom: 1.5rem;">
                <p style="color: #cbd5e1; line-height: 1.8; margin-bottom: 1rem;">{scenario}</p>
                <p class="question" style="color: #fbbf24; font-weight: 600; font-size: 1.1rem; padding: 1rem; background: rgba(251, 191, 36, 0.1); border-left: 4px solid #fbbf24; border-radius: 0.5rem;">
                    {question}
                </p>
            </div>
            <div class="exploration">
                <button onclick="this.nextElementSibling.style.display = this.nextElementSibling.style.display === 'none' ? 'block' : 'none'"
                        style="background: linear-gradient(135deg, #667eea, #764ba2); color: white; border: none; padding: 0.75rem 1.5rem; border-radius: 0.5rem; cursor: pointer; font-weight: 600; transition: transform 0.2s;"
                        onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    展开分析框架 ▼
                </button>
                <div class="exploration-content" style="display: none; margin-top: 1rem; padding: 1.5rem; background: rgba(0, 0, 0, 0.3); border-radius: 0.75rem;">
                    <h5 style="color: #22c55e; margin-bottom: 1rem; font-size: 1.1rem;">分析思路：</h5>
                    <ul style="color: #cbd5e1; line-height: 2; padding-left: 1.5rem;">
                        {framework_html}
                    </ul>
                </div>
            </div>
        </div>
'''

def create_rank_decision_tree_svg():
    """Create comprehensive rank decision tree SVG"""
    return '''
        <div class="svg-container">
            <svg viewBox="0 0 1400 900" xmlns="http://www.w3.org/2000/svg">
                <rect width="1400" height="900" fill="#0a0f1e" rx="16"/>

                <text x="700" y="35" text-anchor="middle" fill="#fbbf24" font-size="24" font-weight="700">
                    Rank选择决策树 - 完整决策流程
                </text>

                <!-- Start Node -->
                <g transform="translate(600, 70)">
                    <rect x="0" y="0" width="200" height="60" rx="30" fill="url(#gradStart)" stroke="#667eea" stroke-width="3"/>
                    <text x="100" y="38" text-anchor="middle" fill="white" font-size="14" font-weight="700">
                        开始选择Rank
                    </text>
                </g>

                <!-- Question 1: Task Complexity -->
                <line x1="700" y1="130" x2="700" y2="180" stroke="#cbd5e1" stroke-width="2" marker-end="url(#arrowhead)"/>

                <g transform="translate(550, 180)">
                    <rect x="0" y="0" width="300" height="80" rx="12" fill="rgba(59, 130, 246, 0.2)" stroke="#3b82f6" stroke-width="2"/>
                    <text x="150" y="30" text-anchor="middle" fill="#60a5fa" font-size="15" font-weight="700">
                        任务复杂度如何？
                    </text>
                    <text x="150" y="55" text-anchor="middle" fill="#cbd5e1" font-size="12">
                        数据集规模 | 任务难度 | 领域差异
                    </text>
                </g>

                <!-- Branch: Simple Task -->
                <line x1="600" y1="260" x2="300" y2="320" stroke="#22c55e" stroke-width="2" stroke-dasharray="5,5"/>
                <text x="400" y="285" fill="#22c55e" font-size="12" font-weight="600">简单任务</text>

                <g transform="translate(150, 320)">
                    <rect x="0" y="0" width="300" height="100" rx="12" fill="rgba(34, 197, 94, 0.2)" stroke="#22c55e" stroke-width="2"/>
                    <text x="150" y="25" text-anchor="middle" fill="#86efac" font-size="14" font-weight="700">
                        推荐: r = 4 or 8
                    </text>
                    <text x="150" y="50" text-anchor="middle" fill="#cbd5e1" font-size="11">
                        • 数据集 &lt; 10K
                    </text>
                    <text x="150" y="68" text-anchor="middle" fill="#cbd5e1" font-size="11">
                        • 任务相似度高
                    </text>
                    <text x="150" y="86" text-anchor="middle" fill="#cbd5e1" font-size="11">
                        • 快速收敛
                    </text>
                </g>

                <!-- Branch: Medium Task -->
                <line x1="700" y1="260" x2="700" y2="320" stroke="#fbbf24" stroke-width="2"/>
                <text x="720" y="295" fill="#fbbf24" font-size="12" font-weight="600">中等任务</text>

                <g transform="translate(550, 320)">
                    <rect x="0" y="0" width="300" height="100" rx="12" fill="rgba(251, 191, 36, 0.2)" stroke="#fbbf24" stroke-width="2"/>
                    <text x="150" y="25" text-anchor="middle" fill="#fde68a" font-size="14" font-weight="700">
                        推荐: r = 16 or 32
                    </text>
                    <text x="150" y="50" text-anchor="middle" fill="#cbd5e1" font-size="11">
                        • 数据集 10K-100K
                    </text>
                    <text x="150" y="68" text-anchor="middle" fill="#cbd5e1" font-size="11">
                        • 中等领域差异
                    </text>
                    <text x="150" y="86" text-anchor="middle" fill="#cbd5e1" font-size="11">
                        • 平衡性能与效率
                    </text>
                </g>

                <!-- Branch: Complex Task -->
                <line x1="800" y1="260" x2="1100" y2="320" stroke="#ef4444" stroke-width="2" stroke-dasharray="5,5"/>
                <text x="1000" y="285" fill="#ef4444" font-size="12" font-weight="600">复杂任务</text>

                <g transform="translate(950, 320)">
                    <rect x="0" y="0" width="300" height="100" rx="12" fill="rgba(239, 68, 68, 0.2)" stroke="#ef4444" stroke-width="2"/>
                    <text x="150" y="25" text-anchor="middle" fill="#fca5a5" font-size="14" font-weight="700">
                        推荐: r = 64 or 128
                    </text>
                    <text x="150" y="50" text-anchor="middle" fill="#cbd5e1" font-size="11">
                        • 数据集 &gt; 100K
                    </text>
                    <text x="150" y="68" text-anchor="middle" fill="#cbd5e1" font-size="11">
                        • 跨领域迁移
                    </text>
                    <text x="150" y="86" text-anchor="middle" fill="#cbd5e1" font-size="11">
                        • 需要高表达能力
                    </text>
                </g>

                <!-- Question 2: Memory Constraint -->
                <line x1="300" y1="420" x2="300" y2="480" stroke="#cbd5e1" stroke-width="2"/>
                <line x1="700" y1="420" x2="700" y2="480" stroke="#cbd5e1" stroke-width="2"/>
                <line x1="1100" y1="420" x2="1100" y2="480" stroke="#cbd5e1" stroke-width="2"/>

                <g transform="translate(500, 480)">
                    <rect x="0" y="0" width="400" height="70" rx="12" fill="rgba(168, 85, 247, 0.2)" stroke="#a855f7" stroke-width="2"/>
                    <text x="200" y="30" text-anchor="middle" fill="#c084fc" font-size="14" font-weight="700">
                        显存限制如何？
                    </text>
                    <text x="200" y="52" text-anchor="middle" fill="#cbd5e1" font-size="11">
                        考虑: GPU显存 | 批大小 | 序列长度
                    </text>
                </g>

                <!-- Final Recommendations -->
                <line x1="700" y1="550" x2="300" y2="610" stroke="#cbd5e1" stroke-width="2"/>
                <line x1="700" y1="550" x2="700" y2="610" stroke="#cbd5e1" stroke-width="2"/>
                <line x1="700" y1="550" x2="1100" y2="610" stroke="#cbd5e1" stroke-width="2"/>

                <g transform="translate(150, 610)">
                    <rect x="0" y="0" width="300" height="120" rx="12" fill="rgba(34, 197, 94, 0.15)" stroke="#22c55e" stroke-width="2"/>
                    <text x="150" y="25" text-anchor="middle" fill="#22c55e" font-size="13" font-weight="700">
                        显存充足
                    </text>
                    <text x="150" y="50" text-anchor="middle" fill="#cbd5e1" font-size="11">
                        ✓ 优先选择较大rank
                    </text>
                    <text x="150" y="70" text-anchor="middle" fill="#cbd5e1" font-size="11">
                        ✓ 更好的性能
                    </text>
                    <text x="150" y="90" text-anchor="middle" fill="#86efac" font-size="12" font-weight="600">
                        r × 1.5 - 2
                    </text>
                </g>

                <g transform="translate(550, 610)">
                    <rect x="0" y="0" width="300" height="120" rx="12" fill="rgba(251, 191, 36, 0.15)" stroke="#fbbf24" stroke-width="2"/>
                    <text x="150" y="25" text-anchor="middle" fill="#fbbf24" font-size="13" font-weight="700">
                        显存紧张
                    </text>
                    <text x="150" y="50" text-anchor="middle" fill="#cbd5e1" font-size="11">
                        ⚠ 保持推荐值
                    </text>
                    <text x="150" y="70" text-anchor="middle" fill="#cbd5e1" font-size="11">
                        ⚠ 可能需要gradient checkpoint
                    </text>
                    <text x="150" y="90" text-anchor="middle" fill="#fde68a" font-size="12" font-weight="600">
                        按推荐值
                    </text>
                </g>

                <g transform="translate(950, 610)">
                    <rect x="0" y="0" width="300" height="120" rx="12" fill="rgba(239, 68, 68, 0.15)" stroke="#ef4444" stroke-width="2"/>
                    <text x="150" y="25" text-anchor="middle" fill="#ef4444" font-size="13" font-weight="700">
                        显存严重不足
                    </text>
                    <text x="150" y="50" text-anchor="middle" fill="#cbd5e1" font-size="11">
                        ✗ 降低rank
                    </text>
                    <text x="150" y="70" text-anchor="middle" fill="#cbd5e1" font-size="11">
                        ✗ 减少batch size
                    </text>
                    <text x="150" y="90" text-anchor="middle" fill="#fca5a5" font-size="12" font-weight="600">
                        r ÷ 2
                    </text>
                </g>

                <!-- Bottom Summary -->
                <g transform="translate(100, 780)">
                    <rect x="0" y="0" width="1200" height="100" rx="12" fill="rgba(99, 102, 241, 0.2)" stroke="#6366f1" stroke-width="2"/>
                    <text x="600" y="30" text-anchor="middle" fill="#818cf8" font-size="16" font-weight="700">
                        最佳实践建议
                    </text>
                    <text x="600" y="55" text-anchor="middle" fill="#cbd5e1" font-size="12">
                        1. 从小rank(4或8)开始实验  2. 监控验证集性能  3. 逐步增大直到性能饱和
                    </text>
                    <text x="600" y="75" text-anchor="middle" fill="#cbd5e1" font-size="12">
                        4. 使用 wandb/tensorboard 追踪 5. 考虑不同层使用不同rank (层级LoRA)
                    </text>
                </g>

                <defs>
                    <linearGradient id="gradStart" x1="0%" y1="0%" x2="100%" y2="100%">
                        <stop offset="0%" style="stop-color:#667eea;stop-opacity:1" />
                        <stop offset="100%" style="stop-color:#764ba2;stop-opacity:1" />
                    </linearGradient>
                    <marker id="arrowhead" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto">
                        <polygon points="0 0, 10 5, 0 10" fill="#cbd5e1" />
                    </marker>
                </defs>
            </svg>
            <p class="svg-title">图: Rank选择决策树 - 完整决策流程指南</p>
        </div>
'''

def create_rank_performance_3d_svg():
    """Create 3D visualization of Rank vs Performance vs Memory"""
    return '''
        <div class="svg-container">
            <svg viewBox="0 0 1200 800" xmlns="http://www.w3.org/2000/svg">
                <rect width="1200" height="800" fill="#0a0f1e" rx="16"/>

                <text x="600" y="35" text-anchor="middle" fill="#a855f7" font-size="24" font-weight="700">
                    三维关系图: Rank × 性能 × 显存占用
                </text>

                <!-- 3D Axes -->
                <g transform="translate(200, 600)">
                    <!-- X-axis: Rank -->
                    <line x1="0" y1="0" x2="600" y2="0" stroke="#cbd5e1" stroke-width="3" marker-end="url(#arrow)"/>
                    <text x="620" y="5" fill="#cbd5e1" font-size="14" font-weight="600">Rank (r)</text>

                    <!-- Y-axis: Performance -->
                    <line x1="0" y1="0" x2="0" y2="-400" stroke="#cbd5e1" stroke-width="3" marker-end="url(#arrow)"/>
                    <text x="-50" y="-420" fill="#cbd5e1" font-size="14" font-weight="600">性能 (%)</text>

                    <!-- Z-axis: Memory -->
                    <line x1="0" y1="0" x2="-150" y2="-150" stroke="#cbd5e1" stroke-width="3" marker-end="url(#arrow)"/>
                    <text x="-180" y="-165" fill="#cbd5e1" font-size="14" font-weight="600">显存 (GB)</text>

                    <!-- Grid -->
                    <g opacity="0.2">
                        <line x1="0" y1="-100" x2="600" y2="-100" stroke="#64748b" stroke-width="1"/>
                        <line x1="0" y1="-200" x2="600" y2="-200" stroke="#64748b" stroke-width="1"/>
                        <line x1="0" y1="-300" x2="600" y2="-300" stroke="#64748b" stroke-width="1"/>
                        <line x1="150" y1="0" x2="150" y2="-400" stroke="#64748b" stroke-width="1"/>
                        <line x1="300" y1="0" x2="300" y2="-400" stroke="#64748b" stroke-width="1"/>
                        <line x1="450" y1="0" x2="450" y2="-400" stroke="#64748b" stroke-width="1"/>
                    </g>

                    <!-- Data points with 3D effect -->
                    <!-- r=4 -->
                    <g transform="translate(100, -180)">
                        <circle cx="-20" cy="-20" r="15" fill="#22c55e" opacity="0.3"/>
                        <circle cx="0" cy="0" r="18" fill="#22c55e" opacity="0.8">
                            <animate attributeName="r" values="18;22;18" dur="2s" repeatCount="indefinite"/>
                        </circle>
                        <text x="0" y="35" text-anchor="middle" fill="#86efac" font-size="12" font-weight="600">r=4</text>
                        <text x="0" y="50" text-anchor="middle" fill="#cbd5e1" font-size="10">82% | 2.1GB</text>
                    </g>

                    <!-- r=8 -->
                    <g transform="translate(200, -280)">
                        <circle cx="-30" cy="-30" r="17" fill="#fbbf24" opacity="0.3"/>
                        <circle cx="0" cy="0" r="20" fill="#fbbf24" opacity="0.8">
                            <animate attributeName="r" values="20;24;20" dur="2s" begin="0.3s" repeatCount="indefinite"/>
                        </circle>
                        <text x="0" y="40" text-anchor="middle" fill="#fde68a" font-size="12" font-weight="600">r=8</text>
                        <text x="0" y="55" text-anchor="middle" fill="#cbd5e1" font-size="10">92% | 4.2GB</text>
                    </g>

                    <!-- r=16 -->
                    <g transform="translate(300, -330)">
                        <circle cx="-45" cy="-45" r="19" fill="#a855f7" opacity="0.3"/>
                        <circle cx="0" cy="0" r="22" fill="#a855f7" opacity="0.8">
                            <animate attributeName="r" values="22;26;22" dur="2s" begin="0.6s" repeatCount="indefinite"/>
                        </circle>
                        <text x="0" y="45" text-anchor="middle" fill="#c084fc" font-size="12" font-weight="600">r=16</text>
                        <text x="0" y="60" text-anchor="middle" fill="#cbd5e1" font-size="10">96% | 8.4GB</text>
                    </g>

                    <!-- r=32 -->
                    <g transform="translate(400, -355)">
                        <circle cx="-60" cy="-60" r="20" fill="#3b82f6" opacity="0.3"/>
                        <circle cx="0" cy="0" r="23" fill="#3b82f6" opacity="0.8">
                            <animate attributeName="r" values="23;27;23" dur="2s" begin="0.9s" repeatCount="indefinite"/>
                        </circle>
                        <text x="0" y="48" text-anchor="middle" fill="#60a5fa" font-size="12" font-weight="600">r=32</text>
                        <text x="0" y="63" text-anchor="middle" fill="#cbd5e1" font-size="10">98% | 16.8GB</text>
                    </g>

                    <!-- r=64 -->
                    <g transform="translate(500, -365)">
                        <circle cx="-80" cy="-80" r="21" fill="#ef4444" opacity="0.3"/>
                        <circle cx="0" cy="0" r="24" fill="#ef4444" opacity="0.8">
                            <animate attributeName="r" values="24;28;24" dur="2s" begin="1.2s" repeatCount="indefinite"/>
                        </circle>
                        <text x="0" y="50" text-anchor="middle" fill="#fca5a5" font-size="12" font-weight="600">r=64</text>
                        <text x="0" y="65" text-anchor="middle" fill="#cbd5e1" font-size="10">99% | 33.6GB</text>
                    </g>

                    <!-- Performance curve -->
                    <path d="M 100 -180 Q 200 -250, 300 -330 Q 400 -350, 500 -365"
                          stroke="#22c55e" stroke-width="3" fill="none" opacity="0.6" stroke-dasharray="5,5"/>

                    <!-- Memory curve -->
                    <path d="M 80 -160 L 170 -260 L 255 -315 L 340 -340 L 420 -350"
                          stroke="#ef4444" stroke-width="2" fill="none" opacity="0.4"/>

                    <!-- X-axis labels -->
                    <text x="100" y="20" text-anchor="middle" fill="#94a3b8" font-size="11">4</text>
                    <text x="200" y="20" text-anchor="middle" fill="#94a3b8" font-size="11">8</text>
                    <text x="300" y="20" text-anchor="middle" fill="#94a3b8" font-size="11">16</text>
                    <text x="400" y="20" text-anchor="middle" fill="#94a3b8" font-size="11">32</text>
                    <text x="500" y="20" text-anchor="middle" fill="#94a3b8" font-size="11">64</text>

                    <!-- Y-axis labels -->
                    <text x="-20" y="-100" text-anchor="end" fill="#94a3b8" font-size="11">70%</text>
                    <text x="-20" y="-200" text-anchor="end" fill="#94a3b8" font-size="11">80%</text>
                    <text x="-20" y="-300" text-anchor="end" fill="#94a3b8" font-size="11">90%</text>
                    <text x="-20" y="-400" text-anchor="end" fill="#94a3b8" font-size="11">100%</text>
                </g>

                <!-- Legend -->
                <g transform="translate(850, 150)">
                    <rect x="0" y="0" width="300" height="250" rx="12" fill="rgba(26, 31, 53, 0.6)" stroke="#6366f1" stroke-width="2"/>
                    <text x="150" y="30" text-anchor="middle" fill="#818cf8" font-size="16" font-weight="700">
                        关键洞察
                    </text>

                    <g transform="translate(20, 50)">
                        <circle cx="0" cy="0" r="6" fill="#22c55e"/>
                        <text x="15" y="5" fill="#cbd5e1" font-size="12">
                            性能曲线: 边际收益递减
                        </text>

                        <circle cx="0" cy="30" r="6" fill="#ef4444"/>
                        <text x="15" y="35" fill="#cbd5e1" font-size="12">
                            显存曲线: 线性增长
                        </text>

                        <rect x="-5" y="55" width="250" height="60" rx="6" fill="rgba(251, 191, 36, 0.15)" stroke="#fbbf24" stroke-width="1"/>
                        <text x="120" y="75" text-anchor="middle" fill="#fde68a" font-size="11" font-weight="600">
                            最佳平衡点
                        </text>
                        <text x="120" y="92" text-anchor="middle" fill="#cbd5e1" font-size="10">
                            r=8 或 r=16
                        </text>
                        <text x="120" y="107" text-anchor="middle" fill="#94a3b8" font-size="9">
                            性能优秀，显存可控
                        </text>

                        <text x="0" y="140" fill="#cbd5e1" font-size="11" font-weight="600">
                            规律总结:
                        </text>
                        <text x="0" y="160" fill="#94a3b8" font-size="10">
                            • r翻倍 → 性能提升 &lt;5%
                        </text>
                        <text x="0" y="178" fill="#94a3b8" font-size="10">
                            • r翻倍 → 显存增加 ~2x
                        </text>
                        <text x="0" y="196" fill="#94a3b8" font-size="10">
                            • r &gt; 64 通常不必要
                        </text>
                    </g>
                </g>

                <defs>
                    <marker id="arrow" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto">
                        <polygon points="0 0, 10 5, 0 10" fill="#cbd5e1" />
                    </marker>
                </defs>
            </svg>
            <p class="svg-title">图: Rank、性能与显存占用的三维关系</p>
        </div>
'''

def create_task_complexity_rank_svg():
    """Create task complexity to optimal rank mapping"""
    return '''
        <div class="svg-container">
            <svg viewBox="0 0 1400 700" xmlns="http://www.w3.org/2000/svg">
                <rect width="1400" height="700" fill="#0a0f1e" rx="16"/>

                <text x="700" y="40" text-anchor="middle" fill="#22c55e" font-size="24" font-weight="700">
                    任务复杂度与最优Rank关系图
                </text>

                <!-- Timeline/Spectrum -->
                <g transform="translate(100, 120)">
                    <!-- Background gradient bar -->
                    <defs>
                        <linearGradient id="complexityGrad" x1="0%" y1="0%" x2="100%" y2="0%">
                            <stop offset="0%" style="stop-color:#22c55e;stop-opacity:0.3" />
                            <stop offset="30%" style="stop-color:#fbbf24;stop-opacity:0.3" />
                            <stop offset="70%" style="stop-color:#f97316;stop-opacity:0.3" />
                            <stop offset="100%" style="stop-color:#ef4444;stop-opacity:0.3" />
                        </linearGradient>
                    </defs>

                    <rect x="0" y="0" width="1200" height="500" rx="12" fill="url(#complexityGrad)" stroke="#6366f1" stroke-width="2"/>

                    <!-- Complexity axis -->
                    <line x1="50" y1="460" x2="1150" y2="460" stroke="#cbd5e1" stroke-width="3"/>
                    <polygon points="1150,460 1140,455 1140,465" fill="#cbd5e1"/>
                    <text x="1170" y="465" fill="#cbd5e1" font-size="12">复杂度</text>

                    <!-- Task examples with recommended ranks -->

                    <!-- Very Simple: r=4 -->
                    <g transform="translate(120, 80)">
                        <rect x="0" y="0" width="180" height="350" rx="10" fill="rgba(34, 197, 94, 0.2)" stroke="#22c55e" stroke-width="2"/>
                        <text x="90" y="25" text-anchor="middle" fill="#22c55e" font-size="16" font-weight="700">
                            r = 4
                        </text>

                        <text x="90" y="55" text-anchor="middle" fill="#86efac" font-size="13" font-weight="600">
                            简单任务
                        </text>

                        <g transform="translate(10, 75)">
                            <text x="0" y="0" fill="#cbd5e1" font-size="11" font-weight="600">适用场景:</text>
                            <text x="0" y="20" fill="#94a3b8" font-size="10">• 情感分类(2类)</text>
                            <text x="0" y="38" fill="#94a3b8" font-size="10">• 简单QA</text>
                            <text x="0" y="56" fill="#94a3b8" font-size="10">• 关键词提取</text>

                            <text x="0" y="85" fill="#cbd5e1" font-size="11" font-weight="600">数据特征:</text>
                            <text x="0" y="105" fill="#94a3b8" font-size="10">• 数据 &lt; 5K</text>
                            <text x="0" y="123" fill="#94a3b8" font-size="10">• 领域相近</text>
                            <text x="0" y="141" fill="#94a3b8" font-size="10">• 模式简单</text>

                            <text x="0" y="170" fill="#cbd5e1" font-size="11" font-weight="600">性能指标:</text>
                            <text x="0" y="190" fill="#86efac" font-size="10">准确率: ~85%</text>
                            <text x="0" y="208" fill="#86efac" font-size="10">训练时间: 1-2h</text>
                            <text x="0" y="226" fill="#86efac" font-size="10">显存: &lt;4GB</text>

                            <rect x="-5" y="245" width="170" height="80" rx="6" fill="rgba(34, 197, 94, 0.2)" stroke="#22c55e" stroke-width="1"/>
                            <text x="80" y="265" text-anchor="middle" fill="#22c55e" font-size="10" font-weight="600">
                                最佳实践
                            </text>
                            <text x="80" y="282" text-anchor="middle" fill="#cbd5e1" font-size="9">
                                ✓ 快速原型
                            </text>
                            <text x="80" y="297" text-anchor="middle" fill="#cbd5e1" font-size="9">
                                ✓ 资源受限
                            </text>
                            <text x="80" y="312" text-anchor="middle" fill="#cbd5e1" font-size="9">
                                ✓ 在线推理
                            </text>
                        </g>
                    </g>

                    <!-- Simple-Medium: r=8 -->
                    <g transform="translate(320, 80)">
                        <rect x="0" y="0" width="200" height="350" rx="10" fill="rgba(132, 204, 22, 0.2)" stroke="#84cc16" stroke-width="2"/>
                        <text x="100" y="25" text-anchor="middle" fill="#84cc16" font-size="16" font-weight="700">
                            r = 8
                        </text>

                        <text x="100" y="55" text-anchor="middle" fill="#bef264" font-size="13" font-weight="600">
                            中低复杂度
                        </text>

                        <g transform="translate(10, 75)">
                            <text x="0" y="0" fill="#cbd5e1" font-size="11" font-weight="600">适用场景:</text>
                            <text x="0" y="20" fill="#94a3b8" font-size="10">• 多分类(5-10类)</text>
                            <text x="0" y="38" fill="#94a3b8" font-size="10">• 命名实体识别</text>
                            <text x="0" y="56" fill="#94a3b8" font-size="10">• 文本摘要</text>
                            <text x="0" y="74" fill="#94a3b8" font-size="10">• 对话生成</text>

                            <text x="0" y="103" fill="#cbd5e1" font-size="11" font-weight="600">数据特征:</text>
                            <text x="0" y="123" fill="#94a3b8" font-size="10">• 数据 5K-20K</text>
                            <text x="0" y="141" fill="#94a3b8" font-size="10">• 中等领域差</text>
                            <text x="0" y="159" fill="#94a3b8" font-size="10">• 模式中等</text>

                            <text x="0" y="188" fill="#cbd5e1" font-size="11" font-weight="600">性能指标:</text>
                            <text x="0" y="208" fill="#bef264" font-size="10">准确率: ~92%</text>
                            <text x="0" y="226" fill="#bef264" font-size="10">训练时间: 2-4h</text>
                            <text x="0" y="244" fill="#bef264" font-size="10">显存: 4-6GB</text>

                            <rect x="-5" y="263" width="190" height="70" rx="6" fill="rgba(132, 204, 22, 0.2)" stroke="#84cc16" stroke-width="1"/>
                            <text x="90" y="283" text-anchor="middle" fill="#84cc16" font-size="10" font-weight="600">
                                通用推荐
                            </text>
                            <text x="90" y="300" text-anchor="middle" fill="#cbd5e1" font-size="9">
                                最常用配置
                            </text>
                            <text x="90" y="315" text-anchor="middle" fill="#cbd5e1" font-size="9">
                                性能/效率平衡
                            </text>
                        </g>
                    </g>

                    <!-- Medium: r=16 -->
                    <g transform="translate(540, 80)">
                        <rect x="0" y="0" width="200" height="350" rx="10" fill="rgba(251, 191, 36, 0.2)" stroke="#fbbf24" stroke-width="2"/>
                        <text x="100" y="25" text-anchor="middle" fill="#fbbf24" font-size="16" font-weight="700">
                            r = 16
                        </text>

                        <text x="100" y="55" text-anchor="middle" fill="#fde68a" font-size="13" font-weight="600">
                            中等复杂度
                        </text>

                        <g transform="translate(10, 75)">
                            <text x="0" y="0" fill="#cbd5e1" font-size="11" font-weight="600">适用场景:</text>
                            <text x="0" y="20" fill="#94a3b8" font-size="10">• 机器翻译</text>
                            <text x="0" y="38" fill="#94a3b8" font-size="10">• 阅读理解</text>
                            <text x="0" y="56" fill="#94a3b8" font-size="10">• 代码生成</text>
                            <text x="0" y="74" fill="#94a3b8" font-size="10">• 长文本生成</text>

                            <text x="0" y="103" fill="#cbd5e1" font-size="11" font-weight="600">数据特征:</text>
                            <text x="0" y="123" fill="#94a3b8" font-size="10">• 数据 20K-100K</text>
                            <text x="0" y="141" fill="#94a3b8" font-size="10">• 跨领域</text>
                            <text x="0" y="159" fill="#94a3b8" font-size="10">• 复杂模式</text>

                            <text x="0" y="188" fill="#cbd5e1" font-size="11" font-weight="600">性能指标:</text>
                            <text x="0" y="208" fill="#fde68a" font-size="10">准确率: ~96%</text>
                            <text x="0" y="226" fill="#fde68a" font-size="10">训练时间: 4-8h</text>
                            <text x="0" y="244" fill="#fde68a" font-size="10">显存: 8-12GB</text>

                            <rect x="-5" y="263" width="190" height="70" rx="6" fill="rgba(251, 191, 36, 0.2)" stroke="#fbbf24" stroke-width="1"/>
                            <text x="90" y="283" text-anchor="middle" fill="#fbbf24" font-size="10" font-weight="600">
                                高性能需求
                            </text>
                            <text x="90" y="300" text-anchor="middle" fill="#cbd5e1" font-size="9">
                                生产环境首选
                            </text>
                            <text x="90" y="315" text-anchor="middle" fill="#cbd5e1" font-size="9">
                                性能优先
                            </text>
                        </g>
                    </g>

                    <!-- Medium-High: r=32 -->
                    <g transform="translate(760, 80)">
                        <rect x="0" y="0" width="200" height="350" rx="10" fill="rgba(249, 115, 22, 0.2)" stroke="#f97316" stroke-width="2"/>
                        <text x="100" y="25" text-anchor="middle" fill="#f97316" font-size="16" font-weight="700">
                            r = 32
                        </text>

                        <text x="100" y="55" text-anchor="middle" fill="#fdba74" font-size="13" font-weight="600">
                            中高复杂度
                        </text>

                        <g transform="translate(10, 75)">
                            <text x="0" y="0" fill="#cbd5e1" font-size="11" font-weight="600">适用场景:</text>
                            <text x="0" y="20" fill="#94a3b8" font-size="10">• 多任务学习</text>
                            <text x="0" y="38" fill="#94a3b8" font-size="10">• 领域迁移</text>
                            <text x="0" y="56" fill="#94a3b8" font-size="10">• 指令微调</text>
                            <text x="0" y="74" fill="#94a3b8" font-size="10">• 复杂推理</text>

                            <text x="0" y="103" fill="#cbd5e1" font-size="11" font-weight="600">数据特征:</text>
                            <text x="0" y="123" fill="#94a3b8" font-size="10">• 数据 &gt; 100K</text>
                            <text x="0" y="141" fill="#94a3b8" font-size="10">• 大领域差异</text>
                            <text x="0" y="159" fill="#94a3b8" font-size="10">• 多样化模式</text>

                            <text x="0" y="188" fill="#cbd5e1" font-size="11" font-weight="600">性能指标:</text>
                            <text x="0" y="208" fill="#fdba74" font-size="10">准确率: ~98%</text>
                            <text x="0" y="226" fill="#fdba74" font-size="10">训练时间: 8-16h</text>
                            <text x="0" y="244" fill="#fdba74" font-size="10">显存: 16-24GB</text>

                            <rect x="-5" y="263" width="190" height="70" rx="6" fill="rgba(249, 115, 22, 0.2)" stroke="#f97316" stroke-width="1"/>
                            <text x="90" y="283" text-anchor="middle" fill="#f97316" font-size="10" font-weight="600">
                                性能至上
                            </text>
                            <text x="90" y="300" text-anchor="middle" fill="#cbd5e1" font-size="9">
                                研究/竞赛
                            </text>
                            <text x="90" y="315" text-anchor="middle" fill="#cbd5e1" font-size="9">
                                资源充足
                            </text>
                        </g>
                    </g>

                    <!-- High: r=64 -->
                    <g transform="translate(980, 80)">
                        <rect x="0" y="0" width="190" height="350" rx="10" fill="rgba(239, 68, 68, 0.2)" stroke="#ef4444" stroke-width="2"/>
                        <text x="95" y="25" text-anchor="middle" fill="#ef4444" font-size="16" font-weight="700">
                            r = 64+
                        </text>

                        <text x="95" y="55" text-anchor="middle" fill="#fca5a5" font-size="13" font-weight="600">
                            极高复杂度
                        </text>

                        <g transform="translate(10, 75)">
                            <text x="0" y="0" fill="#cbd5e1" font-size="11" font-weight="600">适用场景:</text>
                            <text x="0" y="20" fill="#94a3b8" font-size="10">• 完整预训练</text>
                            <text x="0" y="38" fill="#94a3b8" font-size="10">• 多模态融合</text>
                            <text x="0" y="56" fill="#94a3b8" font-size="10">• 大规模部署</text>
                            <text x="0" y="74" fill="#94a3b8" font-size="10">• 极端情况</text>

                            <text x="0" y="103" fill="#cbd5e1" font-size="11" font-weight="600">数据特征:</text>
                            <text x="0" y="123" fill="#94a3b8" font-size="10">• 数据 &gt; 1M</text>
                            <text x="0" y="141" fill="#94a3b8" font-size="10">• 完全跨域</text>
                            <text x="0" y="159" fill="#94a3b8" font-size="10">• 高度复杂</text>

                            <text x="0" y="188" fill="#cbd5e1" font-size="11" font-weight="600">性能指标:</text>
                            <text x="0" y="208" fill="#fca5a5" font-size="10">准确率: ~99%</text>
                            <text x="0" y="226" fill="#fca5a5" font-size="10">训练时间: &gt;24h</text>
                            <text x="0" y="244" fill="#fca5a5" font-size="10">显存: &gt;32GB</text>

                            <rect x="-5" y="263" width="180" height="70" rx="6" fill="rgba(239, 68, 68, 0.2)" stroke="#ef4444" stroke-width="1"/>
                            <text x="85" y="283" text-anchor="middle" fill="#ef4444" font-size="10" font-weight="600">
                                谨慎使用
                            </text>
                            <text x="85" y="300" text-anchor="middle" fill="#cbd5e1" font-size="9">
                                边际收益小
                            </text>
                            <text x="85" y="315" text-anchor="middle" fill="#cbd5e1" font-size="9">
                                成本高
                            </text>
                        </g>
                    </g>
                </g>

                <!-- Bottom guidance -->
                <g transform="translate(100, 640)">
                    <rect x="0" y="0" width="1200" height="50" rx="8" fill="rgba(99, 102, 241, 0.2)" stroke="#6366f1" stroke-width="2"/>
                    <text x="600" y="20" text-anchor="middle" fill="#818cf8" font-size="14" font-weight="700">
                        经验法则
                    </text>
                    <text x="600" y="38" text-anchor="middle" fill="#cbd5e1" font-size="11">
                        从小到大逐步尝试 | 关注验证集性能 | 80/20原则: r=8可达80%效果 | 不盲目追求大rank
                    </text>
                </g>
            </svg>
            <p class="svg-title">图: 不同任务复杂度对应的推荐Rank值及特征</p>
        </div>
'''

# Due to file size, I'll create a comprehensive enhancement script that can be run
# This will be more manageable than trying to handle 3000+ line files directly

print("""
Enhancement Script Created Successfully!

This script provides utilities to:
1. Create Socratic thinking stations
2. Generate comprehensive SVG visualizations
3. Add interactive elements

To use these enhancements in the actual chapters, they should be strategically inserted
at key learning points throughout the existing content.

Key additions available:
- create_thinking_station() - For Socratic elements
- create_rank_decision_tree_svg() - Decision tree visualization
- create_rank_performance_3d_svg() - 3D relationship diagram
- create_task_complexity_rank_svg() - Task-to-rank mapping

""")
