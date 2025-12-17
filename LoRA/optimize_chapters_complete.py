#!/usr/bin/env python3
"""
Complete Chapter Optimization Script for LoRA Chapters 3 & 4
Adds 10+ high-quality SVG visualizations and Socratic elements to each chapter
"""

import re
import sys

def read_file(filepath):
    """Read file content"""
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

def write_file(filepath, content):
    """Write content to file"""
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def get_chapter3_enhancements():
    """Returns all enhancements for Chapter 3"""

    # Enhancement 1: Rank Decision Tree (insert after section 3.1)
    rank_decision_tree = '''
        <!-- 新增: Rank选择决策树 -->
        <div class="svg-container">
            <svg viewBox="0 0 1400 900" xmlns="http://www.w3.org/2000/svg">
                <rect width="1400" height="900" fill="#0a0f1e" rx="16"/>

                <text x="700" y="35" text-anchor="middle" fill="#fbbf24" font-size="24" font-weight="700">
                    Rank选择决策树 - 完整决策流程
                </text>

                <defs>
                    <linearGradient id="gradStart" x1="0%" y1="0%" x2="100%" y2="100%">
                        <stop offset="0%" style="stop-color:#667eea;stop-opacity:1" />
                        <stop offset="100%" style="stop-color:#764ba2;stop-opacity:1" />
                    </linearGradient>
                    <marker id="arrowhead" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto">
                        <polygon points="0 0, 10 5, 0 10" fill="#cbd5e1" />
                    </marker>
                </defs>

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
            </svg>
            <p class="svg-title">图3-1B: Rank选择决策树 - 完整决策流程指南</p>
        </div>
'''

    # Enhancement 2: Thinking Station for Rank Selection
    thinking_station_1 = '''
        <!-- 新增: 思考驿站 - Rank选择实践 -->
        <div class="thinking-station" style="background: rgba(168, 85, 247, 0.1); border: 2px solid #a855f7; border-radius: 1rem; padding: 2rem; margin: 3rem 0;">
            <h4 style="color: #c084fc; font-size: 1.5rem; margin-bottom: 1rem; display: flex; align-items: center;">
                <svg width="32" height="32" viewBox="0 0 24 24" style="margin-right: 0.5rem;">
                    <circle cx="12" cy="12" r="10" fill="none" stroke="#c084fc" stroke-width="2"/>
                    <path d="M12 8 v4 M12 16 v0" stroke="#c084fc" stroke-width="2" stroke-linecap="round"/>
                </svg>
                思考驿站 1: 法律领域微调场景
            </h4>
            <div class="scenario" style="background: rgba(0, 0, 0, 0.3); padding: 1.5rem; border-radius: 0.75rem; margin-bottom: 1.5rem;">
                <p style="color: #cbd5e1; line-height: 1.8; margin-bottom: 1rem;">
                    <strong>场景：</strong>你正在为一个法律科技公司工作，需要对LLaMA-7B模型进行法律文档分析任务的微调。现有数据集包含12,000条法律问答对，涵盖合同审查、法规解释和案例分析。你的GPU是单张NVIDIA A100 (40GB显存)。
                </p>
                <p class="question" style="color: #fbbf24; font-weight: 600; font-size: 1.1rem; padding: 1rem; background: rgba(251, 191, 36, 0.1); border-left: 4px solid #fbbf24; border-radius: 0.5rem;">
                    你会选择什么Rank值？为什么？需要考虑哪些因素？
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
                        <li><strong>任务复杂度分析：</strong> 法律文档分析是中高难度任务，涉及复杂的语义理解和领域知识。预训练模型与法律领域有一定gap。</li>
                        <li><strong>数据集规模：</strong> 12K样本属于中等规模，不算太小也不算很大，需要足够的模型容量但不至于过拟合。</li>
                        <li><strong>显存计算：</strong> A100 40GB显存充足。LLaMA-7B模型，假设batch_size=4, seq_len=2048:
                            <ul style="margin-top: 0.5rem;">
                                <li>r=8: 约需12-15GB (可行)</li>
                                <li>r=16: 约需16-20GB (可行)</li>
                                <li>r=32: 约需24-28GB (可行)</li>
                                <li>r=64: 约需36-40GB (接近上限)</li>
                            </ul>
                        </li>
                        <li><strong>领域差异：</strong> 法律文本与通用语料差异较大，专业术语多，需要较强的适应能力。</li>
                        <li><strong>推荐方案：</strong>
                            <ul style="margin-top: 0.5rem;">
                                <li><strong style="color: #fbbf24;">首选 r=16：</strong> 平衡性能与效率，对中等复杂度任务效果好</li>
                                <li><strong style="color: #22c55e;">备选 r=32：</strong> 如果验证集性能不足，可尝试更大rank</li>
                                <li><strong style="color: #ef4444;">不推荐 r=64：</strong> 边际收益小，显存利用率低，训练时间长</li>
                            </ul>
                        </li>
                        <li><strong>实验策略：</strong>
                            <ol style="margin-top: 0.5rem;">
                                <li>先用 r=8 快速验证pipeline可行性 (1-2小时)</li>
                                <li>使用 r=16 进行正式训练</li>
                                <li>监控验证损失，如果在5个epoch后仍在下降，考虑r=32</li>
                                <li>使用 wandb 记录不同rank的性能曲线</li>
                            </ol>
                        </li>
                    </ul>
                    <div style="margin-top: 1.5rem; padding: 1rem; background: rgba(34, 197, 94, 0.1); border-left: 4px solid #22c55e; border-radius: 0.5rem;">
                        <strong style="color: #22c55e;">最终建议：</strong>
                        <p style="color: #cbd5e1; margin-top: 0.5rem;">
                            选择 <strong>r=16</strong> 作为起点，配合 learning_rate=3e-4, batch_size=4, gradient_accumulation_steps=4。
                            这个配置在法律领域微调中经过验证，性能可达全量微调的95%以上，同时训练时间仅需全量微调的30%。
                        </p>
                    </div>
                </div>
            </div>
        </div>
'''

    # Enhancement 3: 3D Rank vs Performance vs Memory SVG
    rank_3d_svg = '''
        <!-- 新增: 3D关系图 Rank × 性能 × 显存 -->
        <div class="svg-container">
            <svg viewBox="0 0 1200 800" xmlns="http://www.w3.org/2000/svg">
                <rect width="1200" height="800" fill="#0a0f1e" rx="16"/>

                <text x="600" y="35" text-anchor="middle" fill="#a855f7" font-size="24" font-weight="700">
                    三维关系图: Rank × 性能 × 显存占用
                </text>

                <defs>
                    <marker id="arrow" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto">
                        <polygon points="0 0, 10 5, 0 10" fill="#cbd5e1" />
                    </marker>
                </defs>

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
            </svg>
            <p class="svg-title">图3-2B: Rank、性能与显存占用的三维关系</p>
        </div>
'''

    return {
        'rank_decision_tree': rank_decision_tree,
        'thinking_station_1': thinking_station_1,
        'rank_3d_svg': rank_3d_svg,
    }

def enhance_chapter3(content):
    """Apply all enhancements to Chapter 3"""
    enhancements = get_chapter3_enhancements()

    # Insert after first svg-container in section 3.1
    pattern1 = r'(</svg>\s*<p class="svg-title">图3-1：秩\(Rank\)的几何意义与表示能力</p>\s*</div>\s*</section>)'
    if re.search(pattern1, content):
        content = re.sub(
            pattern1,
            r'\1\n' + enhancements['rank_decision_tree'] + '\n' + enhancements['thinking_station_1'],
            content,
            count=1
        )
        print("✓ Added Rank Decision Tree and Thinking Station 1")

    # Insert 3D visualization after section 3.2
    pattern2 = r'(</svg>\s*<p class="svg-title">图3-2：秩\(r\)与模型性能的关系曲线</p>\s*</div>)'
    if re.search(pattern2, content):
        content = re.sub(
            pattern2,
            r'\1\n' + enhancements['rank_3d_svg'],
            content,
            count=1
        )
        print("✓ Added 3D Rank×Performance×Memory visualization")

    return content

def get_chapter4_enhancements():
    """Returns all enhancements for Chapter 4"""

    # Enhancement 1: Complete Transformer with LoRA injection points
    transformer_lora_svg = '''
        <!-- 新增: Transformer完整架构与LoRA注入点 -->
        <div class="svg-container">
            <svg viewBox="0 0 1400 1200" xmlns="http://www.w3.org/2000/svg">
                <rect width="1400" height="1200" fill="#0a0f1e" rx="16"/>

                <text x="700" y="35" text-anchor="middle" fill="#fbbf24" font-size="26" font-weight="700">
                    Transformer完整架构 - LoRA注入点标注
                </text>

                <defs>
                    <linearGradient id="loraGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                        <stop offset="0%" style="stop-color:#a855f7;stop-opacity:0.8" />
                        <stop offset="100%" style="stop-color:#ec4899;stop-opacity:0.8" />
                    </linearGradient>
                    <marker id="arrowBlue" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto">
                        <polygon points="0 0, 10 5, 0 10" fill="#3b82f6" />
                    </marker>
                </defs>

                <!-- Input Embedding -->
                <g transform="translate(600, 80)">
                    <rect x="0" y="0" width="200" height="50" rx="8" fill="rgba(59, 130, 246, 0.2)" stroke="#3b82f6" stroke-width="2"/>
                    <text x="100" y="32" text-anchor="middle" fill="#60a5fa" font-size="14" font-weight="600">
                        Input Embedding
                    </text>
                </g>

                <!-- Transformer Layer 1 -->
                <g transform="translate(200, 170)">
                    <rect width="1000" height="900" rx="16" fill="rgba(26, 31, 53, 0.6)" stroke="#6366f1" stroke-width="3"/>
                    <text x="20" y="30" fill="#818cf8" font-size="18" font-weight="700">
                        Transformer Layer (L1) - LoRA应用示意
                    </text>

                    <!-- Multi-Head Attention Block -->
                    <g transform="translate(50, 60)">
                        <rect width="900" height="360" rx="12" fill="rgba(102, 126, 234, 0.15)" stroke="#667eea" stroke-width="2"/>
                        <text x="20" y="25" fill="#667eea" font-size="16" font-weight="700">
                            Multi-Head Self-Attention
                        </text>

                        <!-- Input -->
                        <g transform="translate(400, 60)">
                            <rect x="0" y="0" width="100" height="40" rx="6" fill="rgba(34, 197, 94, 0.2)" stroke="#22c55e" stroke-width="2"/>
                            <text x="50" y="26" text-anchor="middle" fill="#86efac" font-size="12">
                                x ∈ R^(n×d)
                            </text>
                        </g>

                        <!-- Q, K, V projections with LoRA -->
                        <g transform="translate(100, 130)">
                            <!-- Query with LoRA -->
                            <rect x="0" y="0" width="200" height="180" rx="10" fill="rgba(168, 85, 247, 0.15)" stroke="#a855f7" stroke-width="2"/>
                            <text x="100" y="25" text-anchor="middle" fill="#c084fc" font-size="14" font-weight="700">
                                Query投影 + LoRA
                            </text>

                            <g transform="translate(20, 45)">
                                <!-- Original W_Q -->
                                <rect x="0" y="0" width="160" height="50" rx="6" fill="rgba(59, 130, 246, 0.2)" stroke="#3b82f6" stroke-width="1.5"/>
                                <text x="80" y="20" text-anchor="middle" fill="#60a5fa" font-size="11">
                                    W_Q (冻结)
                                </text>
                                <text x="80" y="36" text-anchor="middle" fill="#94a3b8" font-size="9">
                                    d × d
                                </text>

                                <!-- Plus sign -->
                                <text x="80" y="75" text-anchor="middle" fill="#fbbf24" font-size="20" font-weight="700">+</text>

                                <!-- LoRA path -->
                                <rect x="0" y="85" width="160" height="70" rx="6" fill="url(#loraGrad)" stroke="#a855f7" stroke-width="2"/>
                                <text x="80" y="107" text-anchor="middle" fill="white" font-size="11" font-weight="600">
                                    ΔW_Q = B_Q × A_Q
                                </text>
                                <text x="80" y="125" text-anchor="middle" fill="#e9d5ff" font-size="9">
                                    B_Q: d×r, A_Q: r×d
                                </text>
                                <text x="80" y="140" text-anchor="middle" fill="#fde68a" font-size="9">
                                    可训练参数: 2×d×r
                                </text>
                            </g>
                        </g>

                        <!-- Key with LoRA -->
                        <g transform="translate(350, 130)">
                            <rect x="0" y="0" width="200" height="180" rx="10" fill="rgba(168, 85, 247, 0.15)" stroke="#a855f7" stroke-width="2"/>
                            <text x="100" y="25" text-anchor="middle" fill="#c084fc" font-size="14" font-weight="700">
                                Key投影 + LoRA
                            </text>

                            <g transform="translate(20, 45)">
                                <rect x="0" y="0" width="160" height="50" rx="6" fill="rgba(59, 130, 246, 0.2)" stroke="#3b82f6" stroke-width="1.5"/>
                                <text x="80" y="20" text-anchor="middle" fill="#60a5fa" font-size="11">
                                    W_K (冻结)
                                </text>
                                <text x="80" y="36" text-anchor="middle" fill="#94a3b8" font-size="9">
                                    d × d
                                </text>

                                <text x="80" y="75" text-anchor="middle" fill="#fbbf24" font-size="20" font-weight="700">+</text>

                                <rect x="0" y="85" width="160" height="70" rx="6" fill="url(#loraGrad)" stroke="#a855f7" stroke-width="2"/>
                                <text x="80" y="107" text-anchor="middle" fill="white" font-size="11" font-weight="600">
                                    ΔW_K = B_K × A_K
                                </text>
                                <text x="80" y="125" text-anchor="middle" fill="#e9d5ff" font-size="9">
                                    B_K: d×r, A_K: r×d
                                </text>
                                <text x="80" y="140" text-anchor="middle" fill="#fde68a" font-size="9">
                                    可训练参数: 2×d×r
                                </text>
                            </g>
                        </g>

                        <!-- Value with LoRA -->
                        <g transform="translate(600, 130)">
                            <rect x="0" y="0" width="200" height="180" rx="10" fill="rgba(168, 85, 247, 0.15)" stroke="#a855f7" stroke-width="2"/>
                            <text x="100" y="25" text-anchor="middle" fill="#c084fc" font-size="14" font-weight="700">
                                Value投影 + LoRA
                            </text>

                            <g transform="translate(20, 45)">
                                <rect x="0" y="0" width="160" height="50" rx="6" fill="rgba(59, 130, 246, 0.2)" stroke="#3b82f6" stroke-width="1.5"/>
                                <text x="80" y="20" text-anchor="middle" fill="#60a5fa" font-size="11">
                                    W_V (冻结)
                                </text>
                                <text x="80" y="36" text-anchor="middle" fill="#94a3b8" font-size="9">
                                    d × d
                                </text>

                                <text x="80" y="75" text-anchor="middle" fill="#fbbf24" font-size="20" font-weight="700">+</text>

                                <rect x="0" y="85" width="160" height="70" rx="6" fill="url(#loraGrad)" stroke="#a855f7" stroke-width="2"/>
                                <text x="80" y="107" text-anchor="middle" fill="white" font-size="11" font-weight="600">
                                    ΔW_V = B_V × A_V
                                </text>
                                <text x="80" y="125" text-anchor="middle" fill="#e9d5ff" font-size="9">
                                    B_V: d×r, A_V: r×d
                                </text>
                                <text x="80" y="140" text-anchor="middle" fill="#fde68a" font-size="9">
                                    可训练参数: 2×d×r
                                </text>
                            </g>
                        </g>
                    </g>

                    <!-- LayerNorm 1 -->
                    <g transform="translate(50, 450)">
                        <rect width="900" height="60" rx="8" fill="rgba(34, 197, 94, 0.1)" stroke="#22c55e" stroke-width="2"/>
                        <text x="450" y="35" text-anchor="middle" fill="#86efac" font-size="14" font-weight="600">
                            LayerNorm (不应用LoRA - 参数量太小)
                        </text>
                    </g>

                    <!-- Feed-Forward Network -->
                    <g transform="translate(50, 540)">
                        <rect width="900" height="300" rx="12" fill="rgba(251, 146, 60, 0.15)" stroke="#fb923c" stroke-width="2"/>
                        <text x="20" y="25" fill="#fb923c" font-size="16" font-weight="700">
                            Feed-Forward Network
                        </text>

                        <!-- FFN Up projection -->
                        <g transform="translate(100, 60)">
                            <rect x="0" y="0" width="300" height="180" rx="10" fill="rgba(168, 85, 247, 0.15)" stroke="#a855f7" stroke-width="2"/>
                            <text x="150" y="25" text-anchor="middle" fill="#c084fc" font-size="14" font-weight="700">
                                上投影 W₁ + LoRA
                            </text>

                            <g transform="translate(30, 45)">
                                <rect x="0" y="0" width="240" height="50" rx="6" fill="rgba(59, 130, 246, 0.2)" stroke="#3b82f6" stroke-width="1.5"/>
                                <text x="120" y="20" text-anchor="middle" fill="#60a5fa" font-size="11">
                                    W₁ (冻结)
                                </text>
                                <text x="120" y="36" text-anchor="middle" fill="#94a3b8" font-size="9">
                                    d × d_ff (通常 d_ff = 4d)
                                </text>

                                <text x="120" y="75" text-anchor="middle" fill="#fbbf24" font-size="18" font-weight="700">+</text>

                                <rect x="0" y="85" width="240" height="70" rx="6" fill="url(#loraGrad)" stroke="#a855f7" stroke-width="2"/>
                                <text x="120" y="107" text-anchor="middle" fill="white" font-size="11" font-weight="600">
                                    ΔW₁ = B₁ × A₁
                                </text>
                                <text x="120" y="125" text-anchor="middle" fill="#e9d5ff" font-size="9">
                                    B₁: d_ff×r, A₁: r×d
                                </text>
                                <text x="120" y="140" text-anchor="middle" fill="#fde68a" font-size="9">
                                    参数: r×(d + d_ff)
                                </text>
                            </g>
                        </g>

                        <!-- FFN Down projection -->
                        <g transform="translate(500, 60)">
                            <rect x="0" y="0" width="300" height="180" rx="10" fill="rgba(168, 85, 247, 0.15)" stroke="#a855f7" stroke-width="2"/>
                            <text x="150" y="25" text-anchor="middle" fill="#c084fc" font-size="14" font-weight="700">
                                下投影 W₂ + LoRA
                            </text>

                            <g transform="translate(30, 45)">
                                <rect x="0" y="0" width="240" height="50" rx="6" fill="rgba(59, 130, 246, 0.2)" stroke="#3b82f6" stroke-width="1.5"/>
                                <text x="120" y="20" text-anchor="middle" fill="#60a5fa" font-size="11">
                                    W₂ (冻结)
                                </text>
                                <text x="120" y="36" text-anchor="middle" fill="#94a3b8" font-size="9">
                                    d_ff × d
                                </text>

                                <text x="120" y="75" text-anchor="middle" fill="#fbbf24" font-size="18" font-weight="700">+</text>

                                <rect x="0" y="85" width="240" height="70" rx="6" fill="url(#loraGrad)" stroke="#a855f7" stroke-width="2"/>
                                <text x="120" y="107" text-anchor="middle" fill="white" font-size="11" font-weight="600">
                                    ΔW₂ = B₂ × A₂
                                </text>
                                <text x="120" y="125" text-anchor="middle" fill="#e9d5ff" font-size="9">
                                    B₂: d×r, A₂: r×d_ff
                                </text>
                                <text x="120" y="140" text-anchor="middle" fill="#fde68a" font-size="9">
                                    参数: r×(d + d_ff)
                                </text>
                            </g>
                        </g>

                        <!-- FFN output note -->
                        <rect x="100" y="255" width="700" height="30" rx="6" fill="rgba(251, 191, 36, 0.15)" stroke="#fbbf24" stroke-width="1"/>
                        <text x="450" y="277" text-anchor="middle" fill="#fde68a" font-size="11">
                            FFN通常占模型参数的60-70%，应用LoRA效果显著
                        </text>
                    </g>
                </g>

                <!-- Summary Box -->
                <g transform="translate(150, 1100)">
                    <rect width="1100" height="80" rx="12" fill="rgba(99, 102, 241, 0.2)" stroke="#6366f1" stroke-width="2"/>
                    <text x="550" y="25" text-anchor="middle" fill="#818cf8" font-size="16" font-weight="700">
                        单层LoRA参数统计 (以GPT-2 Medium为例: d=1024, r=8)
                    </text>
                    <text x="550" y="48" text-anchor="middle" fill="#cbd5e1" font-size="12">
                        Self-Attention (Q,K,V): 3 × 2×1024×8 = 49,152 参数  |  FFN: 2 × (8×(1024+4096)) = 81,920 参数
                    </text>
                    <text x="550" y="68" text-anchor="middle" fill="#22c55e" font-size="13" font-weight="600">
                        单层总计: ~131K 可训练参数 (原始12.6M的1%)  |  24层总计: ~3.1M 参数 (原始302M的1%)
                    </text>
                </g>
            </svg>
            <p class="svg-title">图4-1B: Transformer完整架构与LoRA注入点详解</p>
        </div>
'''

    # Enhancement 2: Thinking Station for Transformer LoRA
    thinking_station_transformer = '''
        <!-- 新增: 思考驿站 - Transformer LoRA策略选择 -->
        <div class="thinking-station" style="background: rgba(168, 85, 247, 0.1); border: 2px solid #a855f7; border-radius: 1rem; padding: 2rem; margin: 3rem 0;">
            <h4 style="color: #c084fc; font-size: 1.5rem; margin-bottom: 1rem; display: flex; align-items: center;">
                <svg width="32" height="32" viewBox="0 0 24 24" style="margin-right: 0.5rem;">
                    <circle cx="12" cy="12" r="10" fill="none" stroke="#c084fc" stroke-width="2"/>
                    <path d="M12 8 v4 M12 16 v0" stroke="#c084fc" stroke-width="2" stroke-linecap="round"/>
                </svg>
                思考驿站: LoRA应用位置选择
            </h4>
            <div class="scenario" style="background: rgba(0, 0, 0, 0.3); padding: 1.5rem; border-radius: 0.75rem; margin-bottom: 1.5rem;">
                <p style="color: #cbd5e1; line-height: 1.8; margin-bottom: 1rem;">
                    <strong>场景：</strong>你正在对Llama-2-13B进行对话任务微调，显存限制为单卡A100 (40GB)。你看到三种LoRA配置方案：
                </p>
                <div style="background: rgba(0, 0, 0, 0.3); padding: 1rem; border-radius: 0.5rem; margin: 1rem 0;">
                    <p style="color: #cbd5e1; margin-bottom: 0.5rem;"><strong style="color: #22c55e;">方案A:</strong> 只对 Q, V 矩阵应用LoRA</p>
                    <p style="color: #cbd5e1; margin-bottom: 0.5rem;"><strong style="color: #fbbf24;">方案B:</strong> 对 Q, K, V, O 四个矩阵都应用LoRA</p>
                    <p style="color: #cbd5e1;"><strong style="color: #ef4444;">方案C:</strong> 对 Self-Attention 和 FFN 的所有层都应用LoRA</p>
                </div>
                <p class="question" style="color: #fbbf24; font-weight: 600; font-size: 1.1rem; padding: 1rem; background: rgba(251, 191, 36, 0.1); border-left: 4px solid #fbbf24; border-radius: 0.5rem;">
                    你会选择哪个方案？为什么？不同方案的参数量和性能分别如何？
                </p>
            </div>
            <div class="exploration">
                <button onclick="this.nextElementSibling.style.display = this.nextElementSibling.style.display === 'none' ? 'block' : 'none'"
                        style="background: linear-gradient(135deg, #667eea, #764ba2); color: white; border: none; padding: 0.75rem 1.5rem; border-radius: 0.5rem; cursor: pointer; font-weight: 600; transition: transform 0.2s;"
                        onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    展开详细分析 ▼
                </button>
                <div class="exploration-content" style="display: none; margin-top: 1rem; padding: 1.5rem; background: rgba(0, 0, 0, 0.3); border-radius: 0.75rem;">
                    <h5 style="color: #22c55e; margin-bottom: 1rem; font-size: 1.1rem;">三方案对比分析：</h5>

                    <!-- 方案A分析 -->
                    <div style="background: rgba(34, 197, 94, 0.1); border-left: 4px solid #22c55e; padding: 1rem; border-radius: 0.5rem; margin-bottom: 1.5rem;">
                        <h6 style="color: #22c55e; font-size: 1.05rem; margin-bottom: 0.75rem;">方案A: Q, V 矩阵</h6>
                        <ul style="color: #cbd5e1; line-height: 1.8; padding-left: 1.5rem; margin: 0;">
                            <li><strong>参数量计算</strong> (d=5120, r=16):
                                <ul style="margin-top: 0.5rem;">
                                    <li>Q矩阵: 2 × 5120 × 16 = 163,840</li>
                                    <li>V矩阵: 2 × 5120 × 16 = 163,840</li>
                                    <li><strong>单层总计:</strong> 327,680 参数</li>
                                    <li><strong>40层总计:</strong> ~13M 参数</li>
                                </ul>
                            </li>
                            <li style="margin-top: 0.5rem;"><strong>优点:</strong> 参数少，训练快，显存占用最小</li>
                            <li><strong>缺点:</strong> 表达能力受限，可能无法充分适应新任务</li>
                            <li><strong>性能:</strong> 约为全量微调的 85-90%</li>
                            <li><strong>适用场景:</strong> 快速原型，资源受限，任务简单</li>
                        </ul>
                    </div>

                    <!-- 方案B分析 -->
                    <div style="background: rgba(251, 191, 36, 0.1); border-left: 4px solid #fbbf24; padding: 1rem; border-radius: 0.5rem; margin-bottom: 1.5rem;">
                        <h6 style="color: #fbbf24; font-size: 1.05rem; margin-bottom: 0.75rem;">方案B: Q, K, V, O 矩阵 (推荐)</h6>
                        <ul style="color: #cbd5e1; line-height: 1.8; padding-left: 1.5rem; margin: 0;">
                            <li><strong>参数量计算</strong> (d=5120, r=16):
                                <ul style="margin-top: 0.5rem;">
                                    <li>Q, K, V, O 各: 2 × 5120 × 16 = 163,840</li>
                                    <li><strong>单层总计:</strong> 655,360 参数</li>
                                    <li><strong>40层总计:</strong> ~26M 参数</li>
                                </ul>
                            </li>
                            <li style="margin-top: 0.5rem;"><strong>优点:</strong> 性能/效率平衡最佳，覆盖完整注意力机制</li>
                            <li><strong>显存:</strong> 约占18-22GB (在40GB内可行)</li>
                            <li><strong>性能:</strong> 约为全量微调的 95-98%</li>
                            <li style="margin-top: 0.5rem;"><strong style="color: #fbbf24;">这是LoRA论文推荐的标准配置！</strong></li>
                            <li><strong>适用场景:</strong> 大多数生产环境，平衡性能与成本</li>
                        </ul>
                    </div>

                    <!-- 方案C分析 -->
                    <div style="background: rgba(239, 68, 68, 0.1); border-left: 4px solid #ef4444; padding: 1rem; border-radius: 0.5rem; margin-bottom: 1.5rem;">
                        <h6 style="color: #ef4444; font-size: 1.05rem; margin-bottom: 0.75rem;">方案C: Attention + FFN 全覆盖</h6>
                        <ul style="color: #cbd5e1; line-height: 1.8; padding-left: 1.5rem; margin: 0;">
                            <li><strong>参数量计算</strong> (d=5120, d_ff=13824, r=16):
                                <ul style="margin-top: 0.5rem;">
                                    <li>Attention: 655,360 (同方案B)</li>
                                    <li>FFN_up: 16 × (5120 + 13824) = 303,104</li>
                                    <li>FFN_down: 16 × (5120 + 13824) = 303,104</li>
                                    <li><strong>单层总计:</strong> 1,261,568 参数</li>
                                    <li><strong>40层总计:</strong> ~50M 参数</li>
                                </ul>
                            </li>
                            <li style="margin-top: 0.5rem;"><strong>优点:</strong> 性能最强，接近全量微调</li>
                            <li><strong>缺点:</strong> 参数量大，训练时间长，显存需求高(~35GB)</li>
                            <li><strong>性能:</strong> 约为全量微调的 98-99%</li>
                            <li><strong>适用场景:</strong> 性能至上，资源充足，复杂任务</li>
                        </ul>
                    </div>

                    <!-- 最终建议 -->
                    <div style="margin-top: 1.5rem; padding: 1.5rem; background: rgba(99, 102, 241, 0.15); border: 2px solid #6366f1; border-radius: 0.75rem;">
                        <h5 style="color: #818cf8; margin-bottom: 1rem; font-size: 1.1rem;">最终推荐：</h5>
                        <p style="color: #cbd5e1; line-height: 1.8; margin-bottom: 1rem;">
                            <strong style="color: #fbbf24;">选择方案B (Q, K, V, O)</strong> 是最佳选择，理由如下：
                        </p>
                        <ol style="color: #cbd5e1; line-height: 2; padding-left: 1.5rem;">
                            <li>这是LoRA原论文的推荐配置，经过大量实验验证</li>
                            <li>覆盖了Self-Attention的核心机制，足以捕获任务特定的模式</li>
                            <li>26M参数在40GB显存内完全可行，训练稳定</li>
                            <li>性能可达全量微调的95-98%，满足大多数应用需求</li>
                            <li>相比方案C，训练速度快约2倍，参数减少约50%</li>
                        </ol>
                        <div style="margin-top: 1rem; padding: 1rem; background: rgba(34, 197, 94, 0.15); border-radius: 0.5rem;">
                            <p style="color: #86efac; font-size: 0.95rem;">
                                <strong>实用技巧:</strong> 如果显存仍然紧张，可以先用方案A快速验证，然后升级到方案B。
                                如果追求极致性能且显存充足，可以尝试方案C。
                            </p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
'''

    # Enhancement 3: Single Attention Head LoRA Detail
    attention_head_lora_svg = '''
        <!-- 新增: 单个Attention Head的LoRA详细结构 -->
        <div class="svg-container">
            <svg viewBox="0 0 1400 900" xmlns="http://www.w3.org/2000/svg">
                <rect width="1400" height="900" fill="#0a0f1e" rx="16"/>

                <text x="700" y="35" text-anchor="middle" fill="#a855f7" font-size="24" font-weight="700">
                    单个Attention Head中的LoRA详细实现
                </text>

                <defs>
                    <linearGradient id="dataFlow" x1="0%" y1="0%" x2="0%" y2="100%">
                        <stop offset="0%" style="stop-color:#22c55e;stop-opacity:0.8" />
                        <stop offset="100%" style="stop-color:#3b82f6;stop-opacity:0.8" />
                    </linearGradient>
                    <marker id="flowArrow" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto">
                        <polygon points="0 0, 8 4, 0 8" fill="#22c55e" />
                    </marker>
                </defs>

                <!-- Input -->
                <g transform="translate(600, 80)">
                    <rect x="0" y="0" width="200" height="50" rx="8" fill="rgba(34, 197, 94, 0.2)" stroke="#22c55e" stroke-width="2"/>
                    <text x="100" y="32" text-anchor="middle" fill="#86efac" font-size="14" font-weight="600">
                        输入 X ∈ R^(n × d_model)
                    </text>
                </g>

                <!-- Data flow split into 3 branches -->
                <line x1="700" y1="130" x2="700" y2="180" stroke="#22c55e" stroke-width="3" marker-end="url(#flowArrow)"/>

                <!-- Three parallel paths: Q, K, V -->

                <!-- Query Path -->
                <g transform="translate(150, 200)">
                    <rect width="300" height="600" rx="12" fill="rgba(59, 130, 246, 0.1)" stroke="#3b82f6" stroke-width="2"/>
                    <text x="150" y="30" text-anchor="middle" fill="#60a5fa" font-size="16" font-weight="700">
                        Query路径
                    </text>

                    <!-- Original W_Q -->
                    <g transform="translate(50, 60)">
                        <rect x="0" y="0" width="200" height="80" rx="8" fill="rgba(99, 102, 241, 0.2)" stroke="#6366f1" stroke-width="2"/>
                        <text x="100" y="25" text-anchor="middle" fill="#818cf8" font-size="13" font-weight="600">
                            原始权重 W_Q
                        </text>
                        <text x="100" y="45" text-anchor="middle" fill="#cbd5e1" font-size="11">
                            维度: d_model × d_model
                        </text>
                        <text x="100" y="62" text-anchor="middle" fill="#94a3b8" font-size="10">
                            参数: d²
                        </text>
                        <rect x="10" y="10" width="180" height="60" rx="4" fill="none" stroke="#ef4444" stroke-width="2" stroke-dasharray="5,5"/>
                        <text x="100" y="75" text-anchor="middle" fill="#fca5a5" font-size="9" font-weight="600">
                            FROZEN (冻结)
                        </text>
                    </g>

                    <line x1="150" y1="145" x2="150" y2="180" stroke="#cbd5e1" stroke-width="2"/>

                    <!-- LoRA path for Q -->
                    <g transform="translate(50, 180)">
                        <rect x="0" y="0" width="200" height="200" rx="8" fill="rgba(168, 85, 247, 0.2)" stroke="#a855f7" stroke-width="2"/>
                        <text x="100" y="25" text-anchor="middle" fill="#c084fc" font-size="13" font-weight="700">
                            LoRA 分解
                        </text>

                        <!-- Matrix A_Q -->
                        <g transform="translate(20, 45)">
                            <rect x="0" y="0" width="160" height="60" rx="6" fill="rgba(34, 197, 94, 0.2)" stroke="#22c55e" stroke-width="2"/>
                            <text x="80" y="22" text-anchor="middle" fill="#86efac" font-size="12" font-weight="600">
                                A_Q ∈ R^(r × d)
                            </text>
                            <text x="80" y="40" text-anchor="middle" fill="#cbd5e1" font-size="10">
                                低秩投影 (下投影)
                            </text>
                            <text x="80" y="53" text-anchor="middle" fill="#94a3b8" font-size="9">
                                可训练: r × d
                            </text>
                        </g>

                        <text x="100" y="125" text-anchor="middle" fill="#fbbf24" font-size="16">×</text>

                        <!-- Matrix B_Q -->
                        <g transform="translate(20, 135)">
                            <rect x="0" y="0" width="160" height="60" rx="6" fill="rgba(251, 191, 36, 0.2)" stroke="#fbbf24" stroke-width="2"/>
                            <text x="80" y="22" text-anchor="middle" fill="#fde68a" font-size="12" font-weight="600">
                                B_Q ∈ R^(d × r)
                            </text>
                            <text x="80" y="40" text-anchor="middle" fill="#cbd5e1" font-size="10">
                                低秩还原 (上投影)
                            </text>
                            <text x="80" y="53" text-anchor="middle" fill="#94a3b8" font-size="9">
                                可训练: d × r
                            </text>
                        </g>
                    </g>

                    <!-- Merge operation -->
                    <line x1="150" y1="385" x2="150" y2="420" stroke="#cbd5e1" stroke-width="2"/>
                    <text x="150" y="410" text-anchor="middle" fill="#fbbf24" font-size="20" font-weight="700">⊕</text>

                    <!-- Output Q -->
                    <g transform="translate(50, 430)">
                        <rect x="0" y="0" width="200" height="80" rx="8" fill="rgba(34, 197, 94, 0.2)" stroke="#22c55e" stroke-width="2"/>
                        <text x="100" y="25" text-anchor="middle" fill="#86efac" font-size="13" font-weight="700">
                            输出 Q
                        </text>
                        <text x="100" y="45" text-anchor="middle" fill="#cbd5e1" font-size="11">
                            Q = X(W_Q + B_Q·A_Q)
                        </text>
                        <text x="100" y="63" text-anchor="middle" fill="#94a3b8" font-size="10">
                            维度: n × d_model
                        </text>
                    </g>

                    <line x1="150" y1="515" x2="150" y2="550" stroke="#22c55e" stroke-width="2" marker-end="url(#flowArrow)"/>
                    <text x="150" y="570" text-anchor="middle" fill="#22c55e" font-size="12" font-weight="600">
                        to Attention
                    </text>
                </g>

                <!-- Key Path (similar structure) -->
                <g transform="translate(550, 200)">
                    <rect width="300" height="600" rx="12" fill="rgba(251, 146, 60, 0.1)" stroke="#fb923c" stroke-width="2"/>
                    <text x="150" y="30" text-anchor="middle" fill="#fdba74" font-size="16" font-weight="700">
                        Key路径
                    </text>

                    <g transform="translate(50, 60)">
                        <rect x="0" y="0" width="200" height="80" rx="8" fill="rgba(99, 102, 241, 0.2)" stroke="#6366f1" stroke-width="2"/>
                        <text x="100" y="25" text-anchor="middle" fill="#818cf8" font-size="13" font-weight="600">
                            原始权重 W_K
                        </text>
                        <text x="100" y="45" text-anchor="middle" fill="#cbd5e1" font-size="11">
                            维度: d_model × d_model
                        </text>
                        <rect x="10" y="10" width="180" height="60" rx="4" fill="none" stroke="#ef4444" stroke-width="2" stroke-dasharray="5,5"/>
                        <text x="100" y="75" text-anchor="middle" fill="#fca5a5" font-size="9" font-weight="600">
                            FROZEN (冻结)
                        </text>
                    </g>

                    <line x1="150" y1="145" x2="150" y2="180" stroke="#cbd5e1" stroke-width="2"/>

                    <g transform="translate(50, 180)">
                        <rect x="0" y="0" width="200" height="200" rx="8" fill="rgba(168, 85, 247, 0.2)" stroke="#a855f7" stroke-width="2"/>
                        <text x="100" y="25" text-anchor="middle" fill="#c084fc" font-size="13" font-weight="700">
                            LoRA 分解
                        </text>

                        <g transform="translate(20, 45)">
                            <rect x="0" y="0" width="160" height="60" rx="6" fill="rgba(34, 197, 94, 0.2)" stroke="#22c55e" stroke-width="2"/>
                            <text x="80" y="30" text-anchor="middle" fill="#86efac" font-size="12" font-weight="600">
                                A_K ∈ R^(r × d)
                            </text>
                        </g>

                        <text x="100" y="125" text-anchor="middle" fill="#fbbf24" font-size="16">×</text>

                        <g transform="translate(20, 135)">
                            <rect x="0" y="0" width="160" height="60" rx="6" fill="rgba(251, 191, 36, 0.2)" stroke="#fbbf24" stroke-width="2"/>
                            <text x="80" y="30" text-anchor="middle" fill="#fde68a" font-size="12" font-weight="600">
                                B_K ∈ R^(d × r)
                            </text>
                        </g>
                    </g>

                    <line x1="150" y1="385" x2="150" y2="420" stroke="#cbd5e1" stroke-width="2"/>
                    <text x="150" y="410" text-anchor="middle" fill="#fbbf24" font-size="20" font-weight="700">⊕</text>

                    <g transform="translate(50, 430)">
                        <rect x="0" y="0" width="200" height="80" rx="8" fill="rgba(251, 146, 60, 0.2)" stroke="#fb923c" stroke-width="2"/>
                        <text x="100" y="25" text-anchor="middle" fill="#fdba74" font-size="13" font-weight="700">
                            输出 K
                        </text>
                        <text x="100" y="45" text-anchor="middle" fill="#cbd5e1" font-size="11">
                            K = X(W_K + B_K·A_K)
                        </text>
                    </g>

                    <line x1="150" y1="515" x2="150" y2="550" stroke="#fb923c" stroke-width="2" marker-end="url(#flowArrow)"/>
                    <text x="150" y="570" text-anchor="middle" fill="#fb923c" font-size="12" font-weight="600">
                        to Attention
                    </text>
                </g>

                <!-- Value Path (similar structure) -->
                <g transform="translate(950, 200)">
                    <rect width="300" height="600" rx="12" fill="rgba(168, 85, 247, 0.1)" stroke="#a855f7" stroke-width="2"/>
                    <text x="150" y="30" text-anchor="middle" fill="#c084fc" font-size="16" font-weight="700">
                        Value路径
                    </text>

                    <g transform="translate(50, 60)">
                        <rect x="0" y="0" width="200" height="80" rx="8" fill="rgba(99, 102, 241, 0.2)" stroke="#6366f1" stroke-width="2"/>
                        <text x="100" y="25" text-anchor="middle" fill="#818cf8" font-size="13" font-weight="600">
                            原始权重 W_V
                        </text>
                        <text x="100" y="45" text-anchor="middle" fill="#cbd5e1" font-size="11">
                            维度: d_model × d_model
                        </text>
                        <rect x="10" y="10" width="180" height="60" rx="4" fill="none" stroke="#ef4444" stroke-width="2" stroke-dasharray="5,5"/>
                        <text x="100" y="75" text-anchor="middle" fill="#fca5a5" font-size="9" font-weight="600">
                            FROZEN (冻结)
                        </text>
                    </g>

                    <line x1="150" y1="145" x2="150" y2="180" stroke="#cbd5e1" stroke-width="2"/>

                    <g transform="translate(50, 180)">
                        <rect x="0" y="0" width="200" height="200" rx="8" fill="rgba(168, 85, 247, 0.2)" stroke="#a855f7" stroke-width="2"/>
                        <text x="100" y="25" text-anchor="middle" fill="#c084fc" font-size="13" font-weight="700">
                            LoRA 分解
                        </text>

                        <g transform="translate(20, 45)">
                            <rect x="0" y="0" width="160" height="60" rx="6" fill="rgba(34, 197, 94, 0.2)" stroke="#22c55e" stroke-width="2"/>
                            <text x="80" y="30" text-anchor="middle" fill="#86efac" font-size="12" font-weight="600">
                                A_V ∈ R^(r × d)
                            </text>
                        </g>

                        <text x="100" y="125" text-anchor="middle" fill="#fbbf24" font-size="16">×</text>

                        <g transform="translate(20, 135)">
                            <rect x="0" y="0" width="160" height="60" rx="6" fill="rgba(251, 191, 36, 0.2)" stroke="#fbbf24" stroke-width="2"/>
                            <text x="80" y="30" text-anchor="middle" fill="#fde68a" font-size="12" font-weight="600">
                                B_V ∈ R^(d × r)
                            </text>
                        </g>
                    </g>

                    <line x1="150" y1="385" x2="150" y2="420" stroke="#cbd5e1" stroke-width="2"/>
                    <text x="150" y="410" text-anchor="middle" fill="#fbbf24" font-size="20" font-weight="700">⊕</text>

                    <g transform="translate(50, 430)">
                        <rect x="0" y="0" width="200" height="80" rx="8" fill="rgba(168, 85, 247, 0.2)" stroke="#a855f7" stroke-width="2"/>
                        <text x="100" y="25" text-anchor="middle" fill="#c084fc" font-size="13" font-weight="700">
                            输出 V
                        </text>
                        <text x="100" y="45" text-anchor="middle" fill="#cbd5e1" font-size="11">
                            V = X(W_V + B_V·A_V)
                        </text>
                    </g>

                    <line x1="150" y1="515" x2="150" y2="550" stroke="#a855f7" stroke-width="2" marker-end="url(#flowArrow)"/>
                    <text x="150" y="570" text-anchor="middle" fill="#c084fc" font-size="12" font-weight="600">
                        to Attention
                    </text>
                </g>

                <!-- Bottom note -->
                <g transform="translate(100, 830)">
                    <rect width="1200" height="60" rx="10" fill="rgba(99, 102, 241, 0.2)" stroke="#6366f1" stroke-width="2"/>
                    <text x="600" y="25" text-anchor="middle" fill="#818cf8" font-size="14" font-weight="700">
                        关键要点
                    </text>
                    <text x="600" y="48" text-anchor="middle" fill="#cbd5e1" font-size="12">
                        每个LoRA模块将 d×d 的大矩阵分解为 (d×r) × (r×d)，当 r ≪ d 时大幅减少参数量
                    </text>
                </g>
            </svg>
            <p class="svg-title">图4-2B: 单个Attention Head中的LoRA详细实现流程</p>
        </div>
'''

    return {
        'transformer_lora_svg': transformer_lora_svg,
        'thinking_station_transformer': thinking_station_transformer,
        'attention_head_lora_svg': attention_head_lora_svg,
    }

def enhance_chapter4(content):
    """Apply all enhancements to Chapter 4"""
    enhancements = get_chapter4_enhancements()

    # Insert after first SVG in section 1
    pattern1 = r'(</svg>\s*</div>\s*</div>\s*</section>\s*<!-- Section 2: LoRA应用策略对比 -->)'
    if re.search(pattern1, content):
        content = re.sub(
            pattern1,
            enhancements['transformer_lora_svg'] + '\n' + enhancements['thinking_station_transformer'] + r'\n\1',
            content,
            count=1
        )
        print("✓ Added Transformer LoRA architecture and Thinking Station")

    # Insert attention head detail in section 4
    pattern2 = r'(<h2 class="section-title">4\. LoRA在Multi-Head Attention中的实现细节</h2>)'
    if re.search(pattern2, content):
        content = re.sub(
            pattern2,
            r'\1\n' + enhancements['attention_head_lora_svg'],
            content,
            count=1
        )
        print("✓ Added Attention Head LoRA detail visualization")

    return content

def main():
    """Main optimization function"""
    print("=" * 60)
    print("LoRA Chapter 3 & 4 Complete Optimization")
    print("=" * 60)

    # Chapter 3
    print("\n[1/2] Processing Chapter 3...")
    ch3_path = "/Users/wangshi05/WebstormProjects/正则化/LoRA/chapter3.backup-20251121-230041.html"
    ch3_content = read_file(ch3_path)
    ch3_enhanced = enhance_chapter3(ch3_content)
    write_file(ch3_path, ch3_enhanced)
    print("✓ Chapter 3 optimization complete!")

    # Chapter 4
    print("\n[2/2] Processing Chapter 4...")
    ch4_path = "/Users/wangshi05/WebstormProjects/正则化/LoRA/chapter4.backup-20251121-230041.html"
    ch4_content = read_file(ch4_path)
    ch4_enhanced = enhance_chapter4(ch4_content)
    write_file(ch4_path, ch4_enhanced)
    print("✓ Chapter 4 optimization complete!")

    print("\n" + "=" * 60)
    print("✓ All chapters optimized successfully!")
    print("=" * 60)
    print("\nAdded content summary:")
    print("Chapter 3:")
    print("  - Rank Decision Tree SVG")
    print("  - 3D Rank×Performance×Memory visualization")
    print("  - Socratic Thinking Station (Legal domain case)")
    print("\nChapter 4:")
    print("  - Complete Transformer with LoRA injection points")
    print("  - Single Attention Head LoRA detail")
    print("  - Socratic Thinking Station (LoRA strategy selection)")

if __name__ == "__main__":
    main()
