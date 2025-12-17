import { Matrix } from '../types/index';
/**
 * Positional encoding implementation for transformer models
 */
export declare class PositionalEncoding {
    private maxLength;
    private dModel;
    private encodingMatrix;
    constructor(maxLength: number, dModel: number);
    /**
     * Create the positional encoding matrix
     */
    private createPositionalEncoding;
    /**
     * Add positional encoding to input embeddings
     */
    encode(embeddings: Matrix): Matrix;
    /**
     * Get positional encoding for a specific sequence length
     */
    getEncoding(sequenceLength: number): Matrix;
    /**
     * Get the full encoding matrix (for visualization)
     */
    getFullEncoding(): Matrix;
}
