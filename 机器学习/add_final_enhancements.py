#!/usr/bin/env python3
"""
添加最终增强元素到 chapter11.html
包括：便签、时间线、思考模块、警告框等
"""

import re
from pathlib import Path

def add_enhancements():
    input_file = Path("/Users/wangshi05/WebstormProjects/正则化/机器学习/chapter11.html")
    content = input_file.read_text(encoding='utf-8')

    # 1. 在交叉验证章节后添加时间线（查找 "🔄 交叉验证"）
    cv_timeline = '''
            <!-- K折交叉验证流程时间线 -->
            <div class="timeline fade-in-trigger delay-2" style="margin: 3rem 0;">
                <div class="timeline-item">
                    <div class="timeline-marker">1</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">数据集划分</h4>
                        <p class="timeline-text">
                            将数据集D随机划分为K个大小相似的互斥子集
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">2</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">迭代训练</h4>
                        <p class="timeline-text">
                            每次用K-1个子集训练，1个子集测试，重复K次
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">3</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">性能平均</h4>
                        <p class="timeline-text">
                            对K次测试结果取平均，得到最终评估结果
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">4</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">模型稳定性</h4>
                        <p class="timeline-text">
                            通过多次验证降低随机性，获得更可靠的性能估计
                        </p>
                    </div>
                </div>
            </div>
'''

    # 在交叉验证标题后添加时间线
    content = re.sub(
        r'(<h2 class="section-title">🔄 交叉验证.*?</h2>)',
        r'\1\n' + cv_timeline,
        content,
        count=1,
        flags=re.DOTALL
    )

    # 2. 在优化算法后添加思考模块
    thinking_box = '''
            <!-- 引导思考模块 -->
            <div class="thinking-prompt fade-in-trigger" style="margin: 3rem 0;">
                <h4 class="thinking-prompt-title">💭 深度思考</h4>
                <p class="thinking-prompt-question">
                    为什么梯度下降可能陷入局部最优？如何改进？
                </p>
                <ul class="thinking-prompt-hints">
                    <li>考虑损失函数的凸性和非凸性</li>
                    <li>思考学习率和动量的作用</li>
                    <li>了解Adam、RMSprop等现代优化器</li>
                </ul>
            </div>
'''

    # 在优化算法标题后添加
    content = re.sub(
        r'(<h2 class="section-title">⚙️ 优化算法.*?</h2>)',
        r'\1\n' + thinking_box,
        content,
        count=1,
        flags=re.DOTALL
    )

    # 3. 在模型评价指标后添加便签板效果
    metrics_notes = '''
            <!-- 评价指标对比便签板 -->
            <div style="position: relative; min-height: 400px; display: flex; justify-content: center; align-items: center; gap: 1.5rem; flex-wrap: wrap; margin: 4rem 0;">

                <div class="sticky-note-container" style="max-width: 280px; position: relative; top: -20px; left: -20px;">
                    <div class="sticky-pin red"></div>
                    <div class="sticky-note yellow" style="transform: rotate(-3deg); padding: 1.8rem 2.2rem;">
                        <div class="sticky-content">
                            <p class="sticky-text" style="font-size: 1.3rem; text-align: left;">
                                🎯 分类任务<br>
                                <strong>Accuracy</strong><br>
                                Precision<br>
                                Recall / F1
                            </p>
                        </div>
                    </div>
                </div>

                <div class="sticky-note-container" style="max-width: 280px; position: relative; top: 25px;">
                    <div class="sticky-pin blue"></div>
                    <div class="sticky-note pink" style="transform: rotate(1.5deg); padding: 1.8rem 2.2rem;">
                        <div class="sticky-content">
                            <p class="sticky-text" style="font-size: 1.3rem; text-align: left;">
                                📊 回归任务<br>
                                <strong>MSE / RMSE</strong><br>
                                MAE<br>
                                R² Score
                            </p>
                        </div>
                    </div>
                </div>

                <div class="sticky-note-container" style="max-width: 280px; position: relative; top: -15px; left: 15px;">
                    <div class="sticky-pin red"></div>
                    <div class="sticky-pin blue"></div>
                    <div class="sticky-note blue" style="transform: rotate(-2deg); padding: 1.8rem 2.2rem;">
                        <div class="sticky-content">
                            <p class="sticky-text" style="font-size: 1.3rem; text-align: left;">
                                🔍 不平衡数据<br>
                                <strong>AUC-ROC</strong><br>
                                PR曲线<br>
                                F-beta
                            </p>
                        </div>
                    </div>
                </div>

            </div>
'''

    # 在模型评价指标标题后添加
    content = re.sub(
        r'(<h2 class="section-title">📏 模型评价指标.*?</h2>)',
        r'\1\n' + metrics_notes,
        content,
        count=1,
        flags=re.DOTALL
    )

    # 4. 在正则化部分添加警告框
    warning_box = '''
            <!-- 正则化使用警告 -->
            <div class="alert-box warning fade-in-trigger" style="margin: 2rem 0;">
                <div class="alert-icon">⚠️</div>
                <div class="alert-content">
                    <h4 class="alert-title">正则化的使用要点</h4>
                    <p class="alert-text">
                        <strong>1. 特征标准化</strong>：使用正则化前必须对特征进行标准化<br>
                        <strong>2. 超参数调节</strong>：λ过大导致欠拟合，过小失去正则化效果<br>
                        <strong>3. 不惩罚偏置项</strong>：通常只对权重w进行惩罚，不惩罚偏置b
                    </p>
                </div>
            </div>
'''

    # 在正则化标题后添加
    content = re.sub(
        r'(<h2 class="section-title">🛡️ 正则化.*?</h2>)',
        r'\1\n' + warning_box,
        content,
        count=1,
        flags=re.DOTALL
    )

    # 5. 在损失函数后添加便签
    loss_note = '''
            <!-- 损失函数便签 -->
            <div class="sticky-note-container fade-in-trigger delay-2" style="margin: 2rem auto;">
                <div class="sticky-pin red"></div>
                <div class="sticky-note green" style="transform: rotate(2deg);">
                    <div class="sticky-content">
                        <p class="sticky-text" style="font-size: 1.5rem;">
                            💡 损失函数选择法则<br>
                            回归任务 → <span class="wavy-underline">MSE</span><br>
                            分类任务 → <span class="wavy-underline">Cross-Entropy</span>
                        </p>
                        <p class="sticky-signature">— ML Cheatsheet</p>
                    </div>
                </div>
            </div>
'''

    # 在损失函数标题后添加
    content = re.sub(
        r'(<h2 class="section-title">📉 损失函数.*?</h2>)',
        r'\1\n' + loss_note,
        content,
        count=1,
        flags=re.DOTALL
    )

    # 6. 在欠拟合与过拟合后添加成功提示
    success_box = '''
            <!-- 诊断与解决方案 -->
            <div class="alert-box success fade-in-trigger" style="margin: 2rem 0;">
                <div class="alert-icon">✅</div>
                <div class="alert-content">
                    <h4 class="alert-title">诊断与解决方案</h4>
                    <p class="alert-text">
                        <strong>欠拟合？</strong>增加模型复杂度、添加特征、减少正则化<br>
                        <strong>过拟合？</strong>增加训练数据、使用正则化、降低模型复杂度<br>
                        <strong>完美平衡？</strong>继续监控，小心测试集泄露
                    </p>
                </div>
            </div>
'''

    # 在欠拟合与过拟合标题后添加
    content = re.sub(
        r'(<h2 class="section-title">📊 欠拟合与过拟合.*?</h2>)',
        r'\1\n' + success_box,
        content,
        count=1,
        flags=re.DOTALL
    )

    # 保存文件
    print("正在保存增强内容...")
    input_file.write_text(content, encoding='utf-8')
    print("✅ 增强完成！")
    print("\n新增内容：")
    print("  ✓ K折交叉验证时间线")
    print("  ✓ 优化算法思考模块")
    print("  ✓ 评价指标便签板")
    print("  ✓ 正则化警告框")
    print("  ✓ 损失函数便签")
    print("  ✓ 欠拟合/过拟合解决方案")

if __name__ == '__main__':
    add_enhancements()
