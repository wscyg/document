import { Matrix, AttentionOutput } from '../types/index';
/**
 * Multi-head self-attention mechanism implementation
 */
export declare class MultiHeadAttention {
    private dModel;
    private numHeads;
    private dropoutRate;
    private wq;
    private wk;
    private wv;
    private wo;
    private dHead;
    constructor(dModel: number, numHeads: number, dropoutRate?: number);
    /**
     * Forward pass through multi-head attention
     */
    forward(query: Matrix, key: Matrix, value: Matrix, mask?: Matrix): AttentionOutput;
    /**
     * Single head attention computation
     */
    private singleHeadAttention;
    /**
     * Scaled dot-product attention: Attention(Q,K,V) = softmax(QK^T/√d_k)V
     */
    private scaledDotProductAttention;
    /**
     * Apply attention mask (set masked positions to large negative value)
     */
    private applyMask;
    /**
     * Apply dropout to attention weights
     */
    private applyDropout;
    /**
     * Concatenate outputs from all heads
     */
    private concatenateHeads;
    /**
     * Create causal mask for decoder self-attention
     */
    static createCausalMask(sequenceLength: number): Matrix;
    /**
     * Get query weights for a specific head (for visualization)
     */
    getQueryWeights(head: number): Matrix;
    /**
     * Get key weights for a specific head (for visualization)
     */
    getKeyWeights(head: number): Matrix;
    /**
     * Get value weights for a specific head (for visualization)
     */
    getValueWeights(head: number): Matrix;
    /**
     * Get output projection weights (for visualization)
     */
    getOutputWeights(): Matrix;
}
