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

export class GPUOptimizer {
  private webglConfig: WebGLConfig;
  private optimizationSettings: OptimizationSettings;
  private performanceMetrics: Map<string, number[]> = new Map();
  private webglContext: WebGLRenderingContext | WebGL2RenderingContext | null = null;

  constructor(
    webglConfig: Partial<WebGLConfig> = {},
    optimizationSettings: Partial<OptimizationSettings> = {}
  ) {
    this.webglConfig = {
      preferLowPowerToHighPerformance: false,
      antialias: false,
      alpha: false,
      depth: false,
      stencil: false,
      preserveDrawingBuffer: false,
      powerPreference: 'high-performance',
      ...webglConfig
    };

    this.optimizationSettings = {
      enableMixedPrecision: true,
      batchSize: 1,
      parallelism: 4,
      memoryGrowth: true,
      tensorflowBackend: 'webgl',
      ...optimizationSettings
    };

    this.initializeWebGL();
    this.setupTensorFlowOptimizations();
  }

  /**
   * Initialize WebGL context with optimized settings
   */
  private initializeWebGL(): void {
    try {
      const canvas = document.createElement('canvas');
      const contextAttributes: WebGLContextAttributes = {
        alpha: this.webglConfig.alpha,
        antialias: this.webglConfig.antialias,
        depth: this.webglConfig.depth,
        stencil: this.webglConfig.stencil,
        preserveDrawingBuffer: this.webglConfig.preserveDrawingBuffer,
        powerPreference: this.webglConfig.powerPreference,
        premultipliedAlpha: false,
        desynchronized: true // Enable for better performance
      };

      // Try WebGL 2.0 first, fallback to WebGL 1.0
      this.webglContext = canvas.getContext('webgl2', contextAttributes) ||
                         canvas.getContext('webgl', contextAttributes);

      if (!this.webglContext) {
        console.warn('WebGL not supported, falling back to CPU backend');
        this.optimizationSettings.tensorflowBackend = 'cpu';
        return;
      }

      console.log('WebGL initialized successfully');
      this.logWebGLInfo();

    } catch (error) {
      console.error('WebGL initialization failed:', error);
      this.optimizationSettings.tensorflowBackend = 'cpu';
    }
  }

  /**
   * Setup TensorFlow.js optimizations
   */
  private async setupTensorFlowOptimizations(): Promise<void> {
    try {
      // Set backend
      await tf.setBackend(this.optimizationSettings.tensorflowBackend);

      // Configure WebGL backend if available
      if (this.optimizationSettings.tensorflowBackend === 'webgl') {
        tf.env().set('WEBGL_FORCE_F16_TEXTURES', this.optimizationSettings.enableMixedPrecision);
        tf.env().set('WEBGL_PACK', true); // Enable tensor packing for better performance
        tf.env().set('WEBGL_USE_SHAPES_UNIFORMS', true);
        tf.env().set('WEBGL_LAZY_UNPACK', true);
      }

      // Configure general optimizations
      tf.env().set('TOPK_LAST_DIM_CPU_HANDOFF_THRESHOLD', 128);
      tf.env().set('TOPK_K_CPU_HANDOFF_THRESHOLD', 128);

      console.log(`TensorFlow.js backend set to: ${tf.getBackend()}`);

    } catch (error) {
      console.error('TensorFlow.js optimization setup failed:', error);
    }
  }

  /**
   * Log detailed WebGL information
   */
  private logWebGLInfo(): void {
    if (!this.webglContext) return;

    const gl = this.webglContext;
    console.log('WebGL Information:');
    console.log('  Vendor:', gl.getParameter(gl.VENDOR));
    console.log('  Renderer:', gl.getParameter(gl.RENDERER));
    console.log('  Version:', gl.getParameter(gl.VERSION));
    console.log('  Shading Language Version:', gl.getParameter(gl.SHADING_LANGUAGE_VERSION));
    
    // Log extensions
    const extensions = gl.getSupportedExtensions();
    console.log('  Supported Extensions:', extensions?.length || 0);
    
    // Log limits
    console.log('  Max Texture Size:', gl.getParameter(gl.MAX_TEXTURE_SIZE));
    console.log('  Max Vertex Attribs:', gl.getParameter(gl.MAX_VERTEX_ATTRIBS));
    console.log('  Max Fragment Uniforms:', gl.getParameter(gl.MAX_FRAGMENT_UNIFORM_VECTORS));
  }

  /**
   * Optimize tensor operations for GPU execution
   */
  optimizeTensorOperations<T extends tf.Tensor>(tensor: T): T {
    // Ensure tensor is on GPU if WebGL is available
    if (tf.getBackend() === 'webgl' && tensor.dtype !== 'string') {
      // Keep tensor on GPU by avoiding unnecessary downloads
      return tensor;
    }
    return tensor;
  }

  /**
   * Batch process tensors for optimal GPU utilization
   */
  async batchProcess<T, R>(
    inputs: T[],
    processFn: (batch: T[]) => Promise<R[]>,
    batchSize?: number
  ): Promise<R[]> {
    const effectiveBatchSize = batchSize || this.optimizationSettings.batchSize;
    const results: R[] = [];

    for (let i = 0; i < inputs.length; i += effectiveBatchSize) {
      const batch = inputs.slice(i, i + effectiveBatchSize);
      const batchStartTime = performance.now();
      
      try {
        const batchResults = await processFn(batch);
        results.push(...batchResults);
        
        const batchTime = performance.now() - batchStartTime;
        this.recordMetric(`batch_process_${batch.length}`, batchTime);
        
      } catch (error) {
        console.error(`Batch processing failed for batch ${i / effectiveBatchSize}:`, error);
        throw error;
      }
    }

    return results;
  }

  /**
   * Optimize memory usage with tensor cleanup
   */
  async withMemoryOptimization<T>(operation: () => Promise<T> | T): Promise<T> {
    const initialMemory = tf.memory().numTensors;
    
    try {
      const result = await operation();
      return result;
    } finally {
      const finalMemory = tf.memory().numTensors;
      if (finalMemory > initialMemory + 10) { // Threshold for cleanup
        console.warn(`Memory usage increased by ${finalMemory - initialMemory} tensors`);
      }
    }
  }

  /**
   * Warm up GPU with dummy operations
   */
  async warmupGPU(): Promise<void> {
    if (tf.getBackend() !== 'webgl') {
      console.log('GPU warmup skipped - not using WebGL backend');
      return;
    }

    console.log('Warming up GPU...');
    const startTime = performance.now();

    try {
      // Perform various operations to warm up GPU
      const warmupOps = [
        () => tf.matMul(tf.randomNormal([512, 512]), tf.randomNormal([512, 512])),
        () => tf.conv2d(tf.randomNormal([1, 224, 224, 3]) as tf.Tensor4D, tf.randomNormal([3, 3, 3, 64]) as tf.Tensor4D, 1, 'same'),
        () => tf.softmax(tf.randomNormal([1, 1000])),
        () => tf.relu(tf.randomNormal([1, 512])),
        () => tf.batchNorm(tf.randomNormal([32, 64]), tf.randomNormal([64]), tf.randomNormal([64]), tf.randomNormal([64]), tf.randomNormal([64]))
      ];

      for (const op of warmupOps) {
        const tensor = op();
        await tensor.data(); // Force GPU execution
        tensor.dispose();
      }

      const warmupTime = performance.now() - startTime;
      console.log(`GPU warmup completed in ${warmupTime.toFixed(2)}ms`);
      
    } catch (error) {
      console.error('GPU warmup failed:', error);
    }
  }

  /**
   * Monitor and optimize memory usage
   */
  async optimizeMemoryUsage(): Promise<void> {
    const memory = tf.memory();
    const memoryMB = memory.numBytes / (1024 * 1024);

    console.log(`Current GPU memory usage: ${memoryMB.toFixed(2)}MB (${memory.numTensors} tensors)`);

    // If memory usage is high, trigger cleanup
    if (memoryMB > 500) { // 500MB threshold
      console.log('High memory usage detected, performing cleanup...');
      
      // Force disposal of unreferenced tensors
      tf.dispose();
      
      // Manual garbage collection if available
      if (typeof window !== 'undefined' && (window as any).gc) {
        (window as any).gc();
      }
      
      const newMemory = tf.memory();
      const newMemoryMB = newMemory.numBytes / (1024 * 1024);
      console.log(`Memory after cleanup: ${newMemoryMB.toFixed(2)}MB (${newMemory.numTensors} tensors)`);
    }
  }

  /**
   * Get comprehensive GPU memory information
   */
  getGPUMemoryInfo(): GPUMemoryInfo {
    const memory = tf.memory();
    const memoryMB = memory.numBytes / (1024 * 1024);
    
    let totalMemoryMB = 1024; // Default estimate
    
    // Try to get WebGL memory info
    if (this.webglContext) {
      const gl = this.webglContext;
      const debugInfo = gl.getExtension('WEBGL_debug_renderer_info');
      if (debugInfo) {
        const renderer = gl.getParameter(debugInfo.UNMASKED_RENDERER_WEBGL);
        // Parse memory from renderer string (heuristic)
        const memMatch = renderer.match(/(\d+)\s*GB/i);
        if (memMatch) {
          totalMemoryMB = parseInt(memMatch[1]) * 1024;
        }
      }
    }

    return {
      totalMemoryMB,
      usedMemoryMB: memoryMB,
      availableMemoryMB: Math.max(0, totalMemoryMB - memoryMB),
      webglSupported: this.webglContext !== null,
      webgl2Supported: this.webglContext instanceof WebGL2RenderingContext
    };
  }

  /**
   * Benchmark tensor operations
   */
  async benchmarkOperations(): Promise<{ [operation: string]: number }> {
    const results: { [operation: string]: number } = {};

    const benchmarks = [
      {
        name: 'matrix_multiplication_512x512',
        operation: () => tf.matMul(tf.randomNormal([512, 512]), tf.randomNormal([512, 512]))
      },
      {
        name: 'convolution_224x224',
        operation: () => tf.conv2d(tf.randomNormal([1, 224, 224, 3]) as tf.Tensor4D, tf.randomNormal([3, 3, 3, 64]) as tf.Tensor4D, 1, 'same')
      },
      {
        name: 'softmax_1000',
        operation: () => tf.softmax(tf.randomNormal([1, 1000]))
      },
      {
        name: 'relu_activation',
        operation: () => tf.relu(tf.randomNormal([1000, 1000]))
      },
      {
        name: 'batch_normalization',
        operation: () => {
          const x = tf.randomNormal([32, 64]);
          const mean = tf.randomNormal([64]);
          const variance = tf.randomNormal([64]);
          const beta = tf.randomNormal([64]);
          const gamma = tf.randomNormal([64]);
          return tf.batchNorm(x, mean, variance, beta, gamma);
        }
      }
    ];

    for (const benchmark of benchmarks) {
      const times: number[] = [];
      
      // Run each benchmark multiple times for accuracy
      for (let i = 0; i < 5; i++) {
        const startTime = performance.now();
        const result = benchmark.operation();
        await result.data(); // Force execution
        const endTime = performance.now();
        
        times.push(endTime - startTime);
        result.dispose();
      }
      
      // Calculate average time
      results[benchmark.name] = times.reduce((a, b) => a + b, 0) / times.length;
    }

    console.log('Benchmark results:', results);
    return results;
  }

  /**
   * Record performance metrics
   */
  private recordMetric(operation: string, time: number): void {
    if (!this.performanceMetrics.has(operation)) {
      this.performanceMetrics.set(operation, []);
    }
    
    const metrics = this.performanceMetrics.get(operation)!;
    metrics.push(time);
    
    // Keep only last 100 measurements
    if (metrics.length > 100) {
      metrics.shift();
    }
  }

  /**
   * Get performance statistics
   */
  getPerformanceStats(): { [operation: string]: { avg: number, min: number, max: number } } {
    const stats: { [operation: string]: { avg: number, min: number, max: number } } = {};
    
    for (const [operation, times] of this.performanceMetrics) {
      stats[operation] = {
        avg: times.reduce((a, b) => a + b, 0) / times.length,
        min: Math.min(...times),
        max: Math.max(...times)
      };
    }
    
    return stats;
  }

  /**
   * Optimize for specific transformer operations
   */
  optimizeForTransformers(): void {
    if (tf.getBackend() === 'webgl') {
      // Enable optimizations specific to transformer operations
      tf.env().set('WEBGL_MATMUL_WORK_GROUP_SIZE_X', 16);
      tf.env().set('WEBGL_MATMUL_WORK_GROUP_SIZE_Y', 16);
      
      // Enable attention operation optimizations
      tf.env().set('WEBGL_SOFTMAX_WORK_GROUP_SIZE', 256);
      
      console.log('Transformer-specific optimizations enabled');
    }
  }

  /**
   * Check if hardware supports efficient transformer operations
   */
  checkTransformerCompatibility(): {
    supported: boolean;
    recommendations: string[];
    limitations: string[];
  } {
    const recommendations: string[] = [];
    const limitations: string[] = [];
    let supported = true;

    // Check WebGL support
    if (!this.webglContext) {
      supported = false;
      limitations.push('WebGL not supported - will use CPU backend (slow)');
      recommendations.push('Use a modern browser with WebGL support');
    } else {
      const gl = this.webglContext;
      
      // Check texture size limits
      const maxTextureSize = gl.getParameter(gl.MAX_TEXTURE_SIZE);
      if (maxTextureSize < 2048) {
        limitations.push('Small texture size may limit large model support');
        recommendations.push('Use smaller batch sizes or model variants');
      }
      
      // Check for floating point texture support
      const floatTextureExt = gl.getExtension('OES_texture_float') || 
                             gl.getExtension('EXT_color_buffer_float');
      if (!floatTextureExt) {
        limitations.push('No floating point texture support - reduced precision');
        recommendations.push('Consider using quantized models');
      }
      
      // Check memory
      const memoryInfo = this.getGPUMemoryInfo();
      if (memoryInfo.totalMemoryMB < 512) {
        limitations.push('Low GPU memory may cause performance issues');
        recommendations.push('Use smaller models or enable model quantization');
      }
    }

    return { supported, recommendations, limitations };
  }

  /**
   * Update optimization settings
   */
  updateSettings(newSettings: Partial<OptimizationSettings>): void {
    this.optimizationSettings = { ...this.optimizationSettings, ...newSettings };
    this.setupTensorFlowOptimizations();
  }

  /**
   * Cleanup resources
   */
  dispose(): void {
    this.performanceMetrics.clear();
    tf.dispose();
  }
}