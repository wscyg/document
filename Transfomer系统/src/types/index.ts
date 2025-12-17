/**
 * Core type definitions for the transformer visualization system
 */

export interface Matrix {
  data: Float32Array;
  rows: number;
  cols: number;
}

export interface TransformerConfig {
  dModel: number;           // Model dimension (e.g., 512)
  numHeads: number;         // Number of attention heads (e.g., 8)
  numLayers: number;        // Number of encoder/decoder layers (e.g., 6)
  dFeedforward: number;     // Feedforward dimension (e.g., 2048)
  vocabSize: number;        // Vocabulary size
  maxSequenceLength: number; // Maximum sequence length
  dropoutRate: number;      // Dropout rate for training
}

export interface AttentionComputationDetails {
  q: Matrix;                // [seq_len, d_head] Query projections
  k: Matrix;                // [seq_len, d_head] Key projections
  v: Matrix;                // [seq_len, d_head] Value projections
  qkT: Matrix;              // [seq_len, seq_len] Raw attention scores QK^T
  scaledScores: Matrix;     // [seq_len, seq_len] Scaled scores QK^T/√d_k
  maskedScores?: Matrix;    // [seq_len, seq_len] Scores after applying mask (if any)
  softmaxWeights: Matrix;   // [seq_len, seq_len] Softmaxed attention weights
  droppedWeights: Matrix;   // [seq_len, seq_len] Weights after dropout (for viz)
  headOutput?: Matrix;      // [seq_len, d_head] Output of this head before concatenation
}

export interface AttentionWeights {
  weights: Matrix;          // [seq_len, seq_len] attention weights
  head: number;             // Which attention head this belongs to
  details?: AttentionComputationDetails; // Optional detailed computation trace per head
}

export interface AttentionOutput {
  output: Matrix;           // [seq_len, d_model] attention output
  weights: AttentionWeights[]; // Attention weights for each head
  concatenatedHeads?: Matrix;   // [seq_len, d_model] concatenation of all head outputs before WO
}

export interface LayerOutput {
  input: Matrix;            // Input to the layer
  attention: AttentionOutput; // Primary attention mechanism output
  feedforward: Matrix;      // Feedforward network output
  output: Matrix;           // Final layer output after residual + norm
  // Optional fields (mainly for decoder layers) to expose both attentions
  selfAttention?: AttentionOutput;   // Decoder masked self-attention output
  crossAttention?: AttentionOutput;  // Decoder cross-attention output
  // Optional intermediates from within the layer (for detailed visualization)
  intermediates?: {
    [name: string]: Matrix;
  };
}

export interface EncoderState {
  layers: LayerOutput[];    // Output from each encoder layer
  finalOutput: Matrix;      // Final encoder output
}

export interface DecoderState {
  layers: LayerOutput[];    // Output from each decoder layer
  finalOutput: Matrix;      // Final decoder output
}

export interface TransformerState {
  inputEmbeddings: Matrix;  // Input token embeddings
  outputEmbeddings: Matrix; // Output token embeddings (decoder)
  inputPositional: Matrix;  // Input positional encodings
  outputPositional: Matrix; // Output positional encodings
  encoder: EncoderState;    // Complete encoder state
  decoder: DecoderState;    // Complete decoder state
  logits: Matrix;          // Final output logits
}

export interface Token {
  id: number;
  text: string;
  position: number;
}

export interface Sequence {
  tokens: Token[];
  embeddings: Matrix;
}

export interface VisualizationData {
  step: string;             // Current processing step
  description: string;      // Human-readable description
  matrices: {               // All matrices at this step
    [key: string]: Matrix;
  };
  metadata?: {              // Optional metadata for visualization
    [key: string]: any;
  };
}

// TensorFlow.js Integration Types
export interface TFJSModel {
  name: string;
  url: string;
  type: 'bert' | 'gpt2' | 'universal-sentence-encoder' | 'custom';
  inputShape: number[];
  outputShape: number[];
  vocabSize?: number;
}

export interface ModelLoadProgress {
  modelName: string;
  progress: number;         // 0-1
  status: 'loading' | 'loaded' | 'error';
  message?: string;
}

export interface InferenceResult {
  predictions: Float32Array | number[][];
  attentionWeights?: Float32Array[];
  hiddenStates?: Float32Array[];
  timing: {
    preprocessTime: number;
    inferenceTime: number;
    postprocessTime: number;
    totalTime: number;
  };
}

export interface GPUMemoryInfo {
  totalMemoryMB: number;
  usedMemoryMB: number;
  availableMemoryMB: number;
  webglSupported: boolean;
  webgl2Supported: boolean;
}

export interface ModelQuantizationConfig {
  method: 'int8' | 'int16' | 'float16';
  sparsity?: number;        // 0-1, percentage of weights to zero
  compressionRatio?: number; // Target compression ratio
}

export interface BridgeConfig {
  syncMode: 'bidirectional' | 'tfjs-to-custom' | 'custom-to-tfjs';
  realTimeUpdates: boolean;
  maxLatency: number;       // Maximum acceptable latency in ms
  batchSize: number;
}