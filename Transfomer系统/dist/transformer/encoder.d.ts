import { Matrix, LayerOutput, EncoderState } from '../types/index';
import { MultiHeadAttention } from './attention';
import { FeedForward } from './feedforward';
import { LayerNorm } from './layer-norm';
/**
 * Single encoder layer implementation
 */
export declare class EncoderLayer {
    private attention;
    private feedforward;
    private norm1;
    private norm2;
    constructor(dModel: number, numHeads: number, dFeedforward: number, dropoutRate?: number);
    /**
     * Forward pass through encoder layer
     * Uses pre-norm architecture: norm -> attention -> residual -> norm -> ffn -> residual
     */
    forward(input: Matrix, mask?: Matrix): LayerOutput;
    /**
     * Get attention mechanism (for visualization)
     */
    getAttention(): MultiHeadAttention;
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
    };
}
/**
 * Complete transformer encoder stack
 */
export declare class TransformerEncoder {
    private numLayers;
    private dModel;
    private numHeads;
    private dFeedforward;
    private dropoutRate;
    private layers;
    constructor(numLayers: number, dModel: number, numHeads: number, dFeedforward: number, dropoutRate?: number);
    /**
     * Forward pass through all encoder layers
     */
    forward(input: Matrix, mask?: Matrix): EncoderState;
    /**
     * Get a specific encoder layer (for visualization)
     */
    getLayer(index: number): EncoderLayer;
    /**
     * Get all encoder layers (for visualization)
     */
    getAllLayers(): EncoderLayer[];
    /**
     * Get encoder configuration
     */
    getConfig(): {
        numLayers: number;
        dModel: number;
        numHeads: number;
        dFeedforward: number;
        dropoutRate: number;
    };
}
