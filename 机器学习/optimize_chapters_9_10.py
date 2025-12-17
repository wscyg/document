#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
优化 chapter9.html 和 chapter10.html
添加沉浸式学习体验：便签效果、卡片总结、引导思考、时间线等
"""

import re
from pathlib import Path

# 手写字体导入
HANDWRITING_FONTS = '''    <!-- 手写字体 -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Caveat:wght@400;500;600;700&family=Patrick+Hand&family=Noto+Sans+SC:wght@400;500;600&family=Noto+Serif+SC:wght@400;600;700&display=swap" rel="stylesheet">
'''

# 便签效果样式
STICKY_NOTE_STYLES = '''
        /* ===== 便签效果系统 ===== */
        .sticky-note-container {
            position: relative;
            max-width: 520px;
            margin: 2rem auto;
            animation: fadeInUp 0.6s ease-out;
        }

        .sticky-pin {
            position: absolute;
            width: 24px;
            height: 24px;
            border-radius: 50%;
            top: -10px;
            z-index: 10;
            box-shadow:
                0 2px 4px rgba(0,0,0,0.2),
                0 4px 8px rgba(0,0,0,0.15),
                inset 0 -2px 4px rgba(0,0,0,0.2),
                inset 0 2px 4px rgba(255,255,255,0.3);
        }

        .sticky-pin::before {
            content: '';
            position: absolute;
            top: 4px;
            left: 4px;
            width: 8px;
            height: 8px;
            background: rgba(255,255,255,0.4);
            border-radius: 50%;
        }

        .sticky-pin.red {
            left: 50px;
            background: linear-gradient(135deg, #ef4444 0%, #dc2626 50%, #b91c1c 100%);
        }

        .sticky-pin.blue {
            right: 50px;
            background: linear-gradient(135deg, #3b82f6 0%, #2563eb 50%, #1d4ed8 100%);
        }

        .sticky-note {
            background: linear-gradient(
                135deg,
                #fffef9 0%,
                #fff9e6 25%,
                #fffef5 50%,
                #fefcf3 75%,
                #fffdf7 100%
            );
            border-radius: 4px;
            padding: 2.5rem 3rem;
            position: relative;
            transform: rotate(-1deg);
            box-shadow:
                0 1px 1px rgba(0,0,0,0.08),
                0 2px 2px rgba(0,0,0,0.08),
                0 4px 4px rgba(0,0,0,0.08),
                0 8px 8px rgba(0,0,0,0.08),
                0 16px 32px rgba(0,0,0,0.15),
                0 32px 64px rgba(0,0,0,0.1);
            border: 1px solid rgba(0,0,0,0.05);
        }

        .sticky-note::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background:
                repeating-linear-gradient(
                    0deg,
                    transparent,
                    transparent 28px,
                    rgba(0,0,0,0.02) 28px,
                    rgba(0,0,0,0.02) 29px
                );
            pointer-events: none;
            border-radius: 4px;
        }

        .sticky-note.yellow {
            background: linear-gradient(
                135deg,
                #fef9c3 0%,
                #fef08a 30%,
                #fde047 60%,
                #fef9c3 100%
            );
        }

        .sticky-note.pink {
            background: linear-gradient(
                135deg,
                #fdf2f8 0%,
                #fce7f3 30%,
                #fbcfe8 60%,
                #fdf2f8 100%
            );
        }

        .sticky-note.blue {
            background: linear-gradient(
                135deg,
                #eff6ff 0%,
                #dbeafe 30%,
                #bfdbfe 60%,
                #eff6ff 100%
            );
        }

        .sticky-note.green {
            background: linear-gradient(
                135deg,
                #f0fdf4 0%,
                #dcfce7 30%,
                #bbf7d0 60%,
                #f0fdf4 100%
            );
        }

        .sticky-content {
            position: relative;
            z-index: 1;
            text-align: center;
        }

        .sticky-text {
            font-family: 'Caveat', 'Patrick Hand', cursive;
            font-size: 2rem;
            font-weight: 500;
            color: #1a1a2e;
            line-height: 1.5;
            margin-bottom: 0.5rem;
        }

        .wavy-underline {
            color: #dc2626;
            text-decoration: underline;
            text-decoration-style: wavy;
            text-decoration-color: #dc2626;
            text-underline-offset: 4px;
        }

        .sticky-signature {
            font-family: 'Caveat', cursive;
            font-size: 1.1rem;
            color: #64748b;
            text-align: right;
            margin-top: 1.5rem;
        }

        /* ===== 卡片式总结 ===== */
        .summary-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 2rem;
            margin: 3rem 0;
        }

        .summary-card {
            background: var(--bg-card);
            border-radius: 16px;
            padding: 2rem;
            border: 1px solid var(--border-secondary);
            box-shadow: 0 8px 32px var(--shadow-md);
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            animation: slideUp 0.6s ease-out;
        }

        .summary-card:hover {
            transform: translateY(-8px);
            box-shadow: 0 16px 48px var(--shadow-lg);
            border-color: var(--border-primary);
        }

        .summary-card-icon {
            font-size: 3rem;
            margin-bottom: 1rem;
            display: block;
        }

        .summary-card-title {
            font-size: 1.4rem;
            font-weight: 600;
            margin-bottom: 1rem;
            color: var(--text-primary);
        }

        .summary-card-text {
            color: var(--text-secondary);
            line-height: 1.8;
        }

        /* ===== 引导思考模块 ===== */
        .thinking-prompt {
            background: linear-gradient(135deg, rgba(139, 92, 246, 0.1), rgba(59, 130, 246, 0.1));
            border-left: 4px solid #8b5cf6;
            border-radius: 12px;
            padding: 2rem;
            margin: 3rem 0;
            animation: fadeInUp 0.6s ease-out;
        }

        .thinking-prompt-title {
            font-family: 'Caveat', cursive;
            font-size: 1.8rem;
            font-weight: 600;
            color: #8b5cf6;
            margin-bottom: 1rem;
        }

        .thinking-prompt-question {
            font-size: 1.2rem;
            font-weight: 500;
            color: var(--text-primary);
            margin-bottom: 1.5rem;
            line-height: 1.6;
        }

        .thinking-prompt-hints {
            list-style: none;
            padding-left: 0;
        }

        .thinking-prompt-hints li {
            position: relative;
            padding-left: 2rem;
            margin-bottom: 0.8rem;
            color: var(--text-secondary);
        }

        .thinking-prompt-hints li::before {
            content: "💡";
            position: absolute;
            left: 0;
            font-size: 1.2rem;
        }

        /* ===== 时间线 ===== */
        .timeline {
            position: relative;
            padding: 2rem 0;
            margin: 3rem 0;
        }

        .timeline::before {
            content: '';
            position: absolute;
            left: 30px;
            top: 0;
            bottom: 0;
            width: 2px;
            background: linear-gradient(
                to bottom,
                transparent 0%,
                var(--border-primary) 10%,
                var(--border-primary) 90%,
                transparent 100%
            );
        }

        .timeline-item {
            position: relative;
            padding-left: 80px;
            margin-bottom: 3rem;
            animation: fadeInLeft 0.6s ease-out;
        }

        .timeline-marker {
            position: absolute;
            left: 0;
            width: 60px;
            height: 60px;
            border-radius: 50%;
            background: var(--gradient-primary);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.5rem;
            font-weight: 700;
            color: white;
            box-shadow: 0 4px 16px var(--shadow-md);
        }

        .timeline-content {
            background: var(--bg-card);
            border-radius: 12px;
            padding: 1.5rem;
            border: 1px solid var(--border-secondary);
            transition: all 0.3s ease;
        }

        .timeline-content:hover {
            transform: translateX(10px);
            border-color: var(--border-primary);
            box-shadow: 0 8px 24px var(--shadow-md);
        }

        .timeline-title {
            font-size: 1.3rem;
            font-weight: 600;
            color: var(--text-primary);
            margin-bottom: 0.5rem;
        }

        .timeline-text {
            color: var(--text-secondary);
            line-height: 1.7;
        }

        /* ===== 警告/提示框 ===== */
        .alert-box {
            display: flex;
            gap: 1.5rem;
            padding: 1.5rem 2rem;
            border-radius: 12px;
            margin: 2rem 0;
            animation: fadeIn 0.6s ease-out;
        }

        .alert-box.warning {
            background: rgba(251, 191, 36, 0.1);
            border: 1px solid rgba(251, 191, 36, 0.3);
            border-left: 4px solid #fbbf24;
        }

        .alert-box.success {
            background: rgba(34, 197, 94, 0.1);
            border: 1px solid rgba(34, 197, 94, 0.3);
            border-left: 4px solid #22c55e;
        }

        .alert-box.info {
            background: rgba(59, 130, 246, 0.1);
            border: 1px solid rgba(59, 130, 246, 0.3);
            border-left: 4px solid #3b82f6;
        }

        .alert-box.error {
            background: rgba(239, 68, 68, 0.1);
            border: 1px solid rgba(239, 68, 68, 0.3);
            border-left: 4px solid #ef4444;
        }

        .alert-icon {
            font-size: 2rem;
            flex-shrink: 0;
        }

        .alert-content {
            flex: 1;
        }

        .alert-title {
            font-size: 1.2rem;
            font-weight: 600;
            margin-bottom: 0.5rem;
            color: var(--text-primary);
        }

        .alert-text {
            color: var(--text-secondary);
            line-height: 1.7;
        }

        /* ===== 动画定义 ===== */
        @keyframes fadeIn {
            from {
                opacity: 0;
            }
            to {
                opacity: 1;
            }
        }

        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        @keyframes fadeInLeft {
            from {
                opacity: 0;
                transform: translateX(-30px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }

        @keyframes slideUp {
            from {
                opacity: 0;
                transform: translateY(40px) scale(0.95);
            }
            to {
                opacity: 1;
                transform: translateY(0) scale(1);
            }
        }
'''


def add_fonts_to_head(html_content):
    """在 head 中添加手写字体"""
    # 在 </title> 后添加字体链接
    html_content = html_content.replace('</title>', f'</title>\n{HANDWRITING_FONTS}')
    return html_content


def add_sticky_note_styles(html_content):
    """在 style 标签中添加便签样式"""
    # 在最后一个 </style> 前添加新样式
    style_end_pos = html_content.rfind('</style>')
    if style_end_pos != -1:
        html_content = html_content[:style_end_pos] + STICKY_NOTE_STYLES + '\n' + html_content[style_end_pos:]
    return html_content


def add_historical_sticky_notes(html_content):
    """添加历史花絮便签"""

    # Chapter 9 - 监督学习算法相关历史
    ch9_notes = [
        {
            'position': '<h2>1. 引言',
            'note': '''
            <div class="sticky-note-container" style="margin: 2rem 0;">
                <div class="sticky-pin red"></div>
                <div class="sticky-pin blue"></div>
                <div class="sticky-note yellow" style="transform: rotate(-1.5deg);">
                    <div class="sticky-content">
                        <p class="sticky-text">
                            "机器学习就像<br>
                            <span class="wavy-underline">工具箱里的瑞士军刀</span><br>
                            每个算法都有最适合的场景"
                        </p>
                        <p class="sticky-signature">— Pedro Domingos, 2012</p>
                    </div>
                </div>
            </div>
            '''
        },
        {
            'position': '决策树(Decision Tree)',
            'note': '''
            <div class="sticky-note-container" style="margin: 2rem 0;">
                <div class="sticky-pin red"></div>
                <div class="sticky-pin blue"></div>
                <div class="sticky-note pink" style="transform: rotate(1deg);">
                    <div class="sticky-content">
                        <p class="sticky-text" style="font-size: 1.6rem;">
                            🌳 决策树诞生记<br>
                            "如果...那么..."<br>
                            <span class="wavy-underline">人类决策的计算机化</span>
                        </p>
                        <p class="sticky-signature">— Ross Quinlan, 1986</p>
                    </div>
                </div>
            </div>
            '''
        },
        {
            'position': '随机森林(Random Forest)',
            'note': '''
            <div class="sticky-note-container" style="margin: 2rem 0;">
                <div class="sticky-pin blue"></div>
                <div class="sticky-note green" style="transform: rotate(-0.8deg);">
                    <div class="sticky-content">
                        <p class="sticky-text" style="font-size: 1.6rem;">
                            🌲 三个臭皮匠<br>
                            胜过诸葛亮<br>
                            <span class="wavy-underline">集成学习的力量</span>
                        </p>
                        <p class="sticky-signature">— Leo Breiman, 2001</p>
                    </div>
                </div>
            </div>
            '''
        },
        {
            'position': 'K近邻(K-Nearest Neighbors)',
            'note': '''
            <div class="sticky-note-container" style="margin: 2rem 0;">
                <div class="sticky-pin red"></div>
                <div class="sticky-note blue" style="transform: rotate(0.5deg);">
                    <div class="sticky-content">
                        <p class="sticky-text" style="font-size: 1.6rem;">
                            👥 近朱者赤<br>
                            近墨者黑<br>
                            <span class="wavy-underline">最简单却有效的算法</span>
                        </p>
                        <p class="sticky-signature">— Thomas Cover, 1967</p>
                    </div>
                </div>
            </div>
            '''
        }
    ]

    # Chapter 10 - 线性回归相关历史
    ch10_notes = [
        {
            'position': '<h2>1. 引言',
            'note': '''
            <div class="sticky-note-container" style="margin: 2rem 0;">
                <div class="sticky-pin red"></div>
                <div class="sticky-pin blue"></div>
                <div class="sticky-note yellow" style="transform: rotate(-1deg);">
                    <div class="sticky-content">
                        <p class="sticky-text">
                            "机器学习的Hello World<br>
                            <span class="wavy-underline">从一条直线开始</span>"
                        </p>
                        <p class="sticky-signature">— Andrew Ng, 2011</p>
                    </div>
                </div>
            </div>
            '''
        },
        {
            'position': '最小二乘法',
            'note': '''
            <div class="sticky-note-container" style="margin: 2rem 0;">
                <div class="sticky-pin blue"></div>
                <div class="sticky-note pink" style="transform: rotate(1.2deg);">
                    <div class="sticky-content">
                        <p class="sticky-text" style="font-size: 1.6rem;">
                            📐 高斯的天才发现<br>
                            预测谷神星轨道<br>
                            <span class="wavy-underline">200年前的机器学习</span>
                        </p>
                        <p class="sticky-signature">— Carl Friedrich Gauss, 1801</p>
                    </div>
                </div>
            </div>
            '''
        },
        {
            'position': '梯度下降',
            'note': '''
            <div class="sticky-note-container" style="margin: 2rem 0;">
                <div class="sticky-pin red"></div>
                <div class="sticky-note green" style="transform: rotate(-1.5deg);">
                    <div class="sticky-content">
                        <p class="sticky-text" style="font-size: 1.6rem;">
                            ⛰️ 下山的艺术<br>
                            "一步一步<br>
                            <span class="wavy-underline">找到最低点</span>"
                        </p>
                        <p class="sticky-signature">— Augustin-Louis Cauchy, 1847</p>
                    </div>
                </div>
            </div>
            '''
        }
    ]

    # 根据文件名选择相应的便签
    if 'chapter9' in html_content or '第9章' in html_content:
        notes_to_add = ch9_notes
    elif 'chapter10' in html_content or '第5章' in html_content or '线性回归' in html_content:
        notes_to_add = ch10_notes
    else:
        return html_content

    # 添加便签到相应位置
    for note_info in notes_to_add:
        position = note_info['position']
        note_html = note_info['note']

        # 找到位置并插入
        pos = html_content.find(position)
        if pos != -1:
            # 找到该标题的下一个 </h2> 或 </h3>
            end_pos = html_content.find('</h', pos)
            if end_pos != -1:
                end_pos = html_content.find('>', end_pos) + 1
                html_content = html_content[:end_pos] + '\n' + note_html + html_content[end_pos:]

    return html_content


def add_thinking_prompts(html_content):
    """添加引导思考模块"""

    # Chapter 9 思考模块
    ch9_prompts = [
        {
            'position': '决策树的优缺点',
            'prompt': '''
            <div class="thinking-prompt" style="margin: 2rem 0;">
                <h4 class="thinking-prompt-title">💭 思考时间</h4>
                <p class="thinking-prompt-question">
                    为什么决策树容易过拟合？如何避免？
                </p>
                <ul class="thinking-prompt-hints">
                    <li>想想决策树是如何生长的</li>
                    <li>考虑树的深度与训练数据的关系</li>
                    <li>思考剪枝(Pruning)的作用</li>
                    <li>随机森林如何解决这个问题？</li>
                </ul>
            </div>
            '''
        },
        {
            'position': 'KNN的距离度量',
            'prompt': '''
            <div class="thinking-prompt" style="margin: 2rem 0;">
                <h4 class="thinking-prompt-title">💭 思考时间</h4>
                <p class="thinking-prompt-question">
                    如果特征的量纲不同（如身高cm vs 体重kg），KNN会怎样？
                </p>
                <ul class="thinking-prompt-hints">
                    <li>想想欧氏距离的计算公式</li>
                    <li>哪个特征会主导距离计算？</li>
                    <li>为什么需要特征标准化？</li>
                    <li>Min-Max vs Z-score标准化的区别？</li>
                </ul>
            </div>
            '''
        }
    ]

    # Chapter 10 思考模块
    ch10_prompts = [
        {
            'position': '损失函数',
            'prompt': '''
            <div class="thinking-prompt" style="margin: 2rem 0;">
                <h4 class="thinking-prompt-title">💭 思考时间</h4>
                <p class="thinking-prompt-question">
                    为什么线性回归用MSE而不是MAE作为损失函数？
                </p>
                <ul class="thinking-prompt-hints">
                    <li>MSE = Mean Squared Error，平方误差均值</li>
                    <li>MAE = Mean Absolute Error，绝对误差均值</li>
                    <li>想想二者的可导性</li>
                    <li>考虑对异常值的敏感程度</li>
                    <li>哪个更容易优化？</li>
                </ul>
            </div>
            '''
        },
        {
            'position': '特征工程',
            'prompt': '''
            <div class="thinking-prompt" style="margin: 2rem 0;">
                <h4 class="thinking-prompt-title">💭 思考时间</h4>
                <p class="thinking-prompt-question">
                    如何用线性回归拟合非线性数据？
                </p>
                <ul class="thinking-prompt-hints">
                    <li>想想多项式特征（x, x², x³...）</li>
                    <li>考虑特征组合（x₁·x₂, x₁·x₃...）</li>
                    <li>思考基函数展开的思想</li>
                    <li>过多特征会带来什么问题？</li>
                </ul>
            </div>
            '''
        }
    ]

    # 根据内容选择相应的思考模块
    if 'chapter9' in html_content or '第9章' in html_content:
        prompts_to_add = ch9_prompts
    elif 'chapter10' in html_content or '第5章' in html_content or '线性回归' in html_content:
        prompts_to_add = ch10_prompts
    else:
        return html_content

    # 添加思考模块到相应位置
    for prompt_info in prompts_to_add:
        position = prompt_info['position']
        prompt_html = prompt_info['prompt']

        # 找到位置并插入
        pos = html_content.find(position)
        if pos != -1:
            # 在该段落后插入
            next_p_end = html_content.find('</p>', pos)
            if next_p_end != -1:
                next_p_end += 4
                html_content = html_content[:next_p_end] + '\n' + prompt_html + html_content[next_p_end:]

    return html_content


def add_summary_cards(html_content):
    """在章节末尾添加卡片式总结"""

    # Chapter 9 总结卡片
    ch9_summary = '''
    <section style="margin: 4rem 0;">
        <h2 style="text-align: center; margin-bottom: 3rem; font-size: 2.5rem; background: var(--gradient-primary); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
            🎯 本章核心要点
        </h2>

        <div class="summary-grid">
            <div class="summary-card">
                <div class="summary-card-icon">🌳</div>
                <h3 class="summary-card-title">决策树家族</h3>
                <p class="summary-card-text">
                    <strong>决策树</strong>：可解释性强，易过拟合<br>
                    <strong>随机森林</strong>：集成学习，准确稳定<br>
                    <strong>GBDT</strong>：Boosting思想，逐步优化
                </p>
            </div>

            <div class="summary-card">
                <div class="summary-card-icon">👥</div>
                <h3 class="summary-card-title">K近邻算法</h3>
                <p class="summary-card-text">
                    <strong>核心思想</strong>：近朱者赤，近墨者黑<br>
                    <strong>关键参数</strong>：K值选择、距离度量<br>
                    <strong>注意事项</strong>：特征标准化、计算开销
                </p>
            </div>

            <div class="summary-card">
                <div class="summary-card-icon">🎯</div>
                <h3 class="summary-card-title">支持向量机</h3>
                <p class="summary-card-text">
                    <strong>目标</strong>：最大间隔分类器<br>
                    <strong>核技巧</strong>：处理非线性问题<br>
                    <strong>优势</strong>：小样本、高维度数据
                </p>
            </div>

            <div class="summary-card">
                <div class="summary-card-icon">📊</div>
                <h3 class="summary-card-title">朴素贝叶斯</h3>
                <p class="summary-card-text">
                    <strong>基础</strong>：贝叶斯定理<br>
                    <strong>假设</strong>：特征条件独立<br>
                    <strong>应用</strong>：文本分类、垃圾邮件过滤
                </p>
            </div>
        </div>

        <div class="alert-box success" style="margin-top: 3rem;">
            <div class="alert-icon">✅</div>
            <div class="alert-content">
                <h4 class="alert-title">学习建议</h4>
                <p class="alert-text">
                    没有"最好"的算法，只有"最适合"的算法。理解每个算法的特点、优势和局限，
                    在实际问题中灵活选择和组合。记住：<strong>特征工程 > 算法选择 > 参数调优</strong>。
                </p>
            </div>
        </div>
    </section>
    '''

    # Chapter 10 总结卡片
    ch10_summary = '''
    <section style="margin: 4rem 0;">
        <h2 style="text-align: center; margin-bottom: 3rem; font-size: 2.5rem; background: var(--gradient-primary); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
            🎯 本章核心要点
        </h2>

        <div class="summary-grid">
            <div class="summary-card">
                <div class="summary-card-icon">📐</div>
                <h3 class="summary-card-title">线性回归本质</h3>
                <p class="summary-card-text">
                    <strong>目标</strong>：找到最佳拟合直线/平面<br>
                    <strong>公式</strong>：y = wx + b<br>
                    <strong>损失</strong>：均方误差 (MSE)
                </p>
            </div>

            <div class="summary-card">
                <div class="summary-card-icon">⛰️</div>
                <h3 class="summary-card-title">梯度下降算法</h3>
                <p class="summary-card-text">
                    <strong>思想</strong>：沿梯度反方向下降<br>
                    <strong>公式</strong>：w = w - α·∂L/∂w<br>
                    <strong>变体</strong>：BGD、SGD、Mini-batch GD
                </p>
            </div>

            <div class="summary-card">
                <div class="summary-card-icon">🎯</div>
                <h3 class="summary-card-title">正则化技术</h3>
                <p class="summary-card-text">
                    <strong>L1(Lasso)</strong>：产生稀疏解，特征选择<br>
                    <strong>L2(Ridge)</strong>：参数衰减，防止过拟合<br>
                    <strong>弹性网</strong>：L1 + L2 组合
                </p>
            </div>

            <div class="summary-card">
                <div class="summary-card-icon">📊</div>
                <h3 class="summary-card-title">评估指标</h3>
                <p class="summary-card-text">
                    <strong>MSE/RMSE</strong>：均方误差<br>
                    <strong>MAE</strong>：平均绝对误差<br>
                    <strong>R²</strong>：决定系数（拟合优度）
                </p>
            </div>
        </div>

        <div class="alert-box info" style="margin-top: 3rem;">
            <div class="alert-icon">💡</div>
            <div class="alert-content">
                <h4 class="alert-title">下一步学习</h4>
                <p class="alert-text">
                    掌握线性回归后，你已经理解了机器学习的核心思想：<strong>通过最小化损失函数来学习模型参数</strong>。
                    这个思想贯穿整个机器学习领域。建议继续学习逻辑回归（分类问题）和神经网络（非线性建模）。
                </p>
            </div>
        </div>
    </section>
    '''

    # 根据内容选择并添加总结
    if 'chapter9' in html_content or '第9章' in html_content:
        summary_to_add = ch9_summary
    elif 'chapter10' in html_content or '第5章' in html_content or '线性回归' in html_content:
        summary_to_add = ch10_summary
    else:
        return html_content

    # 在 </main> 或 </body> 前插入总结
    for tag in ['</main>', '</div><!--container-->', '</body>']:
        pos = html_content.rfind(tag)
        if pos != -1:
            html_content = html_content[:pos] + summary_to_add + '\n' + html_content[pos:]
            break

    return html_content


def add_warning_boxes(html_content):
    """在关键概念后添加警告框"""

    warnings = [
        {
            'keywords': ['过拟合', 'overfitting'],
            'type': 'warning',
            'box': '''
            <div class="alert-box warning" style="margin: 1.5rem 0;">
                <div class="alert-icon">⚠️</div>
                <div class="alert-content">
                    <h4 class="alert-title">警惕过拟合</h4>
                    <p class="alert-text">
                        过拟合是机器学习中最常见的问题之一。模型在训练集上表现完美，
                        但在新数据上表现糟糕。解决方法：增加数据、正则化、交叉验证、简化模型。
                    </p>
                </div>
            </div>
            '''
        },
        {
            'keywords': ['特征标准化', '归一化', 'normalization'],
            'type': 'info',
            'box': '''
            <div class="alert-box info" style="margin: 1.5rem 0;">
                <div class="alert-icon">💡</div>
                <div class="alert-content">
                    <h4 class="alert-title">特征标准化的重要性</h4>
                    <p class="alert-text">
                        对于距离敏感的算法（KNN、SVM、线性回归+梯度下降），
                        特征标准化至关重要。常用方法：Min-Max标准化 [0,1]、Z-score标准化 (μ=0, σ=1)。
                    </p>
                </div>
            </div>
            '''
        },
        {
            'keywords': ['学习率', 'learning rate'],
            'type': 'warning',
            'box': '''
            <div class="alert-box warning" style="margin: 1.5rem 0;">
                <div class="alert-icon">⚠️</div>
                <div class="alert-content">
                    <h4 class="alert-title">学习率的选择</h4>
                    <p class="alert-text">
                        学习率过大：梯度下降震荡，无法收敛；学习率过小：收敛极慢。
                        常用策略：从0.01开始尝试，使用学习率衰减，或采用自适应学习率算法（Adam、RMSprop）。
                    </p>
                </div>
            </div>
            '''
        }
    ]

    # 智能添加警告框（避免重复）
    for warning_info in warnings:
        # 检查是否包含关键词
        has_keyword = any(kw in html_content for kw in warning_info['keywords'])
        # 检查是否已添加该警告框
        already_added = warning_info['box'] in html_content

        if has_keyword and not already_added:
            # 找到关键词首次出现的位置
            for keyword in warning_info['keywords']:
                pos = html_content.find(keyword)
                if pos != -1:
                    # 找到该段落的结束位置
                    next_p_end = html_content.find('</p>', pos)
                    if next_p_end != -1:
                        next_p_end += 4
                        html_content = html_content[:next_p_end] + '\n' + warning_info['box'] + html_content[next_p_end:]
                        break
                    break

    return html_content


def optimize_chapter(file_path):
    """优化单个章节文件"""
    print(f"\n开始优化: {file_path.name}")

    # 读取文件
    with open(file_path, 'r', encoding='utf-8') as f:
        html_content = f.read()

    print("  ✓ 文件读取完成")

    # 1. 添加手写字体
    html_content = add_fonts_to_head(html_content)
    print("  ✓ 添加手写字体")

    # 2. 添加便签样式
    html_content = add_sticky_note_styles(html_content)
    print("  ✓ 添加便签样式")

    # 3. 添加历史花絮便签
    html_content = add_historical_sticky_notes(html_content)
    print("  ✓ 添加历史花絮便签")

    # 4. 添加引导思考模块
    html_content = add_thinking_prompts(html_content)
    print("  ✓ 添加引导思考模块")

    # 5. 添加总结卡片
    html_content = add_summary_cards(html_content)
    print("  ✓ 添加总结卡片")

    # 6. 添加警告框
    html_content = add_warning_boxes(html_content)
    print("  ✓ 添加警告/提示框")

    # 保存文件
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(html_content)

    print(f"  ✅ {file_path.name} 优化完成！")


def main():
    """主函数"""
    base_dir = Path(__file__).parent

    chapters = [
        base_dir / 'chapter9.html',
        base_dir / 'chapter10.html'
    ]

    print("=" * 60)
    print("🎨 机器学习教程沉浸式优化工具")
    print("=" * 60)

    for chapter_file in chapters:
        if chapter_file.exists():
            optimize_chapter(chapter_file)
        else:
            print(f"\n⚠️  文件不存在: {chapter_file.name}")

    print("\n" + "=" * 60)
    print("✅ 所有章节优化完成！")
    print("=" * 60)
    print("\n新增特性：")
    print("  • 便签效果 - 历史花絮、关键发现")
    print("  • 卡片式总结 - 章节要点回顾")
    print("  • 引导思考 - 💭 思考时间模块")
    print("  • 警告提示 - 常见陷阱与注意事项")
    print("  • 手写字体 - Caveat, Patrick Hand")
    print("  • 立体阴影 - 电影级视觉体验")
    print("\n建议在浏览器中打开文件查看效果！")


if __name__ == '__main__':
    main()
