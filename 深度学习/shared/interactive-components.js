/**
 * ========================================
 * 深度学习课程 - 交互式组件库
 * Interactive Components for Deep Learning Course
 * ========================================
 *
 * 包含：滑块控制器、参数调整器、对比演示器、动画播放器、热力图、雷达图
 * Version: 1.0.0
 * Last Updated: 2024-12-16
 */

// ========================================
// 1. 滑块控制器 (Slider Controller)
// ========================================

class SliderController {
    /**
     * 创建交互式滑块控制器
     * @param {Object} options - 配置选项
     * @param {string} options.containerId - 容器ID
     * @param {string} options.label - 标签文本
     * @param {number} options.min - 最小值
     * @param {number} options.max - 最大值
     * @param {number} options.value - 初始值
     * @param {number} options.step - 步进值
     * @param {Function} options.onChange - 值变化回调
     */
    constructor(options) {
        this.container = document.getElementById(options.containerId);
        this.label = options.label;
        this.min = options.min || 0;
        this.max = options.max || 100;
        this.value = options.value || (this.min + this.max) / 2;
        this.step = options.step || 1;
        this.onChange = options.onChange || (() => {});

        this.render();
        this.attachEvents();
    }

    render() {
        this.container.innerHTML = `
            <div class="slider-control">
                <label class="slider-label">
                    ${this.label}: <span class="slider-value">${this.value}</span>
                </label>
                <input
                    type="range"
                    class="slider-input"
                    min="${this.min}"
                    max="${this.max}"
                    value="${this.value}"
                    step="${this.step}"
                    aria-label="${this.label}"
                />
                <div class="slider-track">
                    <div class="slider-progress" style="width: ${this.getPercentage()}%"></div>
                </div>
            </div>
        `;
    }

    attachEvents() {
        const slider = this.container.querySelector('.slider-input');
        slider.addEventListener('input', (e) => {
            this.value = parseFloat(e.target.value);
            this.update();
            this.onChange(this.value);
        });
    }

    update() {
        const valueDisplay = this.container.querySelector('.slider-value');
        const progress = this.container.querySelector('.slider-progress');
        valueDisplay.textContent = this.value.toFixed(2);
        progress.style.width = `${this.getPercentage()}%`;
    }

    getPercentage() {
        return ((this.value - this.min) / (this.max - this.min)) * 100;
    }

    setValue(value) {
        this.value = value;
        const slider = this.container.querySelector('.slider-input');
        slider.value = value;
        this.update();
    }
}

// ========================================
// 2. 参数调整器 (Parameter Adjuster)
// ========================================

class ParameterAdjuster {
    /**
     * 创建多参数调整器面板
     * @param {Object} options - 配置选项
     * @param {string} options.containerId - 容器ID
     * @param {Array} options.parameters - 参数配置数组
     * @param {Function} options.onUpdate - 更新回调
     */
    constructor(options) {
        this.container = document.getElementById(options.containerId);
        this.parameters = options.parameters || [];
        this.onUpdate = options.onUpdate || (() => {});
        this.values = {};

        this.render();
        this.attachEvents();
    }

    render() {
        const parametersHtml = this.parameters.map((param, index) => {
            this.values[param.name] = param.value || param.min || 0;
            return `
                <div class="parameter-control" data-param="${param.name}">
                    <div class="parameter-header">
                        <span class="parameter-name">${param.label}</span>
                        <span class="parameter-value">${this.values[param.name]}</span>
                    </div>
                    <div class="parameter-slider-container">
                        <input
                            type="range"
                            class="parameter-slider"
                            min="${param.min}"
                            max="${param.max}"
                            value="${this.values[param.name]}"
                            step="${param.step || 0.01}"
                            data-param="${param.name}"
                            aria-label="${param.label}"
                        />
                    </div>
                    <div class="parameter-description">${param.description || ''}</div>
                </div>
            `;
        }).join('');

        this.container.innerHTML = `
            <div class="parameter-adjuster">
                <div class="parameter-header-main">
                    <h3>参数调整器</h3>
                    <button class="reset-btn" aria-label="重置所有参数">重置</button>
                </div>
                <div class="parameters-list">
                    ${parametersHtml}
                </div>
            </div>
        `;
    }

    attachEvents() {
        // 滑块事件
        this.container.querySelectorAll('.parameter-slider').forEach(slider => {
            slider.addEventListener('input', (e) => {
                const paramName = e.target.dataset.param;
                const value = parseFloat(e.target.value);
                this.values[paramName] = value;
                this.updateDisplay(paramName, value);
                this.onUpdate(this.values);
            });
        });

        // 重置按钮
        const resetBtn = this.container.querySelector('.reset-btn');
        resetBtn.addEventListener('click', () => this.reset());
    }

    updateDisplay(paramName, value) {
        const control = this.container.querySelector(`[data-param="${paramName}"]`);
        const valueDisplay = control.querySelector('.parameter-value');
        valueDisplay.textContent = value.toFixed(2);
    }

    reset() {
        this.parameters.forEach(param => {
            const defaultValue = param.value || param.min || 0;
            this.values[param.name] = defaultValue;
            const slider = this.container.querySelector(`input[data-param="${param.name}"]`);
            slider.value = defaultValue;
            this.updateDisplay(param.name, defaultValue);
        });
        this.onUpdate(this.values);
    }

    getValues() {
        return this.values;
    }
}

// ========================================
// 3. 对比演示器 (Comparison Demonstrator)
// ========================================

class ComparisonDemonstrator {
    /**
     * 创建左右对比演示器
     * @param {Object} options - 配置选项
     * @param {string} options.containerId - 容器ID
     * @param {Function} options.renderLeft - 左侧渲染函数
     * @param {Function} options.renderRight - 右侧渲染函数
     * @param {string} options.leftTitle - 左侧标题
     * @param {string} options.rightTitle - 右侧标题
     */
    constructor(options) {
        this.container = document.getElementById(options.containerId);
        this.renderLeft = options.renderLeft;
        this.renderRight = options.renderRight;
        this.leftTitle = options.leftTitle || '方案A';
        this.rightTitle = options.rightTitle || '方案B';

        this.render();
    }

    render() {
        this.container.innerHTML = `
            <div class="comparison-container">
                <div class="comparison-side left">
                    <div class="comparison-header">
                        <h3>${this.leftTitle}</h3>
                    </div>
                    <div class="comparison-content" id="comparison-left"></div>
                </div>
                <div class="comparison-divider">
                    <div class="vs-badge">VS</div>
                </div>
                <div class="comparison-side right">
                    <div class="comparison-header">
                        <h3>${this.rightTitle}</h3>
                    </div>
                    <div class="comparison-content" id="comparison-right"></div>
                </div>
            </div>
        `;

        // 渲染左右两侧内容
        if (this.renderLeft) {
            this.renderLeft(document.getElementById('comparison-left'));
        }
        if (this.renderRight) {
            this.renderRight(document.getElementById('comparison-right'));
        }
    }

    update() {
        if (this.renderLeft) {
            this.renderLeft(document.getElementById('comparison-left'));
        }
        if (this.renderRight) {
            this.renderRight(document.getElementById('comparison-right'));
        }
    }
}

// ========================================
// 4. 动画播放器 (Animation Player)
// ========================================

class AnimationPlayer {
    /**
     * 创建动画播放控制器
     * @param {Object} options - 配置选项
     * @param {string} options.containerId - 容器ID
     * @param {Array} options.frames - 动画帧数组
     * @param {number} options.fps - 帧率
     * @param {boolean} options.loop - 是否循环
     */
    constructor(options) {
        this.container = document.getElementById(options.containerId);
        this.frames = options.frames || [];
        this.fps = options.fps || 30;
        this.loop = options.loop !== false;
        this.currentFrame = 0;
        this.isPlaying = false;
        this.animationId = null;

        this.render();
        this.attachEvents();
    }

    render() {
        this.container.innerHTML = `
            <div class="animation-player">
                <div class="animation-canvas" id="animation-canvas"></div>
                <div class="animation-controls">
                    <button class="play-btn" aria-label="播放">
                        <svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor">
                            <path d="M8 5v14l11-7z"/>
                        </svg>
                    </button>
                    <button class="pause-btn hidden" aria-label="暂停">
                        <svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor">
                            <path d="M6 4h4v16H6V4zm8 0h4v16h-4V4z"/>
                        </svg>
                    </button>
                    <button class="reset-btn" aria-label="重置">
                        <svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor">
                            <path d="M12 5V1L7 6l5 5V7c3.31 0 6 2.69 6 6s-2.69 6-6 6-6-2.69-6-6H4c0 4.42 3.58 8 8 8s8-3.58 8-8-3.58-8-8-8z"/>
                        </svg>
                    </button>
                    <div class="frame-counter">
                        <span class="current-frame">0</span> / <span class="total-frames">${this.frames.length}</span>
                    </div>
                </div>
                <input
                    type="range"
                    class="frame-slider"
                    min="0"
                    max="${this.frames.length - 1}"
                    value="0"
                    aria-label="动画进度"
                />
            </div>
        `;

        this.renderFrame(0);
    }

    attachEvents() {
        const playBtn = this.container.querySelector('.play-btn');
        const pauseBtn = this.container.querySelector('.pause-btn');
        const resetBtn = this.container.querySelector('.reset-btn');
        const slider = this.container.querySelector('.frame-slider');

        playBtn.addEventListener('click', () => this.play());
        pauseBtn.addEventListener('click', () => this.pause());
        resetBtn.addEventListener('click', () => this.reset());
        slider.addEventListener('input', (e) => {
            this.currentFrame = parseInt(e.target.value);
            this.renderFrame(this.currentFrame);
        });
    }

    play() {
        if (this.isPlaying) return;
        this.isPlaying = true;
        this.container.querySelector('.play-btn').classList.add('hidden');
        this.container.querySelector('.pause-btn').classList.remove('hidden');

        const frameInterval = 1000 / this.fps;
        let lastTime = performance.now();

        const animate = (currentTime) => {
            if (!this.isPlaying) return;

            const deltaTime = currentTime - lastTime;
            if (deltaTime >= frameInterval) {
                this.currentFrame++;
                if (this.currentFrame >= this.frames.length) {
                    if (this.loop) {
                        this.currentFrame = 0;
                    } else {
                        this.pause();
                        return;
                    }
                }
                this.renderFrame(this.currentFrame);
                lastTime = currentTime;
            }

            this.animationId = requestAnimationFrame(animate);
        };

        this.animationId = requestAnimationFrame(animate);
    }

    pause() {
        this.isPlaying = false;
        this.container.querySelector('.play-btn').classList.remove('hidden');
        this.container.querySelector('.pause-btn').classList.add('hidden');
        if (this.animationId) {
            cancelAnimationFrame(this.animationId);
        }
    }

    reset() {
        this.pause();
        this.currentFrame = 0;
        this.renderFrame(0);
    }

    renderFrame(frameIndex) {
        const canvas = this.container.querySelector('#animation-canvas');
        const frame = this.frames[frameIndex];

        if (typeof frame === 'function') {
            frame(canvas);
        } else if (typeof frame === 'string') {
            canvas.innerHTML = frame;
        }

        // 更新UI
        this.container.querySelector('.current-frame').textContent = frameIndex;
        this.container.querySelector('.frame-slider').value = frameIndex;
    }
}

// ========================================
// 5. 热力图可视化 (Heatmap Visualizer)
// ========================================

class HeatmapVisualizer {
    /**
     * 创建热力图
     * @param {Object} options - 配置选项
     * @param {string} options.containerId - 容器ID
     * @param {Array} options.data - 二维数组数据
     * @param {Array} options.xLabels - X轴标签
     * @param {Array} options.yLabels - Y轴标签
     * @param {string} options.colorScheme - 颜色方案 ('blue', 'green', 'red', 'rainbow')
     */
    constructor(options) {
        this.container = document.getElementById(options.containerId);
        this.data = options.data || [];
        this.xLabels = options.xLabels || [];
        this.yLabels = options.yLabels || [];
        this.colorScheme = options.colorScheme || 'blue';

        this.render();
    }

    render() {
        const maxValue = Math.max(...this.data.flat());
        const minValue = Math.min(...this.data.flat());

        const cellWidth = 40;
        const cellHeight = 40;
        const width = this.xLabels.length * cellWidth + 60;
        const height = this.yLabels.length * cellHeight + 60;

        let svg = `
            <svg class="heatmap-svg" viewBox="0 0 ${width} ${height}" width="100%" height="100%">
                <defs>
                    <linearGradient id="heatmap-gradient-${this.colorScheme}" x1="0%" y1="0%" x2="100%" y2="0%">
                        ${this.getGradientStops()}
                    </linearGradient>
                </defs>
        `;

        // 绘制热力图单元格
        this.data.forEach((row, i) => {
            row.forEach((value, j) => {
                const color = this.getColor(value, minValue, maxValue);
                const x = 60 + j * cellWidth;
                const y = 10 + i * cellHeight;

                svg += `
                    <rect
                        x="${x}"
                        y="${y}"
                        width="${cellWidth}"
                        height="${cellHeight}"
                        fill="${color}"
                        stroke="rgba(255,255,255,0.1)"
                        class="heatmap-cell"
                        data-value="${value.toFixed(3)}"
                    >
                        <title>${this.yLabels[i]}, ${this.xLabels[j]}: ${value.toFixed(3)}</title>
                    </rect>
                    <text
                        x="${x + cellWidth/2}"
                        y="${y + cellHeight/2}"
                        text-anchor="middle"
                        dominant-baseline="middle"
                        fill="white"
                        font-size="10"
                        font-weight="bold"
                    >${value.toFixed(2)}</text>
                `;
            });
        });

        // X轴标签
        this.xLabels.forEach((label, i) => {
            const x = 60 + i * cellWidth + cellWidth / 2;
            svg += `
                <text
                    x="${x}"
                    y="${height - 30}"
                    text-anchor="middle"
                    fill="var(--text-secondary)"
                    font-size="12"
                >${label}</text>
            `;
        });

        // Y轴标签
        this.yLabels.forEach((label, i) => {
            const y = 10 + i * cellHeight + cellHeight / 2;
            svg += `
                <text
                    x="50"
                    y="${y}"
                    text-anchor="end"
                    dominant-baseline="middle"
                    fill="var(--text-secondary)"
                    font-size="12"
                >${label}</text>
            `;
        });

        svg += `</svg>`;
        this.container.innerHTML = svg;

        // 添加交互效果
        this.attachEvents();
    }

    getColor(value, min, max) {
        const normalized = (value - min) / (max - min);

        const schemes = {
            blue: (t) => `rgba(6, 182, 212, ${0.3 + t * 0.7})`,
            green: (t) => `rgba(34, 197, 94, ${0.3 + t * 0.7})`,
            red: (t) => `rgba(239, 68, 68, ${0.3 + t * 0.7})`,
            rainbow: (t) => {
                const hue = (1 - t) * 240;
                return `hsla(${hue}, 70%, 50%, 0.8)`;
            }
        };

        return schemes[this.colorScheme](normalized);
    }

    getGradientStops() {
        const schemes = {
            blue: `
                <stop offset="0%" style="stop-color:#0891b2;stop-opacity:0.3" />
                <stop offset="100%" style="stop-color:#06b6d4;stop-opacity:1" />
            `,
            green: `
                <stop offset="0%" style="stop-color:#16a34a;stop-opacity:0.3" />
                <stop offset="100%" style="stop-color:#22c55e;stop-opacity:1" />
            `,
            red: `
                <stop offset="0%" style="stop-color:#dc2626;stop-opacity:0.3" />
                <stop offset="100%" style="stop-color:#ef4444;stop-opacity:1" />
            `,
            rainbow: `
                <stop offset="0%" style="stop-color:#ef4444;stop-opacity:1" />
                <stop offset="50%" style="stop-color:#fbbf24;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#22c55e;stop-opacity:1" />
            `
        };

        return schemes[this.colorScheme];
    }

    attachEvents() {
        const cells = this.container.querySelectorAll('.heatmap-cell');
        cells.forEach(cell => {
            cell.addEventListener('mouseenter', function() {
                this.style.stroke = 'rgba(255,255,255,0.5)';
                this.style.strokeWidth = '2';
            });
            cell.addEventListener('mouseleave', function() {
                this.style.stroke = 'rgba(255,255,255,0.1)';
                this.style.strokeWidth = '1';
            });
        });
    }

    updateData(newData) {
        this.data = newData;
        this.render();
    }
}

// ========================================
// 6. 雷达图生成器 (Radar Chart Generator)
// ========================================

class RadarChart {
    /**
     * 创建雷达图
     * @param {Object} options - 配置选项
     * @param {string} options.containerId - 容器ID
     * @param {Array} options.data - 数据数组
     * @param {Array} options.labels - 标签数组
     * @param {number} options.maxValue - 最大值
     */
    constructor(options) {
        this.container = document.getElementById(options.containerId);
        this.data = options.data || [];
        this.labels = options.labels || [];
        this.maxValue = options.maxValue || 100;

        this.render();
    }

    render() {
        const size = 400;
        const center = size / 2;
        const radius = size / 2 - 60;
        const angleStep = (2 * Math.PI) / this.labels.length;

        let svg = `
            <svg class="radar-chart" viewBox="0 0 ${size} ${size}" width="100%" height="100%">
                <defs>
                    <radialGradient id="radar-gradient">
                        <stop offset="0%" style="stop-color:#8b5cf6;stop-opacity:0.5" />
                        <stop offset="100%" style="stop-color:#06b6d4;stop-opacity:0.1" />
                    </radialGradient>
                </defs>
        `;

        // 绘制背景网格
        for (let i = 1; i <= 5; i++) {
            const r = (radius * i) / 5;
            const points = [];
            for (let j = 0; j < this.labels.length; j++) {
                const angle = angleStep * j - Math.PI / 2;
                const x = center + r * Math.cos(angle);
                const y = center + r * Math.sin(angle);
                points.push(`${x},${y}`);
            }
            svg += `
                <polygon
                    points="${points.join(' ')}"
                    fill="none"
                    stroke="rgba(139, 92, 246, ${0.1 + i * 0.1})"
                    stroke-width="1"
                />
            `;
        }

        // 绘制轴线
        for (let i = 0; i < this.labels.length; i++) {
            const angle = angleStep * i - Math.PI / 2;
            const x = center + radius * Math.cos(angle);
            const y = center + radius * Math.sin(angle);

            svg += `
                <line
                    x1="${center}"
                    y1="${center}"
                    x2="${x}"
                    y2="${y}"
                    stroke="rgba(255,255,255,0.2)"
                    stroke-width="1"
                />
            `;

            // 标签
            const labelX = center + (radius + 30) * Math.cos(angle);
            const labelY = center + (radius + 30) * Math.sin(angle);
            svg += `
                <text
                    x="${labelX}"
                    y="${labelY}"
                    text-anchor="middle"
                    dominant-baseline="middle"
                    fill="var(--text-secondary)"
                    font-size="14"
                    font-weight="bold"
                >${this.labels[i]}</text>
            `;
        }

        // 绘制数据多边形
        const dataPoints = [];
        this.data.forEach((value, i) => {
            const angle = angleStep * i - Math.PI / 2;
            const r = (value / this.maxValue) * radius;
            const x = center + r * Math.cos(angle);
            const y = center + r * Math.sin(angle);
            dataPoints.push(`${x},${y}`);
        });

        svg += `
            <polygon
                points="${dataPoints.join(' ')}"
                fill="url(#radar-gradient)"
                stroke="#8b5cf6"
                stroke-width="3"
                class="radar-data"
            />
        `;

        // 绘制数据点
        this.data.forEach((value, i) => {
            const angle = angleStep * i - Math.PI / 2;
            const r = (value / this.maxValue) * radius;
            const x = center + r * Math.cos(angle);
            const y = center + r * Math.sin(angle);

            svg += `
                <circle
                    cx="${x}"
                    cy="${y}"
                    r="5"
                    fill="#8b5cf6"
                    stroke="white"
                    stroke-width="2"
                    class="radar-point"
                >
                    <title>${this.labels[i]}: ${value}</title>
                </circle>
            `;
        });

        svg += `</svg>`;
        this.container.innerHTML = svg;
    }

    updateData(newData) {
        this.data = newData;
        this.render();
    }
}

// ========================================
// 导出所有组件
// ========================================

if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        SliderController,
        ParameterAdjuster,
        ComparisonDemonstrator,
        AnimationPlayer,
        HeatmapVisualizer,
        RadarChart
    };
}
