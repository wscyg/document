/**
 * 集中式状态管理系统
 * 基于观察者模式，实现响应式状态管理
 */

class StateManager {
    constructor() {
        this.state = {
            // 模型参数
            modelParams: {
                dModel: 512,
                numHeads: 8,
                dff: 2048,
                seqLength: 5,
                vocabSize: 30000,
                dropout: 0.1,
                layers: 6
            },
            
            // UI状态
            ui: {
                currentMode: 'beginner',
                currentView: 'architecture',
                currentStep: 0,
                totalSteps: 20,
                isPlaying: false,
                playSpeed: 1,
                selectedToken: 0,
                showPerformanceOverlay: false,
                showMicroscope: false,
                showConceptExplainer: false
            },
            
            // 数据状态
            data: {
                tokens: ['The', 'cat', 'sat', 'on', 'mat'],
                tokenIds: [101, 234, 567, 890, 123],
                embeddings: null,
                positionEncodings: null,
                Q: null,
                K: null,
                V: null,
                attentionWeights: null,
                attentionOutput: null,
                layerOutputs: [],
                computationHistory: []
            },
            
            // 性能指标
            performance: {
                fps: 60,
                renderTime: 16,
                memoryUsage: 45,
                flops: 0,
                lastFrameTime: 0
            },
            
            // 教学状态
            tutorial: {
                isActive: false,
                currentStep: 0,
                totalSteps: 10,
                hasSkipped: false
            },
            
            // 学习进度
            learning: {
                completedSteps: new Set(),
                accuracy: 0,
                totalQuestions: 0,
                correctAnswers: 0,
                answerHistory: []
            }
        };
        
        // 观察者存储
        this.observers = new Map();
        
        // 中间件
        this.middlewares = [];
        
        // 历史状态（用于撤销/重做）
        this.history = [];
        this.historyIndex = -1;
        this.maxHistoryLength = 50;
        
        // 性能监控
        this.performanceTimer = null;
        
        this.initializePerformanceMonitoring();
    }
    
    /**
     * 订阅状态变化
     * @param {string|Array} paths - 状态路径
     * @param {Function} callback - 回调函数
     * @param {Object} options - 选项
     */
    subscribe(paths, callback, options = {}) {
        const pathArray = Array.isArray(paths) ? paths : [paths];
        const id = this.generateId();
        
        const observer = {
            id,
            paths: pathArray,
            callback,
            options: {
                immediate: false,
                deep: true,
                ...options
            }
        };
        
        pathArray.forEach(path => {
            if (!this.observers.has(path)) {
                this.observers.set(path, new Set());
            }
            this.observers.get(path).add(observer);
        });
        
        // 立即执行（如果需要）
        if (observer.options.immediate) {
            const values = pathArray.map(path => this.get(path));
            callback(values.length === 1 ? values[0] : values, undefined, path);
        }
        
        return () => this.unsubscribe(id);
    }
    
    /**
     * 取消订阅
     * @param {string} id - 观察者ID
     */
    unsubscribe(id) {
        for (const [path, observers] of this.observers.entries()) {
            const toRemove = Array.from(observers).filter(obs => obs.id === id);
            toRemove.forEach(obs => observers.delete(obs));
            
            if (observers.size === 0) {
                this.observers.delete(path);
            }
        }
    }
    
    /**
     * 获取状态值
     * @param {string} path - 状态路径，支持点号分隔
     */
    get(path) {
        return this.getValueByPath(this.state, path);
    }
    
    /**
     * 设置状态值
     * @param {string|Object} pathOrState - 状态路径或状态对象
     * @param {any} value - 新值
     * @param {Object} options - 选项
     */
    set(pathOrState, value, options = {}) {
        const changes = typeof pathOrState === 'string' 
            ? { [pathOrState]: value }
            : pathOrState;
            
        // 应用中间件
        const processedChanges = this.applyMiddlewares(changes, this.state);
        
        // 保存历史状态
        if (options.saveHistory !== false) {
            this.saveToHistory();
        }
        
        // 批量更新
        const updates = {};
        
        Object.entries(processedChanges).forEach(([path, newValue]) => {
            const oldValue = this.get(path);
            
            if (!this.isEqual(oldValue, newValue)) {
                this.setValueByPath(this.state, path, newValue);
                updates[path] = { oldValue, newValue };
            }
        });
        
        // 通知观察者
        this.notifyObservers(updates);
        
        return this;
    }
    
    /**
     * 更新状态（浅合并）
     * @param {string} path - 状态路径
     * @param {Object} updates - 更新对象
     */
    update(path, updates) {
        const current = this.get(path) || {};
        const merged = { ...current, ...updates };
        return this.set(path, merged);
    }
    
    /**
     * 删除状态
     * @param {string} path - 状态路径
     */
    delete(path) {
        const parent = this.getParentPath(path);
        const key = this.getKey(path);
        const parentObj = this.get(parent);
        
        if (parentObj && key in parentObj) {
            delete parentObj[key];
            this.notifyObservers({ [path]: { oldValue: undefined, newValue: undefined } });
        }
        
        return this;
    }
    
    /**
     * 添加中间件
     * @param {Function} middleware - 中间件函数
     */
    use(middleware) {
        this.middlewares.push(middleware);
        return this;
    }
    
    /**
     * 撤销
     */
    undo() {
        if (this.historyIndex > 0) {
            this.historyIndex--;
            this.state = this.deepClone(this.history[this.historyIndex]);
            this.notifyAllObservers();
        }
        return this;
    }
    
    /**
     * 重做
     */
    redo() {
        if (this.historyIndex < this.history.length - 1) {
            this.historyIndex++;
            this.state = this.deepClone(this.history[this.historyIndex]);
            this.notifyAllObservers();
        }
        return this;
    }
    
    /**
     * 重置到初始状态
     */
    reset() {
        if (this.history.length > 0) {
            this.state = this.deepClone(this.history[0]);
            this.historyIndex = 0;
            this.notifyAllObservers();
        }
        return this;
    }
    
    /**
     * 获取快照
     */
    getSnapshot() {
        return this.deepClone(this.state);
    }
    
    /**
     * 从快照恢复
     * @param {Object} snapshot - 快照
     */
    fromSnapshot(snapshot) {
        this.state = this.deepClone(snapshot);
        this.notifyAllObservers();
        return this;
    }
    
    /**
     * 批量操作
     * @param {Function} batchFn - 批量操作函数
     */
    batch(batchFn) {
        const originalNotify = this.notifyObservers;
        const batchUpdates = {};
        
        // 暂时禁用通知
        this.notifyObservers = (updates) => {
            Object.assign(batchUpdates, updates);
        };
        
        try {
            batchFn();
        } finally {
            // 恢复通知并执行批量通知
            this.notifyObservers = originalNotify;
            if (Object.keys(batchUpdates).length > 0) {
                this.notifyObservers(batchUpdates);
            }
        }
        
        return this;
    }
    
    // ================== 私有方法 ==================
    
    getValueByPath(obj, path) {
        if (!path) return obj;
        return path.split('.').reduce((current, key) => {
            return current && current[key] !== undefined ? current[key] : undefined;
        }, obj);
    }
    
    setValueByPath(obj, path, value) {
        const keys = path.split('.');
        const lastKey = keys.pop();
        const target = keys.reduce((current, key) => {
            if (!current[key] || typeof current[key] !== 'object') {
                current[key] = {};
            }
            return current[key];
        }, obj);
        
        target[lastKey] = value;
    }
    
    getParentPath(path) {
        const keys = path.split('.');
        return keys.slice(0, -1).join('.');
    }
    
    getKey(path) {
        const keys = path.split('.');
        return keys[keys.length - 1];
    }
    
    notifyObservers(updates) {
        // 使用微任务确保异步通知
        queueMicrotask(() => {
            const notifiedObservers = new Set();
            
            Object.keys(updates).forEach(path => {
                const { oldValue, newValue } = updates[path];
                
                // 通知精确匹配的观察者
                this.notifyPathObservers(path, newValue, oldValue, notifiedObservers);
                
                // 通知父路径的观察者
                this.notifyParentObservers(path, newValue, oldValue, notifiedObservers);
                
                // 通知子路径的观察者
                this.notifyChildObservers(path, newValue, oldValue, notifiedObservers);
            });
        });
    }
    
    notifyPathObservers(path, newValue, oldValue, notifiedObservers) {
        const observers = this.observers.get(path);
        if (observers) {
            observers.forEach(observer => {
                if (!notifiedObservers.has(observer.id)) {
                    try {
                        observer.callback(newValue, oldValue, path);
                        notifiedObservers.add(observer.id);
                    } catch (error) {
                        console.error(`Observer callback error for path "${path}":`, error);
                    }
                }
            });
        }
    }
    
    notifyParentObservers(path, newValue, oldValue, notifiedObservers) {
        const parts = path.split('.');
        for (let i = parts.length - 1; i > 0; i--) {
            const parentPath = parts.slice(0, i).join('.');
            const observers = this.observers.get(parentPath);
            
            if (observers) {
                observers.forEach(observer => {
                    if (observer.options.deep && !notifiedObservers.has(observer.id)) {
                        try {
                            const parentValue = this.get(parentPath);
                            observer.callback(parentValue, undefined, parentPath);
                            notifiedObservers.add(observer.id);
                        } catch (error) {
                            console.error(`Parent observer callback error for path "${parentPath}":`, error);
                        }
                    }
                });
            }
        }
    }
    
    notifyChildObservers(path, newValue, oldValue, notifiedObservers) {
        for (const [observerPath, observers] of this.observers.entries()) {
            if (observerPath.startsWith(path + '.')) {
                observers.forEach(observer => {
                    if (!notifiedObservers.has(observer.id)) {
                        try {
                            const childValue = this.get(observerPath);
                            observer.callback(childValue, undefined, observerPath);
                            notifiedObservers.add(observer.id);
                        } catch (error) {
                            console.error(`Child observer callback error for path "${observerPath}":`, error);
                        }
                    }
                });
            }
        }
    }
    
    notifyAllObservers() {
        const allUpdates = {};
        for (const path of this.observers.keys()) {
            allUpdates[path] = { 
                oldValue: undefined, 
                newValue: this.get(path) 
            };
        }
        this.notifyObservers(allUpdates);
    }
    
    applyMiddlewares(changes, currentState) {
        return this.middlewares.reduce((acc, middleware) => {
            return middleware(acc, currentState) || acc;
        }, changes);
    }
    
    saveToHistory() {
        // 移除旧的历史记录
        if (this.historyIndex < this.history.length - 1) {
            this.history = this.history.slice(0, this.historyIndex + 1);
        }
        
        // 添加当前状态到历史
        this.history.push(this.deepClone(this.state));
        this.historyIndex = this.history.length - 1;
        
        // 限制历史长度
        if (this.history.length > this.maxHistoryLength) {
            this.history = this.history.slice(-this.maxHistoryLength);
            this.historyIndex = this.history.length - 1;
        }
    }
    
    initializePerformanceMonitoring() {
        let lastTime = performance.now();
        let frameCount = 0;
        
        const updatePerformance = () => {
            const currentTime = performance.now();
            frameCount++;
            
            if (currentTime - lastTime >= 1000) {
                const fps = Math.round((frameCount * 1000) / (currentTime - lastTime));
                const renderTime = Math.round((currentTime - lastTime) / frameCount);
                
                this.set('performance.fps', fps, { saveHistory: false });
                this.set('performance.renderTime', renderTime, { saveHistory: false });
                this.set('performance.lastFrameTime', currentTime, { saveHistory: false });
                
                frameCount = 0;
                lastTime = currentTime;
            }
            
            this.performanceTimer = requestAnimationFrame(updatePerformance);
        };
        
        updatePerformance();
    }
    
    // ================== 工具方法 ==================
    
    isEqual(a, b) {
        if (a === b) return true;
        if (a == null || b == null) return false;
        if (typeof a !== typeof b) return false;
        
        if (typeof a === 'object') {
            const keysA = Object.keys(a);
            const keysB = Object.keys(b);
            
            if (keysA.length !== keysB.length) return false;
            
            return keysA.every(key => this.isEqual(a[key], b[key]));
        }
        
        return false;
    }
    
    deepClone(obj) {
        if (obj === null || typeof obj !== 'object') return obj;
        if (obj instanceof Date) return new Date(obj);
        if (obj instanceof Array) return obj.map(item => this.deepClone(item));
        if (typeof obj === 'object') {
            const cloned = {};
            for (const key in obj) {
                if (obj.hasOwnProperty(key)) {
                    cloned[key] = this.deepClone(obj[key]);
                }
            }
            return cloned;
        }
    }
    
    generateId() {
        return `obs_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`;
    }
    
    destroy() {
        if (this.performanceTimer) {
            cancelAnimationFrame(this.performanceTimer);
        }
        
        this.observers.clear();
        this.middlewares = [];
        this.history = [];
        this.state = {};
    }
}

// 预定义的中间件
export const middlewares = {
    // 参数验证中间件
    validation: (changes, currentState) => {
        const validatedChanges = { ...changes };
        
        Object.keys(changes).forEach(path => {
            const value = changes[path];
            
            // 模型参数验证
            if (path.startsWith('modelParams.')) {
                const param = path.split('.')[1];
                
                switch (param) {
                    case 'dModel':
                        validatedChanges[path] = Math.max(64, Math.min(1024, Math.floor(value / 64) * 64));
                        break;
                    case 'numHeads':
                        validatedChanges[path] = Math.max(1, Math.min(16, Math.floor(value)));
                        break;
                    case 'dff':
                        validatedChanges[path] = Math.max(256, Math.min(4096, Math.floor(value / 256) * 256));
                        break;
                }
            }
            
            // UI状态验证
            if (path === 'ui.currentStep') {
                const totalSteps = currentState.ui.totalSteps;
                validatedChanges[path] = Math.max(0, Math.min(totalSteps - 1, Math.floor(value)));
            }
            
            if (path === 'ui.playSpeed') {
                validatedChanges[path] = Math.max(0.25, Math.min(4, value));
            }
        });
        
        return validatedChanges;
    },
    
    // 日志中间件
    logger: (changes, currentState) => {
        if (process.env.NODE_ENV === 'development') {
            console.group('🔄 State Change');
            Object.keys(changes).forEach(path => {
                const oldValue = currentState[path];
                const newValue = changes[path];
                console.log(`${path}: ${JSON.stringify(oldValue)} → ${JSON.stringify(newValue)}`);
            });
            console.groupEnd();
        }
        return changes;
    },
    
    // 性能追踪中间件
    performance: (changes, currentState) => {
        const start = performance.now();
        
        // 在下一个微任务中记录性能
        queueMicrotask(() => {
            const duration = performance.now() - start;
            if (duration > 5) { // 只记录超过5ms的操作
                console.warn(`⚠️ Slow state update (${duration.toFixed(2)}ms):`, Object.keys(changes));
            }
        });
        
        return changes;
    }
};

// 创建全局状态管理器实例
const stateManager = new StateManager();

// 应用中间件
if (process.env.NODE_ENV === 'development') {
    stateManager
        .use(middlewares.logger)
        .use(middlewares.performance);
}

stateManager.use(middlewares.validation);

export default stateManager;