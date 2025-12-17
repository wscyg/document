/**
 * =====================================================
 * 高级可视化组件库
 * Advanced Visualization Components
 * =====================================================
 *
 * 包含：
 * 1. 矩阵动画和变换可视化
 * 2. 交互式图表（损失曲线、准确率等）
 * 3. 神经网络结构可视化
 * 4. 数据流动画
 * 5. 3D向量空间可视化
 * =====================================================
 */

window.AdvancedViz = window.AdvancedViz || {};

// ============ 1. 矩阵变换可视化 ============

/**
 * 创建交互式矩阵变换动画
 * @param {Object} config - 配置对象
 * @returns {HTMLElement} 可视化容器
 */
window.AdvancedViz.createMatrixTransform = function(config) {
    const {
        inputMatrix,      // 输入矩阵 [[1,2],[3,4]]
        transformMatrix,  // 变换矩阵
        outputMatrix,     // 输出矩阵
        stepByStep = true, // 是否分步展示
        highlightCells = true, // 是否高亮计算过程
        description = ''   // 描述文字
    } = config;

    const container = document.createElement('div');
    container.className = 'matrix-transform-viz';
    container.style.cssText = `
        background: linear-gradient(135deg, rgba(139,92,246,0.1), rgba(59,130,246,0.05));
        border: 2px solid rgba(139,92,246,0.3);
        border-radius: 1rem;
        padding: 2rem;
        margin: 2rem 0;
    `;

    // 创建矩阵HTML
    const createMatrixHTML = (matrix, label, highlight = null) => {
        const rows = matrix.length;
        const cols = matrix[0].length;

        let html = `
            <div class="matrix-display">
                <div style="text-align: center; margin-bottom: 0.5rem; color: var(--accent-cyan); font-weight: 600;">
                    ${label}
                </div>
                <div style="display: grid; gap: 0.5rem; grid-template-columns: repeat(${cols}, 1fr); max-width: ${cols * 80}px; margin: 0 auto;">
        `;

        matrix.forEach((row, i) => {
            row.forEach((val, j) => {
                const isHighlight = highlight && highlight.row === i && highlight.col === j;
                html += `
                    <div class="matrix-cell" style="
                        padding: 0.75rem;
                        background: ${isHighlight ? 'rgba(251,191,36,0.3)' : 'rgba(255,255,255,0.05)'};
                        border: 2px solid ${isHighlight ? 'var(--accent-yellow)' : 'var(--border-color)'};
                        border-radius: 0.5rem;
                        text-align: center;
                        font-weight: 600;
                        transition: all 0.3s ease;
                        cursor: pointer;
                        ${isHighlight ? 'transform: scale(1.1); box-shadow: 0 0 20px rgba(251,191,36,0.5);' : ''}
                    ">${val.toFixed(2)}</div>
                `;
            });
        });

        html += `
                </div>
            </div>
        `;
        return html;
    };

    container.innerHTML = `
        <h3 style="color: var(--accent-purple); margin-bottom: 1.5rem; text-align: center;">
            🔄 矩阵变换可视化
        </h3>
        ${description ? `<p style="text-align: center; margin-bottom: 1.5rem; color: var(--text-secondary);">${description}</p>` : ''}

        <div style="display: grid; grid-template-columns: 1fr auto 1fr auto 1fr; gap: 2rem; align-items: center; justify-items: center;">
            ${createMatrixHTML(inputMatrix, '输入矩阵')}
            <div style="font-size: 2rem; color: var(--accent-cyan);">×</div>
            ${createMatrixHTML(transformMatrix, '变换矩阵')}
            <div style="font-size: 2rem; color: var(--accent-cyan);">=</div>
            ${createMatrixHTML(outputMatrix, '输出矩阵')}
        </div>

        <div class="calculation-steps" style="margin-top: 2rem; padding: 1.5rem; background: rgba(0,0,0,0.2); border-radius: 0.75rem;">
            <h4 style="color: var(--accent-yellow); margin-bottom: 1rem;">📝 计算步骤</h4>
            <div id="step-details"></div>
            <button class="btn-primary" id="show-steps" style="
                margin-top: 1rem;
                padding: 0.75rem 1.5rem;
                background: linear-gradient(135deg, var(--accent-cyan), var(--accent-blue));
                border: none;
                border-radius: 0.5rem;
                color: white;
                font-weight: 600;
                cursor: pointer;
                transition: all 0.3s ease;
            ">▶️ 播放计算过程</button>
        </div>
    `;

    // 添加交互逻辑
    setTimeout(() => {
        const showBtn = container.querySelector('#show-steps');
        const stepDetails = container.querySelector('#step-details');

        if (showBtn) {
            showBtn.addEventListener('click', function() {
                // 展示计算步骤
                let steps = '';
                for (let i = 0; i < outputMatrix.length; i++) {
                    for (let j = 0; j < outputMatrix[0].length; j++) {
                        const calculation = inputMatrix[i].map((val, k) =>
                            `(${val} × ${transformMatrix[k][j]})`
                        ).join(' + ');

                        steps += `
                            <div style="padding: 1rem; margin: 0.5rem 0; background: rgba(139,92,246,0.1); border-left: 3px solid var(--accent-purple); border-radius: 0.5rem; animation: fadeIn 0.5s ease;">
                                <strong style="color: var(--accent-cyan);">输出[${i}][${j}]</strong> = ${calculation} = <strong style="color: var(--accent-green);">${outputMatrix[i][j].toFixed(2)}</strong>
                            </div>
                        `;
                    }
                }
                stepDetails.innerHTML = steps;
                this.textContent = '✓ 计算完成';
                this.disabled = true;
            });
        }
    }, 100);

    return container;
};

// ============ 2. 交互式损失曲线 ============

/**
 * 创建交互式训练曲线图
 * @param {Object} config - 配置对象
 * @returns {HTMLElement} 图表容器
 */
window.AdvancedViz.createTrainingCurve = function(config) {
    const {
        lossData = [],      // 损失值数组
        accuracyData = [],  // 准确率数组
        width = 600,
        height = 400,
        title = '训练过程可视化',
        showLegend = true,
        interactive = true
    } = config;

    const container = document.createElement('div');
    container.className = 'training-curve-viz';
    container.style.cssText = `
        background: var(--bg-card);
        border: 1px solid var(--border-color);
        border-radius: 1rem;
        padding: 2rem;
        margin: 2rem 0;
    `;

    const maxLoss = Math.max(...lossData);
    const maxAcc = Math.max(...accuracyData);
    const epochs = lossData.length;

    // 创建SVG图表
    const svgHTML = `
        <svg width="100%" height="${height}" viewBox="0 0 ${width} ${height}" style="max-width: 100%;">
            <!-- 背景网格 -->
            ${Array.from({length: 5}, (_, i) => {
                const y = height * 0.9 - (i * height * 0.8 / 4);
                return `
                    <line x1="60" y1="${y}" x2="${width - 20}" y2="${y}"
                          stroke="rgba(255,255,255,0.1)" stroke-width="1" stroke-dasharray="5,5"/>
                    <text x="40" y="${y + 5}" fill="var(--text-muted)" font-size="12" text-anchor="end">
                        ${(maxLoss * (4 - i) / 4).toFixed(2)}
                    </text>
                `;
            }).join('')}

            <!-- 坐标轴 -->
            <line x1="60" y1="${height * 0.1}" x2="60" y2="${height * 0.9}"
                  stroke="var(--text-muted)" stroke-width="2"/>
            <line x1="60" y1="${height * 0.9}" x2="${width - 20}" y2="${height * 0.9}"
                  stroke="var(--text-muted)" stroke-width="2"/>

            <!-- 轴标签 -->
            <text x="20" y="${height / 2}" fill="var(--text-primary)" font-size="14"
                  text-anchor="middle" transform="rotate(-90 20 ${height/2})">Loss</text>
            <text x="${width / 2}" y="${height - 5}" fill="var(--text-primary)"
                  font-size="14" text-anchor="middle">Epoch</text>

            <!-- 损失曲线 -->
            <path d="${lossData.map((loss, i) => {
                const x = 60 + (i / (epochs - 1)) * (width - 80);
                const y = height * 0.9 - (loss / maxLoss) * height * 0.8;
                return `${i === 0 ? 'M' : 'L'} ${x} ${y}`;
            }).join(' ')}"
                  stroke="var(--accent-red)" stroke-width="3" fill="none"
                  style="filter: drop-shadow(0 0 5px var(--accent-red));"/>

            <!-- 准确率曲线 -->
            <path d="${accuracyData.map((acc, i) => {
                const x = 60 + (i / (epochs - 1)) * (width - 80);
                const y = height * 0.9 - (acc / maxAcc) * height * 0.8;
                return `${i === 0 ? 'M' : 'L'} ${x} ${y}`;
            }).join(' ')}"
                  stroke="var(--accent-green)" stroke-width="3" fill="none"
                  style="filter: drop-shadow(0 0 5px var(--accent-green));"/>

            <!-- 数据点 -->
            ${lossData.map((loss, i) => {
                const x = 60 + (i / (epochs - 1)) * (width - 80);
                const y = height * 0.9 - (loss / maxLoss) * height * 0.8;
                return `
                    <circle cx="${x}" cy="${y}" r="4" fill="var(--accent-red)"
                            class="data-point" data-epoch="${i}" data-value="${loss.toFixed(3)}"/>
                `;
            }).join('')}

            ${accuracyData.map((acc, i) => {
                const x = 60 + (i / (epochs - 1)) * (width - 80);
                const y = height * 0.9 - (acc / maxAcc) * height * 0.8;
                return `
                    <circle cx="${x}" cy="${y}" r="4" fill="var(--accent-green)"
                            class="data-point" data-epoch="${i}" data-value="${acc.toFixed(3)}"/>
                `;
            }).join('')}
        </svg>
    `;

    container.innerHTML = `
        <h3 style="color: var(--accent-cyan); margin-bottom: 1rem; text-align: center;">${title}</h3>

        ${showLegend ? `
            <div style="display: flex; gap: 2rem; justify-content: center; margin-bottom: 1rem;">
                <div style="display: flex; align-items: center; gap: 0.5rem;">
                    <div style="width: 20px; height: 3px; background: var(--accent-red);"></div>
                    <span>Loss</span>
                </div>
                <div style="display: flex; align-items: center; gap: 0.5rem;">
                    <div style="width: 20px; height: 3px; background: var(--accent-green);"></div>
                    <span>Accuracy</span>
                </div>
            </div>
        ` : ''}

        ${svgHTML}

        <div id="hover-info" style="
            margin-top: 1rem;
            padding: 1rem;
            background: rgba(139,92,246,0.1);
            border-radius: 0.5rem;
            text-align: center;
            min-height: 60px;
            display: none;
        "></div>
    `;

    // 添加交互
    if (interactive) {
        setTimeout(() => {
            const dataPoints = container.querySelectorAll('.data-point');
            const hoverInfo = container.querySelector('#hover-info');

            dataPoints.forEach(point => {
                point.addEventListener('mouseenter', function() {
                    const epoch = this.getAttribute('data-epoch');
                    const value = this.getAttribute('data-value');
                    const isLoss = this.getAttribute('fill').includes('red');

                    hoverInfo.style.display = 'block';
                    hoverInfo.innerHTML = `
                        <strong>Epoch ${epoch}</strong><br>
                        ${isLoss ? 'Loss' : 'Accuracy'}: <strong style="color: ${isLoss ? 'var(--accent-red)' : 'var(--accent-green)'};">${value}</strong>
                    `;

                    this.setAttribute('r', '6');
                });

                point.addEventListener('mouseleave', function() {
                    this.setAttribute('r', '4');
                });
            });
        }, 100);
    }

    return container;
};

// ============ 3. 神经网络结构可视化 ============

/**
 * 创建神经网络结构图
 * @param {Object} config - 配置对象
 * @returns {HTMLElement} 网络结构容器
 */
window.AdvancedViz.createNeuralNetworkViz = function(config) {
    const {
        layers = [3, 4, 4, 2],  // 每层神经元数量
        labels = ['Input', 'Hidden 1', 'Hidden 2', 'Output'],
        activations = ['', 'ReLU', 'ReLU', 'Softmax'],
        showWeights = true,
        animated = true,
        width = 800,
        height = 600
    } = config;

    const container = document.createElement('div');
    container.className = 'neural-network-viz';
    container.style.cssText = `
        background: radial-gradient(circle at center, rgba(139,92,246,0.1), transparent);
        border: 2px solid rgba(139,92,246,0.3);
        border-radius: 1rem;
        padding: 2rem;
        margin: 2rem 0;
        overflow-x: auto;
    `;

    const layerSpacing = (width - 100) / (layers.length - 1);
    const maxNeurons = Math.max(...layers);

    let svgContent = '';

    // 绘制连接线（权重）
    if (showWeights) {
        for (let l = 0; l < layers.length - 1; l++) {
            const currentLayer = layers[l];
            const nextLayer = layers[l + 1];
            const x1 = 50 + l * layerSpacing;
            const x2 = 50 + (l + 1) * layerSpacing;

            for (let i = 0; i < currentLayer; i++) {
                const y1 = (height - currentLayer * 60) / 2 + i * 60 + 30;

                for (let j = 0; j < nextLayer; j++) {
                    const y2 = (height - nextLayer * 60) / 2 + j * 60 + 30;
                    const opacity = 0.2 + Math.random() * 0.3;

                    svgContent += `
                        <line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}"
                              stroke="rgba(79,172,254,${opacity})" stroke-width="1.5"
                              class="${animated ? 'weight-line' : ''}"
                              style="${animated ? 'animation: pulse 2s ease-in-out infinite;' : ''}"/>
                    `;
                }
            }
        }
    }

    // 绘制神经元
    layers.forEach((neuronCount, layerIdx) => {
        const x = 50 + layerIdx * layerSpacing;
        const yOffset = (height - neuronCount * 60) / 2;

        for (let i = 0; i < neuronCount; i++) {
            const y = yOffset + i * 60 + 30;

            svgContent += `
                <circle cx="${x}" cy="${y}" r="20"
                        fill="linear-gradient(135deg, var(--accent-purple), var(--accent-blue))"
                        stroke="var(--accent-cyan)" stroke-width="2"
                        class="neuron ${animated ? 'neuron-pulse' : ''}"
                        style="filter: drop-shadow(0 0 10px rgba(139,92,246,0.5));"/>
                <text x="${x}" y="${y + 5}" text-anchor="middle" fill="white" font-size="12" font-weight="bold">
                    ${layerIdx === 0 ? 'x' : layerIdx === layers.length - 1 ? 'y' : 'h'}${i + 1}
                </text>
            `;
        }

        // 层标签
        svgContent += `
            <text x="${x}" y="${height - 20}" text-anchor="middle"
                  fill="var(--accent-cyan)" font-size="14" font-weight="600">
                ${labels[layerIdx]}
            </text>
        `;

        // 激活函数标签
        if (activations[layerIdx]) {
            svgContent += `
                <text x="${x}" y="30" text-anchor="middle"
                      fill="var(--accent-yellow)" font-size="12">
                    ${activations[layerIdx]}
                </text>
            `;
        }
    });

    container.innerHTML = `
        <h3 style="color: var(--accent-purple); margin-bottom: 1.5rem; text-align: center;">
            🧠 神经网络结构
        </h3>

        <svg width="100%" height="${height}" viewBox="0 0 ${width} ${height}" style="max-width: 100%;">
            ${svgContent}
        </svg>

        <div style="margin-top: 1.5rem; padding: 1.5rem; background: rgba(0,0,0,0.2); border-radius: 0.75rem;">
            <h4 style="color: var(--accent-yellow); margin-bottom: 1rem;">📊 网络信息</h4>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem;">
                <div>
                    <strong>总层数：</strong> ${layers.length}
                </div>
                <div>
                    <strong>总参数：</strong> ${layers.slice(0, -1).reduce((sum, curr, idx) =>
                        sum + curr * layers[idx + 1] + layers[idx + 1], 0)}
                </div>
                <div>
                    <strong>输入维度：</strong> ${layers[0]}
                </div>
                <div>
                    <strong>输出维度：</strong> ${layers[layers.length - 1]}
                </div>
            </div>
        </div>
    `;

    return container;
};

// ============ 4. 数据流动画 ============

/**
 * 创建数据流动画
 * @param {Object} config - 配置对象
 * @returns {HTMLElement} 动画容器
 */
window.AdvancedViz.createDataFlowAnimation = function(config) {
    const {
        steps = [],  // [{label: '输入', dimension: '[B,L,d]'}, ...]
        title = '数据流动过程',
        showDimensions = true
    } = config;

    const container = document.createElement('div');
    container.className = 'data-flow-animation';
    container.style.cssText = `
        background: var(--bg-card);
        border: 2px solid var(--border-color);
        border-radius: 1rem;
        padding: 2rem;
        margin: 2rem 0;
    `;

    let flowHTML = `
        <h3 style="color: var(--accent-cyan); margin-bottom: 2rem; text-align: center;">${title}</h3>
        <div style="display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 1.5rem;">
    `;

    steps.forEach((step, idx) => {
        flowHTML += `
            <div class="flow-step" data-step="${idx}" style="
                background: linear-gradient(135deg, rgba(139,92,246,0.2), rgba(79,172,254,0.1));
                border: 2px solid rgba(139,92,246,0.4);
                border-radius: 0.75rem;
                padding: 1.5rem;
                min-width: 150px;
                text-align: center;
                cursor: pointer;
                transition: all 0.3s ease;
                animation: fadeInScale 0.5s ease ${idx * 0.2}s both;
            ">
                <div style="font-size: 2rem; margin-bottom: 0.5rem;">${step.icon || '📦'}</div>
                <div style="font-weight: 600; color: var(--accent-cyan); margin-bottom: 0.5rem;">
                    ${step.label}
                </div>
                ${showDimensions ? `
                    <div style="font-size: 0.9rem; color: var(--accent-yellow); font-family: monospace;">
                        ${step.dimension}
                    </div>
                ` : ''}
            </div>
        `;

        if (idx < steps.length - 1) {
            flowHTML += `
                <div style="color: var(--accent-purple); font-size: 1.5rem; animation: pulse 2s ease-in-out infinite;">
                    →
                </div>
            `;
        }
    });

    flowHTML += `
        </div>
        <div id="step-detail" style="
            margin-top: 2rem;
            padding: 1.5rem;
            background: rgba(139,92,246,0.1);
            border-radius: 0.75rem;
            min-height: 100px;
            display: none;
        "></div>
    `;

    container.innerHTML = flowHTML;

    // 添加交互
    setTimeout(() => {
        const flowSteps = container.querySelectorAll('.flow-step');
        const stepDetail = container.querySelector('#step-detail');

        flowSteps.forEach((step, idx) => {
            step.addEventListener('click', function() {
                // 移除其他高亮
                flowSteps.forEach(s => s.style.transform = '');

                // 高亮当前
                this.style.transform = 'scale(1.1) translateY(-5px)';

                // 显示详情
                const stepInfo = steps[idx];
                stepDetail.style.display = 'block';
                stepDetail.innerHTML = `
                    <h4 style="color: var(--accent-yellow); margin-bottom: 1rem;">
                        ${stepInfo.icon || '📦'} ${stepInfo.label}
                    </h4>
                    ${stepInfo.description ? `<p style="margin-bottom: 1rem;">${stepInfo.description}</p>` : ''}
                    ${stepInfo.dimension ? `
                        <div style="padding: 1rem; background: rgba(0,0,0,0.2); border-radius: 0.5rem; font-family: monospace;">
                            <strong>维度：</strong> ${stepInfo.dimension}
                        </div>
                    ` : ''}
                    ${stepInfo.operation ? `
                        <div style="margin-top: 1rem; padding: 1rem; background: rgba(34,197,94,0.1); border-left: 3px solid var(--accent-green); border-radius: 0.5rem;">
                            <strong>操作：</strong> ${stepInfo.operation}
                        </div>
                    ` : ''}
                `;
            });
        });
    }, 100);

    return container;
};

// ============ 5. 3D向量空间可视化（简化版，使用2D投影）============

/**
 * 创建向量空间可视化
 * @param {Object} config - 配置对象
 * @returns {HTMLElement} 可视化容器
 */
window.AdvancedViz.createVectorSpaceViz = function(config) {
    const {
        vectors = [],  // [{name: 'word1', x: 0.1, y: 0.2, color: '#xxx'}, ...]
        width = 600,
        height = 600,
        title = '词向量空间可视化',
        showGrid = true
    } = config;

    const container = document.createElement('div');
    container.className = 'vector-space-viz';
    container.style.cssText = `
        background: radial-gradient(circle at center, rgba(6,182,212,0.1), transparent);
        border: 2px solid rgba(6,182,212,0.3);
        border-radius: 1rem;
        padding: 2rem;
        margin: 2rem 0;
    `;

    // 坐标转换
    const toScreenX = (x) => width / 2 + x * (width / 2) * 0.8;
    const toScreenY = (y) => height / 2 - y * (height / 2) * 0.8;

    let svgContent = '';

    // 绘制网格
    if (showGrid) {
        for (let i = -1; i <= 1; i += 0.2) {
            svgContent += `
                <line x1="${toScreenX(i)}" y1="0" x2="${toScreenX(i)}" y2="${height}"
                      stroke="rgba(255,255,255,0.05)" stroke-width="1"/>
                <line x1="0" y1="${toScreenY(i)}" x2="${width}" y2="${toScreenY(i)}"
                      stroke="rgba(255,255,255,0.05)" stroke-width="1"/>
            `;
        }
    }

    // 绘制坐标轴
    svgContent += `
        <line x1="${width/2}" y1="0" x2="${width/2}" y2="${height}"
              stroke="rgba(255,255,255,0.3)" stroke-width="2"/>
        <line x1="0" y1="${height/2}" x2="${width}" y2="${height/2}"
              stroke="rgba(255,255,255,0.3)" stroke-width="2"/>

        <!-- 坐标轴标签 -->
        <text x="${width - 30}" y="${height/2 - 10}" fill="var(--accent-cyan)" font-size="14">X</text>
        <text x="${width/2 + 10}" y="20" fill="var(--accent-cyan)" font-size="14">Y</text>
    `;

    // 绘制向量
    vectors.forEach((vec, idx) => {
        const x = toScreenX(vec.x);
        const y = toScreenY(vec.y);
        const centerX = toScreenX(0);
        const centerY = toScreenY(0);

        svgContent += `
            <!-- 向量箭头 -->
            <line x1="${centerX}" y1="${centerY}" x2="${x}" y2="${y}"
                  stroke="${vec.color || 'var(--accent-cyan)'}" stroke-width="3"
                  marker-end="url(#arrowhead-${idx})"
                  style="filter: drop-shadow(0 0 5px ${vec.color || 'var(--accent-cyan)'});"/>

            <!-- 箭头定义 -->
            <defs>
                <marker id="arrowhead-${idx}" markerWidth="10" markerHeight="10"
                        refX="9" refY="3" orient="auto">
                    <polygon points="0 0, 10 3, 0 6" fill="${vec.color || 'var(--accent-cyan)'}"/>
                </marker>
            </defs>

            <!-- 向量终点 -->
            <circle cx="${x}" cy="${y}" r="6" fill="${vec.color || 'var(--accent-cyan)'}"
                    class="vector-point" data-name="${vec.name}" data-x="${vec.x}" data-y="${vec.y}"/>

            <!-- 标签 -->
            <text x="${x + 10}" y="${y - 10}" fill="${vec.color || 'var(--accent-cyan)'}"
                  font-size="14" font-weight="600">${vec.name}</text>
        `;
    });

    container.innerHTML = `
        <h3 style="color: var(--accent-cyan); margin-bottom: 1.5rem; text-align: center;">${title}</h3>

        <svg width="100%" height="${height}" viewBox="0 0 ${width} ${height}" style="max-width: 100%;">
            ${svgContent}
        </svg>

        <div id="vector-info" style="
            margin-top: 1.5rem;
            padding: 1rem;
            background: rgba(6,182,212,0.1);
            border-radius: 0.5rem;
            text-align: center;
            display: none;
        "></div>
    `;

    // 添加交互
    setTimeout(() => {
        const vectorPoints = container.querySelectorAll('.vector-point');
        const vectorInfo = container.querySelector('#vector-info');

        vectorPoints.forEach(point => {
            point.addEventListener('mouseenter', function() {
                const name = this.getAttribute('data-name');
                const x = this.getAttribute('data-x');
                const y = this.getAttribute('data-y');

                vectorInfo.style.display = 'block';
                vectorInfo.innerHTML = `
                    <strong style="color: var(--accent-cyan);">${name}</strong><br>
                    坐标: (${parseFloat(x).toFixed(2)}, ${parseFloat(y).toFixed(2)})
                `;

                this.setAttribute('r', '8');
            });

            point.addEventListener('mouseleave', function() {
                this.setAttribute('r', '6');
            });
        });
    }, 100);

    return container;
};

// ============ 导出全局命名空间 ============

console.log('✨ 高级可视化组件库已加载');