/**
 * Core type definitions for the transformer visualization system
 */
export interface Matrix {
    data: Float32Array;
    rows: number;
    cols: number;
}
export interface TransformerConfig {
    dModel: number;
    numHeads: number;
    numLayers: number;
    dFeedforward: number;
    vocabSize: number;
    maxSequenceLength: number;
    dropoutRate: number;
}
export interface AttentionComputationDetails {
    q: Matrix;
    k: Matrix;
    v: Matrix;
    qkT: Matrix;
    scaledScores: Matrix;
    maskedScores?: Matrix;
    softmaxWeights: Matrix;
    droppedWeights: Matrix;
    headOutput?: Matrix;
}
export interface AttentionWeights {
    weights: Matrix;
    head: number;
    details?: AttentionComputationDetails;
}
export interface AttentionOutput {
    output: Matrix;
    weights: AttentionWeights[];
    concatenatedHeads?: Matrix;
}
export interface LayerOutput {
    input: Matrix;
    attention: AttentionOutput;
    feedforward: Matrix;
    output: Matrix;
    selfAttention?: AttentionOutput;
    crossAttention?: AttentionOutput;
    intermediates?: {
        [name: string]: Matrix;
    };
}
export interface EncoderState {
    layers: LayerOutput[];
    finalOutput: Matrix;
}
export interface DecoderState {
    layers: LayerOutput[];
    finalOutput: Matrix;
}
export interface TransformerState {
    inputEmbeddings: Matrix;
    outputEmbeddings: Matrix;
    inputPositional: Matrix;
    outputPositional: Matrix;
    encoder: EncoderState;
    decoder: DecoderState;
    logits: Matrix;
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
    step: string;
    description: string;
    matrices: {
        [key: string]: Matrix;
    };
    metadata?: {
        [key: string]: any;
    };
}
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
    progress: number;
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
    sparsity?: number;
    compressionRatio?: number;
}
export interface BridgeConfig {
    syncMode: 'bidirectional' | 'tfjs-to-custom' | 'custom-to-tfjs';
    realTimeUpdates: boolean;
    maxLatency: number;
    batchSize: number;
}
