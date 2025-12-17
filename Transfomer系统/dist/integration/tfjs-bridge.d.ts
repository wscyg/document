/**
 * Bridge between Custom Transformer and TensorFlow.js
 * Enables bidirectional synchronization and unified API
 */
import * as tf from '@tensorflow/tfjs';
import { Matrix, InferenceResult, BridgeConfig, VisualizationData } from '../types/index';
import { Transformer } from '../transformer/index';
import { TFJSLoader } from './tfjs-loader';
export declare class TFJSBridge {
    private config;
    private customTransformer;
    private tfjsLoader;
    private syncEnabled;
    private lastSyncTime;
    constructor(customTransformer: Transformer, tfjsLoader: TFJSLoader, config: BridgeConfig);
    /**
     * Unified inference API that works with both engines
     */
    inference(input: string | number[] | Float32Array, modelName: string, options?: {
        useCustomEngine?: boolean;
        returnAttentionWeights?: boolean;
        returnHiddenStates?: boolean;
        maxLength?: number;
    }): Promise<InferenceResult>;
    /**
     * Run inference using custom transformer engine
     */
    private runCustomInference;
    /**
     * Run inference using TensorFlow.js model
     */
    private runTFJSInference;
    /**
     * Preprocess input for inference
     */
    private preprocessInput;
    /**
     * Simple tokenization (in real implementation, use proper tokenizer)
     */
    private tokenizeString;
    /**
     * Postprocess inference results
     */
    private postprocessResult;
    /**
     * Apply softmax to logits
     */
    private applySoftmax;
    /**
     * Extract predictions from transformer state
     */
    private extractPredictions;
    /**
     * Extract attention weights from transformer state
     */
    private extractAttentionWeights;
    /**
     * Extract hidden states from transformer state
     */
    private extractHiddenStates;
    /**
     * Synchronize engines based on configuration
     */
    private syncEngines;
    /**
     * Bidirectional synchronization
     */
    private bidirectionalSync;
    /**
     * Sync from TensorFlow.js to custom engine
     */
    private syncTFJSToCustom;
    /**
     * Sync from custom engine to TensorFlow.js
     */
    private syncCustomToTFJS;
    /**
     * Convert Matrix to TensorFlow.js tensor
     */
    matrixToTensor(matrix: Matrix): tf.Tensor2D;
    /**
     * Convert TensorFlow.js tensor to Matrix
     */
    tensorToMatrix(tensor: tf.Tensor): Promise<Matrix>;
    /**
     * Get visualization data combining both engines
     */
    getCombinedVisualizationData(inputTokens: number[], outputTokens: number[], modelName: string): Promise<VisualizationData[]>;
    /**
     * Get visualization data from TensorFlow.js model
     */
    private getTFJSVisualizationData;
    /**
     * Enable or disable real-time synchronization
     */
    setSyncEnabled(enabled: boolean): void;
    /**
     * Update bridge configuration
     */
    updateConfig(newConfig: Partial<BridgeConfig>): void;
    /**
     * Get current configuration
     */
    getConfig(): BridgeConfig;
    /**
     * Check if latency is within acceptable limits
     */
    isLatencyAcceptable(latency: number): boolean;
    /**
     * Cleanup resources
     */
    dispose(): void;
}
