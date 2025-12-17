/**
 * Bridge between Custom Transformer and TensorFlow.js
 * Enables bidirectional synchronization and unified API
 */

import * as tf from '@tensorflow/tfjs';
import { 
  Matrix, 
  TransformerState, 
  InferenceResult, 
  BridgeConfig,
  VisualizationData 
} from '../types/index';
import { Transformer } from '../transformer/index';
import { TFJSLoader } from './tfjs-loader';

export class TFJSBridge {
  private config: BridgeConfig;
  private customTransformer: Transformer;
  private tfjsLoader: TFJSLoader;
  private syncEnabled: boolean = true;
  private lastSyncTime: number = 0;

  constructor(
    customTransformer: Transformer,
    tfjsLoader: TFJSLoader,
    config: BridgeConfig
  ) {
    this.customTransformer = customTransformer;
    this.tfjsLoader = tfjsLoader;
    this.config = config;
  }

  /**
   * Unified inference API that works with both engines
   */
  async inference(
    input: string | number[] | Float32Array,
    modelName: string,
    options: {
      useCustomEngine?: boolean;
      returnAttentionWeights?: boolean;
      returnHiddenStates?: boolean;
      maxLength?: number;
    } = {}
  ): Promise<InferenceResult> {
    const startTime = performance.now();
    const timing = {
      preprocessTime: 0,
      inferenceTime: 0,
      postprocessTime: 0,
      totalTime: 0
    };

    try {
      // Preprocessing
      const preprocessStart = performance.now();
      const processedInput = await this.preprocessInput(input, modelName);
      timing.preprocessTime = performance.now() - preprocessStart;

      // Inference
      const inferenceStart = performance.now();
      let result: InferenceResult;

      if (options.useCustomEngine) {
        result = await this.runCustomInference(processedInput, options);
      } else {
        result = await this.runTFJSInference(processedInput, modelName, options);
      }
      
      timing.inferenceTime = performance.now() - inferenceStart;

      // Postprocessing
      const postprocessStart = performance.now();
      result = await this.postprocessResult(result, modelName);
      timing.postprocessTime = performance.now() - postprocessStart;

      timing.totalTime = performance.now() - startTime;
      result.timing = timing;

      // Sync engines if enabled
      if (this.config.syncMode !== 'custom-to-tfjs' && this.syncEnabled) {
        await this.syncEngines(result, modelName);
      }

      return result;

    } catch (error) {
      const errorMessage = error instanceof Error ? error.message : 'Unknown inference error';
      console.error('Inference failed:', errorMessage);
      throw new Error(`Inference failed: ${errorMessage}`);
    }
  }

  /**
   * Run inference using custom transformer engine
   */
  private async runCustomInference(
    input: { tokenIds: number[], embeddings?: Matrix },
    options: any
  ): Promise<InferenceResult> {
    const { tokenIds } = input;
    
    // Use empty output tokens for encoder-only inference
    const outputTokens = options.maxLength ? new Array(options.maxLength).fill(0) : [0];
    
    // Get transformer state with visualization data
    const state = this.customTransformer.forward(tokenIds, outputTokens);
    
    // Extract predictions from logits
    const predictions = this.extractPredictions(state);
    
    const result: InferenceResult = {
      predictions,
      timing: { preprocessTime: 0, inferenceTime: 0, postprocessTime: 0, totalTime: 0 }
    };

    // Add attention weights if requested
    if (options.returnAttentionWeights) {
      result.attentionWeights = this.extractAttentionWeights(state);
    }

    // Add hidden states if requested
    if (options.returnHiddenStates) {
      result.hiddenStates = this.extractHiddenStates(state);
    }

    return result;
  }

  /**
   * Run inference using TensorFlow.js model
   */
  private async runTFJSInference(
    input: { tokenIds: number[], embeddings?: Matrix },
    modelName: string,
    options: any
  ): Promise<InferenceResult> {
    const model = this.tfjsLoader.getModel(modelName);
    if (!model) {
      throw new Error(`Model ${modelName} not loaded`);
    }

    // Convert input to tensor
    const inputTensor = tf.tensor2d([input.tokenIds]);
    
    let predictions: tf.Tensor | undefined;
    let attentionWeights: tf.Tensor[] | undefined;
    let hiddenStates: tf.Tensor[] | undefined;

    try {
      if (model instanceof tf.LayersModel) {
        // For LayersModel, we can potentially get intermediate outputs
        predictions = model.predict(inputTensor) as tf.Tensor;
      } else {
        // For GraphModel, use execute for more control
        const outputs = model.execute(inputTensor);
        
        if (Array.isArray(outputs)) {
          predictions = outputs[0];
          // Additional outputs might be attention weights or hidden states
          if (options.returnAttentionWeights && outputs.length > 1) {
            attentionWeights = outputs.slice(1).filter((_, i) => i % 2 === 0);
          }
          if (options.returnHiddenStates && outputs.length > 1) {
            hiddenStates = outputs.slice(1).filter((_, i) => i % 2 === 1);
          }
        } else {
          predictions = outputs;
        }
      }

      if (!predictions) {
        throw new Error('No predictions generated');
      }

      const result: InferenceResult = {
        predictions: await predictions.data() as Float32Array,
        timing: { preprocessTime: 0, inferenceTime: 0, postprocessTime: 0, totalTime: 0 }
      };

      // Convert attention weights to Float32Array if available
      if (attentionWeights && options.returnAttentionWeights) {
        result.attentionWeights = await Promise.all(
          attentionWeights.map(tensor => tensor.data() as Promise<Float32Array>)
        );
      }

      // Convert hidden states to Float32Array if available
      if (hiddenStates && options.returnHiddenStates) {
        result.hiddenStates = await Promise.all(
          hiddenStates.map(tensor => tensor.data() as Promise<Float32Array>)
        );
      }

      return result;

    } finally {
      // Clean up tensors
      inputTensor.dispose();
      predictions?.dispose();
      attentionWeights?.forEach(tensor => tensor.dispose());
      hiddenStates?.forEach(tensor => tensor.dispose());
    }
  }

  /**
   * Preprocess input for inference
   */
  private async preprocessInput(
    input: string | number[] | Float32Array,
    modelName: string
  ): Promise<{ tokenIds: number[], embeddings?: Matrix }> {
    if (typeof input === 'string') {
      // Tokenize string input (simplified tokenization)
      const tokenIds = this.tokenizeString(input);
      return { tokenIds };
    } else if (Array.isArray(input) || input instanceof Float32Array) {
      const tokenIds = Array.isArray(input) ? input : Array.from(input);
      return { tokenIds };
    } else {
      throw new Error('Unsupported input type');
    }
  }

  /**
   * Simple tokenization (in real implementation, use proper tokenizer)
   */
  private tokenizeString(text: string): number[] {
    // This is a simplified tokenizer
    // In practice, you'd use a proper tokenizer like BPE or WordPiece
    const words = text.toLowerCase().split(/\s+/);
    return words.map(word => {
      // Simple hash-based tokenization for demo
      let hash = 0;
      for (let i = 0; i < word.length; i++) {
        hash = ((hash << 5) - hash + word.charCodeAt(i)) & 0x7fffffff;
      }
      return hash % 30000; // Limit to vocabulary size
    });
  }

  /**
   * Postprocess inference results
   */
  private async postprocessResult(
    result: InferenceResult,
    modelName: string
  ): Promise<InferenceResult> {
    // Apply softmax if predictions are logits
    if (result.predictions instanceof Float32Array) {
      const softmaxResult = this.applySoftmax(result.predictions);
      result.predictions = softmaxResult;
    }

    return result;
  }

  /**
   * Apply softmax to logits
   */
  private applySoftmax(logits: Float32Array): Float32Array {
    const maxLogit = Math.max(...logits);
    let sumExp = 0;
    
    const result = new Float32Array(logits.length);
    for (let i = 0; i < logits.length; i++) {
      result[i] = Math.exp(logits[i] - maxLogit);
      sumExp += result[i];
    }
    
    for (let i = 0; i < result.length; i++) {
      result[i] /= sumExp;
    }
    
    return result;
  }

  /**
   * Extract predictions from transformer state
   */
  private extractPredictions(state: TransformerState): Float32Array {
    const logits = state.logits;
    const lastPosition = logits.rows - 1;
    
    const predictions = new Float32Array(logits.cols);
    for (let i = 0; i < logits.cols; i++) {
      predictions[i] = logits.data[lastPosition * logits.cols + i];
    }
    
    return this.applySoftmax(predictions);
  }

  /**
   * Extract attention weights from transformer state
   */
  private extractAttentionWeights(state: TransformerState): Float32Array[] {
    const weights: Float32Array[] = [];
    
    // Extract from encoder layers
    for (const layer of state.encoder.layers) {
      for (const headWeights of layer.attention.weights) {
        weights.push(new Float32Array(headWeights.weights.data));
      }
    }
    
    // Extract from decoder layers
    for (const layer of state.decoder.layers) {
      for (const headWeights of layer.attention.weights) {
        weights.push(new Float32Array(headWeights.weights.data));
      }
    }
    
    return weights;
  }

  /**
   * Extract hidden states from transformer state
   */
  private extractHiddenStates(state: TransformerState): Float32Array[] {
    const hiddenStates: Float32Array[] = [];
    
    // Add input embeddings
    hiddenStates.push(new Float32Array(state.inputEmbeddings.data));
    
    // Add encoder layer outputs
    for (const layer of state.encoder.layers) {
      hiddenStates.push(new Float32Array(layer.output.data));
    }
    
    // Add decoder layer outputs
    for (const layer of state.decoder.layers) {
      hiddenStates.push(new Float32Array(layer.output.data));
    }
    
    return hiddenStates;
  }

  /**
   * Synchronize engines based on configuration
   */
  private async syncEngines(result: InferenceResult, modelName: string): Promise<void> {
    const now = performance.now();
    
    // Check if we should sync based on timing constraints
    if (now - this.lastSyncTime < 1000 / 60) { // Limit to 60 FPS
      return;
    }

    try {
      switch (this.config.syncMode) {
        case 'bidirectional':
          await this.bidirectionalSync(result, modelName);
          break;
        case 'tfjs-to-custom':
          await this.syncTFJSToCustom(result, modelName);
          break;
        case 'custom-to-tfjs':
          await this.syncCustomToTFJS(result, modelName);
          break;
      }
      
      this.lastSyncTime = now;
    } catch (error) {
      console.warn('Engine synchronization failed:', error);
    }
  }

  /**
   * Bidirectional synchronization
   */
  private async bidirectionalSync(_result: InferenceResult, _modelName: string): Promise<void> {
    // This would implement complex bidirectional synchronization
    // For now, it's a placeholder
    console.log('Bidirectional sync not yet implemented');
  }

  /**
   * Sync from TensorFlow.js to custom engine
   */
  private async syncTFJSToCustom(_result: InferenceResult, _modelName: string): Promise<void> {
    // Transfer learned representations from TFJS model to custom engine
    console.log('TFJS to custom sync not yet implemented');
  }

  /**
   * Sync from custom engine to TensorFlow.js
   */
  private async syncCustomToTFJS(_result: InferenceResult, _modelName: string): Promise<void> {
    // Transfer custom engine state to TFJS model
    console.log('Custom to TFJS sync not yet implemented');
  }

  /**
   * Convert Matrix to TensorFlow.js tensor
   */
  matrixToTensor(matrix: Matrix): tf.Tensor2D {
    return tf.tensor2d(Array.from(matrix.data), [matrix.rows, matrix.cols]);
  }

  /**
   * Convert TensorFlow.js tensor to Matrix
   */
  async tensorToMatrix(tensor: tf.Tensor): Promise<Matrix> {
    const shape = tensor.shape;
    const data = await tensor.data();
    
    if (shape.length !== 2) {
      throw new Error('Only 2D tensors are supported for Matrix conversion');
    }
    
    return {
      data: new Float32Array(data),
      rows: shape[0],
      cols: shape[1]
    };
  }

  /**
   * Get visualization data combining both engines
   */
  async getCombinedVisualizationData(
    inputTokens: number[],
    outputTokens: number[],
    modelName: string
  ): Promise<VisualizationData[]> {
    const customData = this.customTransformer.getVisualizationData(inputTokens, outputTokens);
    
    // Add TensorFlow.js model data if available
    const tfjsModel = this.tfjsLoader.getModel(modelName);
    if (tfjsModel) {
      const tfjsData = await this.getTFJSVisualizationData(inputTokens, tfjsModel);
      return [...customData, ...tfjsData];
    }
    
    return customData;
  }

  /**
   * Get visualization data from TensorFlow.js model
   */
  private async getTFJSVisualizationData(
    _inputTokens: number[],
    _model: tf.LayersModel | tf.GraphModel
  ): Promise<VisualizationData[]> {
    // This would extract intermediate activations from the TFJS model
    // For now, return empty array
    return [];
  }

  /**
   * Enable or disable real-time synchronization
   */
  setSyncEnabled(enabled: boolean): void {
    this.syncEnabled = enabled;
  }

  /**
   * Update bridge configuration
   */
  updateConfig(newConfig: Partial<BridgeConfig>): void {
    this.config = { ...this.config, ...newConfig };
  }

  /**
   * Get current configuration
   */
  getConfig(): BridgeConfig {
    return { ...this.config };
  }

  /**
   * Check if latency is within acceptable limits
   */
  isLatencyAcceptable(latency: number): boolean {
    return latency <= this.config.maxLatency;
  }

  /**
   * Cleanup resources
   */
  dispose(): void {
    this.syncEnabled = false;
    // Additional cleanup if needed
  }
}