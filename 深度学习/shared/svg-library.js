/**
 * ========================================
 * 深度学习课程 - SVG图形库
 * SVG Library for Deep Learning Course
 * ========================================
 *
 * 包含：图标库、动画函数、图表生成器、神经网络可视化
 * Version: 1.0.0
 * Last Updated: 2024-12-16
 */

// ========================================
// 1. SVG图标库 (Icon Library)
// ========================================

const SVGIcons = {
    /**
     * 神经元图标
     */
    neuron: (size = 24, color = '#8b5cf6') => `
        <svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <circle cx="12" cy="12" r="4" fill="${color}" opacity="0.3"/>
            <circle cx="12" cy="12" r="6" stroke="${color}" stroke-width="2" fill="none"/>
            <circle cx="12" cy="12" r="2" fill="${color}"/>
            <line x1="12" y1="2" x2="12" y2="6" stroke="${color}" stroke-width="2"/>
            <line x1="12" y1="18" x2="12" y2="22" stroke="${color}" stroke-width="2"/>
            <line x1="2" y1="12" x2="6" y2="12" stroke="${color}" stroke-width="2"/>
            <line x1="18" y1="12" x2="22" y2="12" stroke="${color}" stroke-width="2"/>
        </svg>
    `,

    /**
     * 网络层图标
     */
    layer: (size = 24, color = '#06b6d4') => `
        <svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <rect x="3" y="4" width="18" height="3" fill="${color}" opacity="0.8" rx="1"/>
            <rect x="3" y="10" width="18" height="3" fill="${color}" opacity="0.6" rx="1"/>
            <rect x="3" y="16" width="18" height="3" fill="${color}" opacity="0.4" rx="1"/>
        </svg>
    `,

    /**
     * 梯度图标
     */
    gradient: (size = 24) => `
        <svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <defs>
                <linearGradient id="grad-icon" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" style="stop-color:#ef4444;stop-opacity:1" />
                    <stop offset="50%" style="stop-color:#f59e0b;stop-opacity:1" />
                    <stop offset="100%" style="stop-color:#22c55e;stop-opacity:1" />
                </linearGradient>
            </defs>
            <path d="M4 20 L12 4 L20 20 Z" fill="url(#grad-icon)"/>
        </svg>
    `,

    /**
     * 损失函数图标
     */
    loss: (size = 24, color = '#ef4444') => `
        <svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M3 20 Q 8 16, 12 10 T 21 4" stroke="${color}" stroke-width="2" fill="none"/>
            <circle cx="12" cy="10" r="2" fill="${color}"/>
        </svg>
    `,

    /**
     * 激活函数图标
     */
    activation: (size = 24, color = '#22c55e') => `
        <svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M3 18 L10 18 L14 6 L21 6" stroke="${color}" stroke-width="2" fill="none"/>
            <circle cx="14" cy="6" r="2" fill="${color}"/>
        </svg>
    `,

    /**
     * 数据集图标
     */
    dataset: (size = 24, color = '#3b82f6') => `
        <svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <rect x="3" y="3" width="7" height="7" fill="${color}" opacity="0.8" rx="1"/>
            <rect x="13" y="3" width="7" height="7" fill="${color}" opacity="0.6" rx="1"/>
            <rect x="3" y="13" width="7" height="7" fill="${color}" opacity="0.6" rx="1"/>
            <rect x="13" y="13" width="7" height="7" fill="${color}" opacity="0.4" rx="1"/>
        </svg>
    `,

    /**
     * 模型图标
     */
    model: (size = 24, color = '#8b5cf6') => `
        <svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <polygon points="12,3 21,8 21,16 12,21 3,16 3,8" stroke="${color}" stroke-width="2" fill="${color}" opacity="0.2"/>
            <circle cx="12" cy="12" r="3" fill="${color}"/>
        </svg>
    `,

    /**
     * 训练图标
     */
    training: (size = 24, color = '#f59e0b') => `
        <svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <circle cx="12" cy="12" r="8" stroke="${color}" stroke-width="2" fill="none" stroke-dasharray="3 3"/>
            <path d="M12 4 L12 12 L16 16" stroke="${color}" stroke-width="2"/>
        </svg>
    `
};

// ========================================
// 2. SVG动画函数 (Animation Functions)
// ========================================

const SVGAnimations = {
    /**
     * 流动动画（用于连接线）
     */
    flow(pathElement, duration = 2000) {
        const length = pathElement.getTotalLength();
        pathElement.style.strokeDasharray = length;
        pathElement.style.strokeDashoffset = length;
        pathElement.style.animation = `flow ${duration}ms ease-in-out infinite`;

        const style = document.createElement('style');
        style.textContent = `
            @keyframes flow {
                to { stroke-dashoffset: 0; }
            }
        `;
        document.head.appendChild(style);
    },

    /**
     * 脉冲动画（用于节点）
     */
    pulse(element, duration = 2000) {
        element.style.animation = `pulse ${duration}ms ease-in-out infinite`;

        const style = document.createElement('style');
        style.textContent = `
            @keyframes pulse {
                0%, 100% { opacity: 0.6; }
                50% { opacity: 1; }
            }
        `;
        document.head.appendChild(style);
    },

    /**
     * 波纹扩散动画
     */
    ripple(element, duration = 1500) {
        element.style.animation = `ripple ${duration}ms ease-out infinite`;

        const style = document.createElement('style');
        style.textContent = `
            @keyframes ripple {
                0% {
                    r: 0;
                    opacity: 1;
                }
                100% {
                    r: 20;
                    opacity: 0;
                }
            }
        `;
        document.head.appendChild(style);
    },

    /**
     * 旋转动画
     */
    rotate(element, duration = 2000, direction = 'clockwise') {
        const rotation = direction === 'clockwise' ? '360deg' : '-360deg';
        element.style.animation = `rotate ${duration}ms linear infinite`;

        const style = document.createElement('style');
        style.textContent = `
            @keyframes rotate {
                from { transform: rotate(0deg); }
                to { transform: rotate(${rotation}); }
            }
        `;
        document.head.appendChild(style);
    },

    /**
     * 渐变颜色动画
     */
    colorShift(element, colors = ['#8b5cf6', '#06b6d4', '#22c55e'], duration = 3000) {
        let currentIndex = 0;
        setInterval(() => {
            currentIndex = (currentIndex + 1) % colors.length;
            element.style.transition = `fill ${duration / colors.length}ms ease`;
            element.style.fill = colors[currentIndex];
        }, duration / colors.length);
    }
};

// ========================================
// 3. 神经网络可视化生成器
// ========================================

class NeuralNetworkVisualizer {
    /**
     * 创建神经网络可视化
     * @param {Object} options - 配置选项
     * @param {string} options.containerId - 容器ID
     * @param {Array} options.layers - 层配置 [4, 6, 4, 2]
     * @param {number} options.width - 宽度
     * @param {number} options.height - 高度
     * @param {boolean} options.animated - 是否动画
     */
    constructor(options) {
        this.container = document.getElementById(options.containerId);
        this.layers = options.layers || [4, 6, 4, 2];
        this.width = options.width || 800;
        this.height = options.height || 400;
        this.animated = options.animated !== false;

        this.render();
    }

    render() {
        const layerSpacing = this.width / (this.layers.length + 1);
        const maxNodes = Math.max(...this.layers);
        const nodeRadius = Math.min(20, this.height / (maxNodes * 3));

        let svg = `
            <svg class="neural-network-svg" viewBox="0 0 ${this.width} ${this.height}" width="100%" height="100%">
                <defs>
                    <linearGradient id="connection-gradient" x1="0%" y1="0%" x2="100%" y2="0%">
                        <stop offset="0%" style="stop-color:#8b5cf6;stop-opacity:0.3" />
                        <stop offset="100%" style="stop-color:#06b6d4;stop-opacity:0.3" />
                    </linearGradient>
                    <filter id="glow">
                        <feGaussianBlur stdDeviation="2" result="coloredBlur"/>
                        <feMerge>
                            <feMergeNode in="coloredBlur"/>
                            <feMergeNode in="SourceGraphic"/>
                        </feMerge>
                    </filter>
                </defs>
        `;

        // 计算节点位置
        const nodePositions = [];
        this.layers.forEach((nodeCount, layerIndex) => {
            const x = layerSpacing * (layerIndex + 1);
            const layerHeight = (nodeCount - 1) * (this.height / (nodeCount + 1));
            const startY = (this.height - layerHeight) / 2;

            const layerNodes = [];
            for (let i = 0; i < nodeCount; i++) {
                const y = startY + i * (this.height / (nodeCount + 1));
                layerNodes.push({ x, y });
            }
            nodePositions.push(layerNodes);
        });

        // 绘制连接线
        for (let i = 0; i < nodePositions.length - 1; i++) {
            const currentLayer = nodePositions[i];
            const nextLayer = nodePositions[i + 1];

            currentLayer.forEach((node1) => {
                nextLayer.forEach((node2) => {
                    const opacity = 0.1 + Math.random() * 0.2;
                    svg += `
                        <line
                            x1="${node1.x}"
                            y1="${node1.y}"
                            x2="${node2.x}"
                            y2="${node2.y}"
                            stroke="url(#connection-gradient)"
                            stroke-width="1"
                            opacity="${opacity}"
                            class="${this.animated ? 'animated-connection' : ''}"
                        />
                    `;
                });
            });
        }

        // 绘制节点
        nodePositions.forEach((layer, layerIndex) => {
            layer.forEach((node, nodeIndex) => {
                const color = this.getNodeColor(layerIndex);
                svg += `
                    <circle
                        cx="${node.x}"
                        cy="${node.y}"
                        r="${nodeRadius}"
                        fill="${color}"
                        filter="url(#glow)"
                        class="${this.animated ? 'animated-node' : ''} network-node"
                        data-layer="${layerIndex}"
                        data-node="${nodeIndex}"
                    >
                        <title>Layer ${layerIndex + 1}, Node ${nodeIndex + 1}</title>
                    </circle>
                `;
            });
        });

        // 添加层标签
        this.layers.forEach((nodeCount, layerIndex) => {
            const x = layerSpacing * (layerIndex + 1);
            const label = layerIndex === 0 ? 'Input' :
                         layerIndex === this.layers.length - 1 ? 'Output' :
                         `Hidden ${layerIndex}`;

            svg += `
                <text
                    x="${x}"
                    y="30"
                    text-anchor="middle"
                    fill="var(--text-secondary)"
                    font-size="14"
                    font-weight="bold"
                >${label}</text>
                <text
                    x="${x}"
                    y="50"
                    text-anchor="middle"
                    fill="var(--text-muted)"
                    font-size="12"
                >(${nodeCount})</text>
            `;
        });

        svg += `</svg>`;
        this.container.innerHTML = svg;

        if (this.animated) {
            this.addAnimations();
        }
    }

    getNodeColor(layerIndex) {
        const colors = ['#8b5cf6', '#06b6d4', '#22c55e', '#f59e0b'];
        return colors[layerIndex % colors.length];
    }

    addAnimations() {
        const nodes = this.container.querySelectorAll('.animated-node');
        nodes.forEach((node, index) => {
            setTimeout(() => {
                SVGAnimations.pulse(node, 2000 + Math.random() * 1000);
            }, index * 50);
        });
    }
}

// ========================================
// 4. 图表生成器 (Chart Generators)
// ========================================

class SVGChartGenerator {
    /**
     * 生成折线图
     * @param {Object} options - 配置选项
     */
    static lineChart(options) {
        const {
            containerId,
            data,
            width = 600,
            height = 300,
            xlabel = 'X',
            ylabel = 'Y',
            title = '',
            color = '#8b5cf6'
        } = options;

        const container = document.getElementById(containerId);
        const padding = 60;
        const chartWidth = width - 2 * padding;
        const chartHeight = height - 2 * padding;

        const maxX = Math.max(...data.map(d => d.x));
        const maxY = Math.max(...data.map(d => d.y));
        const minY = Math.min(...data.map(d => d.y));

        // 生成路径
        const points = data.map(d => {
            const x = padding + (d.x / maxX) * chartWidth;
            const y = height - padding - ((d.y - minY) / (maxY - minY)) * chartHeight;
            return `${x},${y}`;
        }).join(' L ');

        let svg = `
            <svg class="line-chart" viewBox="0 0 ${width} ${height}" width="100%" height="100%">
                <defs>
                    <linearGradient id="line-gradient" x1="0%" y1="0%" x2="100%" y2="0%">
                        <stop offset="0%" style="stop-color:${color};stop-opacity:1" />
                        <stop offset="100%" style="stop-color:${color};stop-opacity:0.5" />
                    </linearGradient>
                </defs>

                <!-- 标题 -->
                ${title ? `<text x="${width/2}" y="30" text-anchor="middle" fill="var(--text-primary)" font-size="18" font-weight="bold">${title}</text>` : ''}

                <!-- 坐标轴 -->
                <line x1="${padding}" y1="${height - padding}" x2="${width - padding}" y2="${height - padding}" stroke="var(--text-muted)" stroke-width="2"/>
                <line x1="${padding}" y1="${padding}" x2="${padding}" y2="${height - padding}" stroke="var(--text-muted)" stroke-width="2"/>

                <!-- Y轴标签 -->
                <text x="20" y="${height/2}" text-anchor="middle" fill="var(--text-secondary)" font-size="14" transform="rotate(-90, 20, ${height/2})">${ylabel}</text>

                <!-- X轴标签 -->
                <text x="${width/2}" y="${height - 10}" text-anchor="middle" fill="var(--text-secondary)" font-size="14">${xlabel}</text>

                <!-- 网格线 -->
                ${this.generateGridLines(padding, width, height, chartWidth, chartHeight)}

                <!-- 折线 -->
                <path d="M ${points}" stroke="url(#line-gradient)" stroke-width="3" fill="none" class="chart-line"/>

                <!-- 数据点 -->
                ${data.map(d => {
                    const x = padding + (d.x / maxX) * chartWidth;
                    const y = height - padding - ((d.y - minY) / (maxY - minY)) * chartHeight;
                    return `<circle cx="${x}" cy="${y}" r="4" fill="${color}" class="data-point"><title>x: ${d.x}, y: ${d.y.toFixed(2)}</title></circle>`;
                }).join('')}
            </svg>
        `;

        container.innerHTML = svg;
    }

    /**
     * 生成柱状图
     * @param {Object} options - 配置选项
     */
    static barChart(options) {
        const {
            containerId,
            data,
            width = 600,
            height = 300,
            xlabel = '',
            ylabel = '',
            title = ''
        } = options;

        const container = document.getElementById(containerId);
        const padding = 60;
        const chartWidth = width - 2 * padding;
        const chartHeight = height - 2 * padding;

        const maxValue = Math.max(...data.map(d => d.value));
        const barWidth = chartWidth / data.length * 0.8;
        const barSpacing = chartWidth / data.length;

        const colors = ['#8b5cf6', '#06b6d4', '#22c55e', '#f59e0b', '#ef4444'];

        let svg = `
            <svg class="bar-chart" viewBox="0 0 ${width} ${height}" width="100%" height="100%">
                <!-- 标题 -->
                ${title ? `<text x="${width/2}" y="30" text-anchor="middle" fill="var(--text-primary)" font-size="18" font-weight="bold">${title}</text>` : ''}

                <!-- 坐标轴 -->
                <line x1="${padding}" y1="${height - padding}" x2="${width - padding}" y2="${height - padding}" stroke="var(--text-muted)" stroke-width="2"/>
                <line x1="${padding}" y1="${padding}" x2="${padding}" y2="${height - padding}" stroke="var(--text-muted)" stroke-width="2"/>

                <!-- 柱状图 -->
                ${data.map((d, i) => {
                    const x = padding + i * barSpacing + (barSpacing - barWidth) / 2;
                    const barHeight = (d.value / maxValue) * chartHeight;
                    const y = height - padding - barHeight;
                    const color = colors[i % colors.length];

                    return `
                        <rect
                            x="${x}"
                            y="${y}"
                            width="${barWidth}"
                            height="${barHeight}"
                            fill="${color}"
                            opacity="0.8"
                            class="bar"
                        >
                            <title>${d.label}: ${d.value}</title>
                        </rect>
                        <text
                            x="${x + barWidth / 2}"
                            y="${height - padding + 20}"
                            text-anchor="middle"
                            fill="var(--text-secondary)"
                            font-size="12"
                        >${d.label}</text>
                        <text
                            x="${x + barWidth / 2}"
                            y="${y - 5}"
                            text-anchor="middle"
                            fill="var(--text-primary)"
                            font-size="12"
                            font-weight="bold"
                        >${d.value}</text>
                    `;
                }).join('')}
            </svg>
        `;

        container.innerHTML = svg;
    }

    static generateGridLines(padding, width, height, chartWidth, chartHeight) {
        let lines = '';
        for (let i = 0; i <= 5; i++) {
            const y = padding + (i / 5) * chartHeight;
            lines += `<line x1="${padding}" y1="${y}" x2="${width - padding}" y2="${y}" stroke="rgba(255,255,255,0.1)" stroke-width="1"/>`;
        }
        return lines;
    }
}

// ========================================
// 5. 流程图生成器
// ========================================

class FlowchartGenerator {
    /**
     * 创建流程图
     * @param {Object} options - 配置选项
     * @param {string} options.containerId - 容器ID
     * @param {Array} options.nodes - 节点数组
     * @param {Array} options.connections - 连接数组
     */
    constructor(options) {
        this.container = document.getElementById(options.containerId);
        this.nodes = options.nodes || [];
        this.connections = options.connections || [];
        this.width = options.width || 800;
        this.height = options.height || 600;

        this.render();
    }

    render() {
        let svg = `
            <svg class="flowchart-svg" viewBox="0 0 ${this.width} ${this.height}" width="100%" height="100%">
                <defs>
                    <marker id="arrowhead" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
                        <polygon points="0 0, 10 3, 0 6" fill="#8b5cf6" />
                    </marker>
                </defs>
        `;

        // 绘制连接线
        this.connections.forEach(conn => {
            const fromNode = this.nodes.find(n => n.id === conn.from);
            const toNode = this.nodes.find(n => n.id === conn.to);

            if (fromNode && toNode) {
                svg += `
                    <line
                        x1="${fromNode.x + 50}"
                        y1="${fromNode.y + 30}"
                        x2="${toNode.x - 10}"
                        y2="${toNode.y + 30}"
                        stroke="#8b5cf6"
                        stroke-width="2"
                        marker-end="url(#arrowhead)"
                    />
                `;
            }
        });

        // 绘制节点
        this.nodes.forEach(node => {
            const shape = node.shape || 'rect';
            svg += this.renderNode(node, shape);
        });

        svg += `</svg>`;
        this.container.innerHTML = svg;
    }

    renderNode(node, shape) {
        const x = node.x;
        const y = node.y;
        const width = node.width || 100;
        const height = node.height || 60;
        const color = node.color || '#8b5cf6';

        let nodeHTML = '';

        if (shape === 'rect') {
            nodeHTML = `
                <rect x="${x}" y="${y}" width="${width}" height="${height}" fill="${color}" opacity="0.8" rx="8"/>
                <text x="${x + width/2}" y="${y + height/2}" text-anchor="middle" dominant-baseline="middle" fill="white" font-size="14">${node.label}</text>
            `;
        } else if (shape === 'circle') {
            nodeHTML = `
                <circle cx="${x + width/2}" cy="${y + height/2}" r="${Math.min(width, height)/2}" fill="${color}" opacity="0.8"/>
                <text x="${x + width/2}" y="${y + height/2}" text-anchor="middle" dominant-baseline="middle" fill="white" font-size="14">${node.label}</text>
            `;
        } else if (shape === 'diamond') {
            nodeHTML = `
                <polygon points="${x + width/2},${y} ${x + width},${y + height/2} ${x + width/2},${y + height} ${x},${y + height/2}" fill="${color}" opacity="0.8"/>
                <text x="${x + width/2}" y="${y + height/2}" text-anchor="middle" dominant-baseline="middle" fill="white" font-size="12">${node.label}</text>
            `;
        }

        return nodeHTML;
    }
}

// ========================================
// 导出所有组件
// ========================================

if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        SVGIcons,
        SVGAnimations,
        NeuralNetworkVisualizer,
        SVGChartGenerator,
        FlowchartGenerator
    };
}
