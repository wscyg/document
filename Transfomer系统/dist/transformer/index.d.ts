import { Matrix, TransformerConfig, TransformerState, Sequence, VisualizationData } from '../types/index';
import { PositionalEncoding } from './positional-encoding';
import { TransformerEncoder } from './encoder';
import { TransformerDecoder } from './decoder';
/**
 * Complete transformer model implementation
 */
export declare class Transformer {
    private config;
    private inputEmbeddings;
    private outputEmbeddings;
    private positionalEncoding;
    private encoder;
    private decoder;
    private outputProjection;
    constructor(config: TransformerConfig);
    /**
     * Validate transformer configuration
     */
    private validateConfig;
    /**
     * Initialize all model components
     */
    private initializeModel;
    /**
     * Forward pass through the complete transformer
     */
    forward(inputTokens: number[], outputTokens: number[]): TransformerState;
    /**
     * Convert token IDs to embeddings
     */
    private embedTokens;
    /**
     * Generate next token probabilities
     */
    generateNextToken(inputTokens: number[], outputTokens: number[]): Float32Array;
    /**
     * Get step-by-step visualization data
     */
    getVisualizationData(inputTokens: number[], outputTokens: number[]): VisualizationData[];
    /**
     * Get model configuration
     */
    getConfig(): TransformerConfig;
    /**
     * Get input embeddings matrix (for visualization)
     */
    getInputEmbeddings(): Matrix;
    /**
     * Get output embeddings matrix (for visualization)
     */
    getOutputEmbeddings(): Matrix;
    /**
     * Get positional encoding (for visualization)
     */
    getPositionalEncoding(): PositionalEncoding;
    /**
     * Get encoder (for visualization)
     */
    getEncoder(): TransformerEncoder;
    /**
     * Get decoder (for visualization)
     */
    getDecoder(): TransformerDecoder;
    /**
     * Create a sequence object from tokens
     */
    createSequence(tokens: number[], texts: string[]): Sequence;
}
export * from '../types/index';
export * from '../math/matrix';
export * from './attention';
export * from './positional-encoding';
export * from './layer-norm';
export * from './feedforward';
export * from './encoder';
export * from './decoder';
