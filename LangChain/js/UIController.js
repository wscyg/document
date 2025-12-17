/**
 * UI控制器 - 处理所有用户交互和DOM更新
 * 基于状态管理器实现响应式UI更新
 */

import stateManager from './StateManager.js';

export default class UIController {
    constructor() {
        this.elements = new Map();
        this.isInitialized = false;
        this.debounceTimers = new Map();
        
        this.init();
    }
    
    init() {
        this.cacheElements();
        this.setupEventListeners();
        this.setupStateSubscriptions();
        this.initializeUI();
        
        this.isInitialized = true;
        console.log('✅ UI Controller initialized');
    }
    
    cacheElements() {
        const elementIds = [
            // 控制按钮
            'playBtn', 'nextStepBtn', 'prevStepBtn', 'resetBtn',
            'microscopeBtn', 'helpBtn', 'skipTutorialBtn', 'nextTutorialBtn',
            
            // 参数控制
            'dModelSlider', 'numHeadsSlider', 'dffSlider', 'speedSlider',
            'dModelValue', 'numHeadsValue', 'dffValue', 'speedValue',
            
            // 显示元素
            'currentStepText', 'complexityText', 'progressFill', 'elapsedTime',
            'inputShape', 'currentShape', 'outputShape', 'dimensionFlowChart',
            
            // 面板和覆盖层
            'computationMicroscope', 'conceptExplainer', 'knowledgeCheckpoint',
            'tutorialOverlay', 'loadingScreen', 'performanceOverlay',
            
            // 矩阵容器
            'queryMatrix', 'keyMatrix', 'valueMatrix', 'attentionMatrix',
            
            // Token列表
            'tokenList',
            
            // 内容区域
            'microscopeContent', 'explainerContent', 'leftPanelContent'
        ];
        
        elementIds.forEach(id => {
            const element = document.getElementById(id);
            if (element) {
                this.elements.set(id, element);
            } else {
                console.warn(`Element with ID '${id}' not found`);
            }
        });
        
        // 缓存按钮组
        this.elements.set('modeBtns', document.querySelectorAll('.mode-btn'));
        this.elements.set('viewBtns', document.querySelectorAll('.view-btn'));
        this.elements.set('panelTabs', document.querySelectorAll('.panel-tab'));
        this.elements.set('explainerTabs', document.querySelectorAll('.explainer-tab'));
        this.elements.set('presetBtns', document.querySelectorAll('.preset-btn'));
        this.elements.set('treeNodes', document.querySelectorAll('.tree-node'));
        this.elements.set('tokenItems', document.querySelectorAll('.token-item'));
    }
    
    setupEventListeners() {
        // 播放控制
        this.addClickListener('playBtn', () => this.togglePlay());
        this.addClickListener('nextStepBtn', () => this.nextStep());
        this.addClickListener('prevStepBtn', () => this.previousStep());
        this.addClickListener('resetBtn', () => this.reset());
        
        // 界面控制
        this.addClickListener('microscopeBtn', () => this.toggleMicroscope());
        this.addClickListener('helpBtn', () => this.showHelp());
        
        // 教程控制
        this.addClickListener('skipTutorialBtn', () => this.skipTutorial());
        this.addClickListener('nextTutorialBtn', () => this.nextTutorialStep());
        
        // 参数滑块
        this.addInputListener('dModelSlider', (value) => {
            this.updateParameter('dModel', parseInt(value));
        });
        this.addInputListener('numHeadsSlider', (value) => {
            this.updateParameter('numHeads', parseInt(value));
        });
        this.addInputListener('dffSlider', (value) => {
            this.updateParameter('dff', parseInt(value));
        });
        this.addInputListener('speedSlider', (value) => {
            stateManager.set('ui.playSpeed', parseFloat(value));
        });
        
        // 模式和视图切换
        this.setupButtonGroups();
        
        // 矩阵交互
        this.setupMatrixInteraction();
        
        // Token交互  
        this.setupTokenInteraction();
        
        // 键盘快捷键
        this.setupKeyboardShortcuts();
        
        // 窗口事件
        window.addEventListener('resize', this.debounce(() => {
            this.handleResize();
        }, 250));
        
        // 性能监控
        this.setupPerformanceMonitoring();
    }
    
    setupButtonGroups() {
        // 模式按钮
        this.elements.get('modeBtns')?.forEach(btn => {
            btn.addEventListener('click', (e) => {
                const mode = e.target.dataset.mode;
                if (mode) {
                    stateManager.set('ui.currentMode', mode);
                    this.updateActiveButton(this.elements.get('modeBtns'), e.target);
                }
            });
        });
        
        // 视图按钮
        this.elements.get('viewBtns')?.forEach(btn => {
            btn.addEventListener('click', (e) => {
                const view = e.target.dataset.view;
                if (view) {
                    stateManager.set('ui.currentView', view);
                    this.updateActiveButton(this.elements.get('viewBtns'), e.target);
                }
            });
        });
        
        // 面板标签
        this.elements.get('panelTabs')?.forEach(tab => {
            tab.addEventListener('click', (e) => {
                const panel = e.target.dataset.panel;
                if (panel) {
                    this.switchPanel(panel);
                    this.updateActiveButton(this.elements.get('panelTabs'), e.target);
                }
            });
        });
        
        // 解释器标签
        this.elements.get('explainerTabs')?.forEach(tab => {
            tab.addEventListener('click', (e) => {
                const tabType = e.target.dataset.tab;
                if (tabType) {
                    this.switchExplainerTab(tabType);
                    this.updateActiveButton(this.elements.get('explainerTabs'), e.target);
                }
            });
        });
        
        // 预设按钮
        this.elements.get('presetBtns')?.forEach(btn => {
            btn.addEventListener('click', (e) => {
                const preset = e.target.dataset.preset;
                if (preset) {
                    this.loadPreset(preset);
                }
            });
        });
        
        // 树节点
        this.elements.get('treeNodes')?.forEach(node => {
            node.addEventListener('click', (e) => {
                const layer = e.currentTarget.dataset.layer;
                if (layer) {
                    this.jumpToLayer(layer);
                }
            });
        });
    }
    
    setupMatrixInteraction() {
        // 使用事件委托处理矩阵单元格交互
        const matrixContainers = ['queryMatrix', 'keyMatrix', 'valueMatrix', 'attentionMatrix'];
        
        matrixContainers.forEach(containerId => {
            const container = this.elements.get(containerId);
            if (!container) return;
            
            container.addEventListener('mouseover', (e) => {
                if (e.target.classList.contains('matrix-cell')) {
                    this.handleMatrixCellHover(e.target, containerId);
                }
            });
            
            container.addEventListener('click', (e) => {
                if (e.target.classList.contains('matrix-cell')) {
                    this.handleMatrixCellClick(e.target, containerId);
                }
            });
            
            container.addEventListener('mouseleave', () => {
                this.clearMatrixHighlights(containerId);
            });
        });
    }
    
    setupTokenInteraction() {
        const tokenList = this.elements.get('tokenList');
        if (!tokenList) return;\n        \n        tokenList.addEventListener('click', (e) => {\n            if (e.target.classList.contains('token-item')) {\n                const tokenIndex = parseInt(e.target.dataset.tokenIndex);\n                if (!isNaN(tokenIndex)) {\n                    this.handleTokenClick(tokenIndex);\n                }\n            }\n        });\n        \n        tokenList.addEventListener('mouseover', (e) => {\n            if (e.target.classList.contains('token-item')) {\n                e.target.style.transform = 'translateY(-3px) scale(1.05)';\n            }\n        });\n        \n        tokenList.addEventListener('mouseout', (e) => {\n            if (e.target.classList.contains('token-item') && !e.target.classList.contains('selected')) {\n                e.target.style.transform = '';\n            }\n        });\n    }\n    \n    setupKeyboardShortcuts() {\n        document.addEventListener('keydown', (e) => {\n            // 防止在输入框中触发快捷键\n            if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') return;\n            \n            switch (e.key.toLowerCase()) {\n                case ' ':\n                    e.preventDefault();\n                    this.togglePlay();\n                    break;\n                case 'arrowright':\n                    this.nextStep();\n                    break;\n                case 'arrowleft':\n                    this.previousStep();\n                    break;\n                case 'r':\n                    this.reset();\n                    break;\n                case 'h':\n                    this.showHelp();\n                    break;\n                case 'm':\n                    this.toggleMicroscope();\n                    break;\n                case 'e':\n                    this.toggleConceptExplainer();\n                    break;\n                case 's':\n                    if (e.ctrlKey || e.metaKey) {\n                        e.preventDefault();\n                        this.saveState();\n                    }\n                    break;\n                case '1':\n                case '2':\n                case '3':\n                case '4':\n                case '5':\n                case '6':\n                    const viewIndex = parseInt(e.key) - 1;\n                    const views = ['architecture', 'attention', 'matrix', 'dataflow', 'gradient', '3d'];\n                    if (views[viewIndex]) {\n                        stateManager.set('ui.currentView', views[viewIndex]);\n                    }\n                    break;\n            }\n        });\n    }\n    \n    setupPerformanceMonitoring() {\n        // 监控性能并在研究模式下显示\n        let frameCount = 0;\n        let lastTime = performance.now();\n        \n        const updatePerformance = () => {\n            frameCount++;\n            const currentTime = performance.now();\n            \n            if (currentTime - lastTime >= 1000) {\n                const fps = Math.round(frameCount * 1000 / (currentTime - lastTime));\n                \n                // 更新FPS显示\n                const fpsElement = document.getElementById('fpsValue');\n                if (fpsElement) {\n                    fpsElement.textContent = fps;\n                }\n                \n                frameCount = 0;\n                lastTime = currentTime;\n            }\n            \n            requestAnimationFrame(updatePerformance);\n        };\n        \n        updatePerformance();\n    }\n    \n    setupStateSubscriptions() {\n        // UI状态订阅\n        stateManager.subscribe('ui.currentStep', (step) => {\n            this.updateStepDisplay(step);\n            this.updateProgressBar(step);\n            this.updateArchitectureTree(step);\n        });\n        \n        stateManager.subscribe('ui.isPlaying', (isPlaying) => {\n            this.updatePlayButton(isPlaying);\n        });\n        \n        stateManager.subscribe('ui.currentMode', (mode) => {\n            this.updateModeDisplay(mode);\n        });\n        \n        stateManager.subscribe('ui.currentView', (view) => {\n            this.updateViewDisplay(view);\n        });\n        \n        stateManager.subscribe('ui.playSpeed', (speed) => {\n            this.updateSpeedDisplay(speed);\n        });\n        \n        // 模型参数订阅\n        stateManager.subscribe('modelParams', (params) => {\n            this.updateParameterDisplays(params);\n            this.updateDimensionDisplay(params);\n            this.updateComplexityDisplay(params);\n        });\n        \n        // 数据状态订阅\n        stateManager.subscribe('data.attentionWeights', (weights) => {\n            this.updateMatrixDisplays('attentionMatrix', weights);\n        });\n        \n        stateManager.subscribe('data.Q', (Q) => {\n            this.updateMatrixDisplays('queryMatrix', Q, 4, 4);\n        });\n        \n        stateManager.subscribe('data.K', (K) => {\n            this.updateMatrixDisplays('keyMatrix', K, 4, 4);\n        });\n        \n        stateManager.subscribe('data.V', (V) => {\n            this.updateMatrixDisplays('valueMatrix', V, 4, 4);\n        });\n        \n        // 性能监控订阅\n        stateManager.subscribe('performance.fps', (fps) => {\n            const fpsElement = document.getElementById('fpsValue');\n            if (fpsElement) fpsElement.textContent = fps;\n        });\n        \n        stateManager.subscribe('performance.renderTime', (time) => {\n            const renderTimeElement = document.getElementById('renderTimeValue');\n            if (renderTimeElement) renderTimeElement.textContent = Math.round(time) + 'ms';\n        });\n    }\n    \n    initializeUI() {\n        // 初始化UI状态\n        this.updateParameterDisplays(stateManager.get('modelParams'));\n        this.updateStepDisplay(stateManager.get('ui.currentStep'));\n        this.updateSpeedDisplay(stateManager.get('ui.playSpeed'));\n        \n        // 启动计时器\n        this.startElapsedTimer();\n        \n        // 初始化工具提示\n        this.initializeTooltips();\n    }\n    \n    // ================== 事件处理方法 ==================\n    \n    togglePlay() {\n        const isPlaying = stateManager.get('ui.isPlaying');\n        stateManager.set('ui.isPlaying', !isPlaying);\n    }\n    \n    nextStep() {\n        const currentStep = stateManager.get('ui.currentStep');\n        const totalSteps = stateManager.get('ui.totalSteps');\n        \n        if (currentStep < totalSteps - 1) {\n            stateManager.set('ui.currentStep', currentStep + 1);\n        }\n    }\n    \n    previousStep() {\n        const currentStep = stateManager.get('ui.currentStep');\n        \n        if (currentStep > 0) {\n            stateManager.set('ui.currentStep', currentStep - 1);\n        }\n    }\n    \n    reset() {\n        stateManager.set('ui.currentStep', 0);\n        stateManager.set('ui.isPlaying', false);\n        stateManager.set('ui.selectedToken', 0);\n        \n        this.showNotification('系统已重置', 'success');\n    }\n    \n    updateParameter(paramName, value) {\n        stateManager.set(`modelParams.${paramName}`, value);\n        \n        // 实时反馈\n        this.showParameterFeedback(paramName, value);\n    }\n    \n    loadPreset(preset) {\n        const presets = {\n            small: { dModel: 256, numHeads: 4, dff: 1024 },\n            base: { dModel: 512, numHeads: 8, dff: 2048 },\n            large: { dModel: 1024, numHeads: 16, dff: 4096 }\n        };\n        \n        const config = presets[preset];\n        if (config) {\n            stateManager.set('modelParams', config);\n            this.showNotification(`已加载${preset}预设配置`, 'info');\n        }\n    }\n    \n    jumpToLayer(layer) {\n        const layerSteps = {\n            embedding: 0,\n            attention: 3,\n            norm1: 9,\n            ffn: 10,\n            norm2: 13\n        };\n        \n        const step = layerSteps[layer];\n        if (step !== undefined) {\n            stateManager.set('ui.currentStep', step);\n        }\n    }\n    \n    handleMatrixCellHover(cell, matrixType) {\n        const row = parseInt(cell.dataset.row);\n        const col = parseInt(cell.dataset.col);\n        \n        if (isNaN(row) || isNaN(col)) return;\n        \n        this.highlightMatrixRowCol(matrixType, row, col);\n        this.showComputationDetails(matrixType, row, col);\n    }\n    \n    handleMatrixCellClick(cell, matrixType) {\n        const row = parseInt(cell.dataset.row);\n        const col = parseInt(cell.dataset.col);\n        \n        // 显示详细的计算过程\n        this.showDetailedComputation(matrixType, row, col);\n    }\n    \n    handleTokenClick(tokenIndex) {\n        stateManager.set('ui.selectedToken', tokenIndex);\n        \n        // 更新UI\n        this.updateSelectedToken(tokenIndex);\n        \n        // 触发token追踪动画\n        this.triggerTokenTracking(tokenIndex);\n    }\n    \n    // ================== UI更新方法 ==================\n    \n    updateStepDisplay(step) {\n        const stepElement = this.elements.get('currentStepText');\n        const totalSteps = stateManager.get('ui.totalSteps');\n        \n        if (stepElement) {\n            stepElement.textContent = `${step + 1} / ${totalSteps}`;\n        }\n    }\n    \n    updateProgressBar(step) {\n        const progressFill = this.elements.get('progressFill');\n        const totalSteps = stateManager.get('ui.totalSteps');\n        \n        if (progressFill) {\n            const percentage = ((step + 1) / totalSteps) * 100;\n            progressFill.style.width = `${percentage}%`;\n        }\n    }\n    \n    updatePlayButton(isPlaying) {\n        const playBtn = this.elements.get('playBtn');\n        if (!playBtn) return;\n        \n        const span = playBtn.querySelector('span');\n        if (span) {\n            span.textContent = isPlaying ? '⏸' : '▶';\n        }\n        \n        const text = playBtn.childNodes[playBtn.childNodes.length - 1];\n        if (text && text.nodeType === Node.TEXT_NODE) {\n            text.textContent = isPlaying ? ' 暂停' : ' 播放';\n        }\n        \n        playBtn.classList.toggle('play', !isPlaying);\n        playBtn.classList.toggle('pause', isPlaying);\n    }\n    \n    updateArchitectureTree(step) {\n        const treeNodes = this.elements.get('treeNodes');\n        if (!treeNodes) return;\n        \n        const stepToLayer = {\n            0: 'embedding', 1: 'embedding', 2: 'embedding',\n            3: 'attention', 4: 'attention', 5: 'attention',\n            6: 'attention', 7: 'attention', 8: 'attention',\n            9: 'norm1', 10: 'ffn', 11: 'ffn', 12: 'ffn',\n            13: 'norm2', 14: 'output'\n        };\n        \n        const activeLayer = stepToLayer[step];\n        \n        treeNodes.forEach(node => {\n            const layer = node.dataset.layer;\n            const isActive = layer === activeLayer;\n            const isCompleted = Object.keys(stepToLayer)\n                .filter(s => parseInt(s) < step)\n                .some(s => stepToLayer[s] === layer);\n            \n            node.classList.toggle('active', isActive);\n            node.classList.toggle('completed', isCompleted);\n        });\n    }\n    \n    updateParameterDisplays(params) {\n        // 更新滑块值\n        const sliders = ['dModel', 'numHeads', 'dff'];\n        sliders.forEach(param => {\n            const slider = this.elements.get(`${param}Slider`);\n            const valueElement = this.elements.get(`${param}Value`);\n            \n            if (slider) slider.value = params[param];\n            if (valueElement) valueElement.textContent = params[param];\n        });\n        \n        // 更新滑块进度显示\n        this.updateSliderProgress('dModelSlider', params.dModel, 64, 1024);\n        this.updateSliderProgress('numHeadsSlider', params.numHeads, 1, 16);\n        this.updateSliderProgress('dffSlider', params.dff, 256, 4096);\n    }\n    \n    updateSliderProgress(sliderId, value, min, max) {\n        const slider = this.elements.get(sliderId);\n        if (!slider) return;\n        \n        const progress = ((value - min) / (max - min)) * 100;\n        slider.style.setProperty('--progress', `${progress}%`);\n    }\n    \n    updateDimensionDisplay(params) {\n        const { dModel, seqLength } = params;\n        \n        const elements = {\n            inputShape: `[${seqLength}, ${dModel}]`,\n            currentShape: `[${seqLength}, ${dModel}]`,\n            outputShape: `[${seqLength}, ${dModel}]`\n        };\n        \n        Object.entries(elements).forEach(([id, value]) => {\n            const element = this.elements.get(id);\n            if (element) element.textContent = value;\n        });\n        \n        // 更新维度流图\n        this.updateDimensionFlowChart(params);\n    }\n    \n    updateDimensionFlowChart(params) {\n        const chart = this.elements.get('dimensionFlowChart');\n        if (!chart) return;\n        \n        const { dModel, seqLength, numHeads } = params;\n        const headDim = Math.floor(dModel / numHeads);\n        \n        chart.innerHTML = `\n            <div style=\"text-align: center; color: #94a3b8; font-size: 11px; line-height: 1.5;\">\n                Input [${seqLength}×${dModel}] <br>\n                ↓ <br>\n                Q,K,V [${seqLength}×${headDim}] × ${numHeads} heads <br>\n                ↓ <br>\n                Attention [${seqLength}×${seqLength}] <br>\n                ↓ <br>\n                Output [${seqLength}×${dModel}]\n            </div>\n        `;\n    }\n    \n    updateComplexityDisplay(params) {\n        const { seqLength, dModel } = params;\n        const complexityElement = this.elements.get('complexityText');\n        \n        if (complexityElement) {\n            complexityElement.textContent = `O(${seqLength}²·${dModel})`;\n        }\n    }\n    \n    updateSpeedDisplay(speed) {\n        const speedValue = this.elements.get('speedValue');\n        const speedSlider = this.elements.get('speedSlider');\n        \n        if (speedValue) speedValue.textContent = speed + '×';\n        if (speedSlider) speedSlider.value = speed;\n    }\n    \n    updateMatrixDisplays(matrixId, data, maxRows = 5, maxCols = 5) {\n        const container = this.elements.get(matrixId);\n        if (!container || !data) return;\n        \n        container.innerHTML = '';\n        \n        const rows = Math.min(maxRows, data.length);\n        const cols = Math.min(maxCols, data[0]?.length || 0);\n        \n        for (let i = 0; i < rows; i++) {\n            for (let j = 0; j < cols; j++) {\n                const cell = document.createElement('div');\n                cell.className = 'matrix-cell';\n                cell.dataset.row = i;\n                cell.dataset.col = j;\n                \n                const value = data[i] && data[i][j] !== undefined ? data[i][j] : 0;\n                cell.textContent = typeof value === 'number' ? value.toFixed(3) : value;\n                \n                // 数据驱动的颜色映射\n                const intensity = Math.abs(value);\n                const hue = value >= 0 ? 240 : 0; // 蓝色为正，红色为负\n                cell.style.background = `hsla(${hue}, 70%, 60%, ${Math.min(intensity, 1) * 0.3})`;\n                \n                container.appendChild(cell);\n            }\n        }\n        \n        // 更新网格模板\n        container.style.gridTemplateColumns = `repeat(${cols}, 1fr)`;\n    }\n    \n    updateSelectedToken(tokenIndex) {\n        const tokenItems = this.elements.get('tokenItems');\n        if (!tokenItems) return;\n        \n        tokenItems.forEach((item, index) => {\n            item.classList.toggle('selected', index === tokenIndex);\n        });\n    }\n    \n    // ================== 工具方法 ==================\n    \n    addClickListener(elementId, handler) {\n        const element = this.elements.get(elementId);\n        if (element) {\n            element.addEventListener('click', handler);\n        }\n    }\n    \n    addInputListener(elementId, handler) {\n        const element = this.elements.get(elementId);\n        if (element) {\n            element.addEventListener('input', (e) => handler(e.target.value));\n        }\n    }\n    \n    updateActiveButton(buttons, activeButton) {\n        buttons.forEach(btn => btn.classList.remove('active'));\n        activeButton.classList.add('active');\n    }\n    \n    debounce(func, wait) {\n        return (...args) => {\n            const key = func.name || 'anonymous';\n            clearTimeout(this.debounceTimers.get(key));\n            this.debounceTimers.set(key, setTimeout(() => func.apply(this, args), wait));\n        };\n    }\n    \n    showNotification(message, type = 'info', duration = 3000) {\n        const notification = document.createElement('div');\n        notification.className = `notification notification-${type}`;\n        notification.textContent = message;\n        \n        // 样式映射\n        const styles = {\n            success: '#10b981',\n            warning: '#f59e0b', \n            error: '#ef4444',\n            info: '#3b82f6'\n        };\n        \n        notification.style.cssText = `\n            position: fixed;\n            top: 80px;\n            right: 20px;\n            padding: 15px 20px;\n            background: ${styles[type] || styles.info};\n            color: white;\n            border-radius: 8px;\n            font-size: 14px;\n            z-index: 10000;\n            animation: slideInRight 0.3s ease-out;\n            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);\n        `;\n        \n        document.body.appendChild(notification);\n        \n        setTimeout(() => {\n            notification.style.animation = 'slideOutRight 0.3s ease-out';\n            setTimeout(() => {\n                if (notification.parentNode) {\n                    document.body.removeChild(notification);\n                }\n            }, 300);\n        }, duration);\n    }\n    \n    showParameterFeedback(paramName, value) {\n        const effects = {\n            dModel: () => {\n                const flops = this.calculateFlops({ dModel: value });\n                this.showNotification(`模型维度: ${value}, 计算量: ${(flops/1e6).toFixed(1)}M FLOPs`, 'info', 2000);\n            },\n            numHeads: () => {\n                this.showNotification(`注意力头数: ${value}, 并行度提升`, 'info', 2000);\n            },\n            dff: () => {\n                this.showNotification(`FFN维度: ${value}, 模型容量变化`, 'info', 2000);\n            }\n        };\n        \n        effects[paramName]?.();\n    }\n    \n    calculateFlops(params) {\n        const { dModel = 512, seqLength = 5, dff = 2048 } = params;\n        return seqLength * seqLength * dModel + seqLength * dModel * dff * 2;\n    }\n    \n    startElapsedTimer() {\n        const startTime = Date.now();\n        const elapsedElement = this.elements.get('elapsedTime');\n        \n        if (!elapsedElement) return;\n        \n        const updateTimer = () => {\n            const elapsed = Date.now() - startTime;\n            const minutes = Math.floor(elapsed / 60000);\n            const seconds = Math.floor((elapsed % 60000) / 1000);\n            \n            elapsedElement.textContent = \n                `${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}`;\n        };\n        \n        updateTimer();\n        setInterval(updateTimer, 1000);\n    }\n    \n    initializeTooltips() {\n        // 为重要的UI元素添加工具提示\n        const tooltips = {\n            'playBtn': '播放/暂停动画演示',\n            'resetBtn': '重置到初始状态',\n            'microscopeBtn': '显示计算显微镜',\n            'dModelSlider': '调整模型维度大小',\n            'numHeadsSlider': '调整注意力头数量',\n            'speedSlider': '调整播放速度'\n        };\n        \n        Object.entries(tooltips).forEach(([elementId, tooltip]) => {\n            const element = this.elements.get(elementId);\n            if (element) {\n                element.title = tooltip;\n            }\n        });\n    }\n    \n    // ================== 高级交互 ==================\n    \n    toggleMicroscope() {\n        const microscope = this.elements.get('computationMicroscope');\n        if (microscope) {\n            microscope.classList.toggle('visible');\n            stateManager.set('ui.showMicroscope', microscope.classList.contains('visible'));\n        }\n    }\n    \n    toggleConceptExplainer() {\n        const explainer = this.elements.get('conceptExplainer');\n        if (explainer) {\n            explainer.classList.toggle('visible');\n            stateManager.set('ui.showConceptExplainer', explainer.classList.contains('visible'));\n        }\n    }\n    \n    showHelp() {\n        const helpContent = `\n🎯 Transformer 可视化系统使用指南\n\n⌨️ 键盘快捷键:\n• 空格键: 播放/暂停\n• 左/右箭头: 上一步/下一步\n• R: 重置系统\n• M: 显示/隐藏计算显微镜\n• E: 显示/隐藏概念解释器\n• H: 显示此帮助\n• 1-6: 快速切换视图\n\n🖱️ 鼠标操作:\n• 点击矩阵单元格: 查看计算细节\n• 点击Token: 追踪其处理过程\n• 拖动参数滑块: 实时调整模型\n• 3D视图中拖拽: 旋转视角\n\n📊 参数调整:\n• d_model: 模型维度\n• num_heads: 注意力头数\n• d_ff: 前馈网络维度\n        `;\n        \n        alert(helpContent);\n    }\n    \n    skipTutorial() {\n        const overlay = this.elements.get('tutorialOverlay');\n        if (overlay) {\n            overlay.classList.remove('active');\n            stateManager.set('tutorial.hasSkipped', true);\n        }\n    }\n    \n    nextTutorialStep() {\n        // 教程步骤逻辑\n        console.log('Next tutorial step');\n    }\n    \n    handleResize() {\n        // 处理窗口大小变化\n        this.updateMatrixDisplays('attentionMatrix', stateManager.get('data.attentionWeights'));\n    }\n    \n    saveState() {\n        // 保存当前状态\n        const state = stateManager.getSnapshot();\n        localStorage.setItem('transformerVizState', JSON.stringify(state));\n        this.showNotification('状态已保存', 'success');\n    }\n    \n    dispose() {\n        // 清理事件监听器和定时器\n        this.debounceTimers.forEach(timer => clearTimeout(timer));\n        this.debounceTimers.clear();\n        this.elements.clear();\n    }\n}