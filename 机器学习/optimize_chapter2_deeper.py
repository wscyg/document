#!/usr/bin/env python3
"""
Deeper optimization for Chapter 2 with more contextual sticky notes,
thinking prompts, timelines, and alert boxes
"""

from pathlib import Path
import re

# Chapter 2 specific sticky notes
STICKY_NOTES_CH2 = [
    {
        'insert_after': '机器学习基本理论',
        'html': '''
            <!-- 理论基础便签 -->
            <div class="sticky-note-container" style="margin: 3rem auto;">
                <div class="sticky-pin red"></div>
                <div class="sticky-pin blue"></div>
                <div class="sticky-note blue">
                    <div class="sticky-content">
                        <p class="sticky-text">
                            "理论是实践的<span class="wavy-underline">指南针</span>"<br>
                            没有理论，机器学习只是<br>
                            盲目的参数调整
                        </p>
                        <p class="sticky-signature">— 机器学习之父 Tom Mitchell</p>
                    </div>
                </div>
            </div>
        '''
    },
    {
        'insert_after': '梯度下降',
        'html': '''
            <!-- 梯度下降发现便签 -->
            <div class="sticky-note-container" style="margin: 3rem auto;">
                <div class="sticky-pin red"></div>
                <div class="sticky-note yellow">
                    <div class="sticky-content">
                        <p class="sticky-text" style="font-size: 1.5rem;">
                            "像登山者在浓雾中下山"<br>
                            <span class="wavy-underline">感受脚下的坡度</span><br>
                            一步步走向最低点
                        </p>
                        <p class="sticky-signature">— 梯度下降直觉</p>
                    </div>
                </div>
            </div>
        '''
    },
    {
        'insert_after': '过拟合',
        'html': '''
            <!-- 过拟合警告便签 -->
            <div class="sticky-note-container" style="margin: 3rem auto;">
                <div class="sticky-pin red"></div>
                <div class="sticky-note pink">
                    <div class="sticky-content">
                        <p class="sticky-text" style="font-size: 1.5rem;">
                            "死记硬背 ≠ 真正理解"<br>
                            <span class="wavy-underline">过拟合</span>就像考试前<br>
                            背答案而不理解原理
                        </p>
                        <p class="sticky-signature">— Andrew Ng, Stanford</p>
                    </div>
                </div>
            </div>
        '''
    },
]

# Thinking prompts for chapter 2
THINKING_PROMPTS_CH2 = [
    {
        'insert_after': '损失函数',
        'html': '''
            <!-- 损失函数思考 -->
            <div class="thinking-prompt">
                <h4 class="thinking-prompt-title">💭 深度思考</h4>
                <p class="thinking-prompt-question">
                    为什么损失函数是机器学习的"心跳"？如果损失函数设计不当会怎样？
                </p>
                <ul class="thinking-prompt-hints">
                    <li>💡 提示1：损失函数定义了什么是"好"和"坏"</li>
                    <li>💡 提示2：不同任务需要不同的损失函数（分类 vs 回归）</li>
                    <li>💡 提示3：损失函数的可微性决定了能否用梯度下降</li>
                    <li>💡 提示4：损失函数与业务目标要一致（如：重视假阳性还是假阴性）</li>
                </ul>
            </div>
        '''
    },
    {
        'insert_after': '正则化',
        'html': '''
            <!-- 正则化思考 -->
            <div class="thinking-prompt">
                <h4 class="thinking-prompt-title">💭 实践问题</h4>
                <p class="thinking-prompt-question">
                    L1正则化和L2正则化有什么区别？什么时候该用哪个？
                </p>
                <ul class="thinking-prompt-hints">
                    <li>💡 L1 (Lasso)：倾向于产生稀疏解（很多权重为0）→ 特征选择</li>
                    <li>💡 L2 (Ridge)：倾向于让所有权重都变小 → 防止过拟合</li>
                    <li>💡 实践经验：数据维度高时先试L1，模型复杂时用L2</li>
                    <li>💡 Elastic Net：结合L1和L2的优点</li>
                </ul>
            </div>
        '''
    },
]

# Timeline for optimization process
TIMELINE_HTML = '''
    <!-- 模型优化时间线 -->
    <div class="timeline">
        <div class="timeline-item">
            <div class="timeline-marker">1</div>
            <div class="timeline-content">
                <h4 class="timeline-title">初始化模型</h4>
                <p class="timeline-text">
                    随机初始化权重参数，设置学习率和迭代次数
                </p>
            </div>
        </div>

        <div class="timeline-item">
            <div class="timeline-marker">2</div>
            <div class="timeline-content">
                <h4 class="timeline-title">前向传播</h4>
                <p class="timeline-text">
                    将输入数据通过模型，计算预测值
                </p>
            </div>
        </div>

        <div class="timeline-item">
            <div class="timeline-marker">3</div>
            <div class="timeline-content">
                <h4 class="timeline-title">计算损失</h4>
                <p class="timeline-text">
                    使用损失函数衡量预测值与真实值的差距
                </p>
            </div>
        </div>

        <div class="timeline-item">
            <div class="timeline-marker">4</div>
            <div class="timeline-content">
                <h4 class="timeline-title">反向传播</h4>
                <p class="timeline-text">
                    计算损失对每个参数的梯度（偏导数）
                </p>
            </div>
        </div>

        <div class="timeline-item">
            <div class="timeline-marker">5</div>
            <div class="timeline-content">
                <h4 class="timeline-title">参数更新</h4>
                <p class="timeline-text">
                    使用梯度下降更新参数：θ = θ - α·∇L
                </p>
            </div>
        </div>

        <div class="timeline-item">
            <div class="timeline-marker">♻️</div>
            <div class="timeline-content">
                <h4 class="timeline-title">迭代直到收敛</h4>
                <p class="timeline-text">
                    重复步骤2-5，直到损失不再显著下降
                </p>
            </div>
        </div>
    </div>
'''

# Alert boxes for chapter 2
ALERT_BOXES_CH2 = [
    {
        'insert_after': '偏差-方差权衡',
        'html': '''
            <!-- 偏差方差权衡警告 -->
            <div class="alert-box warning">
                <div class="alert-icon">⚠️</div>
                <div class="alert-content">
                    <h4 class="alert-title">偏差-方差困境</h4>
                    <p class="alert-text">
                        <strong>高偏差（欠拟合）</strong>：模型太简单，连训练数据都拟合不好<br>
                        <strong>高方差（过拟合）</strong>：模型太复杂，对训练数据过度敏感<br>
                        <strong>目标</strong>：找到sweet spot，平衡两者！<br><br>
                        💡 解决方案：<br>
                        • 欠拟合 → 增加模型复杂度、添加特征、减少正则化<br>
                        • 过拟合 → 获取更多数据、增加正则化、减少特征
                    </p>
                </div>
            </div>
        '''
    },
    {
        'insert_after': '交叉验证',
        'html': '''
            <!-- 交叉验证最佳实践 -->
            <div class="alert-box success">
                <div class="alert-icon">✅</div>
                <div class="alert-content">
                    <h4 class="alert-title">交叉验证最佳实践</h4>
                    <p class="alert-text">
                        <strong>为什么需要交叉验证？</strong><br>
                        单次划分可能碰巧得到好/坏结果，交叉验证给出更可靠的性能估计。<br><br>
                        <strong>常用策略：</strong><br>
                        • 小数据集：留一法 (Leave-One-Out)<br>
                        • 中等数据集：K折交叉验证 (k=5 或 10)<br>
                        • 大数据集：简单划分即可 (70/15/15)<br>
                        • 时间序列：时间序列交叉验证 (不能打乱顺序)
                    </p>
                </div>
            </div>
        '''
    },
]

# Summary cards for chapter 2
SUMMARY_CARDS_CH2 = '''
    <!-- Chapter 2 总结 -->
    <section class="py-20">
        <div class="max-w-7xl mx-auto px-4">
            <h2 class="text-5xl font-bold text-center mb-12">
                <span class="text-purple-400">第2章核心知识点</span>
            </h2>

            <div class="summary-grid">
                <div class="summary-card">
                    <div class="summary-card-icon">📐</div>
                    <h3 class="summary-card-title">损失函数</h3>
                    <p class="summary-card-text">
                        衡量模型预测与真实值差距的指标。
                        分类用交叉熵，回归用MSE/MAE。
                    </p>
                </div>

                <div class="summary-card">
                    <div class="summary-card-icon">⛰️</div>
                    <h3 class="summary-card-title">梯度下降</h3>
                    <p class="summary-card-text">
                        通过计算梯度（导数），沿着损失下降最快的方向更新参数。
                        是深度学习的基石。
                    </p>
                </div>

                <div class="summary-card">
                    <div class="summary-card-icon">🎯</div>
                    <h3 class="summary-card-title">正则化</h3>
                    <p class="summary-card-text">
                        防止过拟合的核心技术。L1产生稀疏解，L2让权重变小。
                        Dropout、Early Stopping也是正则化手段。
                    </p>
                </div>

                <div class="summary-card">
                    <div class="summary-card-icon">⚖️</div>
                    <h3 class="summary-card-title">偏差-方差权衡</h3>
                    <p class="summary-card-text">
                        模型复杂度的两难：太简单欠拟合（高偏差），
                        太复杂过拟合（高方差）。目标是找到平衡点。
                    </p>
                </div>

                <div class="summary-card">
                    <div class="summary-card-icon">🔄</div>
                    <h3 class="summary-card-title">交叉验证</h3>
                    <p class="summary-card-text">
                        更可靠的模型评估方法。将数据分成k份，
                        轮流作为验证集，得到k个性能指标取平均。
                    </p>
                </div>

                <div class="summary-card">
                    <div class="summary-card-icon">📊</div>
                    <h3 class="summary-card-title">评估指标</h3>
                    <p class="summary-card-text">
                        分类：准确率、精确率、召回率、F1-score、AUC<br>
                        回归：MAE、MSE、RMSE、R²<br>
                        根据业务选择合适指标
                    </p>
                </div>
            </div>

            <!-- 本章便签板总结 -->
            <div style="position: relative; min-height: 400px; display: flex; justify-content: center; align-items: center; gap: 1rem; flex-wrap: wrap; margin: 3rem 0;">

                <div class="sticky-note-container" style="max-width: 280px; position: relative; top: -20px; left: -30px;">
                    <div class="sticky-pin red"></div>
                    <div class="sticky-note" style="transform: rotate(-3deg); padding: 1.5rem 2rem;">
                        <div class="sticky-content">
                            <p class="sticky-text" style="font-size: 1.3rem; text-align: left;">
                                🔴 理论核心<br>
                                损失函数 + 梯度<br>
                                = 机器学习的心脏
                            </p>
                        </div>
                    </div>
                </div>

                <div class="sticky-note-container" style="max-width: 280px; position: relative; top: 30px;">
                    <div class="sticky-pin blue"></div>
                    <div class="sticky-note yellow" style="transform: rotate(2deg); padding: 1.5rem 2rem;">
                        <div class="sticky-content">
                            <p class="sticky-text" style="font-size: 1.3rem; text-align: left;">
                                💡 实践要点<br>
                                正则化防过拟合<br>
                                交叉验证评性能
                            </p>
                        </div>
                    </div>
                </div>

                <div class="sticky-note-container" style="max-width: 280px; position: relative; top: -10px; left: 20px;">
                    <div class="sticky-pin red"></div>
                    <div class="sticky-pin blue"></div>
                    <div class="sticky-note green" style="transform: rotate(-1deg); padding: 1.5rem 2rem;">
                        <div class="sticky-content">
                            <p class="sticky-text" style="font-size: 1.3rem; text-align: left;">
                                ✅ 下一步<br>
                                掌握理论后<br>
                                开始实战项目！
                            </p>
                        </div>
                    </div>
                </div>

            </div>

            <!-- 最终提示 -->
            <div class="alert-box info" style="margin-top: 3rem;">
                <div class="alert-icon">🎓</div>
                <div class="alert-content">
                    <h4 class="alert-title">恭喜完成第2章！</h4>
                    <p class="alert-text">
                        你已经理解了机器学习的数学基础和核心算法！<br><br>
                        <strong>推荐学习路径：</strong><br>
                        1️⃣ 动手实现一个梯度下降算法（从零开始，不用库）<br>
                        2️⃣ 在真实数据集上比较L1、L2正则化的效果<br>
                        3️⃣ 使用交叉验证调优超参数<br>
                        4️⃣ 继续学习第3章《常用算法详解》
                    </p>
                </div>
            </div>
        </div>
    </section>
'''


def optimize_chapter2():
    """Apply deeper optimization to chapter2.html"""

    file_path = Path(__file__).parent / 'chapter2.html'

    if not file_path.exists():
        print(f"❌ File not found: {file_path}")
        return

    print(f"🎨 Optimizing Chapter 2 with deeper enhancements...")
    print()

    content = file_path.read_text(encoding='utf-8')

    # Track changes
    changes = []

    # Insert sticky notes
    for i, note in enumerate(STICKY_NOTES_CH2, 1):
        if note['insert_after'] in content and note['html'] not in content:
            content = content.replace(
                note['insert_after'],
                note['insert_after'] + '\n' + note['html']
            )
            changes.append(f"✓ Added sticky note #{i}")

    # Insert thinking prompts
    for i, prompt in enumerate(THINKING_PROMPTS_CH2, 1):
        if prompt['insert_after'] in content and prompt['html'] not in content:
            content = content.replace(
                prompt['insert_after'],
                prompt['insert_after'] + '\n' + prompt['html']
            )
            changes.append(f"✓ Added thinking prompt #{i}")

    # Insert timeline (look for suitable location)
    if '模型训练' in content and TIMELINE_HTML not in content:
        # Find a good insertion point
        insertion_pattern = r'(模型训练.*?</h[234]>)'
        match = re.search(insertion_pattern, content, re.DOTALL)
        if match:
            insert_pos = match.end()
            content = content[:insert_pos] + '\n' + TIMELINE_HTML + content[insert_pos:]
            changes.append("✓ Added training timeline")

    # Insert alert boxes
    for i, alert in enumerate(ALERT_BOXES_CH2, 1):
        if alert['insert_after'] in content and alert['html'] not in content:
            content = content.replace(
                alert['insert_after'],
                alert['insert_after'] + '\n' + alert['html']
            )
            changes.append(f"✓ Added alert box #{i}")

    # Insert summary cards (at the end, before </body>)
    if SUMMARY_CARDS_CH2 not in content:
        content = content.replace('</body>', SUMMARY_CARDS_CH2 + '\n</body>')
        changes.append("✓ Added comprehensive summary section")

    # Write back
    file_path.write_text(content, encoding='utf-8')

    # Report
    if changes:
        print("\n".join(changes))
        print()
        print(f"✅ Chapter 2 optimization complete! {len(changes)} enhancements added.")
    else:
        print("ℹ️  No new changes applied (may already be optimized)")


if __name__ == '__main__':
    optimize_chapter2()
