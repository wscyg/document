import { MatrixOps } from '../math/matrix.js';
/**
 * Layer normalization implementation
 */
export class LayerNorm {
    constructor(dModel, epsilon = 1e-6) {
        this.dModel = dModel;
        this.epsilon = epsilon;
        // Initialize gamma to ones and beta to zeros
        this.gamma = MatrixOps.ones(1, dModel);
        this.beta = MatrixOps.zeros(1, dModel);
    }
    /**
     * Apply layer normalization
     */
    forward(input) {
        if (input.cols !== this.dModel) {
            throw new Error(`Input dimension ${input.cols} doesn't match expected ${this.dModel}`);
        }
        const result = MatrixOps.create(input.rows, input.cols);
        for (let i = 0; i < input.rows; i++) {
            // Compute mean for this sequence position
            let mean = 0;
            for (let j = 0; j < input.cols; j++) {
                mean += input.data[i * input.cols + j];
            }
            mean /= input.cols;
            // Compute variance for this sequence position
            let variance = 0;
            for (let j = 0; j < input.cols; j++) {
                const diff = input.data[i * input.cols + j] - mean;
                variance += diff * diff;
            }
            variance /= input.cols;
            // Apply normalization with learnable parameters
            const std = Math.sqrt(variance + this.epsilon);
            for (let j = 0; j < input.cols; j++) {
                const normalized = (input.data[i * input.cols + j] - mean) / std;
                result.data[i * input.cols + j] = this.gamma.data[j] * normalized + this.beta.data[j];
            }
        }
        return result;
    }
    /**
     * Get the scale parameters (for visualization)
     */
    getGamma() {
        return MatrixOps.copy(this.gamma);
    }
    /**
     * Get the shift parameters (for visualization)
     */
    getBeta() {
        return MatrixOps.copy(this.beta);
    }
    /**
     * Set the scale parameters (for training/fine-tuning)
     */
    setGamma(gamma) {
        if (gamma.rows !== 1 || gamma.cols !== this.dModel) {
            throw new Error(`Gamma dimensions must be 1x${this.dModel}`);
        }
        this.gamma = MatrixOps.copy(gamma);
    }
    /**
     * Set the shift parameters (for training/fine-tuning)
     */
    setBeta(beta) {
        if (beta.rows !== 1 || beta.cols !== this.dModel) {
            throw new Error(`Beta dimensions must be 1x${this.dModel}`);
        }
        this.beta = MatrixOps.copy(beta);
    }
}
