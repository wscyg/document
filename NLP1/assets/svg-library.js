/**
 * SVG Library for NLP Tutorial
 * Version: 2.0
 *
 * Collection of animated SVG diagrams for visualizing NLP concepts
 */

class SVGLibrary {
    /**
     * 创建流程图 SVG
     * @param {Array} steps - 步骤数组 [{label: '', color: ''}]
     * @returns {string} SVG HTML
     */
    static createFlowChart(steps) {
        const width = 720;
        const height = steps.length * 100 + 40;
        const stepHeight = 60;
        const stepWidth = 200;

        let svgContent = `
            <svg viewBox="0 0 ${width} ${height}" xmlns="http://www.w3.org/2000/svg">
                <defs>
                    <marker id="arrowhead" markerWidth="10" markerHeight="7" refX="9" refY="3.5" orient="auto">
                        <polygon points="0 0, 10 3.5, 0 7" fill="#3b82f6"/>
                    </marker>
                    <linearGradient id="flowGradient" x1="0%" y1="0%" x2="100%" y2="0%">
                        <stop offset="0%" style="stop-color:#3b82f6;stop-opacity:1" />
                        <stop offset="100%" style="stop-color:#8b5cf6;stop-opacity:1" />
                    </linearGradient>
                </defs>`;

        steps.forEach((step, i) => {
            const y = i * 100 + 20;
            const color = step.color || '#3b82f6';

            // 步骤矩形
            svgContent += `
                <rect x="${(width - stepWidth) / 2}" y="${y}"
                      width="${stepWidth}" height="${stepHeight}"
                      rx="20" ry="20"
                      fill="url(#flowGradient)"
                      stroke="${color}" stroke-width="2"
                      opacity="0">
                    <animate attributeName="opacity" from="0" to="1"
                             begin="${i * 0.3}s" dur="0.5s" fill="freeze"/>
                </rect>

                <text x="${width / 2}" y="${y + stepHeight / 2}"
                      text-anchor="middle" dominant-baseline="middle"
                      fill="white" font-size="16" font-weight="600"
                      opacity="0">
                    ${step.label}
                    <animate attributeName="opacity" from="0" to="1"
                             begin="${i * 0.3 + 0.2}s" dur="0.5s" fill="freeze"/>
                </text>`;

            // 箭头
            if (i < steps.length - 1) {
                const arrowY = y + stepHeight;
                svgContent += `
                    <line x1="${width / 2}" y1="${arrowY}"
                          x2="${width / 2}" y2="${arrowY + 40}"
                          stroke="#3b82f6" stroke-width="3"
                          marker-end="url(#arrowhead)"
                          stroke-dasharray="40" stroke-dashoffset="40">
                        <animate attributeName="stroke-dashoffset" from="40" to="0"
                                 begin="${i * 0.3 + 0.5}s" dur="0.5s" fill="freeze"/>
                    </line>`;
            }
        });

        svgContent += `</svg>`;
        return svgContent;
    }

    /**
     * 创建对比图
     * @param {Object} options - {before: {title, metrics: []}, after: {title, metrics: []}}
     * @returns {string} SVG HTML
     */
    static createComparisonChart(options) {
        const { before, after } = options;
        const width = 720;
        const height = 300;

        return `
            <svg viewBox="0 0 ${width} ${height}" xmlns="http://www.w3.org/2000/svg">
                <defs>
                    <linearGradient id="beforeGradient" x1="0%" y1="0%" x2="0%" y2="100%">
                        <stop offset="0%" style="stop-color:#ef4444;stop-opacity:0.8" />
                        <stop offset="100%" style="stop-color:#dc2626;stop-opacity:0.9" />
                    </linearGradient>
                    <linearGradient id="afterGradient" x1="0%" y1="0%" x2="0%" y2="100%">
                        <stop offset="0%" style="stop-color:#22c55e;stop-opacity:0.8" />
                        <stop offset="100%" style="stop-color:#16a34a;stop-opacity:0.9" />
                    </linearGradient>
                </defs>

                <!-- Before Section -->
                <g transform="translate(50, 50)">
                    <rect x="0" y="0" width="280" height="200" rx="15" fill="url(#beforeGradient)" opacity="0.2"/>
                    <text x="140" y="30" text-anchor="middle" fill="#ef4444" font-size="20" font-weight="700">
                        ${before.title}
                    </text>
                    ${before.metrics.map((metric, i) => `
                        <text x="20" y="${70 + i * 30}" fill="white" font-size="14">
                            ${metric.label}: ${metric.value}
                        </text>
                    `).join('')}
                </g>

                <!-- Arrow -->
                <g transform="translate(360, 150)">
                    <path d="M0,0 L60,0" stroke="#3b82f6" stroke-width="3"
                          stroke-dasharray="60" stroke-dashoffset="60" fill="none">
                        <animate attributeName="stroke-dashoffset" from="60" to="0"
                                 begin="0s" dur="1s" fill="freeze"/>
                    </path>
                    <polygon points="60,-5 70,0 60,5" fill="#3b82f6">
                        <animate attributeName="opacity" from="0" to="1"
                                 begin="0.8s" dur="0.3s" fill="freeze"/>
                    </polygon>
                </g>

                <!-- After Section -->
                <g transform="translate(440, 50)">
                    <rect x="0" y="0" width="280" height="200" rx="15" fill="url(#afterGradient)" opacity="0.2"/>
                    <text x="140" y="30" text-anchor="middle" fill="#22c55e" font-size="20" font-weight="700">
                        ${after.title}
                    </text>
                    ${after.metrics.map((metric, i) => `
                        <text x="20" y="${70 + i * 30}" fill="white" font-size="14">
                            ${metric.label}: ${metric.value}
                        </text>
                    `).join('')}
                </g>
            </svg>`;
    }

    /**
     * 创建架构图
     * @param {Array} layers - 层级数组 [{name: '', sublayers: []}]
     * @returns {string} SVG HTML
     */
    static createArchitectureDiagram(layers) {
        const width = 720;
        const layerHeight = 80;
        const height = layers.length * (layerHeight + 20) + 40;

        let svgContent = `
            <svg viewBox="0 0 ${width} ${height}" xmlns="http://www.w3.org/2000/svg">
                <defs>
                    <filter id="glow">
                        <feGaussianBlur stdDeviation="4" result="coloredBlur"/>
                        <feMerge>
                            <feMergeNode in="coloredBlur"/>
                            <feMergeNode in="SourceGraphic"/>
                        </feMerge>
                    </filter>
                </defs>`;

        layers.forEach((layer, i) => {
            const y = i * (layerHeight + 20) + 20;
            const colors = ['#3b82f6', '#8b5cf6', '#ec4899', '#f59e0b'];
            const color = colors[i % colors.length];

            svgContent += `
                <rect x="60" y="${y}" width="600" height="${layerHeight}"
                      rx="15" fill="${color}" opacity="0.2"
                      stroke="${color}" stroke-width="2" filter="url(#glow)">
                    <animate attributeName="opacity" from="0" to="0.2"
                             begin="${i * 0.2}s" dur="0.5s" fill="freeze"/>
                </rect>

                <text x="360" y="${y + 25}" text-anchor="middle"
                      fill="white" font-size="18" font-weight="700" opacity="0">
                    ${layer.name}
                    <animate attributeName="opacity" from="0" to="1"
                             begin="${i * 0.2 + 0.2}s" dur="0.5s" fill="freeze"/>
                </text>`;

            if (layer.sublayers && layer.sublayers.length > 0) {
                const sublayerWidth = 500 / layer.sublayers.length;
                layer.sublayers.forEach((sub, j) => {
                    const x = 110 + j * sublayerWidth;
                    svgContent += `
                        <rect x="${x}" y="${y + 40}" width="${sublayerWidth - 10}" height="25"
                              rx="5" fill="${color}" opacity="0.5">
                            <animate attributeName="opacity" from="0" to="0.5"
                                     begin="${i * 0.2 + 0.4 + j * 0.1}s" dur="0.3s" fill="freeze"/>
                        </rect>
                        <text x="${x + sublayerWidth / 2 - 5}" y="${y + 56}"
                              text-anchor="middle" fill="white" font-size="12" opacity="0">
                            ${sub}
                            <animate attributeName="opacity" from="0" to="1"
                                     begin="${i * 0.2 + 0.5 + j * 0.1}s" dur="0.3s" fill="freeze"/>
                        </text>`;
                });
            }
        });

        svgContent += `</svg>`;
        return svgContent;
    }

    /**
     * 创建神经网络图
     * @param {Array} layerSizes - 每层节点数 [3, 4, 2]
     * @returns {string} SVG HTML
     */
    static createNeuralNetworkDiagram(layerSizes) {
        const width = 720;
        const height = 400;
        const nodeRadius = 15;
        const layerSpacing = 200;
        const startX = (width - (layerSizes.length - 1) * layerSpacing) / 2;

        let svgContent = `
            <svg viewBox="0 0 ${width} ${height}" xmlns="http://www.w3.org/2000/svg">
                <defs>
                    <radialGradient id="nodeGradient">
                        <stop offset="0%" style="stop-color:#8b5cf6;stop-opacity:1" />
                        <stop offset="100%" style="stop-color:#3b82f6;stop-opacity:1" />
                    </radialGradient>
                </defs>`;

        // 连接线
        layerSizes.forEach((size, i) => {
            if (i < layerSizes.length - 1) {
                const x1 = startX + i * layerSpacing;
                const x2 = startX + (i + 1) * layerSpacing;
                const nodeSpacing1 = height / (size + 1);
                const nodeSpacing2 = height / (layerSizes[i + 1] + 1);

                for (let j = 0; j < size; j++) {
                    for (let k = 0; k < layerSizes[i + 1]; k++) {
                        const y1 = (j + 1) * nodeSpacing1;
                        const y2 = (k + 1) * nodeSpacing2;

                        svgContent += `
                            <line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}"
                                  stroke="#3b82f6" stroke-width="1" opacity="0">
                                <animate attributeName="opacity" from="0" to="0.3"
                                         begin="${i * 0.5 + 0.2}s" dur="0.5s" fill="freeze"/>
                            </line>`;
                    }
                }
            }
        });

        // 节点
        layerSizes.forEach((size, i) => {
            const x = startX + i * layerSpacing;
            const nodeSpacing = height / (size + 1);

            for (let j = 0; j < size; j++) {
                const y = (j + 1) * nodeSpacing;

                svgContent += `
                    <circle cx="${x}" cy="${y}" r="${nodeRadius}"
                            fill="url(#nodeGradient)"
                            stroke="white" stroke-width="2" opacity="0">
                        <animate attributeName="opacity" from="0" to="1"
                                 begin="${i * 0.5}s" dur="0.5s" fill="freeze"/>
                        <animate attributeName="r" from="${nodeRadius}" to="${nodeRadius + 3}"
                                 begin="${i * 0.5 + 0.5}s" dur="0.5s"
                                 repeatCount="indefinite" direction="alternate"/>
                    </circle>`;
            }

            // 层标签
            svgContent += `
                <text x="${x}" y="${height - 20}" text-anchor="middle"
                      fill="white" font-size="14" opacity="0">
                    Layer ${i + 1}
                    <animate attributeName="opacity" from="0" to="1"
                             begin="${i * 0.5 + 0.3}s" dur="0.5s" fill="freeze"/>
                </text>`;
        });

        svgContent += `</svg>`;
        return svgContent;
    }

    /**
     * 创建性能曲线图
     * @param {Array} data - 数据点 [{x, y}]
     * @param {Object} options - {title, xLabel, yLabel, color}
     * @returns {string} SVG HTML
     */
    static createPerformanceCurve(data, options = {}) {
        const width = 720;
        const height = 300;
        const padding = 60;
        const chartWidth = width - 2 * padding;
        const chartHeight = height - 2 * padding;

        const maxX = Math.max(...data.map(d => d.x));
        const maxY = Math.max(...data.map(d => d.y));

        const scaleX = chartWidth / maxX;
        const scaleY = chartHeight / maxY;

        // 生成路径
        const pathData = data.map((d, i) => {
            const x = padding + d.x * scaleX;
            const y = height - padding - d.y * scaleY;
            return i === 0 ? `M ${x} ${y}` : `L ${x} ${y}`;
        }).join(' ');

        const pathLength = Math.sqrt(chartWidth * chartWidth + chartHeight * chartHeight);

        return `
            <svg viewBox="0 0 ${width} ${height}" xmlns="http://www.w3.org/2000/svg">
                <defs>
                    <linearGradient id="curveGradient" x1="0%" y1="0%" x2="100%" y2="0%">
                        <stop offset="0%" style="stop-color:${options.color || '#3b82f6'};stop-opacity:0.8" />
                        <stop offset="100%" style="stop-color:${options.color || '#8b5cf6'};stop-opacity:0.8" />
                    </linearGradient>
                </defs>

                <!-- Title -->
                <text x="${width / 2}" y="30" text-anchor="middle"
                      fill="white" font-size="20" font-weight="700">
                    ${options.title || 'Performance Curve'}
                </text>

                <!-- Axes -->
                <line x1="${padding}" y1="${height - padding}"
                      x2="${width - padding}" y2="${height - padding}"
                      stroke="white" stroke-width="2"/>
                <line x1="${padding}" y1="${padding}"
                      x2="${padding}" y2="${height - padding}"
                      stroke="white" stroke-width="2"/>

                <!-- Labels -->
                <text x="${width / 2}" y="${height - 10}" text-anchor="middle"
                      fill="white" font-size="14">
                    ${options.xLabel || 'X Axis'}
                </text>
                <text x="20" y="${height / 2}" text-anchor="middle"
                      fill="white" font-size="14" transform="rotate(-90, 20, ${height / 2})">
                    ${options.yLabel || 'Y Axis'}
                </text>

                <!-- Curve -->
                <path d="${pathData}" fill="none"
                      stroke="url(#curveGradient)" stroke-width="3"
                      stroke-dasharray="${pathLength}" stroke-dashoffset="${pathLength}">
                    <animate attributeName="stroke-dashoffset"
                             from="${pathLength}" to="0"
                             begin="0.5s" dur="2s" fill="freeze"/>
                </path>

                <!-- Data points -->
                ${data.map((d, i) => {
                    const x = padding + d.x * scaleX;
                    const y = height - padding - d.y * scaleY;
                    return `
                        <circle cx="${x}" cy="${y}" r="5" fill="${options.color || '#3b82f6'}" opacity="0">
                            <animate attributeName="opacity" from="0" to="1"
                                     begin="${0.5 + (i / data.length) * 2}s" dur="0.3s" fill="freeze"/>
                        </circle>`;
                }).join('')}
            </svg>`;
    }
}

// 导出
if (typeof window !== 'undefined') {
    window.SVGLibrary = SVGLibrary;
}
