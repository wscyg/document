/**
 * Pre-trained Model Management System
 * Handles model registry, downloading, caching, and lifecycle management
 */

import { TFJSModel, ModelLoadProgress, ModelQuantizationConfig, GPUMemoryInfo } from '../types/index';
import { TFJSLoader } from '../integration/tfjs-loader';

export interface ModelRegistry {
  [key: string]: TFJSModel;
}

export interface ModelCache {
  url: string;
  lastAccessed: number;
  size: number;
  compressed: boolean;
}

export interface ModelManagerConfig {
  maxCacheSize: number;      // Maximum cache size in MB
  autoCleanup: boolean;      // Enable automatic cache cleanup
  offlineMode: boolean;      // Allow offline model loading
  preferredBackend: 'webgl' | 'cpu' | 'auto';
}

export class ModelManager {
  private registry: ModelRegistry = {};
  private cache: Map<string, ModelCache> = new Map();
  private loader: TFJSLoader;
  private config: ModelManagerConfig;
  private totalCacheSize: number = 0;

  constructor(config: Partial<ModelManagerConfig> = {}) {
    this.config = {
      maxCacheSize: 500, // 500MB default
      autoCleanup: true,
      offlineMode: false,
      preferredBackend: 'auto',
      ...config
    };
    
    this.loader = new TFJSLoader();
    this.initializeDefaultModels();
    
    if (this.config.autoCleanup) {
      this.startCacheCleanupTimer();
    }
  }

  /**
   * Initialize registry with popular pre-trained models
   */
  private initializeDefaultModels(): void {
    // BERT models
    this.registry['bert-base-uncased'] = {
      name: 'bert-base-uncased',
      url: 'https://storage.googleapis.com/tfjs-models/bert-base-uncased/model.json',
      type: 'bert',
      inputShape: [1, 128], // [batch_size, sequence_length]
      outputShape: [1, 768], // [batch_size, hidden_size]
      vocabSize: 30522
    };

    this.registry['bert-large-uncased'] = {
      name: 'bert-large-uncased',
      url: 'https://storage.googleapis.com/tfjs-models/bert-large-uncased/model.json',
      type: 'bert',
      inputShape: [1, 512],
      outputShape: [1, 1024],
      vocabSize: 30522
    };

    // GPT-2 models
    this.registry['gpt2-small'] = {
      name: 'gpt2-small',
      url: 'https://storage.googleapis.com/tfjs-models/gpt2-small/model.json',
      type: 'gpt2',
      inputShape: [1, 1024],
      outputShape: [1, 50257],
      vocabSize: 50257
    };

    this.registry['gpt2-medium'] = {
      name: 'gpt2-medium',
      url: 'https://storage.googleapis.com/tfjs-models/gpt2-medium/model.json',
      type: 'gpt2',
      inputShape: [1, 1024],
      outputShape: [1, 50257],
      vocabSize: 50257
    };

    // Universal Sentence Encoder
    this.registry['universal-sentence-encoder'] = {
      name: 'universal-sentence-encoder',
      url: 'https://storage.googleapis.com/tfjs-models/universal-sentence-encoder/model.json',
      type: 'universal-sentence-encoder',
      inputShape: [-1], // Variable length string input
      outputShape: [512], // Fixed 512-dimensional output
    };

    this.registry['universal-sentence-encoder-lite'] = {
      name: 'universal-sentence-encoder-lite',
      url: 'https://storage.googleapis.com/tfjs-models/universal-sentence-encoder-lite/model.json',
      type: 'universal-sentence-encoder',
      inputShape: [-1],
      outputShape: [512],
    };

    console.log(`Initialized model registry with ${Object.keys(this.registry).length} models`);
  }

  /**
   * Register a new model
   */
  registerModel(model: TFJSModel): void {
    this.registry[model.name] = model;
    console.log(`Registered model: ${model.name}`);
  }

  /**
   * Get available models
   */
  getAvailableModels(): TFJSModel[] {
    return Object.values(this.registry);
  }

  /**
   * Get model by name
   */
  getModel(name: string): TFJSModel | null {
    return this.registry[name] || null;
  }

  /**
   * Load a model with progress tracking and caching
   */
  async loadModel(
    modelName: string,
    options: {
      quantization?: ModelQuantizationConfig;
      onProgress?: (progress: ModelLoadProgress) => void;
      useCache?: boolean;
      priority?: 'high' | 'normal' | 'low';
    } = {}
  ): Promise<void> {
    const model = this.registry[modelName];
    if (!model) {
      throw new Error(`Model ${modelName} not found in registry`);
    }

    // Check if already loaded
    if (this.loader.isModelLoaded(modelName)) {
      console.log(`Model ${modelName} already loaded`);
      return;
    }

    // Check cache if enabled
    if (options.useCache !== false && this.cache.has(modelName)) {
      console.log(`Loading ${modelName} from cache`);
      this.cache.get(modelName)!.lastAccessed = Date.now();
    }

    // Check available memory before loading
    await this.ensureSufficientMemory(modelName);

    try {
      await this.loader.loadModel(model, options.onProgress, options.quantization);
      
      // Update cache information
      this.updateCache(modelName, model);
      
      console.log(`Model ${modelName} loaded successfully`);
    } catch (error) {
      console.error(`Failed to load model ${modelName}:`, error);
      throw error;
    }
  }

  /**
   * Load multiple models in parallel with priority queue
   */
  async loadModels(
    requests: Array<{
      modelName: string;
      priority?: 'high' | 'normal' | 'low';
      onProgress?: (progress: ModelLoadProgress) => void;
    }>
  ): Promise<void> {
    // Sort by priority
    const sorted = requests.sort((a, b) => {
      const priorityOrder = { high: 3, normal: 2, low: 1 };
      return priorityOrder[b.priority || 'normal'] - priorityOrder[a.priority || 'normal'];
    });

    const loadPromises = sorted.map(request => 
      this.loadModel(request.modelName, { onProgress: request.onProgress })
    );

    try {
      await Promise.all(loadPromises);
      console.log(`Successfully loaded ${requests.length} models`);
    } catch (error) {
      console.error('Failed to load some models:', error);
      throw error;
    }
  }

  /**
   * Unload a model to free memory
   */
  unloadModel(modelName: string): void {
    this.loader.unloadModel(modelName);
    console.log(`Model ${modelName} unloaded`);
  }

  /**
   * Smart model unloading based on usage patterns
   */
  async smartUnload(): Promise<void> {
    const loadedModels = this.loader.getLoadedModelNames();
    const now = Date.now();
    const ONE_HOUR = 60 * 60 * 1000;

    for (const modelName of loadedModels) {
      const cacheEntry = this.cache.get(modelName);
      if (cacheEntry && (now - cacheEntry.lastAccessed) > ONE_HOUR) {
        this.unloadModel(modelName);
        console.log(`Auto-unloaded unused model: ${modelName}`);
      }
    }
  }

  /**
   * Get memory usage information
   */
  getMemoryInfo(): GPUMemoryInfo {
    const tfMemory = this.loader.getMemoryInfo();
    
    return {
      totalMemoryMB: this.estimateAvailableMemory(),
      usedMemoryMB: tfMemory.numBytes / (1024 * 1024),
      availableMemoryMB: this.estimateAvailableMemory() - (tfMemory.numBytes / (1024 * 1024)),
      webglSupported: this.checkWebGLSupport(),
      webgl2Supported: this.checkWebGL2Support()
    };
  }

  /**
   * Estimate available GPU/system memory
   */
  private estimateAvailableMemory(): number {
    // This is a rough estimation - actual implementation would need
    // more sophisticated memory detection
    const canvas = document.createElement('canvas');
    const gl = canvas.getContext('webgl2') || canvas.getContext('webgl');
    
    if (gl) {
      const renderer = gl.getParameter(gl.RENDERER);
      if (renderer.includes('Intel')) return 512; // Integrated GPU
      if (renderer.includes('AMD')) return 2048; // Discrete GPU estimate
      if (renderer.includes('NVIDIA')) return 4096; // Discrete GPU estimate
    }
    
    return 1024; // Default estimate
  }

  /**
   * Check WebGL support
   */
  private checkWebGLSupport(): boolean {
    const canvas = document.createElement('canvas');
    const gl = canvas.getContext('webgl');
    return gl !== null;
  }

  /**
   * Check WebGL 2.0 support
   */
  private checkWebGL2Support(): boolean {
    const canvas = document.createElement('canvas');
    const gl = canvas.getContext('webgl2');
    return gl !== null;
  }

  /**
   * Ensure sufficient memory is available before loading
   */
  private async ensureSufficientMemory(modelName: string): Promise<void> {
    const model = this.registry[modelName];
    const estimatedSize = this.estimateModelSize(model);
    const memoryInfo = this.getMemoryInfo();

    if (estimatedSize > memoryInfo.availableMemoryMB) {
      console.warn(`Insufficient memory for ${modelName}, attempting cleanup...`);
      await this.smartUnload();
      
      // Force garbage collection
      this.loader.cleanupMemory();
      
      // Check again
      const newMemoryInfo = this.getMemoryInfo();
      if (estimatedSize > newMemoryInfo.availableMemoryMB) {
        throw new Error(`Insufficient memory to load ${modelName}. Required: ${estimatedSize}MB, Available: ${newMemoryInfo.availableMemoryMB}MB`);
      }
    }
  }

  /**
   * Estimate model size in MB
   */
  private estimateModelSize(model: TFJSModel): number {
    // Rough estimation based on model type and parameters
    switch (model.type) {
      case 'bert':
        if (model.name.includes('large')) return 400; // ~400MB for BERT-large
        return 150; // ~150MB for BERT-base
      case 'gpt2':
        if (model.name.includes('medium')) return 600; // ~600MB for GPT-2 medium
        if (model.name.includes('large')) return 1200; // ~1.2GB for GPT-2 large
        return 250; // ~250MB for GPT-2 small
      case 'universal-sentence-encoder':
        if (model.name.includes('lite')) return 50; // ~50MB for USE-lite
        return 100; // ~100MB for full USE
      default:
        return 100; // Default estimate
    }
  }

  /**
   * Update cache information
   */
  private updateCache(modelName: string, model: TFJSModel): void {
    const size = this.estimateModelSize(model);
    
    this.cache.set(modelName, {
      url: model.url,
      lastAccessed: Date.now(),
      size,
      compressed: false
    });
    
    this.totalCacheSize += size;
    
    // Check if cache exceeds limit
    if (this.totalCacheSize > this.config.maxCacheSize) {
      this.evictLRUModels();
    }
  }

  /**
   * Evict least recently used models from cache
   */
  private evictLRUModels(): void {
    const cacheEntries = Array.from(this.cache.entries())
      .sort((a, b) => a[1].lastAccessed - b[1].lastAccessed);

    while (this.totalCacheSize > this.config.maxCacheSize && cacheEntries.length > 0) {
      const [modelName, entry] = cacheEntries.shift()!;
      this.unloadModel(modelName);
      this.cache.delete(modelName);
      this.totalCacheSize -= entry.size;
      console.log(`Evicted model from cache: ${modelName}`);
    }
  }

  /**
   * Start cache cleanup timer
   */
  private startCacheCleanupTimer(): void {
    setInterval(() => {
      this.smartUnload();
    }, 10 * 60 * 1000); // Every 10 minutes
  }

  /**
   * Get model recommendations based on task
   */
  getModelRecommendations(task: 'classification' | 'generation' | 'embedding' | 'qa'): TFJSModel[] {
    const models = Object.values(this.registry);
    
    switch (task) {
      case 'classification':
        return models.filter(m => m.type === 'bert');
      case 'generation':
        return models.filter(m => m.type === 'gpt2');
      case 'embedding':
        return models.filter(m => m.type === 'universal-sentence-encoder');
      case 'qa':
        return models.filter(m => m.type === 'bert');
      default:
        return models;
    }
  }

  /**
   * Export model registry for backup
   */
  exportRegistry(): string {
    return JSON.stringify(this.registry, null, 2);
  }

  /**
   * Import model registry from backup
   */
  importRegistry(registryData: string): void {
    try {
      const imported = JSON.parse(registryData);
      this.registry = { ...this.registry, ...imported };
      console.log(`Imported ${Object.keys(imported).length} models to registry`);
    } catch (error) {
      throw new Error('Invalid registry data format');
    }
  }

  /**
   * Get cache statistics
   */
  getCacheStats(): {
    totalSize: number;
    modelCount: number;
    hitRate: number;
    oldestAccess: number;
  } {
    const entries = Array.from(this.cache.values());
    
    return {
      totalSize: this.totalCacheSize,
      modelCount: this.cache.size,
      hitRate: entries.length > 0 ? entries.filter(e => Date.now() - e.lastAccessed < 3600000).length / entries.length : 0,
      oldestAccess: entries.length > 0 ? Math.min(...entries.map(e => e.lastAccessed)) : 0
    };
  }

  /**
   * Update configuration
   */
  updateConfig(newConfig: Partial<ModelManagerConfig>): void {
    this.config = { ...this.config, ...newConfig };
  }

  /**
   * Cleanup all resources
   */
  dispose(): void {
    this.loader.clearAllModels();
    this.cache.clear();
    this.totalCacheSize = 0;
  }
}