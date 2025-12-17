#!/usr/bin/env python3
"""
LoRA Tutorial Chapter Optimizer
Adds comprehensive SVG visualizations, Socratic thinking stations, and interactive elements
"""

def create_thinking_station_styles():
    """Create CSS for thinking stations"""
    return """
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
            min-width: 150px;
            color: var(--text-secondary);
            font-weight: 600;
        }

        .input-group input {
            flex: 1;
            background: rgba(10, 10, 10, 0.6);
            border: 1px solid rgba(102, 126, 234, 0.3);
            color: var(--text-primary);
            padding: 0.75rem;
            border-radius: 0.5rem;
            font-size: 1rem;
        }

        .input-group input:focus {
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
            max-height: 2000px;
            padding: 1.5rem;
        }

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
"""

def create_thinking_station_js():
    """Create JavaScript for interactive elements"""
    return """
        // Toggle hint visibility
        function toggleHint(element) {
            const hintContent = element.nextElementSibling;
            if (hintContent && hintContent.classList.contains('hint-content')) {
                hintContent.classList.toggle('show');
            }
        }

        // Reveal answer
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

            // Memory requirements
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

def get_new_chapter1_svgs():
    """Generate new SVG visualizations for Chapter 1"""
    return [
        # SVG 1: Parameter Explosion Growth Chart
        """
<div class="svg-container">
    <svg viewBox="0 0 1200 600" xmlns="http://www.w3.org/2000/svg">
        <defs>
            <linearGradient id="explosionGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" style="stop-color:#ef4444;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#dc2626;stop-opacity:1" />
            </linearGradient>
            <filter id="glow">
                <feGaussianBlur stdDeviation="4" result="coloredBlur"/>
                <feMerge>
                    <feMergeNode in="coloredBlur"/>
                    <feMergeNode in="SourceGraphic"/>
                </feMerge>
            </filter>
        </defs>

        <rect width="1200" height="600" fill="#0a0f1e" rx="16"/>

        <text x="600" y="40" text-anchor="middle" fill="#ef4444" font-size="24" font-weight="700">
            模型参数量爆炸式增长（小模型 vs 大模型）
        </text>

        <!-- Small Model (BERT-base) -->
        <g transform="translate(150, 200)">
            <rect width="150" height="300" rx="8" fill="rgba(34, 197, 94, 0.2)" stroke="#22c55e" stroke-width="2"/>
            <text x="75" y="-20" text-anchor="middle" fill="#22c55e" font-size="16" font-weight="600">
                小模型时代
            </text>
            <text x="75" y="150" text-anchor="middle" fill="#cbd5e1" font-size="14">
                BERT-base
            </text>
            <text x="75" y="180" text-anchor="middle" fill="#22c55e" font-size="18" font-weight="700">
                110M
            </text>
            <text x="75" y="205" text-anchor="middle" fill="#94a3b8" font-size="11">
                参数量
            </text>

            <rect x="20" y="240" width="110" height="40" rx="4" fill="rgba(34, 197, 94, 0.3)"/>
            <text x="75" y="265" text-anchor="middle" fill="#cbd5e1" font-size="12">
                微调: 110M
            </text>

            <text x="75" y="330" text-anchor="middle" fill="#86efac" font-size="13" font-weight="600">
                ✓ 可行
            </text>
        </g>

        <!-- Medium Model (GPT-2) -->
        <g transform="translate(400, 150)">
            <rect width="180" height="350" rx="8" fill="rgba(59, 130, 246, 0.2)" stroke="#3b82f6" stroke-width="2"/>
            <text x="90" y="-20" text-anchor="middle" fill="#3b82f6" font-size="16" font-weight="600">
                中等模型
            </text>
            <text x="90" y="175" text-anchor="middle" fill="#cbd5e1" font-size="14">
                GPT-2
            </text>
            <text x="90" y="205" text-anchor="middle" fill="#3b82f6" font-size="18" font-weight="700">
                1.5B
            </text>
            <text x="90" y="230" text-anchor="middle" fill="#94a3b8" font-size="11">
                参数量
            </text>

            <rect x="30" y="260" width="120" height="60" rx="4" fill="rgba(59, 130, 246, 0.3)"/>
            <text x="90" y="280" text-anchor="middle" fill="#cbd5e1" font-size="12">
                微调: 1.5B
            </text>
            <text x="90" y="300" text-anchor="middle" fill="#94a3b8" font-size="10">
                (14x BERT)
            </text>

            <text x="90" y="365" text-anchor="middle" fill="#60a5fa" font-size="13" font-weight="600">
                ~ 可行
            </text>
        </g>

        <!-- Large Model (GPT-3) -->
        <g transform="translate(680, 80)">
            <rect width="220" height="420" rx="8" fill="rgba(239, 68, 68, 0.2)" stroke="#ef4444" stroke-width="3">
                <animate attributeName="stroke-opacity" values="0.5;1;0.5" dur="2s" repeatCount="indefinite"/>
            </rect>
            <text x="110" y="-20" text-anchor="middle" fill="#ef4444" font-size="16" font-weight="600">
                大模型时代
            </text>
            <text x="110" y="210" text-anchor="middle" fill="#cbd5e1" font-size="14">
                GPT-3
            </text>
            <text x="110" y="240" text-anchor="middle" fill="#ef4444" font-size="20" font-weight="700" filter="url(#glow)">
                175B
            </text>
            <text x="110" y="265" text-anchor="middle" fill="#94a3b8" font-size="11">
                参数量
            </text>

            <rect x="30" y="290" width="160" height="90" rx="4" fill="rgba(239, 68, 68, 0.4)">
                <animate attributeName="opacity" values="0.4;0.6;0.4" dur="2s" repeatCount="indefinite"/>
            </rect>
            <text x="110" y="315" text-anchor="middle" fill="#cbd5e1" font-size="12" font-weight="600">
                全量微调: 175B
            </text>
            <text x="110" y="335" text-anchor="middle" fill="#fca5a5" font-size="11">
                需要35块A100
            </text>
            <text x="110" y="355" text-anchor="middle" fill="#fca5a5" font-size="11">
                显存: 2800GB
            </text>
            <text x="110" y="370" text-anchor="middle" fill="#94a3b8" font-size="9">
                (1591x BERT)
            </text>

            <text x="110" y="415" text-anchor="middle" fill="#ef4444" font-size="15" font-weight="700">
                ✗ 不可行
            </text>
        </g>

        <!-- Ultra Large Model (GPT-4 estimated) -->
        <g transform="translate(1000, 50)">
            <rect width="150" height="450" rx="8" fill="url(#explosionGrad)" stroke="#dc2626" stroke-width="3">
                <animate attributeName="stroke-opacity" values="0.3;1;0.3" dur="1.5s" repeatCount="indefinite"/>
            </rect>
            <text x="75" y="-20" text-anchor="middle" fill="#dc2626" font-size="14" font-weight="600">
                超大模型
            </text>
            <text x="75" y="225" text-anchor="middle" fill="white" font-size="13">
                GPT-4
            </text>
            <text x="75" y="250" text-anchor="middle" fill="white" font-size="16" font-weight="700" filter="url(#glow)">
                ~1.8T
            </text>
            <text x="75" y="275" text-anchor="middle" fill="#fef2f2" font-size="9">
                (估计值)
            </text>

            <text x="75" y="350" text-anchor="middle" fill="white" font-size="11" font-weight="600">
                全量微调
            </text>
            <text x="75" y="375" text-anchor="middle" fill="#fef2f2" font-size="10">
                几乎不可能
            </text>

            <text x="75" y="465" text-anchor="middle" fill="white" font-size="16" font-weight="700">
                ⚠️ 必须用LoRA
            </text>
        </g>

        <!-- Bottom Legend -->
        <g transform="translate(100, 550)">
            <text x="0" y="0" fill="#94a3b8" font-size="12">
                结论：参数量增长1000倍，全量微调从可行变为不可行
            </text>
        </g>
    </svg>
    <p class="svg-title">新增图1：小模型到大模型的参数爆炸对比</p>
</div>
""",

        # SVG 2: Full Fine-tuning vs LoRA Memory Comparison Animation
        """
<div class="svg-container">
    <svg viewBox="0 0 1200 700" xmlns="http://www.w3.org/2000/svg">
        <defs>
            <linearGradient id="memGrad1" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" style="stop-color:#ef4444;stop-opacity:0.8" />
                <stop offset="100%" style="stop-color:#dc2626;stop-opacity:1" />
            </linearGradient>
            <linearGradient id="memGrad2" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" style="stop-color:#22c55e;stop-opacity:0.8" />
                <stop offset="100%" style="stop-color:#16a34a;stop-opacity:1" />
            </linearGradient>
        </defs>

        <rect width="1200" height="700" fill="#0a0f1e" rx="16"/>

        <text x="600" y="40" text-anchor="middle" fill="#a855f7" font-size="24" font-weight="700">
            全量微调 vs LoRA 显存占用对比动画
        </text>

        <!-- Full Fine-tuning Memory Stack -->
        <g transform="translate(150, 100)">
            <text x="200" y="-20" text-anchor="middle" fill="#ef4444" font-size="18" font-weight="700">
                全量微调 (GPT-3 175B)
            </text>

            <!-- Model Parameters -->
            <rect x="0" y="0" width="400" height="120" rx="8" fill="url(#memGrad1)" opacity="0">
                <animate attributeName="opacity" values="0;1" dur="0.5s" begin="0s" fill="freeze"/>
            </rect>
            <text x="200" y="50" text-anchor="middle" fill="white" font-size="16" font-weight="600">
                模型参数 (FP32)
            </text>
            <text x="200" y="75" text-anchor="middle" fill="#fef2f2" font-size="14">
                175B × 4 bytes = 700 GB
            </text>
            <text x="200" y="100" text-anchor="middle" fill="#fca5a5" font-size="11">
                1️⃣ 必须加载到显存
            </text>

            <!-- Gradients -->
            <rect x="0" y="140" width="400" height="120" rx="8" fill="url(#memGrad1)" opacity="0">
                <animate attributeName="opacity" values="0;1" dur="0.5s" begin="0.5s" fill="freeze"/>
            </rect>
            <text x="200" y="190" text-anchor="middle" fill="white" font-size="16" font-weight="600">
                梯度 (FP32)
            </text>
            <text x="200" y="215" text-anchor="middle" fill="#fef2f2" font-size="14">
                175B × 4 bytes = 700 GB
            </text>
            <text x="200" y="240" text-anchor="middle" fill="#fca5a5" font-size="11">
                2️⃣ 每个参数都需要梯度
            </text>

            <!-- Optimizer States -->
            <rect x="0" y="280" width="400" height="180" rx="8" fill="url(#memGrad1)" opacity="0">
                <animate attributeName="opacity" values="0;1" dur="0.5s" begin="1.0s" fill="freeze"/>
            </rect>
            <text x="200" y="345" text-anchor="middle" fill="white" font-size="16" font-weight="600">
                Adam 优化器状态
            </text>
            <text x="200" y="370" text-anchor="middle" fill="#fef2f2" font-size="13">
                第一动量 m: 700 GB
            </text>
            <text x="200" y="390" text-anchor="middle" fill="#fef2f2" font-size="13">
                第二动量 v: 700 GB
            </text>
            <text x="200" y="415" text-anchor="middle" fill="#fdba74" font-size="14" font-weight="700">
                小计: 1400 GB
            </text>
            <text x="200" y="440" text-anchor="middle" fill="#fca5a5" font-size="11">
                3️⃣ Adam需要两个动量向量
            </text>

            <!-- Total -->
            <rect x="0" y="480" width="400" height="80" rx="8" fill="#dc2626" opacity="0">
                <animate attributeName="opacity" values="0;1" dur="0.5s" begin="1.5s" fill="freeze"/>
                <animate attributeName="opacity" values="1;0.7;1" dur="1s" begin="2s" repeatCount="indefinite"/>
            </rect>
            <text x="200" y="515" text-anchor="middle" fill="white" font-size="20" font-weight="700">
                总计: 2800 GB
            </text>
            <text x="200" y="545" text-anchor="middle" fill="#fef2f2" font-size="14">
                ≈ 35 块 A100 80GB
            </text>
        </g>

        <!-- LoRA Memory Stack -->
        <g transform="translate(650, 100)">
            <text x="200" y="-20" text-anchor="middle" fill="#22c55e" font-size="18" font-weight="700">
                LoRA 微调 (GPT-3 175B, r=8)
            </text>

            <!-- Frozen Model (not trained) -->
            <rect x="0" y="0" width="400" height="120" rx="8" fill="rgba(100, 116, 139, 0.3)" stroke="#64748b" stroke-width="2" opacity="0">
                <animate attributeName="opacity" values="0;1" dur="0.5s" begin="0s" fill="freeze"/>
            </rect>
            <text x="200" y="50" text-anchor="middle" fill="#cbd5e1" font-size="16" font-weight="600">
                冻结的模型参数
            </text>
            <text x="200" y="75" text-anchor="middle" fill="#94a3b8" font-size="14">
                175B × 4 bytes = 700 GB
            </text>
            <text x="200" y="100" text-anchor="middle" fill="#94a3b8" font-size="11">
                ❄️ 冻结，不计算梯度
            </text>

            <!-- LoRA Parameters (tiny) -->
            <rect x="150" y="140" width="100" height="40" rx="8" fill="url(#memGrad2)" opacity="0">
                <animate attributeName="opacity" values="0;1" dur="0.5s" begin="0.5s" fill="freeze"/>
            </rect>
            <text x="200" y="165" text-anchor="middle" fill="white" font-size="12" font-weight="600">
                LoRA参数
            </text>
            <text x="320" y="165" text-anchor="start" fill="#86efac" font-size="11">
                ≈ 0.1 GB
            </text>

            <!-- LoRA Gradients (tiny) -->
            <rect x="150" y="200" width="100" height="40" rx="8" fill="url(#memGrad2)" opacity="0">
                <animate attributeName="opacity" values="0;1" dur="0.5s" begin="1.0s" fill="freeze"/>
            </rect>
            <text x="200" y="225" text-anchor="middle" fill="white" font-size="12" font-weight="600">
                LoRA梯度
            </text>
            <text x="320" y="225" text-anchor="start" fill="#86efac" font-size="11">
                ≈ 0.1 GB
            </text>

            <!-- LoRA Optimizer States (tiny) -->
            <rect x="150" y="260" width="100" height="60" rx="8" fill="url(#memGrad2)" opacity="0">
                <animate attributeName="opacity" values="0;1" dur="0.5s" begin="1.5s" fill="freeze"/>
            </rect>
            <text x="200" y="285" text-anchor="middle" fill="white" font-size="12" font-weight="600">
                优化器状态
            </text>
            <text x="200" y="305" text-anchor="middle" fill="#d1fae5" font-size="10">
                (仅LoRA部分)
            </text>
            <text x="320" y="295" text-anchor="start" fill="#86efac" font-size="11">
                ≈ 0.2 GB
            </text>

            <!-- Total -->
            <rect x="0" y="480" width="400" height="80" rx="8" fill="#16a34a" opacity="0">
                <animate attributeName="opacity" values="0;1" dur="0.5s" begin="2.0s" fill="freeze"/>
                <animate attributeName="opacity" values="1;0.7;1" dur="1s" begin="2.5s" repeatCount="indefinite"/>
            </rect>
            <text x="200" y="515" text-anchor="middle" fill="white" font-size="20" font-weight="700">
                总计: ~700.4 GB
            </text>
            <text x="200" y="545" text-anchor="middle" fill="#d1fae5" font-size="14">
                ≈ 9 块 A100 80GB
            </text>
        </g>

        <!-- Comparison Arrow and Text -->
        <g transform="translate(100, 610)">
            <rect x="0" y="0" width="1000" height="70" rx="12" fill="rgba(251, 191, 36, 0.15)" stroke="#fbbf24" stroke-width="2"/>
            <text x="500" y="30" text-anchor="middle" fill="#fbbf24" font-size="18" font-weight="700">
                LoRA 节省显存: 2800 - 700 = 2100 GB (75%)
            </text>
            <text x="500" y="55" text-anchor="middle" fill="#fde68a" font-size="14">
                节省 26 块 A100 GPU！性能基本一致！
            </text>
        </g>
    </svg>
    <p class="svg-title">新增图2：全量微调与LoRA显存占用对比（带动画）</p>
</div>
""",

        # SVG 3: Weight Matrix Update Visualization
        """
<div class="svg-container">
    <svg viewBox="0 0 1200 650" xmlns="http://www.w3.org/2000/svg">
        <defs>
            <pattern id="gridPattern" width="20" height="20" patternUnits="userSpaceOnUse">
                <rect width="20" height="20" fill="none" stroke="rgba(102, 126, 234, 0.1)" stroke-width="0.5"/>
            </pattern>
            <linearGradient id="updateGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" style="stop-color:#fbbf24;stop-opacity:0.6" />
                <stop offset="100%" style="stop-color:#f59e0b;stop-opacity:0.8" />
            </linearGradient>
        </defs>

        <rect width="1200" height="650" fill="#0a0f1e" rx="16"/>

        <text x="600" y="40" text-anchor="middle" fill="#667eea" font-size="24" font-weight="700">
            模型权重矩阵更新可视化：哪些参数需要更新？
        </text>

        <!-- Full Fine-tuning -->
        <g transform="translate(100, 100)">
            <text x="200" y="-20" text-anchor="middle" fill="#ef4444" font-size="16" font-weight="600">
                全量微调
            </text>

            <!-- Weight Matrix -->
            <rect x="0" y="0" width="400" height="300" rx="8" fill="url(#gridPattern)" stroke="#94a3b8" stroke-width="2"/>

            <!-- Highlighting all cells (animated) -->
            <rect x="0" y="0" width="400" height="300" rx="8" fill="url(#updateGrad)" opacity="0">
                <animate attributeName="opacity" values="0;0.8;0" dur="3s" repeatCount="indefinite"/>
            </rect>

            <text x="200" y="160" text-anchor="middle" fill="white" font-size="16" font-weight="700">
                所有参数都需要更新
            </text>
            <text x="200" y="185" text-anchor="middle" fill="#fef2f2" font-size="13">
                W' = W₀ + ΔW
            </text>
            <text x="200" y="210" text-anchor="middle" fill="#fca5a5" font-size="12">
                ΔW 是一个 d×k 的大矩阵
            </text>

            <!-- Stats -->
            <rect x="0" y="320" width="400" height="100" rx="8" fill="rgba(239, 68, 68, 0.15)" stroke="#ef4444" stroke-width="2"/>
            <text x="200" y="350" text-anchor="middle" fill="#ef4444" font-size="14" font-weight="600">
                需要更新的参数
            </text>
            <text x="200" y="375" text-anchor="middle" fill="#cbd5e1" font-size="16" font-weight="700">
                100%
            </text>
            <text x="200" y="400" text-anchor="middle" fill="#94a3b8" font-size="11">
                所有 d×k 个参数
            </text>
        </g>

        <!-- LoRA -->
        <g transform="translate(650, 100)">
            <text x="200" y="-20" text-anchor="middle" fill="#22c55e" font-size="16" font-weight="600">
                LoRA 微调
            </text>

            <!-- Weight Matrix (frozen) -->
            <rect x="0" y="0" width="400" height="300" rx="8" fill="url(#gridPattern)" stroke="#94a3b8" stroke-width="2"/>

            <!-- Frozen label -->
            <rect x="100" y="100" width="200" height="100" rx="8" fill="rgba(100, 116, 139, 0.4)" stroke="#64748b" stroke-width="2" stroke-dasharray="5,5"/>
            <text x="200" y="140" text-anchor="middle" fill="#cbd5e1" font-size="14" font-weight="600">
                ❄️ 冻结权重 W₀
            </text>
            <text x="200" y="165" text-anchor="middle" fill="#94a3b8" font-size="11">
                不计算梯度
            </text>

            <!-- LoRA matrices (small, highlighted) -->
            <g opacity="0">
                <animate attributeName="opacity" values="0;1" dur="0.5s" begin="0.5s" fill="freeze"/>

                <!-- Matrix B -->
                <rect x="320" y="10" width="70" height="280" rx="6" fill="rgba(34, 197, 94, 0.3)" stroke="#22c55e" stroke-width="2">
                    <animate attributeName="fill-opacity" values="0.3;0.6;0.3" dur="2s" repeatCount="indefinite"/>
                </rect>
                <text x="355" y="155" text-anchor="middle" fill="white" font-size="11" font-weight="600">
                    B
                </text>
                <text x="355" y="170" text-anchor="middle" fill="#d1fae5" font-size="9">
                    d×r
                </text>

                <!-- Matrix A -->
                <rect x="10" y="10" width="300" height="40" rx="6" fill="rgba(168, 85, 247, 0.3)" stroke="#a855f7" stroke-width="2">
                    <animate attributeName="fill-opacity" values="0.3;0.6;0.3" dur="2s" begin="0.5s" repeatCount="indefinite"/>
                </rect>
                <text x="160" y="35" text-anchor="middle" fill="white" font-size="11" font-weight="600">
                    A (r×k)
                </text>
            </g>

            <text x="200" y="210" text-anchor="middle" fill="white" font-size="13">
                只更新两个小矩阵
            </text>
            <text x="200" y="230" text-anchor="middle" fill="#d1fae5" font-size="11">
                ΔW = B×A
            </text>

            <!-- Stats -->
            <rect x="0" y="320" width="400" height="100" rx="8" fill="rgba(34, 197, 94, 0.15)" stroke="#22c55e" stroke-width="2"/>
            <text x="200" y="350" text-anchor="middle" fill="#22c55e" font-size="14" font-weight="600">
                需要更新的参数
            </text>
            <text x="200" y="375" text-anchor="middle" fill="#86efac" font-size="16" font-weight="700">
                0.1% ~ 1%
            </text>
            <text x="200" y="400" text-anchor="middle" fill="#94a3b8" font-size="11">
                仅 r(d+k) 个参数
            </text>
        </g>

        <!-- Bottom Insight -->
        <g transform="translate(100, 570)">
            <rect x="0" y="0" width="1000" height="60" rx="12" fill="rgba(59, 130, 246, 0.15)" stroke="#3b82f6" stroke-width="2"/>
            <text x="500" y="25" text-anchor="middle" fill="#3b82f6" font-size="14" font-weight="600">
                💡 核心洞察
            </text>
            <text x="500" y="48" text-anchor="middle" fill="#cbd5e1" font-size="12">
                大模型微调时，并非所有参数都需要同等程度的更新。LoRA发现权重更新具有低秩性质！
            </text>
        </g>
    </svg>
    <p class="svg-title">新增图3：权重矩阵更新可视化对比</p>
</div>
""",
    ]

def get_chapter1_thinking_stations():
    """Generate thinking stations for Chapter 1"""
    return [
        """
<div class="thinking-station">
    <h4>🤔 思考驿站 1：设计者视角</h4>
    <div class="thought-bubble">
        <p class="question">假设你是微软研究院的工程师，面对 GPT-3 的 175B 参数，需要为文本摘要任务进行微调。你有以下资源：</p>
        <ul style="color: var(--text-secondary); margin: 1rem 0;">
            <li>预算：10万美元</li>
            <li>可用GPU：8块 A100 80GB</li>
            <li>时间限制：2周内完成</li>
        </ul>
        <p class="question">你会如何设计微调方案？为什么？</p>

        <div class="hints">
            <span class="hint" onclick="toggleHint(this)">💡 提示 1</span>
            <div class="hint-content">考虑全量微调需要多少GPU。8块A100共640GB显存，而全量微调需要2800GB...</div>

            <span class="hint" onclick="toggleHint(this)">💡 提示 2</span>
            <div class="hint-content">思考哪些参数是真正需要更新的。所有175B参数都对文本摘要任务同等重要吗？</div>

            <span class="hint" onclick="toggleHint(this)">💡 提示 3</span>
            <div class="hint-content">参考模型压缩领域的知识：低秩分解、知识蒸馏、参数共享等方法。</div>
        </div>

        <div class="reveal-answer">点击查看分析</div>
        <div class="answer-content">
            <h4 style="color: #fbbf24; margin-bottom: 1rem;">💡 深度分析</h4>
            <p><strong>困境分析：</strong></p>
            <ul style="margin: 0.5rem 0; padding-left: 1.5rem;">
                <li>8块A100无法支持全量微调（需要35块）</li>
                <li>即使有足够GPU，成本也会超出预算</li>
                <li>全量微调训练时间长，可能超过2周</li>
            </ul>

            <p style="margin-top: 1rem;"><strong>可行方案：</strong></p>
            <ol style="margin: 0.5rem 0; padding-left: 1.5rem; color: #86efac;">
                <li><strong>参数高效微调：</strong>只更新模型的一小部分参数</li>
                <li><strong>适配器方法：</strong>在模型中插入小型可训练模块</li>
                <li><strong>提示学习：</strong>通过优化提示词而非参数</li>
                <li><strong>LoRA：</strong>利用低秩分解，只训练小矩阵 ✅ 最优选择</li>
            </ol>

            <p style="margin-top: 1rem;"><strong>LoRA为什么是最优解：</strong></p>
            <ul style="margin: 0.5rem 0; padding-left: 1.5rem; color: #fde68a;">
                <li>显存需求下降75%，8块A100足够</li>
                <li>训练速度提升3倍，1周内可完成</li>
                <li>性能与全量微调相当（论文验证）</li>
                <li>成本降低到3万美元左右</li>
            </ul>
        </div>
    </div>
</div>
""",

        """
<div class="thinking-station">
    <h4>🤔 思考驿站 2：参数更新的本质</h4>
    <div class="thought-bubble">
        <p class="question">为什么大模型微调时，权重更新矩阵 ΔW 会具有"低秩"性质？这背后的直觉是什么？</p>

        <div class="hints">
            <span class="hint" onclick="toggleHint(this)">💡 提示 1</span>
            <div class="hint-content">想象你已经学会了英语（预训练），现在要学习写诗（微调）。你需要完全重学英语吗？</div>

            <span class="hint" onclick="toggleHint(this)">💡 提示 2</span>
            <div class="hint-content">从线性代数角度：如果ΔW是低秩的，说明权重更新主要沿着少数几个方向进行。</div>

            <span class="hint" onclick="toggleHint(this)">💡 提示 3</span>
            <div class="hint-content">考虑预训练模型已经学到了丰富的语言表示。微调只是"轻微调整"这些表示。</div>
        </div>

        <div class="reveal-answer">点击查看深度解析</div>
        <div class="answer-content">
            <h4 style="color: #a855f7; margin-bottom: 1rem;">🎯 低秩直觉的三个层次</h4>

            <div style="background: rgba(59, 130, 246, 0.1); padding: 1rem; border-radius: 0.5rem; margin: 1rem 0;">
                <p style="color: #3b82f6; font-weight: 600;">层次 1：任务相关性</p>
                <p style="font-size: 0.95rem; color: var(--text-secondary);">
                    预训练模型（如GPT-3）已经学会了通用的语言理解能力。微调到特定任务（如摘要）时，
                    <strong>只需要调整与该任务相关的知识</strong>，而不是重新学习所有语言知识。
                    这种"局部调整"自然导致权重更新是低秩的。
                </p>
            </div>

            <div style="background: rgba(168, 85, 247, 0.1); padding: 1rem; border-radius: 0.5rem; margin: 1rem 0;">
                <p style="color: #a855f7; font-weight: 600;">层次 2：内在维度（Intrinsic Dimension）</p>
                <p style="font-size: 0.95rem; color: var(--text-secondary);">
                    研究发现，即使模型有175B参数，其"有效参数空间"的维度远小于175B。
                    这意味着模型的行为可以由一个<strong>低维流形</strong>描述。
                    微调实际上是在这个低维流形上移动，因此权重更新自然是低秩的。
                </p>
            </div>

            <div style="background: rgba(34, 197, 94, 0.1); padding: 1rem; border-radius: 0.5rem; margin: 1rem 0;">
                <p style="color: #22c55e; font-weight: 600;">层次 3：信息瓶颈理论</p>
                <p style="font-size: 0.95rem; color: var(--text-secondary);">
                    从信息论角度，下游任务只需要预训练表示中的<strong>部分信息</strong>。
                    权重更新 ΔW 的作用是"提取"和"放大"这部分信息，
                    这个过程可以用少数几个主成分表示，因此是低秩的。
                </p>
            </div>

            <div style="background: rgba(251, 191, 36, 0.1); padding: 1rem; border-radius: 0.5rem; margin: 1rem 0; border-left: 3px solid #fbbf24;">
                <p style="color: #fbbf24; font-weight: 600;">🔬 实验证据</p>
                <p style="font-size: 0.9rem; color: var(--text-secondary);">
                    LoRA论文通过实验验证：对于GPT-3，rank r=1或r=2时就能达到不错的性能，
                    r=4或r=8时性能接近全量微调。这强有力地支持了"权重更新是低秩"的假设。
                </p>
            </div>
        </div>
    </div>
</div>
""",

        """
<div class="thinking-station">
    <h4>🤔 思考驿站 3：成本权衡</h4>
    <div class="thought-bubble">
        <p class="question">假设你是一家AI创业公司的CTO，需要基于GPT-3为10个不同的客户场景进行微调部署。请分析全量微调和LoRA两种方案的总成本。</p>

        <div style="background: rgba(26, 31, 53, 0.6); padding: 1rem; border-radius: 0.5rem; margin: 1rem 0;">
            <p style="font-weight: 600; margin-bottom: 0.5rem;">场景参数：</p>
            <ul style="font-size: 0.95rem; color: var(--text-secondary);">
                <li>模型：GPT-3 175B</li>
                <li>场景数量：10个（客服、摘要、翻译、代码生成等）</li>
                <li>A100 80GB租用成本：$3/小时</li>
                <li>训练时间：每个场景100小时</li>
                <li>需要同时部署所有场景</li>
            </ul>
        </div>

        <div class="hints">
            <span class="hint" onclick="toggleHint(this)">💡 提示 1</span>
            <div class="hint-content">计算训练成本：GPU数量 × 训练时间 × 场景数 × 单价</div>

            <span class="hint" onclick="toggleHint(this)">💡 提示 2</span>
            <div class="hint-content">计算存储成本：每个场景需要存储一个完整模型副本吗？</div>

            <span class="hint" onclick="toggleHint(this)">💡 提示 3</span>
            <div class="hint-content">考虑推理部署：10个场景同时服务时，需要多少GPU显存？</div>
        </div>

        <div class="reveal-answer">点击查看详细计算</div>
        <div class="answer-content">
            <h4 style="color: #22c55e; margin-bottom: 1rem;">💰 成本对比分析</h4>

            <table class="comparison-table">
                <thead>
                    <tr>
                        <th>成本项</th>
                        <th>全量微调</th>
                        <th>LoRA</th>
                        <th>节省</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td><strong>训练GPU数量</strong></td>
                        <td class="highlight-number">35块 A100</td>
                        <td class="highlight-number">9块 A100</td>
                        <td style="color: #22c55e;">↓ 74%</td>
                    </tr>
                    <tr>
                        <td><strong>单场景训练成本</strong></td>
                        <td>35 × 100h × $3 = <span class="highlight-number">$10,500</span></td>
                        <td>9 × 100h × $3 = <span class="highlight-number">$2,700</span></td>
                        <td style="color: #22c55e;">↓ $7,800</td>
                    </tr>
                    <tr>
                        <td><strong>10场景训练总成本</strong></td>
                        <td class="highlight-number">$105,000</td>
                        <td class="highlight-number">$27,000</td>
                        <td style="color: #22c55e; font-weight: 700;">↓ $78,000</td>
                    </tr>
                    <tr>
                        <td><strong>模型存储（每场景）</strong></td>
                        <td>700GB (完整模型)</td>
                        <td>~2MB (仅LoRA权重)</td>
                        <td style="color: #22c55e;">↓ 99.9%</td>
                    </tr>
                    <tr>
                        <td><strong>10场景存储总计</strong></td>
                        <td class="highlight-number">7TB</td>
                        <td>700GB (基础) + 20MB (10个LoRA)</td>
                        <td style="color: #22c55e;">↓ 90%</td>
                    </tr>
                    <tr>
                        <td><strong>推理GPU需求</strong></td>
                        <td>10 × 9 = <span class="highlight-number">90块</span></td>
                        <td>9块 (共享基础模型)</td>
                        <td style="color: #22c55e; font-weight: 700;">↓ 90%</td>
                    </tr>
                    <tr style="background: rgba(251, 191, 36, 0.1); font-weight: 700;">
                        <td>总成本估算（首年）</td>
                        <td style="color: #ef4444;">~$500,000</td>
                        <td style="color: #22c55e;">~$100,000</td>
                        <td style="color: #22c55e; font-size: 1.2rem;">节省 $400,000</td>
                    </tr>
                </tbody>
            </table>

            <div style="background: rgba(34, 197, 94, 0.1); padding: 1rem; border-radius: 0.5rem; margin-top: 1.5rem; border-left: 3px solid #22c55e;">
                <p style="color: #22c55e; font-weight: 600; margin-bottom: 0.5rem;">🎯 关键优势</p>
                <ul style="font-size: 0.95rem; color: var(--text-secondary);">
                    <li><strong>训练成本降低74%：</strong>从$105K降至$27K</li>
                    <li><strong>存储成本降低90%：</strong>共享基础模型，只存储小LoRA权重</li>
                    <li><strong>推理成本降低90%：</strong>多任务共享GPU，动态切换LoRA</li>
                    <li><strong>迭代速度提升：</strong>新场景训练只需1-2天而非1-2周</li>
                </ul>
            </div>

            <div style="background: rgba(59, 130, 246, 0.1); padding: 1rem; border-radius: 0.5rem; margin-top: 1rem;">
                <p style="color: #3b82f6; font-weight: 600;">💡 商业化关键</p>
                <p style="font-size: 0.9rem; color: var(--text-secondary);">
                    LoRA使得大模型商业化成为可能。没有LoRA，为每个客户微调和部署175B模型的成本
                    将使大多数应用场景在经济上不可行。
                </p>
            </div>
        </div>
    </div>
</div>
"""
    ]

def get_chapter1_calculator():
    """Generate interactive calculators for Chapter 1"""
    return """
<div class="interactive-calculator">
    <h3 style="color: var(--primary); margin-bottom: 1.5rem; font-size: 1.5rem;">
        🧮 LoRA 参数计算器
    </h3>
    <p style="color: var(--text-secondary); margin-bottom: 1.5rem;">
        输入模型参数，实时计算LoRA相比全量微调的参数减少量和显存节省
    </p>

    <div class="calculator-input">
        <div class="input-group">
            <label for="model-dim">模型维度 (d):</label>
            <input type="number" id="model-dim" value="4096" min="128" max="16384" step="128">
        </div>

        <div class="input-group">
            <label for="input-dim">输入维度 (k):</label>
            <input type="number" id="input-dim" value="4096" min="128" max="16384" step="128">
        </div>

        <div class="input-group">
            <label for="rank">LoRA 秩 (r):</label>
            <input type="number" id="rank" value="8" min="1" max="256" step="1">
        </div>

        <button class="calculate-btn" onclick="calculateLoRAParams()">
            🚀 计算参数
        </button>
    </div>

    <div class="calculator-result" id="calc-result">
        <!-- Results will be inserted here by JavaScript -->
    </div>
</div>

<div class="interactive-calculator" style="margin-top: 3rem;">
    <h3 style="color: var(--success); margin-bottom: 1.5rem; font-size: 1.5rem;">
        💰 训练成本计算器
    </h3>
    <p style="color: var(--text-secondary); margin-bottom: 1.5rem;">
        估算全量微调 vs LoRA 的训练成本对比
    </p>

    <div class="calculator-input">
        <div class="input-group">
            <label for="param-billions">模型参数量 (B):</label>
            <input type="number" id="param-billions" value="175" min="1" max="1000" step="1">
        </div>

        <div class="input-group">
            <label for="gpu-type">GPU 类型:</label>
            <select id="gpu-type" style="flex: 1; background: rgba(10, 10, 10, 0.6); border: 1px solid rgba(102, 126, 234, 0.3); color: var(--text-primary); padding: 0.75rem; border-radius: 0.5rem; font-size: 1rem;">
                <option value="a100">A100 80GB ($3/hour)</option>
                <option value="v100">V100 32GB ($2.5/hour)</option>
                <option value="a6000">A6000 48GB ($2/hour)</option>
            </select>
        </div>

        <div class="input-group">
            <label for="training-hours">训练时长 (hours):</label>
            <input type="number" id="training-hours" value="100" min="1" max="1000" step="10">
        </div>

        <button class="calculate-btn" onclick="calculateTrainingCost()">
            💸 计算成本
        </button>
    </div>

    <div class="calculator-result" id="cost-result">
        <!-- Results will be inserted here by JavaScript -->
    </div>
</div>
"""

print("Chapter optimization utilities loaded successfully!")
