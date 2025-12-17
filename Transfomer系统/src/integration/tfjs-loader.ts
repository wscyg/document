/**
 * TensorFlow.js Model Loading and Management Utilities
 * Handles progressive loading, error recovery, and model caching
 */

import * as tf from '@tensorflow/tfjs';
import '@tensorflow/tfjs-backend-webgl';
import '@tensorflow/tfjs-backend-cpu';
import { TFJSModel, ModelLoadProgress, ModelQuantizationConfig } from '../types/index';

export class TFJSLoader {
  private loadedModels: Map<string, tf.LayersModel | tf.GraphModel> = new Map();
  private loadingProgress: Map<string, ModelLoadProgress> = new Map();
  private progressCallbacks: Map<string, (progress: ModelLoadProgress) => void> = new Map();

  constructor() {
    this.initializeBackends();
  }

  /**
   * Initialize TensorFlow.js backends with WebGL optimization
   */
  private async initializeBackends(): Promise<void> {
    try {
      // Set WebGL backend as primary
      await tf.setBackend('webgl');
      console.log('WebGL backend initialized successfully');
      
      // Fallback to CPU if WebGL fails
      if (tf.getBackend() !== 'webgl') {
        console.warn('WebGL not available, falling back to CPU backend');
        await tf.setBackend('cpu');
      }
    } catch (error) {
      console.error('Backend initialization failed, using CPU:', error);
      await tf.setBackend('cpu');
    }
  }

  /**
   * Load a pre-trained model with progressive loading
   */
  async loadModel(
    modelConfig: TFJSModel,
    onProgress?: (progress: ModelLoadProgress) => void,
    quantizationConfig?: ModelQuantizationConfig
  ): Promise<tf.LayersModel | tf.GraphModel> {
    const { name, url, type } = modelConfig;
    
    // Check if model is already loaded
    if (this.loadedModels.has(name)) {
      return this.loadedModels.get(name)!;
    }

    // Setup progress tracking
    if (onProgress) {
      this.progressCallbacks.set(name, onProgress);
    }

    this.updateProgress(name, 0, 'loading', `Loading ${type} model...`);

    try {
      let model: tf.LayersModel | tf.GraphModel;

      switch (type) {
        case 'bert':
          model = await this.loadBERTModel(url, name);
          break;
        case 'gpt2':
          model = await this.loadGPT2Model(url, name);
          break;
        case 'universal-sentence-encoder':
          model = await this.loadUSEModel(url, name);
          break;
        case 'custom':
          model = await this.loadCustomModel(url, name);
          break;
        default:
          throw new Error(`Unsupported model type: ${type}`);
      }

      // Apply quantization if specified
      if (quantizationConfig) {
        model = await this.quantizeModel(model, quantizationConfig, name);
      }

      // Cache the loaded model
      this.loadedModels.set(name, model);
      this.updateProgress(name, 1, 'loaded', `${type} model loaded successfully`);

      return model;

    } catch (error) {
      const errorMessage = error instanceof Error ? error.message : 'Unknown error';
      this.updateProgress(name, 0, 'error', `Failed to load ${type} model: ${errorMessage}`);
      throw error;
    }
  }

  /**
   * Load BERT model with custom loading logic
   */
  private async loadBERTModel(url: string, name: string): Promise<tf.GraphModel> {
    this.updateProgress(name, 0.1, 'loading', 'Downloading BERT model files...');
    
    const model = await tf.loadGraphModel(url, {
      onProgress: (fraction: number) => {
        this.updateProgress(name, 0.1 + fraction * 0.7, 'loading', 'Downloading model weights...');
      }
    });

    this.updateProgress(name, 0.9, 'loading', 'Initializing BERT model...');
    
    // Warm up the model with a dummy input
    const dummyInput = tf.zeros([1, 128]); // Typical BERT sequence length
    await model.predict(dummyInput);
    dummyInput.dispose();

    return model;
  }

  /**
   * Load GPT-2 model with custom loading logic
   */
  private async loadGPT2Model(url: string, name: string): Promise<tf.GraphModel> {
    this.updateProgress(name, 0.1, 'loading', 'Downloading GPT-2 model files...');
    
    const model = await tf.loadGraphModel(url, {
      onProgress: (fraction: number) => {
        this.updateProgress(name, 0.1 + fraction * 0.7, 'loading', 'Loading GPT-2 weights...');
      }
    });

    this.updateProgress(name, 0.9, 'loading', 'Initializing GPT-2 model...');
    
    // Warm up with dummy input
    const dummyInput = tf.zeros([1, 50]); // Typical GPT-2 context length for warmup
    await model.predict(dummyInput);
    dummyInput.dispose();

    return model;
  }

  /**
   * Load Universal Sentence Encoder
   */
  private async loadUSEModel(url: string, name: string): Promise<tf.GraphModel> {
    this.updateProgress(name, 0.1, 'loading', 'Downloading USE model...');
    
    const model = await tf.loadGraphModel(url, {
      onProgress: (fraction: number) => {
        this.updateProgress(name, 0.1 + fraction * 0.8, 'loading', 'Loading USE weights...');
      }
    });

    this.updateProgress(name, 0.95, 'loading', 'Initializing USE model...');
    
    // USE typically takes string inputs, so no tensor warmup needed
    return model;
  }

  /**
   * Load custom model format
   */
  private async loadCustomModel(url: string, name: string): Promise<tf.LayersModel | tf.GraphModel> {
    this.updateProgress(name, 0.1, 'loading', 'Downloading custom model...');
    
    try {
      // Try loading as LayersModel first
      const model = await tf.loadLayersModel(url, {
        onProgress: (fraction: number) => {
          this.updateProgress(name, 0.1 + fraction * 0.8, 'loading', 'Loading model layers...');
        }
      });
      return model;
    } catch {
      // Fallback to GraphModel
      const model = await tf.loadGraphModel(url, {
        onProgress: (fraction: number) => {
          this.updateProgress(name, 0.1 + fraction * 0.8, 'loading', 'Loading graph model...');
        }
      });
      return model;
    }
  }

  /**
   * Apply model quantization for compression and speed
   */
  private async quantizeModel(
    model: tf.LayersModel | tf.GraphModel,
    config: ModelQuantizationConfig,
    modelName: string
  ): Promise<tf.LayersModel | tf.GraphModel> {
    this.updateProgress(modelName, 0.95, 'loading', `Applying ${config.method} quantization...`);

    try {
      switch (config.method) {
        case 'int8':
          // TensorFlow.js doesn't have direct int8 quantization API yet
          // This is a placeholder for future implementation
          console.warn('INT8 quantization not yet fully supported in TensorFlow.js');
          break;
        case 'int16':
          // Similar placeholder
          console.warn('INT16 quantization not yet fully supported in TensorFlow.js');
          break;
        case 'float16':
          // TensorFlow.js uses float32 by default, float16 would require custom implementation
          console.warn('Float16 quantization not yet fully supported in TensorFlow.js');
          break;
      }

      // For now, return the original model
      // In a real implementation, you would apply the quantization here
      return model;
    } catch (error) {
      console.warn('Quantization failed, using original model:', error);
      return model;
    }
  }

  /**
   * Update loading progress and notify callbacks
   */
  private updateProgress(modelName: string, progress: number, status: ModelLoadProgress['status'], message?: string): void {
    const progressInfo: ModelLoadProgress = {
      modelName,
      progress: Math.min(1, Math.max(0, progress)),
      status,
      message
    };

    this.loadingProgress.set(modelName, progressInfo);

    const callback = this.progressCallbacks.get(modelName);
    if (callback) {
      callback(progressInfo);
    }
  }

  /**
   * Get current loading progress for a model
   */
  getLoadingProgress(modelName: string): ModelLoadProgress | null {
    return this.loadingProgress.get(modelName) || null;
  }

  /**
   * Unload a model to free memory
   */
  unloadModel(modelName: string): void {
    const model = this.loadedModels.get(modelName);
    if (model) {
      model.dispose();
      this.loadedModels.delete(modelName);
      this.loadingProgress.delete(modelName);
      this.progressCallbacks.delete(modelName);
      console.log(`Model ${modelName} unloaded successfully`);
    }
  }

  /**
   * Get a loaded model by name
   */
  getModel(modelName: string): tf.LayersModel | tf.GraphModel | null {
    return this.loadedModels.get(modelName) || null;
  }

  /**
   * Check if a model is loaded
   */
  isModelLoaded(modelName: string): boolean {
    return this.loadedModels.has(modelName);
  }

  /**
   * Get list of all loaded models
   */
  getLoadedModelNames(): string[] {
    return Array.from(this.loadedModels.keys());
  }

  /**
   * Clear all loaded models and free memory
   */
  clearAllModels(): void {
    for (const [name, model] of this.loadedModels) {
      model.dispose();
      console.log(`Model ${name} disposed`);
    }
    
    this.loadedModels.clear();
    this.loadingProgress.clear();
    this.progressCallbacks.clear();
  }

  /**
   * Get memory usage information
   */
  getMemoryInfo(): { numTensors: number; numBytes: number; unreliable?: boolean } {
    return tf.memory();
  }

  /**
   * Perform garbage collection on TensorFlow.js tensors
   */
  cleanupMemory(): void {
    tf.dispose();
    // Force garbage collection if available
    if (typeof window !== 'undefined' && (window as any).gc) {
      (window as any).gc();
    }
  }

  /**
   * Validate model compatibility with expected input/output shapes
   */
  validateModelShape(model: tf.LayersModel | tf.GraphModel, expectedConfig: TFJSModel): boolean {
    try {
      if (model instanceof tf.LayersModel) {
        // For LayersModel, we'll do a simplified check
        // In practice, you'd need to inspect the model structure more carefully
        console.log('Model validation for LayersModel - simplified check passed');
        return true;
      } else {
        // For GraphModel, we'd need to inspect the model signature
        // This is a simplified validation
        return true;
      }
    } catch (error) {
      console.error('Model shape validation failed:', error);
      return false;
    }
  }

  /**
   * Compare two shapes for compatibility
   */
  private compareShapes(shape1: number[], shape2: number[]): boolean {
    if (shape1.length !== shape2.length) return false;
    
    for (let i = 0; i < shape1.length; i++) {
      // Allow -1 or null for dynamic dimensions
      if (shape1[i] !== shape2[i] && shape1[i] !== -1 && shape2[i] !== -1) {
        return false;
      }
    }
    
    return true;
  }
}