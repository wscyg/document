import { Matrix, LayerOutput, DecoderState } from '../types/index';
import { MultiHeadAttention } from './attention';
import { FeedForward } from './feedforward';
import { LayerNorm } from './layer-norm';
/**
 * Single decoder layer implementation
 */
export declare class DecoderLayer {
    private selfAttention;
    private crossAttention;
    private feedforward;
    private norm1;
    private norm2;
    private norm3;
    constructor(dModel: number, numHeads: number, dFeedforward: number, dropoutRate?: number);
    /**
     * Forward pass through decoder layer
     * Uses pre-norm architecture with three sub-layers:
     * 1. Masked self-attention
     * 2. Cross-attention with encoder output
     * 3. Feedforward network
     */
    forward(input: Matrix, encoderOutput: Matrix, selfAttentionMask?: Matrix, crossAttentionMask?: Matrix): LayerOutput;
    /**
     * Get self-attention mechanism (for visualization)
     */
    getSelfAttention(): MultiHeadAttention;
    /**
     * Get cross-attention mechanism (for visualization)
     */
    getCrossAttention(): MultiHeadAttention;
    /**
     * Get feedforward network (for visualization)
     */
    getFeedforward(): FeedForward;
    /**
     * Get layer normalization modules (for visualization)
     */
    getLayerNorms(): {
        norm1: LayerNorm;
        norm2: LayerNorm;
        norm3: LayerNorm;
    };
}
/**
 * Complete transformer decoder stack
 */
export declare class TransformerDecoder {
    private numLayers;
    private dModel;
    private numHeads;
    private dFeedforward;
    private dropoutRate;
    private layers;
    constructor(numLayers: number, dModel: number, numHeads: number, dFeedforward: number, dropoutRate?: number);
    /**
     * Forward pass through all decoder layers
     */
    forward(input: Matrix, encoderOutput: Matrix, selfAttentionMask?: Matrix, crossAttentionMask?: Matrix): DecoderState;
    /**
     * Get a specific decoder layer (for visualization)
     */
    getLayer(index: number): DecoderLayer;
    /**
     * Get all decoder layers (for visualization)
     */
    getAllLayers(): DecoderLayer[];
    /**
     * Get decoder configuration
     */
    getConfig(): {
        numLayers: number;
        dModel: number;
        numHeads: number;
        dFeedforward: number;
        dropoutRate: number;
    };
}
