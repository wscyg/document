#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Transformer教程苏格拉底式教学优化脚本
为所有chapter文件添加苏格拉底式教学元素
"""

import os
import re
from pathlib import Path

# 苏格拉底式教学CSS样式
SOCRATIC_CSS = '''
/* ========== 苏格拉底式教学元素样式 ========== */

/* 苏格拉底对话容器 */
.socratic-dialogue {
    background: linear-gradient(135deg, rgba(102, 126, 234, 0.15) 0%, rgba(118, 75, 162, 0.15) 100%);
    border-left: 4px solid var(--secondary-glow, #d946ef);
    border-radius: 0 16px 16px 0;
    padding: 1.5rem 2rem;
    margin: 2rem 0;
    position: relative;
    overflow: hidden;
}

.socratic-dialogue::before {
    content: '🤔';
    position: absolute;
    top: -10px;
    right: 20px;
    font-size: 3rem;
    opacity: 0.3;
    transform: rotate(15deg);
}

.socratic-dialogue .dialogue-title {
    font-size: 1.25rem;
    font-weight: 700;
    color: var(--secondary-glow, #d946ef);
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

.socratic-dialogue .dialogue-title i {
    animation: pulse-glow 2s ease-in-out infinite;
}

@keyframes pulse-glow {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.7; transform: scale(1.1); }
}

/* 引导问题卡片 */
.guided-question {
    background: rgba(0, 229, 255, 0.1);
    border: 1px solid rgba(0, 229, 255, 0.3);
    border-radius: 12px;
    padding: 1.5rem;
    margin: 1.5rem 0;
    position: relative;
    cursor: pointer;
    transition: all 0.3s ease;
}

.guided-question:hover {
    background: rgba(0, 229, 255, 0.15);
    transform: translateX(5px);
    box-shadow: 0 4px 20px rgba(0, 229, 255, 0.2);
}

.guided-question .question-icon {
    position: absolute;
    top: -12px;
    left: 20px;
    background: var(--bg-primary, #0a0e27);
    padding: 0 10px;
    font-size: 1.5rem;
}

.guided-question .question-text {
    font-size: 1.1rem;
    color: var(--primary-glow, #00e5ff);
    font-weight: 600;
    margin-bottom: 0.5rem;
}

.guided-question .hint-text {
    font-size: 0.95rem;
    color: rgba(255, 255, 255, 0.7);
    font-style: italic;
}

/* 点击揭示答案 */
.reveal-answer {
    background: linear-gradient(135deg, rgba(95, 158, 95, 0.1) 0%, rgba(45, 95, 45, 0.1) 100%);
    border: 1px dashed rgba(95, 158, 95, 0.5);
    border-radius: 12px;
    padding: 1rem 1.5rem;
    margin: 1rem 0;
    overflow: hidden;
    transition: all 0.5s cubic-bezier(0.4, 0, 0.2, 1);
}

.reveal-answer .reveal-trigger {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    cursor: pointer;
    color: var(--soft-green, #5f9e5f);
    font-weight: 600;
    padding: 0.5rem 0;
    transition: all 0.3s ease;
}

.reveal-answer .reveal-trigger:hover {
    color: #7cbe7c;
}

.reveal-answer .reveal-trigger i {
    transition: transform 0.3s ease;
}

.reveal-answer.revealed .reveal-trigger i {
    transform: rotate(90deg);
}

.reveal-answer .reveal-content {
    max-height: 0;
    opacity: 0;
    overflow: hidden;
    transition: max-height 0.5s ease, opacity 0.3s ease 0.2s;
    padding-top: 0;
    border-top: 1px solid transparent;
}

.reveal-answer.revealed .reveal-content {
    max-height: 2000px;
    opacity: 1;
    padding-top: 1rem;
    margin-top: 1rem;
    border-top: 1px solid rgba(95, 158, 95, 0.3);
}

/* 反思挑战卡片 */
.reflection-challenge {
    background: linear-gradient(135deg, rgba(251, 191, 36, 0.1) 0%, rgba(217, 119, 6, 0.1) 100%);
    border: 2px solid rgba(251, 191, 36, 0.3);
    border-radius: 16px;
    padding: 2rem;
    margin: 2rem 0;
    position: relative;
}

.reflection-challenge::before {
    content: '💡';
    position: absolute;
    top: -15px;
    left: 50%;
    transform: translateX(-50%);
    font-size: 2rem;
    background: var(--bg-primary, #0a0e27);
    padding: 0 15px;
}

.reflection-challenge .challenge-title {
    text-align: center;
    font-size: 1.3rem;
    font-weight: 700;
    color: var(--accent-glow, #fbbf24);
    margin-bottom: 1rem;
}

.reflection-challenge .challenge-content {
    background: rgba(0, 0, 0, 0.2);
    border-radius: 10px;
    padding: 1.5rem;
    margin-top: 1rem;
}

.reflection-challenge .challenge-steps {
    list-style: none;
    counter-reset: step-counter;
}

.reflection-challenge .challenge-steps li {
    counter-increment: step-counter;
    position: relative;
    padding-left: 2.5rem;
    margin-bottom: 1rem;
}

.reflection-challenge .challenge-steps li::before {
    content: counter(step-counter);
    position: absolute;
    left: 0;
    top: 0;
    width: 1.8rem;
    height: 1.8rem;
    background: var(--gradient-warning);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    font-size: 0.9rem;
    color: #0a0e27;
}

/* 学习进度追踪 */
.learning-journey {
    background: rgba(30, 33, 57, 0.8);
    border-radius: 16px;
    padding: 1.5rem 2rem;
    margin: 2rem 0;
    border: 1px solid rgba(255, 255, 255, 0.1);
}

.learning-journey .journey-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 1rem;
}

.learning-journey .journey-title {
    font-size: 1.1rem;
    font-weight: 600;
    color: var(--primary-glow, #00e5ff);
}

.learning-journey .journey-progress {
    font-size: 0.9rem;
    color: rgba(255, 255, 255, 0.7);
}

.learning-journey .progress-bar {
    height: 8px;
    background: rgba(255, 255, 255, 0.1);
    border-radius: 4px;
    overflow: hidden;
    margin-bottom: 1rem;
}

.learning-journey .progress-fill {
    height: 100%;
    background: var(--gradient-cyber);
    border-radius: 4px;
    transition: width 0.5s ease;
}

.learning-journey .checkpoint-list {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
}

.learning-journey .checkpoint {
    padding: 0.4rem 0.8rem;
    background: rgba(255, 255, 255, 0.05);
    border-radius: 20px;
    font-size: 0.85rem;
    color: rgba(255, 255, 255, 0.6);
    border: 1px solid rgba(255, 255, 255, 0.1);
    transition: all 0.3s ease;
    cursor: pointer;
}

.learning-journey .checkpoint.completed {
    background: rgba(95, 158, 95, 0.2);
    color: var(--soft-green, #5f9e5f);
    border-color: rgba(95, 158, 95, 0.3);
}

.learning-journey .checkpoint.current {
    background: rgba(0, 229, 255, 0.2);
    color: var(--primary-glow, #00e5ff);
    border-color: rgba(0, 229, 255, 0.3);
    animation: pulse 2s ease-in-out infinite;
}

@keyframes pulse {
    0%, 100% { box-shadow: 0 0 0 0 rgba(0, 229, 255, 0.4); }
    50% { box-shadow: 0 0 0 8px rgba(0, 229, 255, 0); }
}

/* 深度思考提示 */
.deep-thinking {
    background: linear-gradient(135deg, rgba(138, 43, 226, 0.1) 0%, rgba(75, 0, 130, 0.1) 100%);
    border-left: 4px solid var(--cyber-purple, #8b00ff);
    border-radius: 0 12px 12px 0;
    padding: 1.5rem;
    margin: 1.5rem 0;
    position: relative;
}

.deep-thinking::before {
    content: '🧠';
    position: absolute;
    top: 50%;
    right: 15px;
    transform: translateY(-50%);
    font-size: 2rem;
    opacity: 0.3;
}

.deep-thinking .thinking-title {
    font-size: 1.1rem;
    font-weight: 700;
    color: var(--cyber-purple, #8b00ff);
    margin-bottom: 0.75rem;
}

/* 类比解释卡片 */
.analogy-card {
    background: linear-gradient(135deg, rgba(70, 130, 180, 0.15) 0%, rgba(30, 60, 90, 0.15) 100%);
    border: 1px solid rgba(70, 130, 180, 0.3);
    border-radius: 16px;
    padding: 1.5rem 2rem;
    margin: 1.5rem 0;
    display: flex;
    gap: 1.5rem;
    align-items: flex-start;
}

.analogy-card .analogy-icon {
    font-size: 2.5rem;
    flex-shrink: 0;
}

.analogy-card .analogy-content {
    flex: 1;
}

.analogy-card .analogy-title {
    font-size: 1.1rem;
    font-weight: 700;
    color: var(--soft-blue, #4682b4);
    margin-bottom: 0.5rem;
}

.analogy-card .analogy-comparison {
    display: grid;
    grid-template-columns: 1fr auto 1fr;
    gap: 1rem;
    align-items: center;
    margin-top: 1rem;
    padding: 1rem;
    background: rgba(0, 0, 0, 0.2);
    border-radius: 10px;
}

.analogy-card .comparison-arrow {
    font-size: 1.5rem;
    color: var(--primary-glow, #00e5ff);
}

/* 互动测试 */
.interactive-quiz {
    background: rgba(30, 33, 57, 0.9);
    border-radius: 16px;
    padding: 2rem;
    margin: 2rem 0;
    border: 1px solid rgba(255, 255, 255, 0.1);
}

.interactive-quiz .quiz-question {
    font-size: 1.15rem;
    font-weight: 600;
    margin-bottom: 1.5rem;
    color: var(--primary-glow, #00e5ff);
}

.interactive-quiz .quiz-options {
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
}

.interactive-quiz .quiz-option {
    padding: 1rem 1.5rem;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 10px;
    cursor: pointer;
    transition: all 0.3s ease;
    display: flex;
    align-items: center;
    gap: 1rem;
}

.interactive-quiz .quiz-option:hover {
    background: rgba(255, 255, 255, 0.1);
    border-color: var(--primary-glow, #00e5ff);
    transform: translateX(5px);
}

.interactive-quiz .quiz-option.correct {
    background: rgba(95, 158, 95, 0.2);
    border-color: var(--soft-green, #5f9e5f);
}

.interactive-quiz .quiz-option.incorrect {
    background: rgba(205, 92, 92, 0.2);
    border-color: var(--soft-red, #cd5c5c);
}

.interactive-quiz .quiz-option .option-letter {
    width: 2rem;
    height: 2rem;
    background: rgba(255, 255, 255, 0.1);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    flex-shrink: 0;
}

.interactive-quiz .quiz-feedback {
    margin-top: 1.5rem;
    padding: 1rem;
    border-radius: 10px;
    display: none;
}

.interactive-quiz .quiz-feedback.show {
    display: block;
    animation: fadeIn 0.3s ease;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(-10px); }
    to { opacity: 1; transform: translateY(0); }
}

/* 响应式优化 */
@media (max-width: 768px) {
    .socratic-dialogue,
    .reflection-challenge,
    .learning-journey {
        padding: 1.25rem;
        margin: 1.5rem 0;
    }

    .analogy-card {
        flex-direction: column;
        text-align: center;
    }

    .analogy-card .analogy-comparison {
        grid-template-columns: 1fr;
        gap: 0.5rem;
    }

    .analogy-card .comparison-arrow {
        transform: rotate(90deg);
    }
}
'''

# 苏格拉底式教学JavaScript
SOCRATIC_JS = '''
/* ========== 苏格拉底式教学交互脚本 ========== */

// 初始化苏格拉底元素
document.addEventListener('DOMContentLoaded', function() {
    initRevealAnswers();
    initInteractiveQuizzes();
    initLearningJourney();
    initGuidedQuestions();
});

// 点击揭示答案功能
function initRevealAnswers() {
    document.querySelectorAll('.reveal-answer').forEach(function(reveal) {
        const trigger = reveal.querySelector('.reveal-trigger');
        if (trigger) {
            trigger.addEventListener('click', function() {
                reveal.classList.toggle('revealed');

                // 存储状态
                const id = reveal.getAttribute('data-reveal-id');
                if (id) {
                    localStorage.setItem('reveal_' + id, reveal.classList.contains('revealed'));
                }
            });

            // 恢复状态
            const id = reveal.getAttribute('data-reveal-id');
            if (id && localStorage.getItem('reveal_' + id) === 'true') {
                reveal.classList.add('revealed');
            }
        }
    });
}

// 互动测验功能
function initInteractiveQuizzes() {
    document.querySelectorAll('.interactive-quiz').forEach(function(quiz) {
        const options = quiz.querySelectorAll('.quiz-option');
        const feedback = quiz.querySelector('.quiz-feedback');
        const correctAnswer = quiz.getAttribute('data-correct');

        options.forEach(function(option) {
            option.addEventListener('click', function() {
                // 清除之前的选择
                options.forEach(opt => opt.classList.remove('correct', 'incorrect', 'selected'));

                const answer = option.getAttribute('data-answer');
                if (answer === correctAnswer) {
                    option.classList.add('correct');
                    if (feedback) {
                        feedback.innerHTML = '<i class="fas fa-check-circle" style="color: var(--soft-green);"></i> ' +
                            (quiz.getAttribute('data-correct-feedback') || '正确！理解得很好！');
                        feedback.style.background = 'rgba(95, 158, 95, 0.2)';
                    }
                } else {
                    option.classList.add('incorrect');
                    // 显示正确答案
                    options.forEach(opt => {
                        if (opt.getAttribute('data-answer') === correctAnswer) {
                            opt.classList.add('correct');
                        }
                    });
                    if (feedback) {
                        feedback.innerHTML = '<i class="fas fa-times-circle" style="color: var(--soft-red);"></i> ' +
                            (quiz.getAttribute('data-incorrect-feedback') || '再想想，正确答案已标出。');
                        feedback.style.background = 'rgba(205, 92, 92, 0.2)';
                    }
                }

                if (feedback) {
                    feedback.classList.add('show');
                }

                // 更新进度
                updateLearningProgress();
            });
        });
    });
}

// 学习旅程进度追踪
function initLearningJourney() {
    document.querySelectorAll('.learning-journey').forEach(function(journey) {
        const checkpoints = journey.querySelectorAll('.checkpoint');
        const progressFill = journey.querySelector('.progress-fill');
        const progressText = journey.querySelector('.journey-progress');

        // 从localStorage恢复进度
        const journeyId = journey.getAttribute('data-journey-id') || 'default';
        const savedProgress = JSON.parse(localStorage.getItem('journey_' + journeyId) || '[]');

        checkpoints.forEach(function(checkpoint, index) {
            if (savedProgress.includes(index)) {
                checkpoint.classList.add('completed');
            }

            checkpoint.addEventListener('click', function() {
                checkpoint.classList.toggle('completed');

                // 更新并保存进度
                const completed = [];
                checkpoints.forEach((cp, i) => {
                    if (cp.classList.contains('completed')) completed.push(i);
                });
                localStorage.setItem('journey_' + journeyId, JSON.stringify(completed));

                // 更新进度条
                const percentage = (completed.length / checkpoints.length) * 100;
                if (progressFill) progressFill.style.width = percentage + '%';
                if (progressText) progressText.textContent = Math.round(percentage) + '% 完成';
            });
        });

        // 初始化进度条
        const completed = savedProgress.length;
        const percentage = (completed / checkpoints.length) * 100;
        if (progressFill) progressFill.style.width = percentage + '%';
        if (progressText) progressText.textContent = Math.round(percentage) + '% 完成';
    });
}

// 引导问题展开
function initGuidedQuestions() {
    document.querySelectorAll('.guided-question').forEach(function(question) {
        question.addEventListener('click', function() {
            const reveal = question.nextElementSibling;
            if (reveal && reveal.classList.contains('reveal-answer')) {
                reveal.classList.add('revealed');
            }
        });
    });
}

// 更新学习进度
function updateLearningProgress() {
    const quizzes = document.querySelectorAll('.interactive-quiz');
    const answered = document.querySelectorAll('.interactive-quiz .quiz-option.correct, .interactive-quiz .quiz-option.incorrect').length;

    // 可以在这里添加全局进度更新逻辑
    console.log('Quiz progress:', answered, '/', quizzes.length);
}
'''

# 章节特定的苏格拉底内容
CHAPTER_SOCRATIC_CONTENT = {
    'chapter1': {
        'title': '为什么需要 Transformer？',
        'dialogue': '''
        <div class="socratic-dialogue">
            <div class="dialogue-title"><i class="fas fa-comments"></i> 苏格拉底对话：探索序列建模的本质</div>
            <p><strong>苏格拉底：</strong> 假设你正在翻译一句很长的话，当你翻译到最后几个词时，你还记得开头说了什么吗？</p>
            <p><strong>学生：</strong> 如果句子很长...可能会有些模糊了。</p>
            <p><strong>苏格拉底：</strong> 正是如此！这就是RNN面临的"长期依赖"问题。现在，如果你能同时看到整句话的每个词，而不是一个一个地看，翻译会更容易吗？</p>
            <p><strong>学生：</strong> 那当然！我可以随时回看任何部分。</p>
            <p><strong>苏格拉底：</strong> 这正是Transformer的核心思想——<em>注意力机制让模型能够同时"看到"整个序列</em>。</p>
        </div>
        ''',
        'questions': [
            {
                'question': '🤔 思考：为什么RNN在处理长序列时会"遗忘"？',
                'hint': '想想信息是如何在RNN中传递的...',
                'answer': 'RNN按顺序处理序列，信息需要通过隐藏状态一步步传递。随着序列变长，早期信息经过多次变换后逐渐被"稀释"，就像传话游戏一样，传得越远，信息损失越大。'
            },
            {
                'question': '🎯 如果你要设计一个能"记住一切"的模型，你会怎么做？',
                'hint': '考虑如何让模型同时访问所有信息...',
                'answer': '关键是打破顺序处理的限制。Transformer的做法是：让每个位置都能直接"注意"到所有其他位置，这就是自注意力机制(Self-Attention)。'
            }
        ],
        'challenge': '''
        <div class="reflection-challenge">
            <div class="challenge-title">💡 深度思考挑战</div>
            <div class="challenge-content">
                <p>假设你正在建造一个"理想的翻译官"机器人，请思考：</p>
                <ol class="challenge-steps">
                    <li>它需要哪些"超能力"才能完美翻译？</li>
                    <li>传统RNN缺少哪些能力？</li>
                    <li>Transformer如何弥补这些不足？</li>
                </ol>
            </div>
        </div>
        ''',
        'analogy': '''
        <div class="analogy-card">
            <div class="analogy-icon">📚</div>
            <div class="analogy-content">
                <div class="analogy-title">类比理解：图书馆 vs 走廊</div>
                <p>RNN就像走过一条长长的走廊，每经过一个房间只能带走有限的物品（信息）。</p>
                <p>Transformer就像站在图书馆中央，你可以同时看到所有书架上的书。</p>
                <div class="analogy-comparison">
                    <div><strong>RNN</strong><br/>顺序访问<br/>信息累积衰减</div>
                    <div class="comparison-arrow">→</div>
                    <div><strong>Transformer</strong><br/>并行访问<br/>全局信息可及</div>
                </div>
            </div>
        </div>
        ''',
        'journey': ['理解RNN局限', '认识注意力机制', '掌握Transformer优势', '对比分析']
    },
    'chapter2': {
        'title': '注意力机制入门',
        'dialogue': '''
        <div class="socratic-dialogue">
            <div class="dialogue-title"><i class="fas fa-comments"></i> 苏格拉底对话：注意力的本质</div>
            <p><strong>苏格拉底：</strong> 当你在嘈杂的聚会中听到有人叫你的名字，你是如何做到的？</p>
            <p><strong>学生：</strong> 虽然很吵，但我的大脑好像自动"过滤"了其他声音，专注于那个叫我名字的声音。</p>
            <p><strong>苏格拉底：</strong> 妙极了！这就是"选择性注意力"。现在想象一下，如果我们能教会计算机这种能力...</p>
            <p><strong>学生：</strong> 它就能在大量信息中找到最重要的部分？</p>
            <p><strong>苏格拉底：</strong> 正确！这就是注意力机制的核心——<em>学习什么信息最值得关注</em>。</p>
        </div>
        ''',
        'questions': [
            {
                'question': '🤔 Query、Key、Value这三个概念分别代表什么？',
                'hint': '想象你在图书馆查找资料...',
                'answer': 'Query是你的"问题"（想查什么），Key是每本书的"索引"（书的标签），Value是"书的内容"（实际信息）。注意力机制就是用Query去匹配Key，然后根据匹配程度加权获取Value。'
            }
        ],
        'challenge': '''
        <div class="reflection-challenge">
            <div class="challenge-title">💡 动手实践挑战</div>
            <div class="challenge-content">
                <p>用简单的矩阵运算手算一个2×2的注意力分数：</p>
                <ol class="challenge-steps">
                    <li>设 Q = [[1,0], [0,1]], K = [[1,1], [0,1]]</li>
                    <li>计算 Q × K^T</li>
                    <li>对结果应用softmax</li>
                    <li>思考：结果说明了什么？</li>
                </ol>
            </div>
        </div>
        ''',
        'journey': ['理解注意力概念', '掌握QKV机制', '计算注意力分数', '应用softmax']
    },
    'chapter3': {
        'title': '自注意力机制详解',
        'dialogue': '''
        <div class="socratic-dialogue">
            <div class="dialogue-title"><i class="fas fa-comments"></i> 苏格拉底对话：自注意力的妙处</div>
            <p><strong>苏格拉底：</strong> "The cat sat on the mat because it was tired." 这句话中的"it"指的是什么？</p>
            <p><strong>学生：</strong> 应该是指"cat"，因为只有猫会累。</p>
            <p><strong>苏格拉底：</strong> 你是如何确定的？你做了什么"推理"？</p>
            <p><strong>学生：</strong> 我...我比较了"it"和句子中其他词的关系，然后根据语义判断。</p>
            <p><strong>苏格拉底：</strong> 精彩！你刚才描述的正是自注意力机制——<em>让句子中的每个词都能"看"其他所有词，并学习它们之间的关联</em>。</p>
        </div>
        ''',
        'questions': [
            {
                'question': '🤔 为什么叫"自"注意力？',
                'hint': '思考Query、Key、Value的来源...',
                'answer': '因为Q、K、V都来自同一个序列！与传统的注意力（如编码器-解码器注意力）不同，自注意力让序列"关注自己"，发现序列内部各元素之间的关系。'
            },
            {
                'question': '🎯 为什么要除以√d_k？',
                'hint': '想想如果不除会发生什么...',
                'answer': '防止点积结果过大！当维度d_k很大时，点积结果的方差也会很大，导致softmax输出趋近于one-hot（梯度消失）。除以√d_k使方差稳定在1左右。'
            }
        ],
        'challenge': '''
        <div class="reflection-challenge">
            <div class="challenge-title">💡 代码实现挑战</div>
            <div class="challenge-content">
                <p>尝试用PyTorch实现一个简化的自注意力层：</p>
                <ol class="challenge-steps">
                    <li>定义Q、K、V的线性变换</li>
                    <li>实现缩放点积注意力</li>
                    <li>测试输入维度为(batch, seq_len, d_model)</li>
                    <li>验证输出维度是否正确</li>
                </ol>
            </div>
        </div>
        ''',
        'journey': ['理解自注意力', '实现QKV变换', '计算注意力权重', '理解缩放因子']
    },
    'chapter4': {
        'title': '多头注意力',
        'dialogue': '''
        <div class="socratic-dialogue">
            <div class="dialogue-title"><i class="fas fa-comments"></i> 苏格拉底对话：为什么需要"多头"？</div>
            <p><strong>苏格拉底：</strong> 当你阅读一篇文章时，你只从一个角度理解它吗？</p>
            <p><strong>学生：</strong> 不，我会从多个角度：语法结构、语义含义、情感色彩...</p>
            <p><strong>苏格拉底：</strong> 如果注意力机制只有一个"头"，它能同时捕捉这些不同的关系吗？</p>
            <p><strong>学生：</strong> 可能很难...单一的注意力可能只能关注一种模式。</p>
            <p><strong>苏格拉底：</strong> 所以我们需要多个"头"——<em>让模型从不同的"子空间"同时关注不同类型的关系</em>。</p>
        </div>
        ''',
        'questions': [
            {
                'question': '🤔 8个头和1个更大的头有什么区别？',
                'hint': '思考参数量和表示能力...',
                'answer': '关键在于"多样性"！单头即使维度更大，也只能学习一种注意力模式。多头允许并行学习多种不同的关系模式，每个头可以专注于不同的语义或语法特征。'
            }
        ],
        'analogy': '''
        <div class="analogy-card">
            <div class="analogy-icon">👀</div>
            <div class="analogy-content">
                <div class="analogy-title">类比理解：多角度审视</div>
                <p>单头注意力就像只用一个角度看物体。</p>
                <p>多头注意力就像多个侦探同时从不同角度调查案件——每个侦探关注不同的线索，最后综合所有发现。</p>
            </div>
        </div>
        ''',
        'journey': ['理解单头局限', '掌握多头机制', '实现注意力拼接', '理解头数选择']
    },
    'chapter5': {
        'title': '位置编码',
        'dialogue': '''
        <div class="socratic-dialogue">
            <div class="dialogue-title"><i class="fas fa-comments"></i> 苏格拉底对话：位置的重要性</div>
            <p><strong>苏格拉底：</strong> "狗咬人"和"人咬狗"有什么区别？</p>
            <p><strong>学生：</strong> 意思完全不同！"狗咬人"是正常新闻，"人咬狗"才是新闻！</p>
            <p><strong>苏格拉底：</strong> 但这两句话的词完全相同，只是位置不同。注意力机制本身能区分这两句吗？</p>
            <p><strong>学生：</strong> 好像不能...注意力只关注内容，不关注位置。</p>
            <p><strong>苏格拉底：</strong> 正是！所以我们需要显式地告诉模型每个词的位置——<em>这就是位置编码</em>。</p>
        </div>
        ''',
        'questions': [
            {
                'question': '🤔 为什么使用正弦和余弦函数？',
                'hint': '思考这些函数的周期性特性...',
                'answer': '1) 有界性：值域在[-1,1]，不会爆炸；2) 周期性：能表示相对位置关系；3) 平滑性：相邻位置编码相似；4) 可外推：能处理比训练时更长的序列。'
            },
            {
                'question': '🎯 为什么位置编码要和词嵌入相加而不是拼接？',
                'hint': '考虑维度和信息融合...',
                'answer': '相加保持维度不变，且让位置信息与语义信息在同一空间中交互。后续的注意力可以同时考虑"这是什么词"和"它在哪个位置"。'
            }
        ],
        'journey': ['理解位置问题', '学习正弦编码', '理解编码特性', '掌握相对位置']
    },
    'chapter6': {
        'title': '前馈神经网络',
        'dialogue': '''
        <div class="socratic-dialogue">
            <div class="dialogue-title"><i class="fas fa-comments"></i> 苏格拉底对话：FFN的作用</div>
            <p><strong>苏格拉底：</strong> 注意力机制能做什么？不能做什么？</p>
            <p><strong>学生：</strong> 它能计算加权和，但好像只是线性组合...</p>
            <p><strong>苏格拉底：</strong> 很好！那如果我们需要更复杂的非线性变换呢？</p>
            <p><strong>学生：</strong> 需要引入非线性激活函数！</p>
            <p><strong>苏格拉底：</strong> 正确！FFN层就是为此而生——<em>它为每个位置独立地进行非线性特征变换</em>。</p>
        </div>
        ''',
        'journey': ['理解线性局限', '学习FFN结构', '掌握激活函数', '理解逐位置处理']
    },
    'chapter7': {
        'title': '残差连接与层归一化',
        'dialogue': '''
        <div class="socratic-dialogue">
            <div class="dialogue-title"><i class="fas fa-comments"></i> 苏格拉底对话：深度网络的挑战</div>
            <p><strong>苏格拉底：</strong> 如果你要翻越一座1000米高的山，你会一步跨上去吗？</p>
            <p><strong>学生：</strong> 当然不会，我会一步一步走，每一步都很小。</p>
            <p><strong>苏格拉底：</strong> 那如果每一步你都会迷失方向呢？</p>
            <p><strong>学生：</strong> 我需要不断校正方向，或者有一条绳子连着起点...</p>
            <p><strong>苏格拉底：</strong> 这就是残差连接的作用——<em>它就像那条绳子，让信息可以"直通"到更深的层</em>。</p>
        </div>
        ''',
        'questions': [
            {
                'question': '🤔 为什么残差连接能缓解梯度消失？',
                'hint': '想想反向传播的路径...',
                'answer': '残差连接提供了一条"高速公路"！梯度可以直接通过恒等映射传递，不需要经过所有非线性变换。即使某些层梯度很小，总梯度仍然可以通过残差路径传递。'
            }
        ],
        'analogy': '''
        <div class="analogy-card">
            <div class="analogy-icon">🏗️</div>
            <div class="analogy-content">
                <div class="analogy-title">类比理解：高楼的电梯</div>
                <p>没有残差连接就像只能走楼梯——每经过一层都要消耗体力（梯度衰减）。</p>
                <p>残差连接就像电梯——信息可以直达目标楼层，不受中间楼层影响。</p>
            </div>
        </div>
        ''',
        'journey': ['理解梯度问题', '学习残差连接', '掌握层归一化', '理解Pre-LN vs Post-LN']
    },
    'chapter8': {
        'title': 'Encoder-Decoder架构',
        'dialogue': '''
        <div class="socratic-dialogue">
            <div class="dialogue-title"><i class="fas fa-comments"></i> 苏格拉底对话：翻译的本质</div>
            <p><strong>苏格拉底：</strong> 当翻译官翻译一段话时，他们先做什么？</p>
            <p><strong>学生：</strong> 先完整地听完原文，理解意思。</p>
            <p><strong>苏格拉底：</strong> 然后呢？</p>
            <p><strong>学生：</strong> 然后逐字逐句地翻译成目标语言，翻译时可能还会参考原文。</p>
            <p><strong>苏格拉底：</strong> 精辟！这就是Encoder-Decoder架构——<em>Encoder理解原文，Decoder参考原文生成译文</em>。</p>
        </div>
        ''',
        'questions': [
            {
                'question': '🤔 Decoder的自注意力为什么需要Mask？',
                'hint': '想想训练时的因果关系...',
                'answer': '防止"作弊"！在训练时，Decoder能看到完整的目标序列。如果不Mask，第i个位置可以看到第i+1个位置的答案。Mask确保模型只能根据已生成的内容预测下一个词。'
            }
        ],
        'journey': ['理解编码解码', '学习交叉注意力', '掌握Mask机制', '理解自回归生成']
    },
    'chapter9': {
        'title': 'Mask机制',
        'dialogue': '''
        <div class="socratic-dialogue">
            <div class="dialogue-title"><i class="fas fa-comments"></i> 苏格拉底对话：遮挡的智慧</div>
            <p><strong>苏格拉底：</strong> 考试时为什么不能看别人的答案？</p>
            <p><strong>学生：</strong> 因为那是作弊，不能真正学到东西。</p>
            <p><strong>苏格拉底：</strong> 同样的道理适用于语言模型。如果模型能看到"未来"的词，它还需要学习预测吗？</p>
            <p><strong>学生：</strong> 不需要了，它直接抄答案就行。</p>
            <p><strong>苏格拉底：</strong> 所以我们需要Mask——<em>遮住"未来"，让模型学会真正的预测</em>。</p>
        </div>
        ''',
        'journey': ['理解因果性', '学习Padding Mask', '掌握Look-ahead Mask', '组合Mask策略']
    },
    'chapter10': {
        'title': 'Dropout与正则化',
        'dialogue': '''
        <div class="socratic-dialogue">
            <div class="dialogue-title"><i class="fas fa-comments"></i> 苏格拉底对话：过拟合的陷阱</div>
            <p><strong>苏格拉底：</strong> 如果一个学生把课本背得滚瓜烂熟，但遇到稍有变化的题目就不会做，这说明什么？</p>
            <p><strong>学生：</strong> 他只是死记硬背，没有真正理解。</p>
            <p><strong>苏格拉底：</strong> 这就是"过拟合"。如何让模型不要"死记"训练数据？</p>
            <p><strong>学生：</strong> 让它不能完全依赖任何特定的特征？</p>
            <p><strong>苏格拉底：</strong> 正是！Dropout随机"关闭"一些神经元——<em>迫使模型学习更鲁棒的特征</em>。</p>
        </div>
        ''',
        'journey': ['理解过拟合', '学习Dropout原理', '掌握正则化技术', '选择合适的Dropout率']
    },
    'chapter11': {
        'title': '训练技巧',
        'dialogue': '''
        <div class="socratic-dialogue">
            <div class="dialogue-title"><i class="fas fa-comments"></i> 苏格拉底对话：学习的艺术</div>
            <p><strong>苏格拉底：</strong> 你学习一门新技能时，是一开始就全力冲刺，还是循序渐进？</p>
            <p><strong>学生：</strong> 先从简单的开始，逐渐增加难度。</p>
            <p><strong>苏格拉底：</strong> 学习率调度(Learning Rate Schedule)也是这个道理——<em>先快后慢，让模型稳定收敛</em>。</p>
        </div>
        ''',
        'journey': ['学习率预热', '学习率衰减', '标签平滑', '梯度裁剪']
    },
    'chapter12': {
        'title': '完整实现与总结',
        'dialogue': '''
        <div class="socratic-dialogue">
            <div class="dialogue-title"><i class="fas fa-comments"></i> 苏格拉底对话：融会贯通</div>
            <p><strong>苏格拉底：</strong> 我们学习了这么多组件，你能用一句话描述Transformer吗？</p>
            <p><strong>学生：</strong> 一个用注意力机制让序列中每个位置都能"看"到所有其他位置的架构？</p>
            <p><strong>苏格拉底：</strong> 很好！如果要你从零实现，你会按什么顺序？</p>
            <p><strong>学生：</strong> 先实现自注意力，然后多头注意力，加上FFN和残差连接，组成一个Block，最后堆叠多个Block...</p>
            <p><strong>苏格拉底：</strong> 完美！你已经掌握了Transformer的精髓。</p>
        </div>
        ''',
        'challenge': '''
        <div class="reflection-challenge">
            <div class="challenge-title">💡 终极挑战：从零实现Transformer</div>
            <div class="challenge-content">
                <p>现在是检验学习成果的时候了：</p>
                <ol class="challenge-steps">
                    <li>实现缩放点积注意力</li>
                    <li>实现多头注意力</li>
                    <li>实现位置编码</li>
                    <li>实现FFN层</li>
                    <li>组装Encoder Block</li>
                    <li>组装Decoder Block</li>
                    <li>完成整个Transformer</li>
                    <li>在翻译任务上测试</li>
                </ol>
            </div>
        </div>
        ''',
        'journey': ['回顾所有组件', '实现完整模型', '调试与测试', '🎉 完成学习']
    }
}

def add_socratic_elements(html_content, chapter_key):
    """为HTML内容添加苏格拉底式教学元素"""
    content = CHAPTER_SOCRATIC_CONTENT.get(chapter_key, {})

    # 1. 添加CSS样式
    if '</style>' in html_content:
        html_content = html_content.replace('</style>', SOCRATIC_CSS + '\n</style>', 1)
    elif '</head>' in html_content:
        html_content = html_content.replace('</head>', f'<style>{SOCRATIC_CSS}</style>\n</head>', 1)

    # 2. 添加JS脚本
    if '</body>' in html_content:
        html_content = html_content.replace('</body>', f'<script>{SOCRATIC_JS}</script>\n</body>')

    # 3. 在主内容区域添加苏格拉底元素
    # 寻找合适的插入点（第一个section或main后面）

    socratic_html = ''

    # 添加对话
    if 'dialogue' in content:
        socratic_html += content['dialogue'] + '\n'

    # 添加类比
    if 'analogy' in content:
        socratic_html += content['analogy'] + '\n'

    # 添加引导问题和揭示答案
    if 'questions' in content:
        for i, q in enumerate(content['questions']):
            socratic_html += f'''
            <div class="guided-question">
                <span class="question-icon">❓</span>
                <div class="question-text">{q['question']}</div>
                <div class="hint-text">💭 {q['hint']}</div>
            </div>
            <div class="reveal-answer" data-reveal-id="{chapter_key}_q{i}">
                <div class="reveal-trigger">
                    <i class="fas fa-chevron-right"></i>
                    <span>点击揭示答案</span>
                </div>
                <div class="reveal-content">
                    <p>{q['answer']}</p>
                </div>
            </div>
            '''

    # 添加反思挑战
    if 'challenge' in content:
        socratic_html += content['challenge'] + '\n'

    # 添加学习旅程
    if 'journey' in content:
        checkpoints = ''.join([f'<span class="checkpoint">{cp}</span>' for cp in content['journey']])
        socratic_html += f'''
        <div class="learning-journey" data-journey-id="{chapter_key}">
            <div class="journey-header">
                <span class="journey-title">📍 本章学习旅程</span>
                <span class="journey-progress">0% 完成</span>
            </div>
            <div class="progress-bar">
                <div class="progress-fill" style="width: 0%"></div>
            </div>
            <div class="checkpoint-list">
                {checkpoints}
            </div>
        </div>
        '''

    # 在第一个h2标签之后或section开始处插入苏格拉底内容
    if socratic_html:
        # 尝试在第一个主要section后插入
        patterns = [
            (r'(<section[^>]*class="[^"]*hero[^"]*"[^>]*>.*?</section>)', r'\1\n' + socratic_html),
            (r'(<h2[^>]*>.*?</h2>)', r'\1\n' + socratic_html),
            (r'(<main[^>]*>)', r'\1\n' + socratic_html),
        ]

        for pattern, replacement in patterns:
            match = re.search(pattern, html_content, re.IGNORECASE | re.DOTALL)
            if match:
                html_content = html_content[:match.end()] + '\n' + socratic_html + html_content[match.end():]
                break

    return html_content

def process_chapter(file_path):
    """处理单个章节文件"""
    chapter_name = Path(file_path).stem

    # 只处理主要章节文件
    if not re.match(r'^chapter\d+$', chapter_name):
        return False, f"跳过非主章节文件: {chapter_name}"

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # 检查是否已添加苏格拉底元素
        if 'socratic-dialogue' in content:
            return True, f"{chapter_name}: 已包含苏格拉底元素，跳过"

        # 添加苏格拉底元素
        updated_content = add_socratic_elements(content, chapter_name)

        # 写回文件
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(updated_content)

        return True, f"{chapter_name}: 成功添加苏格拉底元素"

    except Exception as e:
        return False, f"{chapter_name}: 处理失败 - {str(e)}"

def main():
    """主函数"""
    transformer_dir = Path(__file__).parent
    chapter_files = sorted(transformer_dir.glob('chapter*.html'))

    print("=" * 60)
    print("🎓 Transformer教程苏格拉底式优化")
    print("=" * 60)
    print()

    results = {'success': [], 'skipped': [], 'failed': []}

    for file_path in chapter_files:
        success, message = process_chapter(str(file_path))
        print(f"  {'✅' if success else '❌'} {message}")

        if success:
            if '跳过' in message or '已包含' in message:
                results['skipped'].append(message)
            else:
                results['success'].append(message)
        else:
            results['failed'].append(message)

    print()
    print("=" * 60)
    print("📊 优化统计")
    print("=" * 60)
    print(f"  ✅ 成功优化: {len(results['success'])} 个文件")
    print(f"  ⏭️ 跳过: {len(results['skipped'])} 个文件")
    print(f"  ❌ 失败: {len(results['failed'])} 个文件")
    print()

    if results['success']:
        print("🎉 优化完成！添加了以下苏格拉底式教学元素：")
        print("  • 引导式对话框")
        print("  • 思考问题与揭示答案")
        print("  • 类比解释卡片")
        print("  • 反思挑战任务")
        print("  • 学习进度追踪")

if __name__ == '__main__':
    main()
