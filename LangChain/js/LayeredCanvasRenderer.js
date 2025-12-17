/**
 * 分层Canvas渲染系统
 * 通过分离静态和动态内容来优化渲染性能
 */

import stateManager from './StateManager.js';

export default class LayeredCanvasRenderer {
    constructor() {
        this.layers = new Map();
        this.offscreenCanvases = new Map();
        this.isInitialized = false;
        this.currentView = 'architecture';
        this.needsRedraw = new Set();
        
        // 性能监控
        this.frameCount = 0;
        this.lastFrameTime = 0;
        this.renderTimes = [];
        
        // 动画状态
        this.animations = [];
        this.particles = [];
        this.isPlaying = false;
        this.playSpeed = 1;
        
        // 缓存的渲染内容
        this.cachedStaticContent = new Map();
        this.staticContentDirty = true;
        
        this.init();
    }
    
    init() {
        this.setupCanvasLayers();
        this.setupOffscreenCanvases();
        this.setupEventListeners();
        this.isInitialized = true;
        
        console.log('✅ Layered Canvas Renderer initialized');
    }
    
    setupCanvasLayers() {
        const layerConfigs = [
            { id: 'background', element: 'backgroundCanvas', zIndex: 1, static: true },
            { id: 'content', element: 'contentCanvas', zIndex: 2, static: false },
            { id: 'animation', element: 'animationCanvas', zIndex: 4, static: false }
        ];
        
        layerConfigs.forEach(config => {
            const canvas = document.getElementById(config.element);
            if (!canvas) {
                console.warn(`Canvas element ${config.element} not found`);
                return;
            }
            
            const ctx = canvas.getContext('2d', {
                alpha: true,
                desynchronized: true, // 性能优化
                willReadFrequently: false // 声明不会频繁读取
            });
            
            // 设置Canvas属性
            this.setupCanvas(canvas, ctx);
            
            const layer = {
                canvas,
                ctx,
                config,
                needsRedraw: true,
                lastRenderTime: 0,
                renderContent: null
            };
            
            this.layers.set(config.id, layer);
        });
    }
    
    setupCanvas(canvas, ctx) {
        const rect = canvas.parentElement.getBoundingClientRect();
        const dpr = Math.min(window.devicePixelRatio, 2);
        
        canvas.width = rect.width * dpr;
        canvas.height = rect.height * dpr;
        canvas.style.width = rect.width + 'px';
        canvas.style.height = rect.height + 'px';
        
        ctx.scale(dpr, dpr);
        
        // 优化设置
        ctx.imageSmoothingEnabled = true;
        ctx.imageSmoothingQuality = 'high';
        ctx.lineCap = 'round';
        ctx.lineJoin = 'round';
        
        // 性能优化
        ctx.willReadFrequently = false;
    }
    
    setupOffscreenCanvases() {
        // 创建离屏Canvas用于预渲染静态内容
        const offscreenConfigs = [
            'architecture_static',
            'attention_heatmap',
            'matrix_background',
            'dataflow_background'
        ];
        
        offscreenConfigs.forEach(id => {
            if (typeof OffscreenCanvas !== 'undefined') {
                // 支持OffscreenCanvas的浏览器
                const offscreenCanvas = new OffscreenCanvas(800, 600);
                const ctx = offscreenCanvas.getContext('2d');
                this.offscreenCanvases.set(id, { canvas: offscreenCanvas, ctx });
            } else {
                // 回退到普通Canvas
                const canvas = document.createElement('canvas');
                canvas.width = 800;
                canvas.height = 600;
                const ctx = canvas.getContext('2d');
                this.offscreenCanvases.set(id, { canvas, ctx });
            }
        });
    }
    
    setupEventListeners() {
        stateManager.subscribe('ui.currentView', (view) => {
            this.handleViewChange(view);
        });
        
        stateManager.subscribe('ui.currentStep', (step) => {
            this.markLayersForRedraw(['content', 'animation']);
        });
        
        stateManager.subscribe('ui.isPlaying', (isPlaying) => {
            this.isPlaying = isPlaying;
            if (isPlaying) {
                this.startRenderLoop();
            }
        });
        
        stateManager.subscribe('ui.playSpeed', (speed) => {
            this.playSpeed = speed;
        });
        
        stateManager.subscribe('modelParams', () => {
            this.staticContentDirty = true;
            this.markLayersForRedraw(['background', 'content']);
        });
        
        window.addEventListener('resize', () => this.handleResize());
    }
    
    handleViewChange(view) {
        this.currentView = view;
        this.staticContentDirty = true;
        this.markAllLayersForRedraw();
        
        // 根据视图显示/隐藏相应的Canvas
        this.updateLayerVisibility();
    }
    
    updateLayerVisibility() {
        this.layers.forEach((layer, id) => {
            const shouldShow = this.shouldShowLayer(id, this.currentView);
            layer.canvas.style.display = shouldShow ? 'block' : 'none';
        });
    }
    
    shouldShowLayer(layerId, view) {
        const layerViewMap = {
            background: ['architecture', 'attention', 'matrix', 'dataflow', 'gradient'],
            content: ['architecture', 'attention', 'matrix', 'dataflow', 'gradient'],
            animation: ['architecture', 'attention', 'dataflow']
        };
        
        return layerViewMap[layerId]?.includes(view) ?? false;
    }
    
    // ================== 渲染方法 ==================
    
    render() {
        if (!this.isInitialized) return;
        
        const startTime = performance.now();
        let hasRendered = false;
        
        // 按层级顺序渲染
        const renderOrder = ['background', 'content', 'animation'];
        
        renderOrder.forEach(layerId => {
            const layer = this.layers.get(layerId);
            if (!layer || !this.shouldShowLayer(layerId, this.currentView)) return;
            
            if (layer.needsRedraw || this.needsRedraw.has(layerId)) {
                this.renderLayer(layerId);
                layer.needsRedraw = false;
                this.needsRedraw.delete(layerId);
                hasRendered = true;
            }
        });
        
        // 性能监控
        if (hasRendered) {
            const renderTime = performance.now() - startTime;
            this.updatePerformanceMetrics(renderTime);
        }
        
        return hasRendered;
    }
    
    renderLayer(layerId) {
        const layer = this.layers.get(layerId);
        if (!layer) return;
        
        const { ctx, config } = layer;
        
        // 清除画布
        ctx.clearRect(0, 0, layer.canvas.width / window.devicePixelRatio, 
                      layer.canvas.height / window.devicePixelRatio);
        
        // 根据层类型和当前视图渲染
        switch (layerId) {
            case 'background':
                this.renderBackground(ctx);
                break;
            case 'content':
                this.renderContent(ctx);
                break;
            case 'animation':
                this.renderAnimations(ctx);
                break;
        }
        
        layer.lastRenderTime = performance.now();
    }
    
    renderBackground(ctx) {
        // 使用缓存的静态内容
        if (this.staticContentDirty || !this.cachedStaticContent.has('background')) {
            this.generateStaticBackground();
            this.staticContentDirty = false;
        }
        
        const cachedContent = this.cachedStaticContent.get('background');
        if (cachedContent) {
            ctx.drawImage(cachedContent, 0, 0);
        }
        
        // 绘制网格和坐标轴
        this.drawGrid(ctx);
        this.drawAxes(ctx);
    }
    
    renderContent(ctx) {
        switch (this.currentView) {
            case 'architecture':
                this.renderArchitectureView(ctx);
                break;
            case 'attention':
                this.renderAttentionView(ctx);
                break;
            case 'matrix':
                this.renderMatrixView(ctx);
                break;
            case 'dataflow':
                this.renderDataFlowView(ctx);
                break;
            case 'gradient':
                this.renderGradientView(ctx);
                break;
        }
    }
    
    renderAnimations(ctx) {
        if (!this.isPlaying) return;
        
        // 渲染粒子系统
        this.renderParticles(ctx);
        
        // 渲染数据流动画
        this.renderDataFlowAnimations(ctx);
        
        // 渲染注意力流动画
        this.renderAttentionFlows(ctx);
    }
    
    // ================== 具体视图渲染 ==================
    
    renderArchitectureView(ctx) {
        const centerX = ctx.canvas.width / (2 * window.devicePixelRatio);
        const centerY = ctx.canvas.height / (2 * window.devicePixelRatio);
        const layerHeight = 60;
        const layerSpacing = 80;
        
        const layers = [
            { name: '输入嵌入', color: '#10b981', y: centerY - 160 },
            { name: '多头注意力', color: '#6366f1', y: centerY - 80 },
            { name: '残差&归一化', color: '#ec4899', y: centerY },
            { name: '前馈网络', color: '#8b5cf6', y: centerY + 80 },
            { name: '输出', color: '#f59e0b', y: centerY + 160 }
        ];
        
        const currentStep = stateManager.get('ui.currentStep');
        const stepToLayer = [0, 0, 0, 1, 1, 1, 1, 1, 1, 2, 3, 3, 3, 2, 4];
        const activeLayerIndex = stepToLayer[currentStep] || 0;
        
        layers.forEach((layer, index) => {
            const isActive = index === activeLayerIndex;
            this.drawArchitectureLayer(ctx, centerX, layer.y, 300, layerHeight, layer, isActive);
            
            // 绘制连接线
            if (index < layers.length - 1) {
                this.drawConnection(ctx, centerX, layer.y + layerHeight/2, 
                                   centerX, layers[index + 1].y - layerHeight/2);
            }
        });
    }
    
    renderAttentionView(ctx) {
        const tokens = stateManager.get('data.tokens') || ['The', 'cat', 'sat', 'on', 'mat'];
        const attentionWeights = stateManager.get('data.attentionWeights');
        
        if (!attentionWeights) {
            // 显示加载状态
            this.drawLoadingState(ctx, '正在计算注意力权重...');
            return;
        }
        
        const centerX = ctx.canvas.width / (2 * window.devicePixelRatio);
        const centerY = ctx.canvas.height / (2 * window.devicePixelRatio);
        const cellSize = 60;
        const matrixSize = tokens.length;
        
        const startX = centerX - (matrixSize * cellSize) / 2;
        const startY = centerY - (matrixSize * cellSize) / 2;
        
        // 绘制注意力热力图
        this.drawAttentionHeatmap(ctx, startX, startY, cellSize, attentionWeights, tokens);
    }
    
    renderMatrixView(ctx) {
        const centerX = ctx.canvas.width / (2 * window.devicePixelRatio);
        const centerY = ctx.canvas.height / (2 * window.devicePixelRatio);
        
        // 绘制矩阵乘法可视化
        this.drawMatrixMultiplication(ctx, centerX, centerY);
    }
    
    renderDataFlowView(ctx) {
        const tokens = stateManager.get('data.tokens') || [];
        const layers = ['Embedding', 'Attention', 'FFN', 'Output'];
        
        // 绘制数据流图
        this.drawDataFlowDiagram(ctx, tokens, layers);
    }
    
    renderGradientView(ctx) {
        // 绘制梯度流
        this.drawGradientFlow(ctx);
    }
    
    // ================== 绘制工具方法 ==================
    
    drawArchitectureLayer(ctx, x, y, width, height, layer, isActive) {
        ctx.save();
        
        // 设置阴影
        if (isActive) {
            ctx.shadowColor = layer.color;
            ctx.shadowBlur = 20;
        }
        
        // 绘制渐变背景
        const gradient = ctx.createLinearGradient(x - width/2, y, x + width/2, y);
        gradient.addColorStop(0, layer.color + '40');
        gradient.addColorStop(0.5, layer.color + '80');
        gradient.addColorStop(1, layer.color + '40');
        
        ctx.fillStyle = gradient;
        ctx.fillRect(x - width/2, y - height/2, width, height);
        
        // 绘制边框
        ctx.strokeStyle = isActive ? layer.color : layer.color + '60';
        ctx.lineWidth = isActive ? 3 : 2;
        ctx.strokeRect(x - width/2, y - height/2, width, height);
        
        // 绘制文字
        ctx.shadowBlur = 0;
        ctx.fillStyle = '#f8fafc';
        ctx.font = isActive ? 'bold 18px -apple-system' : 'bold 16px -apple-system';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.fillText(layer.name, x, y);
        
        ctx.restore();
    }
    
    drawConnection(ctx, x1, y1, x2, y2) {
        ctx.save();
        
        ctx.strokeStyle = 'rgba(99, 102, 241, 0.3)';
        ctx.lineWidth = 2;
        ctx.setLineDash([5, 5]);
        
        ctx.beginPath();
        ctx.moveTo(x1, y1);
        ctx.lineTo(x2, y2);
        ctx.stroke();
        
        // 绘制箭头
        const angle = Math.atan2(y2 - y1, x2 - x1);
        const arrowSize = 8;
        
        ctx.setLineDash([]);
        ctx.fillStyle = 'rgba(99, 102, 241, 0.6)';
        ctx.save();
        ctx.translate(x2, y2);
        ctx.rotate(angle - Math.PI/2);
        
        ctx.beginPath();
        ctx.moveTo(0, 0);
        ctx.lineTo(-arrowSize/2, -arrowSize);
        ctx.lineTo(arrowSize/2, -arrowSize);
        ctx.closePath();
        ctx.fill();
        
        ctx.restore();
        ctx.restore();
    }
    
    drawAttentionHeatmap(ctx, startX, startY, cellSize, weights, tokens) {
        const selectedToken = stateManager.get('ui.selectedToken') || 0;
        
        // 绘制标签
        ctx.font = 'bold 14px -apple-system';
        ctx.fillStyle = '#cbd5e1';
        
        tokens.forEach((token, i) => {
            // 顶部标签
            ctx.save();
            ctx.translate(startX + i * cellSize + cellSize/2, startY - 20);
            ctx.rotate(-Math.PI / 6);
            ctx.textAlign = 'left';
            ctx.fillText(token, 0, 0);
            ctx.restore();
            
            // 左侧标签
            ctx.textAlign = 'right';
            ctx.fillText(token, startX - 10, startY + i * cellSize + cellSize/2);
        });
        
        // 绘制权重单元格
        for (let i = 0; i < weights.length; i++) {
            for (let j = 0; j < weights[i].length; j++) {
                const weight = weights[i][j];
                const x = startX + j * cellSize;
                const y = startY + i * cellSize;
                
                // 使用更丰富的颜色映射
                const hue = 240 + (1 - weight) * 60; // 从蓝色到紫色
                ctx.fillStyle = `hsla(${hue}, 70%, 60%, ${weight})`;
                ctx.fillRect(x, y, cellSize - 2, cellSize - 2);
                
                // 权重值
                ctx.fillStyle = weight > 0.5 ? '#0f172a' : '#f8fafc';
                ctx.font = '12px monospace';
                ctx.textAlign = 'center';
                ctx.textBaseline = 'middle';
                ctx.fillText(weight.toFixed(2), x + cellSize/2, y + cellSize/2);
                
                // 高亮选中的token
                if (i === selectedToken || j === selectedToken) {
                    ctx.strokeStyle = '#f59e0b';
                    ctx.lineWidth = 3;
                    ctx.strokeRect(x, y, cellSize - 2, cellSize - 2);
                }
            }
        }
    }
    
    drawGrid(ctx) {
        ctx.save();
        ctx.strokeStyle = 'rgba(100, 116, 139, 0.1)';
        ctx.lineWidth = 1;
        
        const width = ctx.canvas.width / window.devicePixelRatio;
        const height = ctx.canvas.height / window.devicePixelRatio;
        const gridSize = 50;
        
        for (let x = 0; x <= width; x += gridSize) {
            ctx.beginPath();
            ctx.moveTo(x, 0);
            ctx.lineTo(x, height);
            ctx.stroke();
        }
        
        for (let y = 0; y <= height; y += gridSize) {
            ctx.beginPath();
            ctx.moveTo(0, y);
            ctx.lineTo(width, y);
            ctx.stroke();
        }
        
        ctx.restore();
    }
    
    drawAxes(ctx) {
        // 简单的坐标轴绘制
        ctx.save();
        ctx.strokeStyle = 'rgba(148, 163, 184, 0.3)';
        ctx.lineWidth = 2;
        
        const width = ctx.canvas.width / window.devicePixelRatio;
        const height = ctx.canvas.height / window.devicePixelRatio;
        const centerX = width / 2;
        const centerY = height / 2;
        
        // X轴
        ctx.beginPath();
        ctx.moveTo(0, centerY);
        ctx.lineTo(width, centerY);
        ctx.stroke();
        
        // Y轴
        ctx.beginPath();
        ctx.moveTo(centerX, 0);
        ctx.lineTo(centerX, height);
        ctx.stroke();
        
        ctx.restore();
    }
    
    drawLoadingState(ctx, message) {
        const centerX = ctx.canvas.width / (2 * window.devicePixelRatio);
        const centerY = ctx.canvas.height / (2 * window.devicePixelRatio);
        
        ctx.save();
        ctx.fillStyle = '#6366f1';
        ctx.font = '18px -apple-system';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.fillText(message, centerX, centerY);
        ctx.restore();
    }
    
    // ================== 动画渲染 ==================
    
    renderParticles(ctx) {
        this.particles.forEach(particle => {
            ctx.save();
            
            ctx.globalAlpha = particle.opacity;
            ctx.fillStyle = particle.color;
            ctx.shadowColor = particle.color;
            ctx.shadowBlur = 10;
            
            ctx.beginPath();
            ctx.arc(particle.x, particle.y, particle.size, 0, Math.PI * 2);
            ctx.fill();
            
            ctx.restore();
        });
    }
    
    renderDataFlowAnimations(ctx) {
        // 实现数据流动画
        const currentTime = Date.now();
        
        // 更新和渲染流动粒子
        this.updateFlowParticles(currentTime);
        
        this.particles.filter(p => p.type === 'flow').forEach(particle => {
            this.drawFlowParticle(ctx, particle);
        });
    }
    
    renderAttentionFlows(ctx) {
        const attentionFlows = stateManager.get('data.attentionFlows') || [];
        
        attentionFlows.forEach(flow => {
            this.drawAttentionFlow(ctx, flow);
        });
    }
    
    // ================== 性能优化 ==================
    
    generateStaticBackground() {
        const offscreen = this.offscreenCanvases.get('architecture_static');
        if (!offscreen) return;
        
        const { ctx } = offscreen;
        ctx.clearRect(0, 0, offscreen.canvas.width, offscreen.canvas.height);
        
        // 在离屏Canvas上绘制静态内容
        this.drawGrid(ctx);
        this.drawAxes(ctx);
        
        // 缓存结果
        this.cachedStaticContent.set('background', offscreen.canvas);
    }
    
    markLayersForRedraw(layerIds) {
        layerIds.forEach(id => {
            this.needsRedraw.add(id);
            const layer = this.layers.get(id);
            if (layer) {
                layer.needsRedraw = true;
            }
        });
    }
    
    markAllLayersForRedraw() {
        this.layers.forEach((layer, id) => {
            this.markLayersForRedraw([id]);
        });
    }
    
    // ================== 渲染循环 ==================
    
    startRenderLoop() {
        if (this.renderLoopId) return;
        
        const render = () => {
            const hasRendered = this.render();
            
            // 更新粒子和动画
            this.updateAnimations();
            
            // 如果有动画或者在播放状态，继续渲染
            if (this.isPlaying || this.animations.length > 0 || this.particles.length > 0) {
                this.renderLoopId = requestAnimationFrame(render);
            } else {
                this.renderLoopId = null;
            }
        };
        
        render();
    }
    
    stopRenderLoop() {
        if (this.renderLoopId) {
            cancelAnimationFrame(this.renderLoopId);
            this.renderLoopId = null;
        }
    }
    
    updateAnimations() {
        const currentTime = Date.now();
        const deltaTime = this.lastAnimationTime ? currentTime - this.lastAnimationTime : 0;
        this.lastAnimationTime = currentTime;
        
        // 更新粒子
        this.updateParticles(deltaTime);
        
        // 清理已完成的动画
        this.animations = this.animations.filter(anim => anim.progress < 1);
        this.particles = this.particles.filter(p => p.life > 0);
        
        // 如果有动画变化，标记动画层需要重绘
        if (this.animations.length > 0 || this.particles.length > 0) {
            this.markLayersForRedraw(['animation']);
        }
    }
    
    updateParticles(deltaTime) {
        this.particles.forEach(particle => {
            particle.x += particle.vx * deltaTime * 0.001 * this.playSpeed;
            particle.y += particle.vy * deltaTime * 0.001 * this.playSpeed;
            particle.life -= deltaTime * 0.001;
            particle.opacity = Math.max(0, particle.life / particle.maxLife);
        });
    }
    
    // ================== 性能监控 ==================
    
    updatePerformanceMetrics(renderTime) {
        this.renderTimes.push(renderTime);
        
        if (this.renderTimes.length > 60) {
            this.renderTimes.shift();
        }
        
        const avgRenderTime = this.renderTimes.reduce((a, b) => a + b, 0) / this.renderTimes.length;
        
        stateManager.set('performance.renderTime', Math.round(avgRenderTime), { saveHistory: false });
    }
    
    // ================== 公共方法 ==================
    
    handleResize() {
        this.layers.forEach(layer => {
            this.setupCanvas(layer.canvas, layer.ctx);
        });
        
        // 重新生成静态内容
        this.staticContentDirty = true;
        this.markAllLayersForRedraw();
    }
    
    addParticle(config) {
        const particle = {
            x: config.x || 0,
            y: config.y || 0,
            vx: config.vx || 0,
            vy: config.vy || 0,
            size: config.size || 2,
            color: config.color || '#ffffff',
            life: config.life || 1000,
            maxLife: config.life || 1000,
            opacity: 1,
            type: config.type || 'default',
            ...config
        };
        
        this.particles.push(particle);
        this.startRenderLoop();
    }
    
    clearAnimations() {
        this.animations = [];
        this.particles = [];
        this.markLayersForRedraw(['animation']);
    }
    
    dispose() {
        this.stopRenderLoop();
        this.layers.clear();
        this.offscreenCanvases.clear();
        this.animations = [];
        this.particles = [];
        this.cachedStaticContent.clear();
    }
}