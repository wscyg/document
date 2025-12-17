#!/usr/bin/env python3
"""
优化机器学习教程 Chapter 5 和 Chapter 6
添加沉浸式学习体验：便签、卡片、思考模块、时间线等
"""

import re
from pathlib import Path

def create_optimized_chapter5():
    """创建优化后的第5章"""

    html_content = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>第5章：线性回归 - 寻找数据背后的规律</title>

    <!-- 核心样式 -->
    <link rel="stylesheet" href="./shared/ml-immersive-system.css">

    <!-- 手写字体 -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Caveat:wght@400;500;600;700&family=Patrick+Hand&family=Noto+Sans+SC:wght@400;500;600&family=Noto+Serif+SC:wght@400;600;700&display=swap" rel="stylesheet">

    <style>
        /* 章节主题色 - 线性回归（绿色系） */
        :root {
            --accent-primary: #22c55e;
            --accent-secondary: #10b981;
            --accent-glow: rgba(34, 197, 94, 0.3);
        }
    </style>
</head>
<body>

    <!-- 氛围背景 -->
    <div class="ambient-bg">
        <div class="ambient-light ambient-light-1"></div>
        <div class="ambient-light ambient-light-2"></div>
        <div class="ambient-light ambient-light-3"></div>
    </div>

    <!-- Hero 区域 -->
    <section class="hero-section">
        <h1 class="hero-title">线性回归</h1>
        <p class="hero-subtitle">寻找数据背后的规律 - 从散点到直线的智慧之旅</p>

        <div class="hero-stats">
            <div class="hero-stat">
                <span class="hero-stat-value">1</span>
                <span class="hero-stat-label">核心算法</span>
            </div>
            <div class="hero-stat">
                <span class="hero-stat-value">3</span>
                <span class="hero-stat-label">关键公式</span>
            </div>
            <div class="hero-stat">
                <span class="hero-stat-value">45</span>
                <span class="hero-stat-label">分钟掌握</span>
            </div>
        </div>

        <div class="scroll-indicator">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M12 5v14M19 12l-7 7-7-7"/>
            </svg>
        </div>
    </section>

    <!-- 主内容区域 -->
    <main class="main-container">

        <!-- 第1节：引言 -->
        <section id="introduction" class="chapter-section" data-title="引言">
            <h2 class="slide-up-trigger">1. 引言：为什么学习线性回归？</h2>

            <p class="fade-in-trigger delay-1">
                在机器学习的世界里，<strong>线性回归</strong>是最简单也最强大的算法之一。
                它就像数学中的"Hello World"——看似简单，却包含了机器学习的核心思想。
            </p>

            <p class="fade-in-trigger delay-2">
                想象一下：你有一组房价数据，能否通过房屋面积预测价格？这就是线性回归要解决的问题。
            </p>

            <!-- 便签：历史花絮 -->
            <div class="sticky-note-container fade-in-trigger delay-3">
                <div class="sticky-pin red"></div>
                <div class="sticky-pin blue"></div>
                <div class="sticky-note yellow">
                    <div class="sticky-content">
                        <p class="sticky-text">
                            "最小二乘法由高斯在1795年发明<br>
                            当时他才<span class="wavy-underline">18岁</span>！"
                        </p>
                        <p class="sticky-signature">— 数学史趣闻</p>
                    </div>
                </div>
            </div>

            <!-- 引用块 -->
            <div class="quote-block fade-in-trigger delay-4">
                <p class="quote-text">
                    一切复杂的模型都源于简单的线性关系。掌握线性回归，你就掌握了机器学习的基石。
                </p>
                <span class="quote-author">— 机器学习箴言</span>
            </div>
        </section>

        <!-- 第2节：核心概念 -->
        <section id="core-concepts" class="chapter-section" data-title="核心概念">
            <h2 class="slide-up-trigger">2. 核心概念：什么是线性回归？</h2>

            <p class="fade-in-trigger delay-1">
                线性回归的核心思想非常直观：<strong>用一条直线来拟合数据点</strong>。
            </p>

            <!-- 卡片式总结 -->
            <div class="summary-grid">
                <div class="summary-card slide-up-trigger delay-1">
                    <div class="summary-card-icon">📐</div>
                    <h3 class="summary-card-title">数学形式</h3>
                    <p class="summary-card-text">
                        y = w·x + b<br>
                        w: 斜率（权重）<br>
                        b: 截距（偏置）
                    </p>
                </div>

                <div class="summary-card slide-up-trigger delay-2">
                    <div class="summary-card-icon">🎯</div>
                    <h3 class="summary-card-title">目标函数</h3>
                    <p class="summary-card-text">
                        最小化预测值与真实值的差距<br>
                        Loss = Σ(y_pred - y_true)²<br>
                        均方误差（MSE）
                    </p>
                </div>

                <div class="summary-card slide-up-trigger delay-3">
                    <div class="summary-card-icon">⚡</div>
                    <h3 class="summary-card-title">求解方法</h3>
                    <p class="summary-card-text">
                        1. 解析解：正规方程<br>
                        2. 数值解：梯度下降<br>
                        两种方法殊途同归
                    </p>
                </div>
            </div>

            <!-- 引导思考 -->
            <div class="thinking-prompt fade-in-trigger delay-4">
                <h4 class="thinking-prompt-title">💭 思考时间</h4>
                <p class="thinking-prompt-question">
                    为什么用"平方误差"而不是"绝对值误差"？
                </p>
                <ul class="thinking-prompt-hints">
                    <li>平方误差可导，便于优化</li>
                    <li>平方误差对离群点更敏感</li>
                    <li>平方误差有良好的几何解释</li>
                </ul>
            </div>
        </section>

        <!-- 第3节：算法流程 -->
        <section id="algorithm" class="chapter-section" data-title="算法流程">
            <h2 class="slide-up-trigger">3. 算法流程：如何训练线性回归模型？</h2>

            <p class="fade-in-trigger delay-1">
                线性回归的训练过程可以分为以下几个步骤：
            </p>

            <!-- 时间线 -->
            <div class="timeline fade-in-trigger delay-2">
                <div class="timeline-item">
                    <div class="timeline-marker">1</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">初始化参数</h4>
                        <p class="timeline-text">
                            设置初始权重 w = 0, 偏置 b = 0<br>
                            或使用随机初始化
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">2</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">前向传播</h4>
                        <p class="timeline-text">
                            计算预测值：y_pred = w·x + b<br>
                            对所有训练样本进行预测
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">3</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">计算损失</h4>
                        <p class="timeline-text">
                            计算均方误差：MSE = (1/n)Σ(y_pred - y_true)²<br>
                            衡量模型预测的准确度
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">4</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">反向传播</h4>
                        <p class="timeline-text">
                            计算梯度：∂Loss/∂w, ∂Loss/∂b<br>
                            确定参数更新方向
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">5</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">更新参数</h4>
                        <p class="timeline-text">
                            w = w - α·∂Loss/∂w<br>
                            b = b - α·∂Loss/∂b<br>
                            α: 学习率
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">6</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">迭代优化</h4>
                        <p class="timeline-text">
                            重复步骤2-5，直到损失收敛<br>
                            或达到最大迭代次数
                        </p>
                    </div>
                </div>
            </div>
        </section>

        <!-- 第4节：代码实现 -->
        <section id="implementation" class="chapter-section" data-title="代码实现">
            <h2 class="slide-up-trigger">4. 代码实现：从零实现线性回归</h2>

            <p class="fade-in-trigger delay-1">
                让我们用 Python 从零实现一个简单的线性回归模型：
            </p>

            <!-- 代码块 1: NumPy实现 -->
            <div class="code-block fade-in-trigger delay-2">
                <div class="code-block-header">
                    <span class="code-block-title">Python - NumPy 实现</span>
                    <button class="code-copy-btn">复制</button>
                </div>
                <pre class="code-content"><code>import numpy as np

class LinearRegression:
    def __init__(self, learning_rate=0.01, epochs=1000):
        self.lr = learning_rate
        self.epochs = epochs
        self.w = None
        self.b = None

    def fit(self, X, y):
        """训练模型"""
        n_samples, n_features = X.shape

        # 初始化参数
        self.w = np.zeros(n_features)
        self.b = 0

        # 梯度下降
        for epoch in range(self.epochs):
            # 前向传播
            y_pred = np.dot(X, self.w) + self.b

            # 计算梯度
            dw = (1/n_samples) * np.dot(X.T, (y_pred - y))
            db = (1/n_samples) * np.sum(y_pred - y)

            # 更新参数
            self.w -= self.lr * dw
            self.b -= self.lr * db

            # 打印损失
            if epoch % 100 == 0:
                loss = np.mean((y_pred - y) ** 2)
                print(f'Epoch {epoch}, Loss: {loss:.4f}')

    def predict(self, X):
        """预测"""
        return np.dot(X, self.w) + self.b

# 使用示例
X = np.array([[1], [2], [3], [4], [5]])
y = np.array([2, 4, 5, 4, 5])

model = LinearRegression(learning_rate=0.01, epochs=1000)
model.fit(X, y)

# 预测
X_test = np.array([[6], [7]])
predictions = model.predict(X_test)
print(f'Predictions: {predictions}')</code></pre>
            </div>

            <!-- 警告框 -->
            <div class="alert-box warning fade-in-trigger delay-3">
                <div class="alert-icon">⚠️</div>
                <div class="alert-content">
                    <h4 class="alert-title">注意事项</h4>
                    <p class="alert-text">
                        1. 学习率不宜过大，否则可能导致不收敛<br>
                        2. 特征需要归一化，避免数值不稳定<br>
                        3. 检查损失是否持续下降
                    </p>
                </div>
            </div>

            <!-- 代码块 2: Sklearn实现 -->
            <div class="code-block fade-in-trigger delay-4">
                <div class="code-block-header">
                    <span class="code-block-title">Python - Scikit-learn 实现</span>
                    <button class="code-copy-btn">复制</button>
                </div>
                <pre class="code-content"><code>from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np

# 生成示例数据
np.random.seed(42)
X = 2 * np.random.rand(100, 1)
y = 4 + 3 * X + np.random.randn(100, 1)

# 分割数据集
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 训练模型
model = LinearRegression()
model.fit(X_train, y_train)

# 预测
y_pred = model.predict(X_test)

# 评估
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f'权重 w: {model.coef_[0][0]:.4f}')
print(f'偏置 b: {model.intercept_[0]:.4f}')
print(f'MSE: {mse:.4f}')
print(f'R²: {r2:.4f}')</code></pre>
            </div>
        </section>

        <!-- 第5节：实践案例 -->
        <section id="case-study" class="chapter-section" data-title="实践案例">
            <h2 class="slide-up-trigger">5. 实践案例：波士顿房价预测</h2>

            <p class="fade-in-trigger delay-1">
                让我们通过一个真实案例来理解线性回归的应用：预测波士顿地区的房价。
            </p>

            <!-- 便签板效果 -->
            <div style="position: relative; min-height: 400px; display: flex; justify-content: center; align-items: center; gap: 1rem; flex-wrap: wrap; margin: 3rem 0;">

                <div class="sticky-note-container" style="max-width: 280px; position: relative; top: -20px; left: -30px;">
                    <div class="sticky-pin red"></div>
                    <div class="sticky-note" style="transform: rotate(-3deg); padding: 1.5rem 2rem;">
                        <div class="sticky-content">
                            <p class="sticky-text" style="font-size: 1.3rem; text-align: left;">
                                🔴 数据集<br>
                                506个样本<br>
                                13个特征<br>
                                目标：房价
                            </p>
                        </div>
                    </div>
                </div>

                <div class="sticky-note-container" style="max-width: 280px; position: relative; top: 30px;">
                    <div class="sticky-pin blue"></div>
                    <div class="sticky-note pink" style="transform: rotate(2deg); padding: 1.5rem 2rem;">
                        <div class="sticky-content">
                            <p class="sticky-text" style="font-size: 1.3rem; text-align: left;">
                                💡 关键特征<br>
                                RM: 房间数<br>
                                LSTAT: 低收入人口比例<br>
                                PTRATIO: 师生比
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
                                ✅ 结果<br>
                                R² = 0.74<br>
                                MSE = 21.89<br>
                                效果良好！
                            </p>
                        </div>
                    </div>
                </div>

            </div>

            <!-- 成功提示 -->
            <div class="alert-box success fade-in-trigger">
                <div class="alert-icon">✅</div>
                <div class="alert-content">
                    <h4 class="alert-title">关键收获</h4>
                    <p class="alert-text">
                        通过这个案例，我们学会了：<br>
                        1. 如何处理多维特征<br>
                        2. 如何评估模型性能（R²和MSE）<br>
                        3. 如何解释模型的预测结果
                    </p>
                </div>
            </div>
        </section>

        <!-- 第6节：深入理解 -->
        <section id="deep-dive" class="chapter-section" data-title="深入理解">
            <h2 class="slide-up-trigger">6. 深入理解：线性回归的数学原理</h2>

            <p class="fade-in-trigger delay-1">
                让我们深入探讨线性回归背后的数学原理。
            </p>

            <!-- 卡片式总结 -->
            <div class="summary-grid">
                <div class="summary-card slide-up-trigger delay-1">
                    <div class="summary-card-icon">📊</div>
                    <h3 class="summary-card-title">正规方程</h3>
                    <p class="summary-card-text">
                        w = (X<sup>T</sup>X)<sup>-1</sup>X<sup>T</sup>y<br><br>
                        优点：一步到位，无需迭代<br>
                        缺点：特征多时计算慢
                    </p>
                </div>

                <div class="summary-card slide-up-trigger delay-2">
                    <div class="summary-card-icon">📈</div>
                    <h3 class="summary-card-title">梯度下降</h3>
                    <p class="summary-card-text">
                        迭代更新：w = w - α·∇L<br><br>
                        优点：适合大数据<br>
                        缺点：需要调学习率
                    </p>
                </div>

                <div class="summary-card slide-up-trigger delay-3">
                    <div class="summary-card-icon">🎲</div>
                    <h3 class="summary-card-title">概率解释</h3>
                    <p class="summary-card-text">
                        假设：y = wx + b + ε<br>
                        ε ~ N(0, σ²)<br><br>
                        最小二乘 = 最大似然估计
                    </p>
                </div>
            </div>

            <!-- 便签：关键发现 -->
            <div class="sticky-note-container fade-in-trigger delay-4" style="margin-top: 3rem;">
                <div class="sticky-pin red"></div>
                <div class="sticky-pin blue"></div>
                <div class="sticky-note blue">
                    <div class="sticky-content">
                        <p class="sticky-text">
                            "线性回归的假设：<br>
                            1. 线性关系<br>
                            2. 独立同分布<br>
                            3. <span class="wavy-underline">高斯噪声</span>"
                        </p>
                        <p class="sticky-signature">— 数学假设</p>
                    </div>
                </div>
            </div>
        </section>

        <!-- 第7节：常见问题 -->
        <section id="common-issues" class="chapter-section" data-title="常见问题">
            <h2 class="slide-up-trigger">7. 常见问题与解决方案</h2>

            <p class="fade-in-trigger delay-1">
                在实际应用中，我们经常会遇到以下问题：
            </p>

            <!-- 警告框组 -->
            <div class="alert-box error fade-in-trigger delay-2">
                <div class="alert-icon">❌</div>
                <div class="alert-content">
                    <h4 class="alert-title">问题1：过拟合</h4>
                    <p class="alert-text">
                        <strong>症状：</strong>训练集表现好，测试集表现差<br>
                        <strong>原因：</strong>模型过于复杂，捕捉了噪声<br>
                        <strong>解决：</strong>使用正则化（Ridge/Lasso）
                    </p>
                </div>
            </div>

            <div class="alert-box warning fade-in-trigger delay-3">
                <div class="alert-icon">⚠️</div>
                <div class="alert-content">
                    <h4 class="alert-title">问题2：多重共线性</h4>
                    <p class="alert-text">
                        <strong>症状：</strong>特征之间高度相关<br>
                        <strong>原因：</strong>特征冗余<br>
                        <strong>解决：</strong>特征选择、PCA降维
                    </p>
                </div>
            </div>

            <div class="alert-box info fade-in-trigger delay-4">
                <div class="alert-icon">💡</div>
                <div class="alert-content">
                    <h4 class="alert-title">问题3：数值不稳定</h4>
                    <p class="alert-text">
                        <strong>症状：</strong>梯度爆炸或消失<br>
                        <strong>原因：</strong>特征尺度差异大<br>
                        <strong>解决：</strong>特征归一化（StandardScaler）
                    </p>
                </div>
            </div>
        </section>

        <!-- 第8节：总结 -->
        <section id="summary" class="chapter-section" data-title="章节总结">
            <h2 class="slide-up-trigger">8. 本章总结</h2>

            <p class="fade-in-trigger delay-1">
                让我们回顾一下本章的核心要点：
            </p>

            <!-- 总结卡片网格 -->
            <div class="summary-grid">
                <div class="summary-card slide-up-trigger delay-1">
                    <div class="summary-card-icon">📚</div>
                    <h3 class="summary-card-title">核心公式</h3>
                    <p class="summary-card-text">
                        y = w·x + b<br>
                        Loss = (1/n)Σ(y_pred - y)²<br>
                        w = (X<sup>T</sup>X)<sup>-1</sup>X<sup>T</sup>y
                    </p>
                </div>

                <div class="summary-card slide-up-trigger delay-2">
                    <div class="summary-card-icon">🔧</div>
                    <h3 class="summary-card-title">两种解法</h3>
                    <p class="summary-card-text">
                        1. 解析解：正规方程（小数据）<br>
                        2. 数值解：梯度下降（大数据）<br>
                        根据数据规模选择
                    </p>
                </div>

                <div class="summary-card slide-up-trigger delay-3">
                    <div class="summary-card-icon">⚡</div>
                    <h3 class="summary-card-title">实践要点</h3>
                    <p class="summary-card-text">
                        特征归一化、正则化、交叉验证<br>
                        避免过拟合和欠拟合<br>
                        评估指标：MSE、R²
                    </p>
                </div>
            </div>

            <!-- 最终便签 -->
            <div class="sticky-note-container fade-in-trigger delay-4" style="margin-top: 3rem;">
                <div class="sticky-pin red"></div>
                <div class="sticky-pin blue"></div>
                <div class="sticky-note yellow">
                    <div class="sticky-content">
                        <p class="sticky-text">
                            "Simple is better than complex<br>
                            <span class="wavy-underline">掌握基础，终身受益</span>"
                        </p>
                        <p class="sticky-signature">— Python之禅</p>
                    </div>
                </div>
            </div>

            <!-- 信息提示 -->
            <div class="alert-box success fade-in-trigger delay-5" style="margin-top: 3rem;">
                <div class="alert-icon">🎉</div>
                <div class="alert-content">
                    <h4 class="alert-title">下一步</h4>
                    <p class="alert-text">
                        恭喜完成线性回归的学习！<br>
                        建议你：<br>
                        1. 用真实数据集练习（Kaggle）<br>
                        2. 学习正则化（Ridge/Lasso）<br>
                        3. 继续学习第6章《逻辑回归》
                    </p>
                </div>
            </div>
        </section>

    </main>

    <!-- 核心交互脚本 -->
    <script src="./shared/ml-immersive-interactions.js"></script>

</body>
</html>'''

    return html_content


def create_optimized_chapter6():
    """创建优化后的第6章"""

    html_content = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>第6章：逻辑回归 - 从预测到决策的智慧跨越</title>

    <!-- 核心样式 -->
    <link rel="stylesheet" href="./shared/ml-immersive-system.css">

    <!-- 手写字体 -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Caveat:wght@400;500;600;700&family=Patrick+Hand&family=Noto+Sans+SC:wght@400;500;600&family=Noto+Serif+SC:wght@400;600;700&display=swap" rel="stylesheet">

    <style>
        /* 章节主题色 - 逻辑回归（紫蓝色系） */
        :root {
            --accent-primary: #667eea;
            --accent-secondary: #764ba2;
            --accent-glow: rgba(102, 126, 234, 0.3);
        }
    </style>
</head>
<body>

    <!-- 氛围背景 -->
    <div class="ambient-bg">
        <div class="ambient-light ambient-light-1"></div>
        <div class="ambient-light ambient-light-2"></div>
        <div class="ambient-light ambient-light-3"></div>
    </div>

    <!-- Hero 区域 -->
    <section class="hero-section">
        <h1 class="hero-title">逻辑回归</h1>
        <p class="hero-subtitle">从预测到决策的智慧跨越 - 二分类问题的优雅解法</p>

        <div class="hero-stats">
            <div class="hero-stat">
                <span class="hero-stat-value">2</span>
                <span class="hero-stat-label">核心函数</span>
            </div>
            <div class="hero-stat">
                <span class="hero-stat-value">∞</span>
                <span class="hero-stat-label">应用场景</span>
            </div>
            <div class="hero-stat">
                <span class="hero-stat-value">50</span>
                <span class="hero-stat-label">分钟掌握</span>
            </div>
        </div>

        <div class="scroll-indicator">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M12 5v14M19 12l-7 7-7-7"/>
            </svg>
        </div>
    </section>

    <!-- 主内容区域 -->
    <main class="main-container">

        <!-- 第1节：引言 -->
        <section id="introduction" class="chapter-section" data-title="引言">
            <h2 class="slide-up-trigger">1. 引言：从回归到分类的华丽转身</h2>

            <p class="fade-in-trigger delay-1">
                如果说线性回归解决的是"多少"的问题（预测数值），那么<strong>逻辑回归</strong>解决的就是"是否"的问题（分类决策）。
            </p>

            <p class="fade-in-trigger delay-2">
                尽管名字叫"回归"，但逻辑回归其实是一个<strong>分类算法</strong>——这是机器学习历史上最大的命名"误导"之一。
            </p>

            <!-- 便签：历史花絮 -->
            <div class="sticky-note-container fade-in-trigger delay-3">
                <div class="sticky-pin red"></div>
                <div class="sticky-pin blue"></div>
                <div class="sticky-note pink">
                    <div class="sticky-content">
                        <p class="sticky-text">
                            "逻辑回归最早用于<br>
                            <span class="wavy-underline">生物学实验</span><br>
                            研究剂量与反应的关系"
                        </p>
                        <p class="sticky-signature">— 1940s 生物统计</p>
                    </div>
                </div>
            </div>

            <!-- 引用块 -->
            <div class="quote-block fade-in-trigger delay-4">
                <p class="quote-text">
                    逻辑回归是分类算法的基石，简单却强大。它的优雅在于用一个S形曲线，
                    将线性空间映射到概率空间。
                </p>
                <span class="quote-author">— 机器学习精髓</span>
            </div>
        </section>

        <!-- 第2节：核心概念 -->
        <section id="core-concepts" class="chapter-section" data-title="核心概念">
            <h2 class="slide-up-trigger">2. 核心概念：Sigmoid函数的魔力</h2>

            <p class="fade-in-trigger delay-1">
                逻辑回归的核心是<strong>Sigmoid函数</strong>（也叫逻辑函数），它能将任意实数映射到(0,1)区间，完美地表示概率。
            </p>

            <!-- 卡片式总结 -->
            <div class="summary-grid">
                <div class="summary-card slide-up-trigger delay-1">
                    <div class="summary-card-icon">📐</div>
                    <h3 class="summary-card-title">Sigmoid函数</h3>
                    <p class="summary-card-text">
                        σ(z) = 1 / (1 + e<sup>-z</sup>)<br>
                        z = w·x + b<br>
                        输出：[0, 1] 之间的概率
                    </p>
                </div>

                <div class="summary-card slide-up-trigger delay-2">
                    <div class="summary-card-icon">🎯</div>
                    <h3 class="summary-card-title">决策边界</h3>
                    <p class="summary-card-text">
                        当 σ(z) ≥ 0.5 时，预测为类别1<br>
                        当 σ(z) < 0.5 时，预测为类别0<br>
                        阈值可调整
                    </p>
                </div>

                <div class="summary-card slide-up-trigger delay-3">
                    <div class="summary-card-icon">⚡</div>
                    <h3 class="summary-card-title">损失函数</h3>
                    <p class="summary-card-text">
                        交叉熵损失（Cross-Entropy）<br>
                        L = -[y·log(ŷ) + (1-y)·log(1-ŷ)]<br>
                        凸函数，易于优化
                    </p>
                </div>
            </div>

            <!-- 引导思考 -->
            <div class="thinking-prompt fade-in-trigger delay-4">
                <h4 class="thinking-prompt-title">💭 思考时间</h4>
                <p class="thinking-prompt-question">
                    为什么不能用均方误差（MSE）作为逻辑回归的损失函数？
                </p>
                <ul class="thinking-prompt-hints">
                    <li>MSE在分类问题中是非凸函数</li>
                    <li>梯度下降容易陷入局部最优</li>
                    <li>交叉熵更符合概率建模的思想</li>
                </ul>
            </div>
        </section>

        <!-- 第3节：数学推导 -->
        <section id="math-derivation" class="chapter-section" data-title="数学推导">
            <h2 class="slide-up-trigger">3. 数学推导：从极大似然到梯度下降</h2>

            <p class="fade-in-trigger delay-1">
                让我们深入理解逻辑回归的数学原理：
            </p>

            <!-- 时间线 -->
            <div class="timeline fade-in-trigger delay-2">
                <div class="timeline-item">
                    <div class="timeline-marker">1</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">概率建模</h4>
                        <p class="timeline-text">
                            P(y=1|x) = σ(w·x + b)<br>
                            P(y=0|x) = 1 - σ(w·x + b)<br>
                            伯努利分布
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">2</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">似然函数</h4>
                        <p class="timeline-text">
                            L(w) = Π P(y<sub>i</sub>|x<sub>i</sub>)<br>
                            目标：最大化似然函数
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">3</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">对数似然</h4>
                        <p class="timeline-text">
                            log L(w) = Σ[y<sub>i</sub>·log(ŷ<sub>i</sub>) + (1-y<sub>i</sub>)·log(1-ŷ<sub>i</sub>)]<br>
                            转化为求和形式
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">4</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">损失函数</h4>
                        <p class="timeline-text">
                            J(w) = -log L(w)<br>
                            最大似然 = 最小化交叉熵
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">5</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">梯度计算</h4>
                        <p class="timeline-text">
                            ∂J/∂w = (1/n)Σ(ŷ<sub>i</sub> - y<sub>i</sub>)·x<sub>i</sub><br>
                            形式与线性回归惊人相似！
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">6</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">参数更新</h4>
                        <p class="timeline-text">
                            w = w - α·∂J/∂w<br>
                            使用梯度下降优化
                        </p>
                    </div>
                </div>
            </div>

            <!-- 便签：关键公式 -->
            <div class="sticky-note-container fade-in-trigger delay-3" style="margin-top: 3rem;">
                <div class="sticky-pin red"></div>
                <div class="sticky-pin blue"></div>
                <div class="sticky-note blue">
                    <div class="sticky-content">
                        <p class="sticky-text">
                            "Sigmoid导数的优美性质：<br>
                            <span class="wavy-underline">σ'(z) = σ(z)·(1-σ(z))</span><br>
                            自带链式法则！"
                        </p>
                        <p class="sticky-signature">— 数学之美</p>
                    </div>
                </div>
            </div>
        </section>

        <!-- 第4节：代码实现 -->
        <section id="implementation" class="chapter-section" data-title="代码实现">
            <h2 class="slide-up-trigger">4. 代码实现：从零实现逻辑回归</h2>

            <p class="fade-in-trigger delay-1">
                让我们用 Python 从零实现一个逻辑回归模型：
            </p>

            <!-- 代码块 1: NumPy实现 -->
            <div class="code-block fade-in-trigger delay-2">
                <div class="code-block-header">
                    <span class="code-block-title">Python - NumPy 实现</span>
                    <button class="code-copy-btn">复制</button>
                </div>
                <pre class="code-content"><code>import numpy as np

class LogisticRegression:
    def __init__(self, learning_rate=0.01, epochs=1000):
        self.lr = learning_rate
        self.epochs = epochs
        self.w = None
        self.b = None

    def sigmoid(self, z):
        """Sigmoid函数"""
        return 1 / (1 + np.exp(-z))

    def fit(self, X, y):
        """训练模型"""
        n_samples, n_features = X.shape

        # 初始化参数
        self.w = np.zeros(n_features)
        self.b = 0

        # 梯度下降
        for epoch in range(self.epochs):
            # 前向传播
            z = np.dot(X, self.w) + self.b
            y_pred = self.sigmoid(z)

            # 计算梯度
            dw = (1/n_samples) * np.dot(X.T, (y_pred - y))
            db = (1/n_samples) * np.sum(y_pred - y)

            # 更新参数
            self.w -= self.lr * dw
            self.b -= self.lr * db

            # 打印损失
            if epoch % 100 == 0:
                loss = -np.mean(y*np.log(y_pred) + (1-y)*np.log(1-y_pred))
                print(f'Epoch {epoch}, Loss: {loss:.4f}')

    def predict_proba(self, X):
        """预测概率"""
        z = np.dot(X, self.w) + self.b
        return self.sigmoid(z)

    def predict(self, X, threshold=0.5):
        """预测类别"""
        return (self.predict_proba(X) >= threshold).astype(int)

# 使用示例
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split

# 生成示例数据
X, y = make_classification(n_samples=1000, n_features=2,
                           n_classes=2, n_informative=2,
                           n_redundant=0, random_state=42)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 训练模型
model = LogisticRegression(learning_rate=0.1, epochs=1000)
model.fit(X_train, y_train)

# 预测和评估
y_pred = model.predict(X_test)
accuracy = np.mean(y_pred == y_test)
print(f'Accuracy: {accuracy:.4f}')</code></pre>
            </div>

            <!-- 警告框 -->
            <div class="alert-box warning fade-in-trigger delay-3">
                <div class="alert-icon">⚠️</div>
                <div class="alert-content">
                    <h4 class="alert-title">数值稳定性</h4>
                    <p class="alert-text">
                        1. Sigmoid函数在z很大或很小时容易溢出<br>
                        2. 使用LogSumExp技巧提高数值稳定性<br>
                        3. 添加梯度裁剪防止梯度爆炸
                    </p>
                </div>
            </div>

            <!-- 代码块 2: Sklearn实现 -->
            <div class="code-block fade-in-trigger delay-4">
                <div class="code-block-header">
                    <span class="code-block-title">Python - Scikit-learn 实现</span>
                    <button class="code-copy-btn">复制</button>
                </div>
                <pre class="code-content"><code>from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.preprocessing import StandardScaler

# 标准化特征
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 训练模型
model = LogisticRegression(
    penalty='l2',          # L2正则化
    C=1.0,                 # 正则化强度
    solver='lbfgs',        # 优化算法
    max_iter=1000
)
model.fit(X_train_scaled, y_train)

# 预测
y_pred = model.predict(X_test_scaled)
y_proba = model.predict_proba(X_test_scaled)

# 评估
print('Accuracy:', model.score(X_test_scaled, y_test))
print('\nClassification Report:')
print(classification_report(y_test, y_pred))
print('\nConfusion Matrix:')
print(confusion_matrix(y_test, y_pred))</code></pre>
            </div>
        </section>

        <!-- 第5节：实践案例 -->
        <section id="case-study" class="chapter-section" data-title="实践案例">
            <h2 class="slide-up-trigger">5. 实践案例：乳腺癌诊断</h2>

            <p class="fade-in-trigger delay-1">
                让我们通过一个医疗诊断案例来理解逻辑回归的实际应用：
            </p>

            <!-- 便签板效果 -->
            <div style="position: relative; min-height: 400px; display: flex; justify-content: center; align-items: center; gap: 1rem; flex-wrap: wrap; margin: 3rem 0;">

                <div class="sticky-note-container" style="max-width: 280px; position: relative; top: -20px; left: -30px;">
                    <div class="sticky-pin red"></div>
                    <div class="sticky-note" style="transform: rotate(-3deg); padding: 1.5rem 2rem;">
                        <div class="sticky-content">
                            <p class="sticky-text" style="font-size: 1.3rem; text-align: left;">
                                🔴 问题<br>
                                569个样本<br>
                                30个特征<br>
                                目标：良性 vs 恶性
                            </p>
                        </div>
                    </div>
                </div>

                <div class="sticky-note-container" style="max-width: 280px; position: relative; top: 30px;">
                    <div class="sticky-pin blue"></div>
                    <div class="sticky-note pink" style="transform: rotate(2deg); padding: 1.5rem 2rem;">
                        <div class="sticky-content">
                            <p class="sticky-text" style="font-size: 1.3rem; text-align: left;">
                                💡 方法<br>
                                标准化特征<br>
                                逻辑回归模型<br>
                                交叉验证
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
                                ✅ 结果<br>
                                准确率: 97%<br>
                                召回率: 96%<br>
                                医疗级精度！
                            </p>
                        </div>
                    </div>
                </div>

            </div>

            <!-- 成功提示 -->
            <div class="alert-box success fade-in-trigger">
                <div class="alert-icon">✅</div>
                <div class="alert-content">
                    <h4 class="alert-title">关键收获</h4>
                    <p class="alert-text">
                        1. 医疗诊断场景下，<strong>召回率</strong>比准确率更重要（避免漏诊）<br>
                        2. 可以调整决策阈值来平衡精确率和召回率<br>
                        3. ROC曲线和AUC是评估二分类模型的重要指标
                    </p>
                </div>
            </div>
        </section>

        <!-- 第6节：多分类扩展 -->
        <section id="multiclass" class="chapter-section" data-title="多分类扩展">
            <h2 class="slide-up-trigger">6. 多分类扩展：从二分类到多分类</h2>

            <p class="fade-in-trigger delay-1">
                逻辑回归可以扩展到多分类问题：
            </p>

            <!-- 卡片式总结 -->
            <div class="summary-grid">
                <div class="summary-card slide-up-trigger delay-1">
                    <div class="summary-card-icon">🎯</div>
                    <h3 class="summary-card-title">One-vs-Rest（OvR）</h3>
                    <p class="summary-card-text">
                        为每个类别训练一个二分类器<br>
                        "当前类 vs 其他类"<br>
                        选择概率最高的类别
                    </p>
                </div>

                <div class="summary-card slide-up-trigger delay-2">
                    <div class="summary-card-icon">🔄</div>
                    <h3 class="summary-card-title">One-vs-One（OvO）</h3>
                    <p class="summary-card-text">
                        为每对类别训练一个分类器<br>
                        K个类别需要K(K-1)/2个模型<br>
                        投票决定最终类别
                    </p>
                </div>

                <div class="summary-card slide-up-trigger delay-3">
                    <div class="summary-card-icon">📊</div>
                    <h3 class="summary-card-title">Softmax回归</h3>
                    <p class="summary-card-text">
                        多分类逻辑回归的自然扩展<br>
                        P(y=k|x) = exp(z<sub>k</sub>) / Σexp(z<sub>j</sub>)<br>
                        输出概率分布
                    </p>
                </div>
            </div>
        </section>

        <!-- 第7节：评估指标 -->
        <section id="metrics" class="chapter-section" data-title="评估指标">
            <h2 class="slide-up-trigger">7. 评估指标：如何衡量分类效果？</h2>

            <p class="fade-in-trigger delay-1">
                分类问题有多种评估指标，选择合适的指标至关重要：
            </p>

            <!-- 时间线风格的指标介绍 -->
            <div class="timeline fade-in-trigger delay-2">
                <div class="timeline-item">
                    <div class="timeline-marker">📊</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">准确率（Accuracy）</h4>
                        <p class="timeline-text">
                            Accuracy = (TP + TN) / (TP + TN + FP + FN)<br>
                            适用于类别平衡的数据集
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">🎯</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">精确率（Precision）</h4>
                        <p class="timeline-text">
                            Precision = TP / (TP + FP)<br>
                            "预测为正的样本中，真正为正的比例"
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">🔍</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">召回率（Recall）</h4>
                        <p class="timeline-text">
                            Recall = TP / (TP + FN)<br>
                            "所有正样本中，被正确预测的比例"
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">⚖️</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">F1分数</h4>
                        <p class="timeline-text">
                            F1 = 2 · (Precision · Recall) / (Precision + Recall)<br>
                            精确率和召回率的调和平均
                        </p>
                    </div>
                </div>

                <div class="timeline-item">
                    <div class="timeline-marker">📈</div>
                    <div class="timeline-content">
                        <h4 class="timeline-title">ROC-AUC</h4>
                        <p class="timeline-text">
                            ROC曲线：TPR vs FPR<br>
                            AUC：曲线下面积（0.5~1.0）<br>
                            衡量模型整体性能
                        </p>
                    </div>
                </div>
            </div>

            <!-- 警告框 -->
            <div class="alert-box info fade-in-trigger delay-3" style="margin-top: 2rem;">
                <div class="alert-icon">💡</div>
                <div class="alert-content">
                    <h4 class="alert-title">指标选择指南</h4>
                    <p class="alert-text">
                        • 类别均衡 → 准确率<br>
                        • 关注误报 → 精确率（如垃圾邮件检测）<br>
                        • 关注漏报 → 召回率（如疾病诊断）<br>
                        • 综合考虑 → F1分数<br>
                        • 评估整体 → ROC-AUC
                    </p>
                </div>
            </div>
        </section>

        <!-- 第8节：总结 -->
        <section id="summary" class="chapter-section" data-title="章节总结">
            <h2 class="slide-up-trigger">8. 本章总结</h2>

            <p class="fade-in-trigger delay-1">
                让我们回顾一下逻辑回归的核心要点：
            </p>

            <!-- 总结卡片网格 -->
            <div class="summary-grid">
                <div class="summary-card slide-up-trigger delay-1">
                    <div class="summary-card-icon">📚</div>
                    <h3 class="summary-card-title">核心公式</h3>
                    <p class="summary-card-text">
                        σ(z) = 1/(1+e<sup>-z</sup>)<br>
                        z = w·x + b<br>
                        Loss = -[y·log(ŷ) + (1-y)·log(1-ŷ)]
                    </p>
                </div>

                <div class="summary-card slide-up-trigger delay-2">
                    <div class="summary-card-icon">🔧</div>
                    <h3 class="summary-card-title">算法特点</h3>
                    <p class="summary-card-text">
                        输出概率值（0-1）<br>
                        凸优化问题（全局最优）<br>
                        可解释性强
                    </p>
                </div>

                <div class="summary-card slide-up-trigger delay-3">
                    <div class="summary-card-icon">⚡</div>
                    <h3 class="summary-card-title">实践要点</h3>
                    <p class="summary-card-text">
                        特征标准化必不可少<br>
                        选择合适的评估指标<br>
                        根据场景调整决策阈值
                    </p>
                </div>
            </div>

            <!-- 最终便签 -->
            <div class="sticky-note-container fade-in-trigger delay-4" style="margin-top: 3rem;">
                <div class="sticky-pin red"></div>
                <div class="sticky-pin blue"></div>
                <div class="sticky-note yellow">
                    <div class="sticky-content">
                        <p class="sticky-text">
                            "分类不是简单的0或1<br>
                            而是<span class="wavy-underline">优雅的概率曲线</span>"
                        </p>
                        <p class="sticky-signature">— 逻辑回归的哲学</p>
                    </div>
                </div>
            </div>

            <!-- 信息提示 -->
            <div class="alert-box success fade-in-trigger delay-5" style="margin-top: 3rem;">
                <div class="alert-icon">🎉</div>
                <div class="alert-content">
                    <h4 class="alert-title">下一步</h4>
                    <p class="alert-text">
                        恭喜完成逻辑回归的学习！<br>
                        建议你：<br>
                        1. 练习调整决策阈值（ROC曲线）<br>
                        2. 学习正则化逻辑回归（避免过拟合）<br>
                        3. 继续学习第7章《支持向量机》
                    </p>
                </div>
            </div>
        </section>

    </main>

    <!-- 核心交互脚本 -->
    <script src="./shared/ml-immersive-interactions.js"></script>

</body>
</html>'''

    return html_content


def main():
    """主函数"""
    print("🚀 开始优化机器学习教程...")

    # 创建优化后的章节
    chapter5_html = create_optimized_chapter5()
    chapter6_html = create_optimized_chapter6()

    # 保存文件
    output_dir = Path(__file__).parent

    chapter5_path = output_dir / 'chapter5_optimized.html'
    chapter6_path = output_dir / 'chapter6_optimized.html'

    with open(chapter5_path, 'w', encoding='utf-8') as f:
        f.write(chapter5_html)
    print(f"✅ Chapter 5 优化完成: {chapter5_path}")

    with open(chapter6_path, 'w', encoding='utf-8') as f:
        f.write(chapter6_html)
    print(f"✅ Chapter 6 优化完成: {chapter6_path}")

    print("\n🎉 优化完成！")
    print("\n新增特性：")
    print("  ✓ 便签效果（手写字体、图钉、倾斜、立体阴影）")
    print("  ✓ 卡片式总结（圆角、渐变背景、悬停效果）")
    print("  ✓ 引导思考模块（💭 思考时间，带提示列表）")
    print("  ✓ 时间线展示流程")
    print("  ✓ 优化代码块样式")
    print("  ✓ 警告框、成功提示等")
    print("  ✓ Hero区域、进度条、侧边导航")
    print("  ✓ 氛围光背景动画")
    print("  ✓ 滚动触发动画")


if __name__ == '__main__':
    main()
