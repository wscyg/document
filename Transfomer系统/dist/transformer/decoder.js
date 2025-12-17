import { MatrixOps } from '../math/matrix.js';
import { MultiHeadAttention } from './attention.js';
import { FeedForward } from './feedforward.js';
import { LayerNorm } from './layer-norm.js';
/**
 * Single decoder layer implementation
 */
export class DecoderLayer {
    constructor(dModel, numHeads, dFeedforward, dropoutRate = 0.0) {
        this.selfAttention = new MultiHeadAttention(dModel, numHeads, dropoutRate);
        this.crossAttention = new MultiHeadAttention(dModel, numHeads, dropoutRate);
        this.feedforward = new FeedForward(dModel, dFeedforward, dropoutRate);
        this.norm1 = new LayerNorm(dModel);
        this.norm2 = new LayerNorm(dModel);
        this.norm3 = new LayerNorm(dModel);
    }
    /**
     * Forward pass through decoder layer
     * Uses pre-norm architecture with three sub-layers:
     * 1. Masked self-attention
     * 2. Cross-attention with encoder output
     * 3. Feedforward network
     */
    forward(input, encoderOutput, selfAttentionMask, crossAttentionMask) {
        // Store original input for residual connections
        const originalInput = MatrixOps.copy(input);
        // First sub-layer: Masked self-attention with residual connection
        const normed1 = this.norm1.forward(input);
        const selfAttentionOutput = this.selfAttention.forward(normed1, normed1, normed1, selfAttentionMask);
        const afterSelfAttention = MatrixOps.add(originalInput, selfAttentionOutput.output);
        // Second sub-layer: Cross-attention with encoder output
        const normed2 = this.norm2.forward(afterSelfAttention);
        const crossAttentionOutput = this.crossAttention.forward(normed2, // Query from decoder
        encoderOutput, // Key from encoder
        encoderOutput, // Value from encoder
        crossAttentionMask);
        const afterCrossAttention = MatrixOps.add(afterSelfAttention, crossAttentionOutput.output);
        // Third sub-layer: Feedforward with residual connection
        const normed3 = this.norm3.forward(afterCrossAttention);
        const feedforwardOutput = this.feedforward.forward(normed3);
        const finalOutput = MatrixOps.add(afterCrossAttention, feedforwardOutput);
        // For simplicity, we return the cross-attention as the main attention
        // In a full implementation, we might want to track both attention mechanisms
        return {
            input: originalInput,
            attention: crossAttentionOutput,
            feedforward: feedforwardOutput,
            output: finalOutput,
            selfAttention: selfAttentionOutput,
            crossAttention: crossAttentionOutput
        };
    }
    /**
     * Get self-attention mechanism (for visualization)
     */
    getSelfAttention() {
        return this.selfAttention;
    }
    /**
     * Get cross-attention mechanism (for visualization)
     */
    getCrossAttention() {
        return this.crossAttention;
    }
    /**
     * Get feedforward network (for visualization)
     */
    getFeedforward() {
        return this.feedforward;
    }
    /**
     * Get layer normalization modules (for visualization)
     */
    getLayerNorms() {
        return {
            norm1: this.norm1,
            norm2: this.norm2,
            norm3: this.norm3
        };
    }
}
/**
 * Complete transformer decoder stack
 */
export class TransformerDecoder {
    constructor(numLayers, dModel, numHeads, dFeedforward, dropoutRate = 0.0) {
        this.numLayers = numLayers;
        this.dModel = dModel;
        this.numHeads = numHeads;
        this.dFeedforward = dFeedforward;
        this.dropoutRate = dropoutRate;
        this.layers = [];
        for (let i = 0; i < numLayers; i++) {
            this.layers.push(new DecoderLayer(dModel, numHeads, dFeedforward, dropoutRate));
        }
    }
    /**
     * Forward pass through all decoder layers
     */
    forward(input, encoderOutput, selfAttentionMask, crossAttentionMask) {
        if (input.cols !== this.dModel) {
            throw new Error(`Input dimension ${input.cols} doesn't match model dimension ${this.dModel}`);
        }
        if (encoderOutput.cols !== this.dModel) {
            throw new Error(`Encoder output dimension ${encoderOutput.cols} doesn't match model dimension ${this.dModel}`);
        }
        const layerOutputs = [];
        let currentInput = input;
        // Pass through each decoder layer
        for (let i = 0; i < this.numLayers; i++) {
            const layerOutput = this.layers[i].forward(currentInput, encoderOutput, selfAttentionMask, crossAttentionMask);
            layerOutputs.push(layerOutput);
            currentInput = layerOutput.output;
        }
        return {
            layers: layerOutputs,
            finalOutput: currentInput
        };
    }
    /**
     * Get a specific decoder layer (for visualization)
     */
    getLayer(index) {
        if (index < 0 || index >= this.numLayers) {
            throw new Error(`Layer index ${index} out of range [0, ${this.numLayers})`);
        }
        return this.layers[index];
    }
    /**
     * Get all decoder layers (for visualization)
     */
    getAllLayers() {
        return [...this.layers];
    }
    /**
     * Get decoder configuration
     */
    getConfig() {
        return {
            numLayers: this.numLayers,
            dModel: this.dModel,
            numHeads: this.numHeads,
            dFeedforward: this.dFeedforward,
            dropoutRate: this.dropoutRate
        };
    }
}
