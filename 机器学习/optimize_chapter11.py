#!/usr/bin/env python3
"""
Chapter 11 Optimization Script - 沉浸式学习体验增强
为最后一章添加电影级视觉效果和特别的总结
"""

import re
from pathlib import Path

def optimize_chapter11():
    input_file = Path("/Users/wangshi05/WebstormProjects/正则化/机器学习/chapter11.html")
    output_file = input_file

    print(f"正在读取 {input_file}...")
    content = input_file.read_text(encoding='utf-8')

    # 1. 替换头部，引入共享样式和手写字体
    head_section = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>第11章：模型评估与选择 - 终章总结</title>

    <!-- 核心样式系统 -->
    <link rel="stylesheet" href="./shared/ml-immersive-system.css">

    <!-- 手写字体 -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Caveat:wght@400;500;600;700&family=Patrick+Hand&family=Noto+Sans+SC:wght@400;500;600&family=Noto+Serif+SC:wght@400;600;700&display=swap" rel="stylesheet">

    <style>
        /* 第11章专属主题色 - 紫金渐变（象征完成与成就） */
        :root {
            --accent-primary: #9333ea;  /* 深紫色 */
            --accent-secondary: #f59e0b; /* 金色 */
            --accent-glow: rgba(147, 51, 234, 0.4);
        }

        /* 终章特殊标记 */
        .final-chapter-badge {
            position: fixed;
            top: 20px;
            right: 20px;
            background: linear-gradient(135deg, #9333ea, #f59e0b);
            color: white;
            padding: 12px 24px;
            border-radius: 50px;
            font-weight: 600;
            font-size: 0.9rem;
            box-shadow: 0 4px 20px rgba(147, 51, 234, 0.4);
            z-index: 1000;
            animation: pulse-glow 2s ease-in-out infinite;
        }

        @keyframes pulse-glow {
            0%, 100% { box-shadow: 0 4px 20px rgba(147, 51, 234, 0.4); }
            50% { box-shadow: 0 4px 30px rgba(147, 51, 234, 0.6), 0 0 50px rgba(245, 158, 11, 0.3); }
        }

        /* 继承原有样式变量 */
        body {
            background: linear-gradient(to bottom, #0a0a0f 0%, #1a0a2e 100%);
        }
    </style>
'''

    # 查找并替换 <head> 部分
    content = re.sub(
        r'<head>.*?</head>',
        head_section + '\n</head>',
        content,
        flags=re.DOTALL
    )

    # 2. 在 body 开始后立即添加终章徽章和氛围背景
    ambient_bg = '''
    <!-- 终章徽章 -->
    <div class="final-chapter-badge">
        🏆 终章：模型评估与选择
    </div>

    <!-- 氛围光背景 -->
    <div class="ambient-bg">
        <div class="ambient-light ambient-light-1"></div>
        <div class="ambient-light ambient-light-2"></div>
        <div class="ambient-light ambient-light-3"></div>
    </div>

'''

    content = re.sub(
        r'(<body[^>]*>)',
        r'\1\n' + ambient_bg,
        content,
        count=1
    )

    # 3. 查找并增强第一个主标题区域
    hero_enhanced = '''
    <!-- ===== Hero 区域 - 终章特别版 ===== -->
    <section class="hero-section">
        <h1 class="hero-title">第11章：模型评估与选择</h1>
        <p class="hero-subtitle">机器学习的试金石 - 如何评估与选择最佳模型</p>

        <div class="hero-stats">
            <div class="hero-stat">
                <span class="hero-stat-value">5</span>
                <span class="hero-stat-label">评估方法</span>
            </div>
            <div class="hero-stat">
                <span class="hero-stat-value">3</span>
                <span class="hero-stat-label">选择策略</span>
            </div>
            <div class="hero-stat">
                <span class="hero-stat-value">45</span>
                <span class="hero-stat-label">分钟阅读</span>
            </div>
        </div>

        <!-- 终章便签 -->
        <div class="sticky-note-container fade-in-trigger" style="margin-top: 4rem;">
            <div class="sticky-pin red"></div>
            <div class="sticky-pin blue"></div>
            <div class="sticky-note yellow">
                <div class="sticky-content">
                    <p class="sticky-text" style="font-size: 1.8rem;">
                        "没有度量，就没有改进<br>
                        <span class="wavy-underline">评估是进步的起点</span>"
                    </p>
                    <p class="sticky-signature">— 机器学习金句</p>
                </div>
            </div>
        </div>

        <div class="scroll-indicator">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M12 5v14M19 12l-7 7-7-7"/>
            </svg>
        </div>
    </section>

    <!-- ===== 主内容容器 ===== -->
    <main class="main-container">
'''

    # 查找第一个 .hero-section 或主标题，替换为增强版
    if '.hero-section' in content or 'hero-content' in content:
        content = re.sub(
            r'<section[^>]*class="[^"]*hero[^"]*"[^>]*>.*?</section>',
            hero_enhanced,
            content,
            count=1,
            flags=re.DOTALL
        )
    else:
        # 如果没有 hero section，在第一个 container 之前插入
        content = re.sub(
            r'(<div[^>]*class="[^"]*container[^"]*"[^>]*>)',
            hero_enhanced + r'\1',
            content,
            count=1
        )

    # 4. 在主要章节标题后添加便签效果（查找所有 h2 或 section-title）
    # 为 2.5 节添加便签
    section_25_note = '''
        <!-- 历史花絮便签 -->
        <div class="sticky-note-container fade-in-trigger delay-2" style="margin: 2rem 0;">
            <div class="sticky-pin red"></div>
            <div class="sticky-note pink" style="transform: rotate(1.5deg);">
                <div class="sticky-content">
                    <p class="sticky-text" style="font-size: 1.5rem;">
                        📊 评估方法的演进<br>
                        从简单的准确率<br>
                        到复杂的<span class="wavy-underline">ROC-AUC曲线</span>
                    </p>
                    <p class="sticky-signature">— ML发展史</p>
                </div>
            </div>
        </div>
'''

    # 查找 2.5 节标题后插入
    content = re.sub(
        r'(<h2[^>]*>.*?2\.5.*?</h2>)',
        r'\1\n' + section_25_note,
        content,
        count=1,
        flags=re.IGNORECASE
    )

    # 5. 为交叉验证部分添加时间线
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

    # 查找交叉验证相关内容
    content = re.sub(
        r'(交叉验证.*?的基本流程)',
        r'\1\n' + cv_timeline,
        content,
        count=1,
        flags=re.DOTALL
    )

    # 6. 添加思考模块
    thinking_box = '''
        <!-- 引导思考模块 -->
        <div class="thinking-prompt fade-in-trigger" style="margin: 3rem 0;">
            <h4 class="thinking-prompt-title">💭 深度思考</h4>
            <p class="thinking-prompt-question">
                为什么交叉验证比简单的训练集/测试集划分更可靠？
            </p>
            <ul class="thinking-prompt-hints">
                <li>考虑数据划分的随机性影响</li>
                <li>思考小数据集的特殊性</li>
                <li>评估计算成本与性能估计的权衡</li>
            </ul>
        </div>
'''

    # 在交叉验证部分后添加
    content = re.sub(
        r'(留一法.*?LOO.*?的计算开销)',
        r'\1\n' + thinking_box,
        content,
        count=1,
        flags=re.DOTALL | re.IGNORECASE
    )

    # 7. 为性能度量部分添加卡片式总结
    metrics_cards = '''
        <!-- 性能度量总结卡片 -->
        <div class="summary-grid" style="margin: 3rem 0;">
            <div class="summary-card slide-up-trigger delay-1">
                <div class="summary-card-icon">🎯</div>
                <h3 class="summary-card-title">准确率 Accuracy</h3>
                <p class="summary-card-text">
                    最基础的指标，适用于类别平衡的分类任务。
                    <br><strong>公式：</strong>(TP+TN)/(TP+TN+FP+FN)
                </p>
            </div>

            <div class="summary-card slide-up-trigger delay-2">
                <div class="summary-card-icon">🔍</div>
                <h3 class="summary-card-title">精确率 Precision</h3>
                <p class="summary-card-text">
                    预测为正例中真正为正例的比例，关注"查准"。
                    <br><strong>公式：</strong>TP/(TP+FP)
                </p>
            </div>

            <div class="summary-card slide-up-trigger delay-3">
                <div class="summary-card-icon">📡</div>
                <h3 class="summary-card-title">召回率 Recall</h3>
                <p class="summary-card-text">
                    真正例中被正确预测的比例，关注"查全"。
                    <br><strong>公式：</strong>TP/(TP+FN)
                </p>
            </div>

            <div class="summary-card slide-up-trigger delay-4">
                <div class="summary-card-icon">⚖️</div>
                <h3 class="summary-card-title">F1分数</h3>
                <p class="summary-card-text">
                    精确率和召回率的调和平均，平衡两者的重要性。
                    <br><strong>公式：</strong>2×P×R/(P+R)
                </p>
            </div>

            <div class="summary-card slide-up-trigger delay-5">
                <div class="summary-card-icon">📊</div>
                <h3 class="summary-card-title">ROC-AUC</h3>
                <p class="summary-card-text">
                    受试者工作特征曲线下面积，综合评估分类器性能。
                    <br><strong>范围：</strong>0.5~1.0（越大越好）
                </p>
            </div>

            <div class="summary-card slide-up-trigger delay-6">
                <div class="summary-card-icon">📈</div>
                <h3 class="summary-card-title">MAE/MSE/RMSE</h3>
                <p class="summary-card-text">
                    回归任务的误差度量，衡量预测值与真实值的偏离程度。
                    <br><strong>应用：</strong>房价预测、销量预测等
                </p>
            </div>
        </div>
'''

    # 查找性能度量章节
    content = re.sub(
        r'(2\.6.*?性能度量.*?</h2>)',
        r'\1\n' + metrics_cards,
        content,
        count=1,
        flags=re.DOTALL | re.IGNORECASE
    )

    # 8. 添加警告框和成功提示
    warning_box = '''
        <!-- 常见陷阱警告 -->
        <div class="alert-box warning fade-in-trigger" style="margin: 2rem 0;">
            <div class="alert-icon">⚠️</div>
            <div class="alert-content">
                <h4 class="alert-title">常见陷阱：过度拟合的隐蔽表现</h4>
                <p class="alert-text">
                    <strong>1. 在训练集上评估</strong>：永远不要这样做！会导致性能严重高估<br>
                    <strong>2. 数据泄露</strong>：标准化等预处理要在训练集上学习，测试集上应用<br>
                    <strong>3. 重复使用测试集</strong>：多次调参后测试集变成"第二训练集"
                </p>
            </div>
        </div>
'''

    # 在偏差-方差部分添加
    content = re.sub(
        r'(偏差.*?方差.*?分解)',
        r'\1\n' + warning_box,
        content,
        count=1,
        flags=re.DOTALL | re.IGNORECASE
    )

    # 9. 添加便签板效果展示对比
    notes_board = '''
        <!-- 便签板对比效果 -->
        <div style="position: relative; min-height: 400px; display: flex; justify-content: center; align-items: center; gap: 1.5rem; flex-wrap: wrap; margin: 4rem 0;">

            <div class="sticky-note-container" style="max-width: 280px; position: relative; top: -20px; left: -20px;">
                <div class="sticky-pin red"></div>
                <div class="sticky-note" style="transform: rotate(-3deg); padding: 1.8rem 2.2rem; background: linear-gradient(135deg, #fef9c3, #fef08a);">
                    <div class="sticky-content">
                        <p class="sticky-text" style="font-size: 1.3rem; text-align: left;">
                            🔴 高偏差<br>
                            <strong>欠拟合</strong><br>
                            训练误差大<br>
                            测试误差大
                        </p>
                    </div>
                </div>
            </div>

            <div class="sticky-note-container" style="max-width: 280px; position: relative; top: 25px;">
                <div class="sticky-pin blue"></div>
                <div class="sticky-note green" style="transform: rotate(1.5deg); padding: 1.8rem 2.2rem; background: linear-gradient(135deg, #d1fae5, #a7f3d0);">
                    <div class="sticky-content">
                        <p class="sticky-text" style="font-size: 1.3rem; text-align: left;">
                            ✅ 理想状态<br>
                            <strong>完美平衡</strong><br>
                            训练误差小<br>
                            测试误差小
                        </p>
                    </div>
                </div>
            </div>

            <div class="sticky-note-container" style="max-width: 280px; position: relative; top: -15px; left: 15px;">
                <div class="sticky-pin red"></div>
                <div class="sticky-pin blue"></div>
                <div class="sticky-note pink" style="transform: rotate(-2deg); padding: 1.8rem 2.2rem; background: linear-gradient(135deg, #fce7f3, #fbcfe8);">
                    <div class="sticky-content">
                        <p class="sticky-text" style="font-size: 1.3rem; text-align: left;">
                            🔵 高方差<br>
                            <strong>过拟合</strong><br>
                            训练误差小<br>
                            测试误差大
                        </p>
                    </div>
                </div>
            </div>

        </div>
'''

    # 在偏差方差权衡部分添加
    content = re.sub(
        r'(偏差.*?方差.*?权衡)',
        r'\1\n' + notes_board,
        content,
        count=1,
        flags=re.DOTALL | re.IGNORECASE
    )

    # 10. 在文档末尾添加特别的终章总结
    final_summary = '''

        <!-- ===== 终章特别总结 ===== -->
        <section id="final-summary" class="chapter-section" style="margin-top: 6rem; padding: 4rem 0;">
            <h2 class="slide-up-trigger" style="text-align: center; font-size: 3rem; margin-bottom: 3rem;">
                🏆 终章总结：机器学习的评估艺术
            </h2>

            <p class="fade-in-trigger delay-1" style="font-size: 1.2rem; text-align: center; margin-bottom: 3rem; color: var(--text-secondary);">
                恭喜你完成了模型评估与选择这一关键章节！让我们回顾核心要点。
            </p>

            <!-- 核心收获卡片 -->
            <div class="summary-grid" style="margin: 3rem 0;">
                <div class="summary-card slide-up-trigger delay-1">
                    <div class="summary-card-icon">🎯</div>
                    <h3 class="summary-card-title">评估方法</h3>
                    <p class="summary-card-text">
                        掌握留出法、交叉验证、自助法三大评估策略，
                        理解它们的适用场景和优缺点。
                    </p>
                </div>

                <div class="summary-card slide-up-trigger delay-2">
                    <div class="summary-card-icon">📊</div>
                    <h3 class="summary-card-title">性能度量</h3>
                    <p class="summary-card-text">
                        熟练运用准确率、精确率、召回率、F1、ROC-AUC等指标，
                        根据业务需求选择合适的度量标准。
                    </p>
                </div>

                <div class="summary-card slide-up-trigger delay-3">
                    <div class="summary-card-icon">⚖️</div>
                    <h3 class="summary-card-title">偏差-方差</h3>
                    <p class="summary-card-text">
                        深刻理解偏差-方差权衡，识别欠拟合和过拟合，
                        调节模型复杂度达到最佳泛化性能。
                    </p>
                </div>
            </div>

            <!-- 特别的金色便签 -->
            <div class="sticky-note-container fade-in-trigger delay-4" style="margin: 4rem auto; max-width: 600px;">
                <div class="sticky-pin red"></div>
                <div class="sticky-pin blue"></div>
                <div class="sticky-note" style="background: linear-gradient(135deg, #fef3c7 0%, #fde68a 30%, #fcd34d 60%, #fef3c7 100%); transform: rotate(-0.5deg);">
                    <div class="sticky-content">
                        <p class="sticky-text" style="font-size: 2rem; text-align: center;">
                            "理论是灰色的，<br>
                            生命之树常青。<br>
                            <span class="wavy-underline" style="text-decoration-color: #b45309;">现在，去实践吧！</span>"
                        </p>
                        <p class="sticky-signature" style="font-size: 1.2rem;">— 歌德《浮士德》/ ML学习建议</p>
                    </div>
                </div>
            </div>

            <!-- 下一步行动指南 -->
            <div class="alert-box info fade-in-trigger delay-5" style="margin-top: 3rem; background: linear-gradient(135deg, rgba(147, 51, 234, 0.1), rgba(245, 158, 11, 0.1)); border: 2px solid rgba(147, 51, 234, 0.3);">
                <div class="alert-icon">🚀</div>
                <div class="alert-content">
                    <h4 class="alert-title">下一步行动建议</h4>
                    <div class="alert-text">
                        <strong>1. 实践项目</strong>：选择一个真实数据集（如Kaggle竞赛），应用本章学到的评估方法<br>
                        <strong>2. 深入学习</strong>：阅读经典论文和教材，如《机器学习》周志华、《统计学习方法》李航<br>
                        <strong>3. 持续进阶</strong>：探索集成学习、神经网络、强化学习等高级主题<br>
                        <strong>4. 加入社区</strong>：参与开源项目，与同行交流，保持学习热情
                    </div>
                </div>
            </div>

            <!-- 成就解锁效果 -->
            <div class="alert-box success fade-in-trigger delay-6" style="margin-top: 2rem;">
                <div class="alert-icon">🏅</div>
                <div class="alert-content">
                    <h4 class="alert-title">成就解锁</h4>
                    <p class="alert-text" style="font-size: 1.1rem;">
                        <strong>恭喜解锁成就：「评估大师」</strong><br>
                        你已掌握机器学习模型评估与选择的核心知识，
                        具备了独立评估模型性能、诊断问题并优化模型的能力。
                        继续前进，更广阔的AI世界等待你探索！
                    </p>
                </div>
            </div>

            <!-- 学习路径图 -->
            <div class="sticky-note-container fade-in-trigger delay-7" style="margin: 4rem auto;">
                <div class="sticky-pin red"></div>
                <div class="sticky-note blue" style="transform: rotate(1deg); max-width: 700px; padding: 3rem;">
                    <div class="sticky-content">
                        <h3 style="font-family: var(--font-handwrite); font-size: 2rem; color: #1e40af; text-align: center; margin-bottom: 1.5rem;">
                            📚 继续学习路径
                        </h3>
                        <div style="font-family: var(--font-handwrite); font-size: 1.4rem; color: #1e293b; line-height: 2;">
                            <p><strong>基础巩固：</strong>线性回归 → 逻辑回归 → 决策树</p>
                            <p><strong>进阶学习：</strong>集成学习 → 支持向量机 → 神经网络</p>
                            <p><strong>深度拓展：</strong>深度学习 → 计算机视觉 → 自然语言处理</p>
                            <p><strong>前沿探索：</strong>强化学习 → 迁移学习 → 多模态学习</p>
                        </div>
                        <p class="sticky-signature" style="margin-top: 2rem; font-size: 1.1rem;">— 你的AI学习地图</p>
                    </div>
                </div>
            </div>

            <!-- 最终鼓励 -->
            <div style="text-align: center; margin: 5rem 0 3rem; padding: 3rem; background: rgba(147, 51, 234, 0.05); border-radius: 20px; border: 2px solid rgba(147, 51, 234, 0.2);">
                <p style="font-size: 2.5rem; font-weight: 700; margin-bottom: 1rem; background: linear-gradient(135deg, #9333ea, #f59e0b); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
                    The Best Is Yet To Come
                </p>
                <p style="font-size: 1.3rem; color: var(--text-tertiary);">
                    最好的还在后面，继续探索机器学习的无限可能！
                </p>
            </div>

        </section>

    </main>

    <!-- 核心交互脚本 -->
    <script src="./shared/ml-immersive-interactions.js"></script>

    <!-- 章节特定交互增强 -->
    <script>
        document.addEventListener('DOMContentLoaded', () => {
            console.log('🏆 Chapter 11: Final Chapter Loaded!');

            // 添加滚动触发动画
            const observerOptions = {
                threshold: 0.1,
                rootMargin: '0px 0px -100px 0px'
            };

            const observer = new IntersectionObserver((entries) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        entry.target.style.opacity = '1';
                        entry.target.style.transform = 'translateY(0)';
                    }
                });
            }, observerOptions);

            // 观察所有带动画触发类的元素
            document.querySelectorAll('.fade-in-trigger, .slide-up-trigger').forEach(el => {
                el.style.opacity = '0';
                el.style.transform = 'translateY(30px)';
                el.style.transition = 'opacity 0.8s ease, transform 0.8s ease';
                observer.observe(el);
            });

            // 便签悬停效果增强
            document.querySelectorAll('.sticky-note').forEach(note => {
                note.addEventListener('mouseenter', function() {
                    this.style.transform = 'rotate(0deg) translateY(-8px) scale(1.02)';
                    this.style.boxShadow = '0 20px 60px rgba(0,0,0,0.25)';
                });

                note.addEventListener('mouseleave', function() {
                    const originalRotation = this.parentElement.querySelector('.sticky-note').style.transform.match(/rotate\\(([^)]+)\\)/);
                    const rotation = originalRotation ? originalRotation[1] : '-1deg';
                    this.style.transform = `rotate(${rotation})`;
                    this.style.boxShadow = '';
                });
            });

            // 卡片悬停交互
            document.querySelectorAll('.summary-card').forEach(card => {
                card.addEventListener('mouseenter', function() {
                    this.style.transform = 'translateY(-8px) scale(1.03)';
                    this.style.boxShadow = '0 20px 40px rgba(147, 51, 234, 0.3)';
                });

                card.addEventListener('mouseleave', function() {
                    this.style.transform = 'translateY(0) scale(1)';
                    this.style.boxShadow = '';
                });
            });

            // 终章徽章动画
            const badge = document.querySelector('.final-chapter-badge');
            if (badge) {
                badge.addEventListener('click', () => {
                    badge.style.transform = 'scale(1.2) rotate(360deg)';
                    setTimeout(() => {
                        badge.style.transform = 'scale(1) rotate(0deg)';
                    }, 600);
                });
            }

            // 代码复制功能
            document.querySelectorAll('.code-copy-btn').forEach(btn => {
                btn.addEventListener('click', async function() {
                    const codeBlock = this.closest('.code-block').querySelector('code');
                    try {
                        await navigator.clipboard.writeText(codeBlock.textContent);
                        this.textContent = '✅ 已复制';
                        setTimeout(() => {
                            this.textContent = '复制';
                        }, 2000);
                    } catch (err) {
                        console.error('复制失败:', err);
                    }
                });
            });

            console.log('✨ 终章增强交互已激活');
        });
    </script>

</body>
</html>
'''

    # 在 </body> 之前添加终章总结（如果还没有）
    if 'final-summary' not in content:
        content = re.sub(
            r'(</body>)',
            final_summary,
            content,
            count=1
        )

    # 保存优化后的文件
    print(f"正在保存到 {output_file}...")
    output_file.write_text(content, encoding='utf-8')
    print("✅ 优化完成！")
    print("\n增强内容包括：")
    print("  ✓ 终章徽章和氛围光背景")
    print("  ✓ 增强版 Hero 区域")
    print("  ✓ 历史花絮便签效果")
    print("  ✓ K折交叉验证时间线")
    print("  ✓ 引导思考模块")
    print("  ✓ 性能度量卡片总结")
    print("  ✓ 警告框和成功提示")
    print("  ✓ 偏差-方差便签板对比")
    print("  ✓ 终章特别总结和学习路径")
    print("  ✓ 交互动画和悬停效果")

if __name__ == '__main__':
    optimize_chapter11()
