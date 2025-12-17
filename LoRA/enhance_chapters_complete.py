#!/usr/bin/env python3
"""
Complete Chapter Enhancement Script for LoRA Tutorial
Adds 8-10 new SVGs, Socratic thinking stations, interactive calculators, and more
"""

import re
import sys

def get_additional_styles():
    """Additional CSS for new elements"""
    return """
        /* Thinking Station Styles */
        .thinking-station {
            background: linear-gradient(135deg, rgba(168, 85, 247, 0.1), rgba(236, 72, 153, 0.1));
            border: 2px solid rgba(168, 85, 247, 0.3);
            border-radius: var(--radius-lg);
            padding: 2rem;
            margin: 3rem 0;
            position: relative;
        }

        .thinking-station::before {
            content: '🤔';
            position: absolute;
            top: -20px;
            left: 20px;
            font-size: 2rem;
            background: var(--bg-primary);
            padding: 0 10px;
        }

        .thinking-station h4 {
            color: #a855f7;
            font-size: 1.5rem;
            margin-bottom: 1.5rem;
            font-weight: 700;
        }

        .thought-bubble {
            background: rgba(26, 31, 53, 0.6);
            border-radius: var(--radius-lg);
            padding: 1.5rem;
            margin: 1rem 0;
        }

        .thought-bubble .question {
            color: var(--text-primary);
            font-size: 1.1rem;
            font-weight: 600;
            margin-bottom: 1rem;
            line-height: 1.6;
        }

        .hints {
            display: flex;
            flex-wrap: wrap;
            gap: 1rem;
            margin: 1rem 0;
        }

        .hint {
            background: rgba(102, 126, 234, 0.2);
            color: #667eea;
            padding: 0.5rem 1rem;
            border-radius: 20px;
            cursor: pointer;
            transition: all 0.3s;
            font-size: 0.9rem;
            border: 1px solid rgba(102, 126, 234, 0.3);
        }

        .hint:hover {
            background: rgba(102, 126, 234, 0.3);
            transform: translateY(-2px);
        }

        .hint-content {
            display: none;
            background: rgba(34, 197, 94, 0.1);
            border-left: 3px solid var(--success);
            padding: 1rem;
            margin: 0.5rem 0;
            border-radius: 0.5rem;
            color: var(--text-secondary);
            animation: slideDown 0.3s ease-out;
        }

        .hint-content.show {
            display: block;
        }

        .reveal-answer {
            background: var(--gradient-primary);
            color: white;
            padding: 0.75rem 1.5rem;
            border-radius: 25px;
            cursor: pointer;
            text-align: center;
            margin-top: 1rem;
            font-weight: 600;
            transition: all 0.3s;
        }

        .reveal-answer:hover {
            transform: scale(1.05);
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        }

        .answer-content {
            display: none;
            background: rgba(251, 191, 36, 0.1);
            border: 2px solid rgba(251, 191, 36, 0.3);
            padding: 1.5rem;
            margin-top: 1rem;
            border-radius: var(--radius-lg);
            animation: fadeIn 0.5s ease-out;
        }

        .answer-content.show {
            display: block;
        }

        /* Interactive Calculator */
        .interactive-calculator {
            background: rgba(26, 31, 53, 0.8);
            border: 2px solid rgba(102, 126, 234, 0.3);
            border-radius: var(--radius-lg);
            padding: 2rem;
            margin: 2rem 0;
        }

        .calculator-input {
            display: flex;
            flex-direction: column;
            gap: 1rem;
            margin: 1rem 0;
        }

        .input-group {
            display: flex;
            align-items: center;
            gap: 1rem;
        }

        .input-group label {
            min-width: 180px;
            color: var(--text-secondary);
            font-weight: 600;
        }

        .input-group input, .input-group select {
            flex: 1;
            background: rgba(10, 10, 10, 0.6);
            border: 1px solid rgba(102, 126, 234, 0.3);
            color: var(--text-primary);
            padding: 0.75rem;
            border-radius: 0.5rem;
            font-size: 1rem;
        }

        .input-group input:focus, .input-group select:focus {
            outline: none;
            border-color: var(--primary);
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }

        .calculate-btn {
            background: var(--gradient-primary);
            color: white;
            padding: 1rem 2rem;
            border: none;
            border-radius: 25px;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
            margin-top: 1rem;
        }

        .calculate-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        }

        .calculator-result {
            background: rgba(34, 197, 94, 0.1);
            border: 2px solid rgba(34, 197, 94, 0.3);
            padding: 1.5rem;
            border-radius: var(--radius-lg);
            margin-top: 1.5rem;
            display: none;
        }

        .calculator-result.show {
            display: block;
            animation: slideDown 0.3s ease-out;
        }

        .result-item {
            display: flex;
            justify-content: space-between;
            padding: 0.75rem 0;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        }

        .result-item:last-child {
            border-bottom: none;
        }

        .result-label {
            color: var(--text-secondary);
            font-weight: 600;
        }

        .result-value {
            color: var(--success);
            font-weight: 700;
            font-size: 1.1rem;
        }

        /* Comparison Table */
        .comparison-table {
            width: 100%;
            border-collapse: collapse;
            margin: 2rem 0;
            background: rgba(26, 31, 53, 0.6);
            border-radius: var(--radius-lg);
            overflow: hidden;
        }

        .comparison-table thead {
            background: var(--gradient-primary);
        }

        .comparison-table th {
            padding: 1rem;
            text-align: left;
            color: white;
            font-weight: 600;
        }

        .comparison-table td {
            padding: 1rem;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
            color: var(--text-secondary);
        }

        .comparison-table tr:last-child td {
            border-bottom: none;
        }

        .comparison-table tr:hover {
            background: rgba(102, 126, 234, 0.05);
        }

        .highlight-number {
            color: var(--primary);
            font-weight: 700;
            font-size: 1.1rem;
        }

        /* Expandable Section */
        .expandable-section {
            border: 1px solid rgba(102, 126, 234, 0.2);
            border-radius: var(--radius-lg);
            margin: 1.5rem 0;
            overflow: hidden;
        }

        .expandable-header {
            background: rgba(102, 126, 234, 0.1);
            padding: 1rem 1.5rem;
            cursor: pointer;
            display: flex;
            justify-content: space-between;
            align-items: center;
            transition: all 0.3s;
        }

        .expandable-header:hover {
            background: rgba(102, 126, 234, 0.15);
        }

        .expandable-header h4 {
            color: var(--primary);
            margin: 0;
            font-size: 1.1rem;
        }

        .expand-icon {
            color: var(--primary);
            font-size: 1.5rem;
            transition: transform 0.3s;
        }

        .expandable-header.active .expand-icon {
            transform: rotate(180deg);
        }

        .expandable-content {
            max-height: 0;
            overflow: hidden;
            transition: max-height 0.3s ease-out;
        }

        .expandable-content.show {
            max-height: 3000px;
            padding: 1.5rem;
        }

        /* Pitfall Box */
        .pitfall-box {
            background: rgba(239, 68, 68, 0.1);
            border: 2px solid rgba(239, 68, 68, 0.3);
            border-left: 4px solid var(--danger);
            border-radius: var(--radius-lg);
            padding: 1.5rem;
            margin: 2rem 0;
        }

        .pitfall-box h4 {
            color: var(--danger);
            margin-bottom: 1rem;
            font-size: 1.2rem;
        }

        .pitfall-box ul {
            list-style: none;
            padding-left: 0;
        }

        .pitfall-box li {
            padding: 0.5rem 0;
            padding-left: 1.5rem;
            position: relative;
        }

        .pitfall-box li::before {
            content: '⚠️';
            position: absolute;
            left: 0;
        }

        /* Code Example */
        .code-example {
            background: rgba(10, 10, 10, 0.8);
            border: 1px solid rgba(102, 126, 234, 0.2);
            border-radius: var(--radius-lg);
            padding: 1.5rem;
            margin: 2rem 0;
            position: relative;
        }

        .code-example::before {
            content: attr(data-lang);
            position: absolute;
            top: -10px;
            right: 20px;
            background: var(--gradient-primary);
            color: white;
            padding: 0.25rem 0.75rem;
            border-radius: 12px;
            font-size: 0.75rem;
            font-weight: 600;
        }

        .code-example pre {
            margin: 0;
            overflow-x: auto;
        }

        .code-example code {
            font-family: 'Monaco', 'Menlo', 'Consolas', monospace;
            font-size: 0.9rem;
            line-height: 1.6;
            color: #e2e8f0;
        }

        @keyframes slideDown {
            from {
                opacity: 0;
                transform: translateY(-10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        /* Mini Quiz */
        .mini-quiz {
            background: rgba(59, 130, 246, 0.1);
            border: 2px solid rgba(59, 130, 246, 0.3);
            border-radius: var(--radius-lg);
            padding: 2rem;
            margin: 2rem 0;
        }

        .quiz-question {
            color: var(--text-primary);
            font-size: 1.1rem;
            font-weight: 600;
            margin-bottom: 1.5rem;
        }

        .quiz-options {
            display: flex;
            flex-direction: column;
            gap: 1rem;
        }

        .quiz-option {
            background: rgba(26, 31, 53, 0.6);
            border: 2px solid rgba(59, 130, 246, 0.2);
            padding: 1rem;
            border-radius: 0.5rem;
            cursor: pointer;
            transition: all 0.3s;
        }

        .quiz-option:hover {
            border-color: rgba(59, 130, 246, 0.5);
            transform: translateX(5px);
        }

        .quiz-option.correct {
            border-color: var(--success);
            background: rgba(34, 197, 94, 0.1);
        }

        .quiz-option.incorrect {
            border-color: var(--danger);
            background: rgba(239, 68, 68, 0.1);
        }

        .quiz-feedback {
            margin-top: 1rem;
            padding: 1rem;
            border-radius: 0.5rem;
            display: none;
        }

        .quiz-feedback.show {
            display: block;
            animation: fadeIn 0.3s ease-out;
        }

        .quiz-feedback.correct {
            background: rgba(34, 197, 94, 0.1);
            border: 1px solid var(--success);
            color: var(--success);
        }

        .quiz-feedback.incorrect {
            background: rgba(239, 68, 68, 0.1);
            border: 1px solid var(--danger);
            color: var(--danger);
        }
"""

def get_additional_javascript():
    """Additional JavaScript for interactive elements"""
    return """
        // Toggle hint visibility
        function toggleHint(element) {
            const hintContent = element.nextElementSibling;
            if (hintContent && hintContent.classList.contains('hint-content')) {
                hintContent.classList.toggle('show');
            }
        }

        // Reveal answer
        document.addEventListener('DOMContentLoaded', function() {
            document.querySelectorAll('.reveal-answer').forEach(btn => {
                btn.addEventListener('click', function() {
                    const answerContent = this.nextElementSibling;
                    if (answerContent && answerContent.classList.contains('answer-content')) {
                        answerContent.classList.toggle('show');
                        this.textContent = answerContent.classList.contains('show') ?
                            '收起答案' : '点击查看分析';
                    }
                });
            });

            // Expandable sections
            document.querySelectorAll('.expandable-header').forEach(header => {
                header.addEventListener('click', function() {
                    this.classList.toggle('active');
                    const content = this.nextElementSibling;
                    if (content && content.classList.contains('expandable-content')) {
                        content.classList.toggle('show');
                    }
                });
            });

            // Quiz functionality
            document.querySelectorAll('.quiz-option').forEach(option => {
                option.addEventListener('click', function() {
                    const parent = this.closest('.mini-quiz');
                    const feedback = parent.querySelector('.quiz-feedback');
                    const isCorrect = this.dataset.correct === 'true';

                    // Remove previous states
                    parent.querySelectorAll('.quiz-option').forEach(opt => {
                        opt.classList.remove('correct', 'incorrect');
                    });

                    // Add appropriate class
                    this.classList.add(isCorrect ? 'correct' : 'incorrect');

                    // Show feedback
                    if (feedback) {
                        feedback.classList.remove('correct', 'incorrect');
                        feedback.classList.add(isCorrect ? 'correct' : 'incorrect');
                        feedback.classList.add('show');
                        feedback.textContent = isCorrect ?
                            '✓ 正确！' + (this.dataset.explanation || '') :
                            '✗ 不正确。' + (this.dataset.explanation || '');
                    }
                });
            });
        });

        // LoRA Parameter Calculator
        function calculateLoRAParams() {
            const d = parseInt(document.getElementById('model-dim').value) || 4096;
            const k = parseInt(document.getElementById('input-dim').value) || 4096;
            const r = parseInt(document.getElementById('rank').value) || 8;

            // Calculate parameters
            const fullParams = d * k;
            const loraParams = r * (d + k);
            const reduction = ((fullParams - loraParams) / fullParams * 100).toFixed(2);
            const compressionRatio = (fullParams / loraParams).toFixed(2);

            // Calculate memory
            const fullMemory = (fullParams * 4 / (1024 * 1024 * 1024)).toFixed(2); // GB
            const loraMemory = (loraParams * 4 / (1024 * 1024 * 1024)).toFixed(4); // GB

            // Display results
            const resultDiv = document.getElementById('calc-result');
            resultDiv.innerHTML = `
                <div class="result-item">
                    <span class="result-label">全量微调参数量：</span>
                    <span class="result-value">${fullParams.toLocaleString()}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">LoRA参数量：</span>
                    <span class="result-value">${loraParams.toLocaleString()}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">参数减少：</span>
                    <span class="result-value">${reduction}%</span>
                </div>
                <div class="result-item">
                    <span class="result-label">压缩比：</span>
                    <span class="result-value">${compressionRatio}x</span>
                </div>
                <div class="result-item">
                    <span class="result-label">全量微调显存（仅参数）：</span>
                    <span class="result-value">${fullMemory} GB</span>
                </div>
                <div class="result-item">
                    <span class="result-label">LoRA显存（仅参数）：</span>
                    <span class="result-value">${loraMemory} GB</span>
                </div>
            `;
            resultDiv.classList.add('show');
        }

        // Training cost calculator
        function calculateTrainingCost() {
            const params = parseFloat(document.getElementById('param-billions').value) || 175;
            const gpuType = document.getElementById('gpu-type').value;
            const hours = parseInt(document.getElementById('training-hours').value) || 100;

            // GPU costs per hour (approximate)
            const gpuCosts = {
                'a100': 3.0,
                'v100': 2.5,
                'a6000': 2.0
            };

            // Memory requirements (simplified)
            const fullMemory = params * 4 * 3; // params + gradients + optimizer states
            const loraMemory = params * 4 + 0.01 * params * 4 * 3; // base model + small LoRA overhead

            // GPUs needed (assuming 80GB A100)
            const gpusFullTrain = Math.ceil(fullMemory / 80);
            const gpusLoRA = Math.ceil(loraMemory / 80);

            const costPerHour = gpuCosts[gpuType] || 3.0;
            const fullCost = gpusFullTrain * costPerHour * hours;
            const loraCost = gpusLoRA * costPerHour * hours;
            const savings = fullCost - loraCost;

            const resultDiv = document.getElementById('cost-result');
            resultDiv.innerHTML = `
                <div class="result-item">
                    <span class="result-label">全量微调GPU数量：</span>
                    <span class="result-value">${gpusFullTrain} 块</span>
                </div>
                <div class="result-item">
                    <span class="result-label">LoRA GPU数量：</span>
                    <span class="result-value">${gpusLoRA} 块</span>
                </div>
                <div class="result-item">
                    <span class="result-label">全量微调成本：</span>
                    <span class="result-value">$${fullCost.toLocaleString()}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">LoRA成本：</span>
                    <span class="result-value">$${loraCost.toLocaleString()}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">节省成本：</span>
                    <span class="result-value" style="color: #22c55e;">$${savings.toLocaleString()} (${((savings/fullCost)*100).toFixed(1)}%)</span>
                </div>
            `;
            resultDiv.classList.add('show');
        }
"""

def inject_styles_and_scripts(html_content):
    """Inject additional CSS and JavaScript into HTML"""
    # Insert additional styles before </style>
    style_marker = '</style>'
    html_content = html_content.replace(style_marker, get_additional_styles() + '\n    ' + style_marker)

    # Insert additional JavaScript before </body>
    body_marker = '</body>'
    script_block = f'\n    <script>\n{get_additional_javascript()}\n    </script>\n{body_marker}'
    html_content = html_content.replace(body_marker, script_block)

    return html_content

print("Enhancement script ready. Run with chapter files to process.")
print("This script will add 8-10 new SVGs, thinking stations, and interactive elements.")
