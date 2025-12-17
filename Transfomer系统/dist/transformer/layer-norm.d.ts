import { Matrix } from '../types/index';
/**
 * Layer normalization implementation
 */
export declare class LayerNorm {
    private dModel;
    private epsilon;
    private gamma;
    private beta;
    constructor(dModel: number, epsilon?: number);
    /**
     * Apply layer normalization
     */
    forward(input: Matrix): Matrix;
    /**
     * Get the scale parameters (for visualization)
     */
    getGamma(): Matrix;
    /**
     * Get the shift parameters (for visualization)
     */
    getBeta(): Matrix;
    /**
     * Set the scale parameters (for training/fine-tuning)
     */
    setGamma(gamma: Matrix): void;
    /**
     * Set the shift parameters (for training/fine-tuning)
     */
    setBeta(beta: Matrix): void;
}
