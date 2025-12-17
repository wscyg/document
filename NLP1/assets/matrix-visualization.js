/**
 * Matrix Visualization System
 * For NLP Tutorial Project
 * Version: 2.0
 *
 * Features:
 * - Animated matrix operations (4-6 steps)
 * - Different cell states (normal, dropped, scaled, active)
 * - Step-by-step visualization
 * - Interactive cells
 */

class MatrixVisualization {
    constructor(containerId, options = {}) {
        this.container = document.getElementById(containerId);
        if (!this.container) {
            console.error(`Container #${containerId} not found`);
            return;
        }

        this.options = {
            size: options.size || 4, // 4x4 or 6x6
            autoPlay: options.autoPlay !== false,
            playSpeed: options.playSpeed || 2000, // ms
            ...options
        };

        this.currentStep = 0;
        this.steps = [];
    }

    /**
     * 添加步骤
     * @param {Object} step - {title, matrix, cellStates}
     * cellStates: 'normal', 'dropped', 'scaled', 'active'
     */
    addStep(step) {
        this.steps.push(step);
    }

    /**
     * 渲染可视化
     */
    render() {
        if (this.steps.length === 0) {
            console.warn('No steps to visualize');
            return;
        }

        this.container.innerHTML = `
            <div class="matrix-visualization">
                <div class="matrix-controls">
                    <button class="matrix-btn matrix-prev">← Previous</button>
                    <span class="matrix-step-indicator">
                        Step <span class="current-step">1</span> / ${this.steps.length}
                    </span>
                    <button class="matrix-btn matrix-next">Next →</button>
                    <button class="matrix-btn matrix-play">▶ Play</button>
                </div>
                <div class="matrix-display"></div>
            </div>
        `;

        this.setupControls();
        this.renderStep(0);

        if (this.options.autoPlay) {
            this.play();
        }
    }

    /**
     * 渲染特定步骤
     * @param {number} stepIndex
     */
    renderStep(stepIndex) {
        if (stepIndex < 0 || stepIndex >= this.steps.length) return;

        this.currentStep = stepIndex;
        const step = this.steps[stepIndex];
        const display = this.container.querySelector('.matrix-display');

        display.innerHTML = `
            <div class="matrix-step">
                <div class="matrix-step-title">${step.title}</div>
                <div class="matrix-grid grid-${this.options.size}x${this.options.size}">
                    ${this.renderMatrix(step.matrix, step.cellStates)}
                </div>
                ${step.description ? `<div class="matrix-description">${step.description}</div>` : ''}
            </div>
        `;

        // 更新步骤指示器
        const indicator = this.container.querySelector('.current-step');
        if (indicator) {
            indicator.textContent = stepIndex + 1;
        }

        // 添加动画
        this.animateCells();
    }

    /**
     * 渲染矩阵
     * @param {Array} matrix - 2D array
     * @param {Array} cellStates - 2D array of states
     * @returns {string} HTML
     */
    renderMatrix(matrix, cellStates) {
        return matrix.map((row, i) =>
            row.map((value, j) => {
                const state = cellStates ? cellStates[i][j] : 'normal';
                return `
                    <div class="matrix-cell ${state}"
                         data-row="${i}" data-col="${j}"
                         style="animation-delay: ${(i * row.length + j) * 0.05}s">
                        ${this.formatValue(value)}
                    </div>
                `;
            }).join('')
        ).join('');
    }

    /**
     * 格式化值
     * @param {*} value
     * @returns {string}
     */
    formatValue(value) {
        if (typeof value === 'number') {
            return value.toFixed(2);
        }
        return String(value);
    }

    /**
     * 动画化单元格
     */
    animateCells() {
        const cells = this.container.querySelectorAll('.matrix-cell');
        cells.forEach((cell, i) => {
            cell.style.opacity = '0';
            cell.style.transform = 'scale(0.8)';

            setTimeout(() => {
                cell.style.opacity = '1';
                cell.style.transform = 'scale(1)';
                cell.style.transition = 'all 0.3s ease';
            }, i * 50);
        });
    }

    /**
     * 设置控制按钮
     */
    setupControls() {
        const prevBtn = this.container.querySelector('.matrix-prev');
        const nextBtn = this.container.querySelector('.matrix-next');
        const playBtn = this.container.querySelector('.matrix-play');

        prevBtn.addEventListener('click', () => this.previous());
        nextBtn.addEventListener('click', () => this.next());
        playBtn.addEventListener('click', () => this.togglePlay());

        // 更新按钮状态
        this.updateButtonStates();
    }

    /**
     * 上一步
     */
    previous() {
        if (this.currentStep > 0) {
            this.renderStep(this.currentStep - 1);
            this.updateButtonStates();
        }
    }

    /**
     * 下一步
     */
    next() {
        if (this.currentStep < this.steps.length - 1) {
            this.renderStep(this.currentStep + 1);
            this.updateButtonStates();
        } else {
            // 循环回第一步
            this.renderStep(0);
        }
        this.updateButtonStates();
    }

    /**
     * 播放/暂停
     */
    togglePlay() {
        if (this.playing) {
            this.stop();
        } else {
            this.play();
        }
    }

    /**
     * 播放
     */
    play() {
        this.playing = true;
        const playBtn = this.container.querySelector('.matrix-play');
        if (playBtn) {
            playBtn.textContent = '⏸ Pause';
        }

        this.playInterval = setInterval(() => {
            this.next();
        }, this.options.playSpeed);
    }

    /**
     * 停止
     */
    stop() {
        this.playing = false;
        const playBtn = this.container.querySelector('.matrix-play');
        if (playBtn) {
            playBtn.textContent = '▶ Play';
        }

        if (this.playInterval) {
            clearInterval(this.playInterval);
            this.playInterval = null;
        }
    }

    /**
     * 更新按钮状态
     */
    updateButtonStates() {
        const prevBtn = this.container.querySelector('.matrix-prev');
        const nextBtn = this.container.querySelector('.matrix-next');

        if (prevBtn) {
            prevBtn.disabled = this.currentStep === 0;
        }
        if (nextBtn) {
            nextBtn.textContent = this.currentStep === this.steps.length - 1 ? 'Restart →' : 'Next →';
        }
    }
}

/**
 * 预设可视化：Dropout
 */
class DropoutVisualization extends MatrixVisualization {
    constructor(containerId, dropoutRate = 0.5) {
        super(containerId, { size: 4 });
        this.dropoutRate = dropoutRate;
        this.createDropoutSteps();
    }

    createDropoutSteps() {
        // 步骤1：原始矩阵
        const original = [
            [0.5, 0.8, 0.3, 0.9],
            [0.7, 0.4, 0.6, 0.2],
            [0.9, 0.5, 0.7, 0.8],
            [0.3, 0.6, 0.4, 0.5]
        ];
        this.addStep({
            title: 'Step 1: Original Activations',
            description: 'Neural network layer activations before dropout',
            matrix: original,
            cellStates: Array(4).fill(Array(4).fill('normal'))
        });

        // 步骤2：生成Dropout掩码
        const mask = original.map(row =>
            row.map(() => Math.random() > this.dropoutRate ? 1 : 0)
        );
        const maskStates = mask.map(row =>
            row.map(val => val === 0 ? 'dropped' : 'normal')
        );
        this.addStep({
            title: 'Step 2: Generate Dropout Mask',
            description: `Randomly drop ${this.dropoutRate * 100}% of neurons`,
            matrix: mask,
            cellStates: maskStates
        });

        // 步骤3：应用Dropout
        const dropped = original.map((row, i) =>
            row.map((val, j) => mask[i][j] * val)
        );
        this.addStep({
            title: 'Step 3: Apply Dropout',
            description: 'Multiply original activations by mask',
            matrix: dropped,
            cellStates: maskStates
        });

        // 步骤4：缩放
        const scale = 1 / (1 - this.dropoutRate);
        const scaled = dropped.map(row =>
            row.map(val => val * scale)
        );
        const scaledStates = mask.map(row =>
            row.map(val => val === 0 ? 'dropped' : 'scaled')
        );
        this.addStep({
            title: 'Step 4: Scale Up',
            description: `Scale by 1/(1-${this.dropoutRate}) = ${scale.toFixed(2)} to maintain expected value`,
            matrix: scaled,
            cellStates: scaledStates
        });
    }
}

/**
 * 预设可视化：Attention
 */
class AttentionVisualization extends MatrixVisualization {
    constructor(containerId) {
        super(containerId, { size: 4 });
        this.createAttentionSteps();
    }

    createAttentionSteps() {
        // 步骤1：Query和Key
        const query = [
            [0.5, 0.3, 0.8, 0.2],
            [0.7, 0.4, 0.6, 0.9],
            [0.3, 0.8, 0.5, 0.4],
            [0.9, 0.2, 0.7, 0.6]
        ];
        this.addStep({
            title: 'Step 1: Query Matrix (Q)',
            description: 'Query vectors for attention mechanism',
            matrix: query,
            cellStates: Array(4).fill(Array(4).fill('normal'))
        });

        // 步骤2：计算相似度得分
        const scores = [
            [0.85, 0.32, 0.67, 0.41],
            [0.43, 0.91, 0.28, 0.76],
            [0.59, 0.24, 0.88, 0.35],
            [0.22, 0.71, 0.46, 0.93]
        ];
        this.addStep({
            title: 'Step 2: Compute Attention Scores',
            description: 'Q·K^T / √d_k',
            matrix: scores,
            cellStates: Array(4).fill(Array(4).fill('active'))
        });

        // 步骤3：Softmax归一化
        const softmax = scores.map(row => {
            const expSum = row.reduce((sum, val) => sum + Math.exp(val), 0);
            return row.map(val => Math.exp(val) / expSum);
        });
        this.addStep({
            title: 'Step 3: Softmax Normalization',
            description: 'Convert scores to probability distribution',
            matrix: softmax,
            cellStates: Array(4).fill(Array(4).fill('scaled'))
        });

        // 步骤4：加权求和
        const output = softmax.map(row =>
            row.map((val, i) => val * query[i].reduce((a, b) => a + b, 0) / 4)
        );
        this.addStep({
            title: 'Step 4: Weighted Sum',
            description: 'Attention weights × Values',
            matrix: output,
            cellStates: Array(4).fill(Array(4).fill('normal'))
        });
    }
}

// 添加矩阵控制按钮样式
const matrixStyle = document.createElement('style');
matrixStyle.textContent = `
    .matrix-visualization {
        margin: 3rem 0;
    }

    .matrix-controls {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 1rem;
        margin-bottom: 2rem;
    }

    .matrix-btn {
        padding: 0.75rem 1.5rem;
        background: var(--primary);
        color: white;
        border: none;
        border-radius: 0.5rem;
        font-size: 0.95rem;
        font-weight: 500;
        cursor: pointer;
        transition: all 0.3s ease;
    }

    .matrix-btn:hover:not(:disabled) {
        background: var(--primary-dark);
        transform: translateY(-2px);
    }

    .matrix-btn:disabled {
        opacity: 0.5;
        cursor: not-allowed;
    }

    .matrix-step-indicator {
        font-size: 1rem;
        font-weight: 600;
        color: var(--text-secondary);
    }

    .matrix-step-indicator .current-step {
        color: var(--primary);
        font-size: 1.2rem;
    }

    .matrix-display {
        background: var(--bg-card);
        border-radius: 1rem;
        padding: 2rem;
        box-shadow: var(--shadow);
    }

    .matrix-description {
        margin-top: 1.5rem;
        padding: 1rem;
        background: rgba(99, 102, 241, 0.1);
        border-left: 3px solid var(--primary);
        border-radius: 0.5rem;
        color: var(--text-secondary);
        font-size: 0.95rem;
    }
`;
document.head.appendChild(matrixStyle);

// 导出
if (typeof window !== 'undefined') {
    window.MatrixVisualization = MatrixVisualization;
    window.DropoutVisualization = DropoutVisualization;
    window.AttentionVisualization = AttentionVisualization;
}
