/**
 * Pre-trained Model Management System
 * Handles model registry, downloading, caching, and lifecycle management
 */
import { TFJSModel, ModelLoadProgress, ModelQuantizationConfig, GPUMemoryInfo } from '../types/index';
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
    maxCacheSize: number;
    autoCleanup: boolean;
    offlineMode: boolean;
    preferredBackend: 'webgl' | 'cpu' | 'auto';
}
export declare class ModelManager {
    private registry;
    private cache;
    private loader;
    private config;
    private totalCacheSize;
    constructor(config?: Partial<ModelManagerConfig>);
    /**
     * Initialize registry with popular pre-trained models
     */
    private initializeDefaultModels;
    /**
     * Register a new model
     */
    registerModel(model: TFJSModel): void;
    /**
     * Get available models
     */
    getAvailableModels(): TFJSModel[];
    /**
     * Get model by name
     */
    getModel(name: string): TFJSModel | null;
    /**
     * Load a model with progress tracking and caching
     */
    loadModel(modelName: string, options?: {
        quantization?: ModelQuantizationConfig;
        onProgress?: (progress: ModelLoadProgress) => void;
        useCache?: boolean;
        priority?: 'high' | 'normal' | 'low';
    }): Promise<void>;
    /**
     * Load multiple models in parallel with priority queue
     */
    loadModels(requests: Array<{
        modelName: string;
        priority?: 'high' | 'normal' | 'low';
        onProgress?: (progress: ModelLoadProgress) => void;
    }>): Promise<void>;
    /**
     * Unload a model to free memory
     */
    unloadModel(modelName: string): void;
    /**
     * Smart model unloading based on usage patterns
     */
    smartUnload(): Promise<void>;
    /**
     * Get memory usage information
     */
    getMemoryInfo(): GPUMemoryInfo;
    /**
     * Estimate available GPU/system memory
     */
    private estimateAvailableMemory;
    /**
     * Check WebGL support
     */
    private checkWebGLSupport;
    /**
     * Check WebGL 2.0 support
     */
    private checkWebGL2Support;
    /**
     * Ensure sufficient memory is available before loading
     */
    private ensureSufficientMemory;
    /**
     * Estimate model size in MB
     */
    private estimateModelSize;
    /**
     * Update cache information
     */
    private updateCache;
    /**
     * Evict least recently used models from cache
     */
    private evictLRUModels;
    /**
     * Start cache cleanup timer
     */
    private startCacheCleanupTimer;
    /**
     * Get model recommendations based on task
     */
    getModelRecommendations(task: 'classification' | 'generation' | 'embedding' | 'qa'): TFJSModel[];
    /**
     * Export model registry for backup
     */
    exportRegistry(): string;
    /**
     * Import model registry from backup
     */
    importRegistry(registryData: string): void;
    /**
     * Get cache statistics
     */
    getCacheStats(): {
        totalSize: number;
        modelCount: number;
        hitRate: number;
        oldestAccess: number;
    };
    /**
     * Update configuration
     */
    updateConfig(newConfig: Partial<ModelManagerConfig>): void;
    /**
     * Cleanup all resources
     */
    dispose(): void;
}
