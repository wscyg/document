/**
 * TensorFlow.js Model Loading and Management Utilities
 * Handles progressive loading, error recovery, and model caching
 */
import * as tf from '@tensorflow/tfjs';
import '@tensorflow/tfjs-backend-webgl';
import '@tensorflow/tfjs-backend-cpu';
import { TFJSModel, ModelLoadProgress, ModelQuantizationConfig } from '../types/index';
export declare class TFJSLoader {
    private loadedModels;
    private loadingProgress;
    private progressCallbacks;
    constructor();
    /**
     * Initialize TensorFlow.js backends with WebGL optimization
     */
    private initializeBackends;
    /**
     * Load a pre-trained model with progressive loading
     */
    loadModel(modelConfig: TFJSModel, onProgress?: (progress: ModelLoadProgress) => void, quantizationConfig?: ModelQuantizationConfig): Promise<tf.LayersModel | tf.GraphModel>;
    /**
     * Load BERT model with custom loading logic
     */
    private loadBERTModel;
    /**
     * Load GPT-2 model with custom loading logic
     */
    private loadGPT2Model;
    /**
     * Load Universal Sentence Encoder
     */
    private loadUSEModel;
    /**
     * Load custom model format
     */
    private loadCustomModel;
    /**
     * Apply model quantization for compression and speed
     */
    private quantizeModel;
    /**
     * Update loading progress and notify callbacks
     */
    private updateProgress;
    /**
     * Get current loading progress for a model
     */
    getLoadingProgress(modelName: string): ModelLoadProgress | null;
    /**
     * Unload a model to free memory
     */
    unloadModel(modelName: string): void;
    /**
     * Get a loaded model by name
     */
    getModel(modelName: string): tf.LayersModel | tf.GraphModel | null;
    /**
     * Check if a model is loaded
     */
    isModelLoaded(modelName: string): boolean;
    /**
     * Get list of all loaded models
     */
    getLoadedModelNames(): string[];
    /**
     * Clear all loaded models and free memory
     */
    clearAllModels(): void;
    /**
     * Get memory usage information
     */
    getMemoryInfo(): {
        numTensors: number;
        numBytes: number;
        unreliable?: boolean;
    };
    /**
     * Perform garbage collection on TensorFlow.js tensors
     */
    cleanupMemory(): void;
    /**
     * Validate model compatibility with expected input/output shapes
     */
    validateModelShape(model: tf.LayersModel | tf.GraphModel, expectedConfig: TFJSModel): boolean;
    /**
     * Compare two shapes for compatibility
     */
    private compareShapes;
}
