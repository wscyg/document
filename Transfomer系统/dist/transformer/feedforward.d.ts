import { Matrix } from '../types/index';
/**
 * Position-wise feedforward network implementation
 */
export declare class FeedForward {
    private dModel;
    private dFeedforward;
    private dropoutRate;
    private w1;
    private b1;
    private w2;
    private b2;
    constructor(dModel: number, dFeedforward: number, dropoutRate?: number);
    /**
     * Forward pass through the feedforward network
     * FFN(x) = max(0, xW1 + b1)W2 + b2
     */
    forward(input: Matrix): Matrix;
    /**
     * Detailed forward pass returning all intermediate matrices
     */
    forwardDetailed(input: Matrix): {
        linear1: Matrix;
        biased1: Matrix;
        activated: Matrix;
        dropped: Matrix;
        linear2: Matrix;
        output: Matrix;
    };
    /**
     * Add bias to matrix (broadcast bias across all sequence positions)
     */
    private addBias;
    /**
     * Apply dropout (simplified - in real training this would be stochastic)
     */
    private applyDropout;
    /**
     * Get the first weight matrix (for visualization)
     */
    getW1(): Matrix;
    /**
     * Get the second weight matrix (for visualization)
     */
    getW2(): Matrix;
    /**
     * Get the first bias vector (for visualization)
     */
    getB1(): Matrix;
    /**
     * Get the second bias vector (for visualization)
     */
    getB2(): Matrix;
    /**
     * Set weights (for training/fine-tuning)
     */
    setWeights(w1: Matrix, b1: Matrix, w2: Matrix, b2: Matrix): void;
}
