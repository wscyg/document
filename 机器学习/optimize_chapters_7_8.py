#!/usr/bin/env python3
"""
优化 chapter7.html 和 chapter8.html
添加沉浸式视觉设计：便签效果、卡片总结、思考模块、时间线等
"""

import re
from pathlib import Path


def add_immersive_enhancements(html_content, chapter_num, theme_colors):
    """为章节添加沉浸式增强"""

    # 1. 添加手写字体导入和共享CSS
    font_and_css = '''
    <!-- 手写字体 -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Caveat:wght@400;500;600;700&family=Patrick+Hand&family=Noto+Sans+SC:wght@400;500;600&display=swap" rel="stylesheet">

    <!-- 核心沉浸式样式系统 -->
    <link rel="stylesheet" href="shared/ml-immersive-system.css">

    <style>
        /* 章节主题色覆盖 */
        :root {
            --accent-primary: ''' + theme_colors['primary'] + ''';
            --accent-secondary: ''' + theme_colors['secondary'] + ''';
            --accent-glow: ''' + theme_colors['glow'] + ''';
        }
    </style>
'''

    # 插入到 <title> 之后
    html_content = re.sub(
        r'(<title>.*?</title>)',
        r'\1' + font_and_css,
        html_content,
        flags=re.DOTALL
    )

    # 2. 在 </body> 之前添加交互脚本
    interaction_script = '''
    <!-- 核心交互脚本 -->
    <script src="shared/ml-immersive-interactions.js"></script>

    <!-- 氛围光背景 -->
    <div class="ambient-bg">
        <div class="ambient-light ambient-light-1"></div>
        <div class="ambient-light ambient-light-2"></div>
        <div class="ambient-light ambient-light-3"></div>
    </div>
'''

    html_content = html_content.replace('</body>', interaction_script + '\n</body>')

    return html_content


def enhance_chapter7(html_path):
    """优化第7章 - 感知机"""
    print(f"🔨 优化 {html_path.name}...")

    content = html_path.read_text(encoding='utf-8')

    # 定义主题色
    theme = {
        'primary': '#00bcd4',
        'secondary': '#9c27b0',
        'glow': 'rgba(0, 188, 212, 0.3)'
    }

    # 添加基础增强
    content = add_immersive_enhancements(content, 7, theme)

    # ===== 添加历史花絮便签 =====
    # 在"感知机的诞生"部分后添加
    history_sticky = '''
            <!-- 历史花絮便签 -->
            <div class="sticky-note-container fade-in-trigger delay-2">
                <div class="sticky-pin red"></div>
                <div class="sticky-pin blue"></div>
                <div class="sticky-note yellow">
                    <div class="sticky-content">
                        <p class="sticky-text">
                            "Rosenblatt's perceptron demo at Cornell —<br>
                            <span class="wavy-underline">newspaper headline: 'Electronic Brain'!</span>"
                        </p>
                        <p class="sticky-signature">— NY Times, 1958.7.8</p>
                    </div>
                </div>
            </div>
'''

    # 查找合适的插入位置（历史背景后）
    content = re.sub(
        r'(1957.*?感知机.*?</p>)',
        r'\1\n' + history_sticky,
        content,
        count=1,
        flags=re.DOTALL
    )

    # ===== 添加关键发现便签 =====
    insight_sticky = '''
            <!-- 关键发现便签 -->
            <div class="sticky-note-container fade-in-trigger delay-1">
                <div class="sticky-pin red"></div>
                <div class="sticky-pin blue"></div>
                <div class="sticky-note pink">
                    <div class="sticky-content">
                        <p class="sticky-text">
                            "💡 Insight:<br>
                            Linear boundary can only solve<br>
                            <span class="wavy-underline">linearly separable problems</span>"
                        </p>
                        <p class="sticky-signature">— Minsky & Papert, 1969</p>
                    </div>
                </div>
            </div>
'''

    # 在XOR问题讨论附近插入
    content = re.sub(
        r'(异或.*?XOR.*?无法.*?解决.*?</p>)',
        r'\1\n' + insight_sticky,
        content,
        count=1,
        flags=re.DOTALL | re.IGNORECASE
    )

    # ===== 添加思考模块 =====
    thinking_prompt = '''
            <!-- 引导思考模块 -->
            <div class="thinking-prompt">
                <h4 class="thinking-prompt-title">💭 思考时间</h4>
                <p class="thinking-prompt-question">
                    为什么感知机无法解决XOR问题？如果给你添加一个隐藏层，你会如何设计？
                </p>
                <ul class="thinking-prompt-hints">
                    <li>考虑XOR的真值表特点</li>
                    <li>思考线性分类器的几何意义</li>
                    <li>想象如何用多个超平面组合</li>
                </ul>
            </div>
'''

    # 在感知机局限性讨论后插入
    content = re.sub(
        r'(感知机.*?局限.*?</h[23]>)',
        r'\1\n' + thinking_prompt,
        content,
        count=1,
        flags=re.DOTALL | re.IGNORECASE
    )

    # ===== 添加算法流程时间线 =====
    timeline = '''
            <!-- 感知机训练流程时间线 -->
            <div class="timeline fade-in-trigger delay-2">
                <div class="timeline-item">
                    <div class="timeline-marker">1</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">初始化权重</h4>
                        <p class="timeline-text">
                            随机初始化权重向量 w 和偏置 b，或设置为零向量
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">2</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">前向传播</h4>
                        <p class="timeline-text">
                            计算线性组合：z = w·x + b<br>
                            应用激活函数：y = sign(z)
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">3</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">计算误差</h4>
                        <p class="timeline-text">
                            比较预测值 ŷ 与真实标签 y<br>
                            误差 e = y - ŷ
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">4</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">更新权重</h4>
                        <p class="timeline-text">
                            仅当分类错误时更新：<br>
                            w ← w + η · e · x<br>
                            b ← b + η · e
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">5</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">迭代直到收敛</h4>
                        <p class="timeline-text">
                            重复步骤2-4，直到所有样本都被正确分类<br>
                            或达到最大迭代次数
                        </p>
                    </div>
                </div>
            </div>
'''

    # 在算法描述部分插入
    content = re.sub(
        r'(感知机.*?算法.*?步骤.*?</h[23]>)',
        r'\1\n' + timeline,
        content,
        count=1,
        flags=re.DOTALL | re.IGNORECASE
    )

    # ===== 添加警告框 =====
    warning_box = '''
            <!-- 常见陷阱警告 -->
            <div class="alert-box warning fade-in-trigger">
                <div class="alert-icon">⚠️</div>
                <div class="alert-content">
                    <h4 class="alert-title">常见陷阱</h4>
                    <p class="alert-text">
                        <strong>学习率过大</strong>：可能导致权重震荡，永不收敛<br>
                        <strong>学习率过小</strong>：收敛速度极慢，训练时间过长<br>
                        <strong>数据不可分</strong>：感知机将永远无法找到合适的决策边界
                    </p>
                </div>
            </div>
'''

    # 在训练参数讨论后插入
    content = re.sub(
        r'(学习率.*?learning rate.*?</p>)',
        r'\1\n' + warning_box,
        content,
        count=1,
        flags=re.DOTALL | re.IGNORECASE
    )

    # ===== 添加概念卡片 =====
    summary_cards = '''
            <!-- 核心概念卡片 -->
            <div class="summary-grid">
                <div class="summary-card slide-up-trigger delay-1">
                    <div class="summary-card-icon">⚡</div>
                    <h3 class="summary-card-title">感知机原理</h3>
                    <p class="summary-card-text">
                        通过线性组合和阈值函数，将输入空间分为两个半空间，
                        实现二分类任务
                    </p>
                </div>

                <div class="summary-card slide-up-trigger delay-2">
                    <div class="summary-card-icon">📐</div>
                    <h3 class="summary-card-title">几何意义</h3>
                    <p class="summary-card-text">
                        权重向量 w 决定决策边界的方向，
                        偏置 b 决定边界与原点的距离
                    </p>
                </div>

                <div class="summary-card slide-up-trigger delay-3">
                    <div class="summary-card-icon">🔄</div>
                    <h3 class="summary-card-title">学习过程</h3>
                    <p class="summary-card-text">
                        通过错误驱动的学习规则，不断调整权重，
                        直到所有样本被正确分类
                    </p>
                </div>
            </div>
'''

    # 在开头理论介绍后插入
    content = re.sub(
        r'(感知机.*?是.*?神经网络.*?基础.*?</p>)',
        r'\1\n' + summary_cards,
        content,
        count=1,
        flags=re.DOTALL | re.IGNORECASE
    )

    # ===== 添加成功提示框 =====
    success_box = '''
            <!-- 关键收获 -->
            <div class="alert-box success fade-in-trigger">
                <div class="alert-icon">✅</div>
                <div class="alert-content">
                    <h4 class="alert-title">本章关键收获</h4>
                    <p class="alert-text">
                        <strong>1. 理解感知机的生物学启发</strong> — 模拟神经元的阈值激活机制<br>
                        <strong>2. 掌握线性分类器的几何意义</strong> — 决策边界就是超平面<br>
                        <strong>3. 认识感知机的局限性</strong> — 只能解决线性可分问题<br>
                        <strong>4. 了解神经网络的发展历程</strong> — 从感知机到多层网络
                    </p>
                </div>
            </div>
'''

    # 在章节结尾插入
    content = re.sub(
        r'(</section>\s*</div>\s*</body>)',
        success_box + r'\n\1',
        content,
        count=1,
        flags=re.DOTALL
    )

    # 保存文件
    html_path.write_text(content, encoding='utf-8')
    print(f"✅ {html_path.name} 优化完成！")


def enhance_chapter8(html_path):
    """优化第8章 - 聚类算法"""
    print(f"🔨 优化 {html_path.name}...")

    content = html_path.read_text(encoding='utf-8')

    # 定义主题色
    theme = {
        'primary': '#4facfe',
        'secondary': '#00f2fe',
        'glow': 'rgba(79, 172, 254, 0.3)'
    }

    # 添加基础增强
    content = add_immersive_enhancements(content, 8, theme)

    # ===== 添加历史花絮便签 =====
    history_sticky = '''
            <!-- 历史花絮便签 -->
            <div class="sticky-note-container fade-in-trigger delay-2">
                <div class="sticky-pin red"></div>
                <div class="sticky-pin blue"></div>
                <div class="sticky-note blue">
                    <div class="sticky-content">
                        <p class="sticky-text">
                            "K-means algorithm published in 1967,<br>
                            but the idea traces back to<br>
                            <span class="wavy-underline">1950s signal processing!</span>"
                        </p>
                        <p class="sticky-signature">— MacQueen, 1967</p>
                    </div>
                </div>
            </div>
'''

    # 在K-means历史介绍后插入
    content = re.sub(
        r'(K-means.*?1967.*?</p>)',
        r'\1\n' + history_sticky,
        content,
        count=1,
        flags=re.DOTALL | re.IGNORECASE
    )

    # ===== 添加关键发现便签板 =====
    sticky_board = '''
            <!-- 关键发现便签板 -->
            <div style="position: relative; min-height: 400px; display: flex; justify-content: center; align-items: center; gap: 1rem; flex-wrap: wrap; margin: 3rem 0;">

                <div class="sticky-note-container" style="max-width: 280px; position: relative; top: -20px; left: -30px;">
                    <div class="sticky-pin red"></div>
                    <div class="sticky-note" style="transform: rotate(-3deg); padding: 1.5rem 2rem;">
                        <div class="sticky-content">
                            <p class="sticky-text" style="font-size: 1.3rem; text-align: left;">
                                🔴 挑战<br>
                                如何自动发现<br>
                                数据的内在结构？
                            </p>
                        </div>
                    </div>
                </div>

                <div class="sticky-note-container" style="max-width: 280px; position: relative; top: 30px;">
                    <div class="sticky-pin blue"></div>
                    <div class="sticky-note yellow" style="transform: rotate(2deg); padding: 1.5rem 2rem;">
                        <div class="sticky-content">
                            <p class="sticky-text" style="font-size: 1.3rem; text-align: left;">
                                💡 方案<br>
                                相似的点聚在一起<br>
                                距离是关键！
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
                                ✅ K-means<br>
                                简单、快速、有效<br>
                                广泛应用！
                            </p>
                        </div>
                    </div>
                </div>

            </div>
'''

    # 在聚类算法介绍后插入
    content = re.sub(
        r'(聚类.*?无监督学习.*?</p>)',
        r'\1\n' + sticky_board,
        content,
        count=1,
        flags=re.DOTALL | re.IGNORECASE
    )

    # ===== 添加K-means算法流程时间线 =====
    kmeans_timeline = '''
            <!-- K-means算法流程 -->
            <div class="timeline fade-in-trigger delay-2">
                <div class="timeline-item">
                    <div class="timeline-marker">1</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">初始化聚类中心</h4>
                        <p class="timeline-text">
                            随机选择 K 个数据点作为初始聚类中心<br>
                            或使用 K-means++ 智能初始化
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">2</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">分配数据点</h4>
                        <p class="timeline-text">
                            计算每个点到各聚类中心的距离<br>
                            将点分配给最近的聚类中心
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">3</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">更新聚类中心</h4>
                        <p class="timeline-text">
                            计算每个簇内所有点的均值<br>
                            将均值作为新的聚类中心
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">4</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">检查收敛</h4>
                        <p class="timeline-text">
                            如果聚类中心不再变化，或变化很小<br>
                            算法收敛，停止迭代
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">5</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">输出结果</h4>
                        <p class="timeline-text">
                            返回最终的聚类中心和每个点的簇标签<br>
                            可视化聚类结果
                        </p>
                    </div>
                </div>
            </div>
'''

    # 在K-means算法描述后插入
    content = re.sub(
        r'(K-means.*?算法.*?步骤.*?</h[23]>)',
        r'\1\n' + kmeans_timeline,
        content,
        count=1,
        flags=re.DOTALL | re.IGNORECASE
    )

    # ===== 添加思考模块 =====
    thinking_prompt = '''
            <!-- 引导思考模块 -->
            <div class="thinking-prompt">
                <h4 class="thinking-prompt-title">💭 思考时间</h4>
                <p class="thinking-prompt-question">
                    为什么K-means算法对初始聚类中心的选择很敏感？如何改进？
                </p>
                <ul class="thinking-prompt-hints">
                    <li>考虑局部最优解的问题</li>
                    <li>思考不同初始化会导致什么结果</li>
                    <li>了解K-means++的改进思路</li>
                    <li>评估运行多次取最佳结果的方法</li>
                </ul>
            </div>
'''

    # 在初始化讨论后插入
    content = re.sub(
        r'(初始化.*?敏感.*?</p>)',
        r'\1\n' + thinking_prompt,
        content,
        count=1,
        flags=re.DOTALL | re.IGNORECASE
    )

    # ===== 添加警告框 =====
    warning_box = '''
            <!-- 常见陷阱警告 -->
            <div class="alert-box warning fade-in-trigger">
                <div class="alert-icon">⚠️</div>
                <div class="alert-content">
                    <h4 class="alert-title">K-means常见陷阱</h4>
                    <p class="alert-text">
                        <strong>K值选择困难</strong>：需要事先知道聚类数量，可用肘部法则辅助<br>
                        <strong>对异常值敏感</strong>：均值计算容易被极端值影响<br>
                        <strong>假设簇是球形</strong>：对非凸形状的簇效果不佳<br>
                        <strong>局部最优</strong>：不同初始化可能得到不同结果
                    </p>
                </div>
            </div>
'''

    # 在局限性讨论后插入
    content = re.sub(
        r'(K-means.*?局限.*?</h[23]>)',
        r'\1\n' + warning_box,
        content,
        count=1,
        flags=re.DOTALL | re.IGNORECASE
    )

    # ===== 添加概念卡片 =====
    summary_cards = '''
            <!-- 聚类算法对比卡片 -->
            <div class="summary-grid">
                <div class="summary-card slide-up-trigger delay-1">
                    <div class="summary-card-icon">🎯</div>
                    <h3 class="summary-card-title">K-means</h3>
                    <p class="summary-card-text">
                        <strong>优点</strong>：简单快速，易于实现<br>
                        <strong>缺点</strong>：需要指定K值，对初始化敏感<br>
                        <strong>适用</strong>：大规模数据，球形簇
                    </p>
                </div>

                <div class="summary-card slide-up-trigger delay-2">
                    <div class="summary-card-icon">🌲</div>
                    <h3 class="summary-card-title">层次聚类</h3>
                    <p class="summary-card-text">
                        <strong>优点</strong>：无需指定K值，可视化树状图<br>
                        <strong>缺点</strong>：计算复杂度高O(n³)<br>
                        <strong>适用</strong>：小规模数据，探索性分析
                    </p>
                </div>

                <div class="summary-card slide-up-trigger delay-3">
                    <div class="summary-card-icon">🔍</div>
                    <h3 class="summary-card-title">DBSCAN</h3>
                    <p class="summary-card-text">
                        <strong>优点</strong>：发现任意形状簇，识别噪声点<br>
                        <strong>缺点</strong>：参数调优困难<br>
                        <strong>适用</strong>：非凸形状，有噪声的数据
                    </p>
                </div>
            </div>
'''

    # 在算法对比部分插入
    content = re.sub(
        r'(常见.*?聚类算法.*?</h[23]>)',
        r'\1\n' + summary_cards,
        content,
        count=1,
        flags=re.DOTALL | re.IGNORECASE
    )

    # ===== 添加信息提示框 =====
    info_box = '''
            <!-- 评估指标说明 -->
            <div class="alert-box info fade-in-trigger">
                <div class="alert-icon">📊</div>
                <div class="alert-content">
                    <h4 class="alert-title">聚类评估指标</h4>
                    <p class="alert-text">
                        <strong>轮廓系数 (Silhouette)</strong>：-1到1，越接近1越好<br>
                        <strong>Calinski-Harabasz指数</strong>：簇间方差与簇内方差的比值<br>
                        <strong>Davies-Bouldin指数</strong>：簇内距离与簇间距离的比值，越小越好<br>
                        <strong>肘部法则 (Elbow Method)</strong>：通过SSE曲线选择最佳K值
                    </p>
                </div>
            </div>
'''

    # 在评估部分插入
    content = re.sub(
        r'(聚类.*?评估.*?</h[23]>)',
        r'\1\n' + info_box,
        content,
        count=1,
        flags=re.DOTALL | re.IGNORECASE
    )

    # ===== 添加成功提示框 =====
    success_box = '''
            <!-- 关键收获 -->
            <div class="alert-box success fade-in-trigger">
                <div class="alert-icon">✅</div>
                <div class="alert-content">
                    <h4 class="alert-title">本章关键收获</h4>
                    <p class="alert-text">
                        <strong>1. 理解无监督学习的核心思想</strong> — 从无标签数据中发现模式<br>
                        <strong>2. 掌握K-means算法原理</strong> — EM算法的经典应用<br>
                        <strong>3. 了解距离度量的重要性</strong> — 不同距离函数适用不同场景<br>
                        <strong>4. 学会评估聚类质量</strong> — 轮廓系数、肘部法则等方法<br>
                        <strong>5. 认识聚类算法的局限性</strong> — 根据数据特点选择合适算法
                    </p>
                </div>
            </div>
'''

    # 在章节结尾插入
    content = re.sub(
        r'(</section>\s*</div>\s*</body>)',
        success_box + r'\n\1',
        content,
        count=1,
        flags=re.DOTALL
    )

    # 保存文件
    html_path.write_text(content, encoding='utf-8')
    print(f"✅ {html_path.name} 优化完成！")


def main():
    """主函数"""
    base_dir = Path(__file__).parent

    chapter7 = base_dir / 'chapter7.html'
    chapter8 = base_dir / 'chapter8.html'

    if not chapter7.exists():
        print(f"❌ 文件不存在: {chapter7}")
        return

    if not chapter8.exists():
        print(f"❌ 文件不存在: {chapter8}")
        return

    print("=" * 60)
    print("🚀 开始优化 chapter7.html 和 chapter8.html")
    print("=" * 60)

    # 备份原文件
    import shutil
    from datetime import datetime
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

    backup7 = chapter7.with_suffix(f'.backup_{timestamp}.html')
    backup8 = chapter8.with_suffix(f'.backup_{timestamp}.html')

    shutil.copy2(chapter7, backup7)
    shutil.copy2(chapter8, backup8)
    print(f"📦 备份已创建: {backup7.name}, {backup8.name}")

    # 执行优化
    enhance_chapter7(chapter7)
    print()
    enhance_chapter8(chapter8)

    print()
    print("=" * 60)
    print("✨ 所有优化完成！")
    print("=" * 60)
    print("\n增强内容包括：")
    print("  ✅ 沉浸式氛围光背景")
    print("  ✅ 便签效果（历史花絮、关键发现）")
    print("  ✅ 卡片式总结（圆角渐变、悬停效果）")
    print("  ✅ 引导思考模块（思考问题 + 提示）")
    print("  ✅ 时间线展示（算法流程）")
    print("  ✅ 警告框、成功提示、信息框")
    print("  ✅ 手写字体（Caveat, Patrick Hand）")
    print("  ✅ 滚动触发动画")
    print("  ✅ 侧边导航和进度条")
    print("\n现在可以在浏览器中打开查看效果！")


if __name__ == '__main__':
    main()
