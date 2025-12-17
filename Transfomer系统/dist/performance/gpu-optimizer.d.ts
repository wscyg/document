/**
 * GPU Acceleration and WebGL Optimization
 * Optimizes TensorFlow.js performance for transformer models
 */
import * as tf from '@tensorflow/tfjs';
import { GPUMemoryInfo } from '../types/index';
export interface WebGLConfig {
    preferLowPowerToHighPerformance: boolean;
    antialias: boolean;
    alpha: boolean;
    depth: boolean;
    stencil: boolean;
    preserveDrawingBuffer: boolean;
    powerPreference: 'default' | 'high-performance' | 'low-power';
}
export interface OptimizationSettings {
    enableMixedPrecision: boolean;
    batchSize: number;
    parallelism: number;
    memoryGrowth: boolean;
    tensorflowBackend: 'webgl' | 'cpu' | 'webgpu';
}
export declare class GPUOptimizer {
    private webglConfig;
    private optimizationSettings;
    private performanceMetrics;
    private webglContext;
    constructor(webglConfig?: Partial<WebGLConfig>, optimizationSettings?: Partial<OptimizationSettings>);
    /**
     * Initialize WebGL context with optimized settings
     */
    private initializeWebGL;
    /**
     * Setup TensorFlow.js optimizations
     */
    private setupTensorFlowOptimizations;
    /**
     * Log detailed WebGL information
     */
    private logWebGLInfo;
    /**
     * Optimize tensor operations for GPU execution
     */
    optimizeTensorOperations<T extends tf.Tensor>(tensor: T): T;
    /**
     * Batch process tensors for optimal GPU utilization
     */
    batchProcess<T, R>(inputs: T[], processFn: (batch: T[]) => Promise<R[]>, batchSize?: number): Promise<R[]>;
    /**
     * Optimize memory usage with tensor cleanup
     */
    withMemoryOptimization<T>(operation: () => Promise<T> | T): Promise<T>;
    /**
     * Warm up GPU with dummy operations
     */
    warmupGPU(): Promise<void>;
    /**
     * Monitor and optimize memory usage
     */
    optimizeMemoryUsage(): Promise<void>;
    /**
     * Get comprehensive GPU memory information
     */
    getGPUMemoryInfo(): GPUMemoryInfo;
    /**
     * Benchmark tensor operations
     */
    benchmarkOperations(): Promise<{
        [operation: string]: number;
    }>;
    /**
     * Record performance metrics
     */
    private recordMetric;
    /**
     * Get performance statistics
     */
    getPerformanceStats(): {
        [operation: string]: {
            avg: number;
            min: number;
            max: number;
        };
    };
    /**
     * Optimize for specific transformer operations
     */
    optimizeForTransformers(): void;
    /**
     * Check if hardware supports efficient transformer operations
     */
    checkTransformerCompatibility(): {
        supported: boolean;
        recommendations: string[];
        limitations: string[];
    };
    /**
     * Update optimization settings
     */
    updateSettings(newSettings: Partial<OptimizationSettings>): void;
    /**
     * Cleanup resources
     */
    dispose(): void;
}
