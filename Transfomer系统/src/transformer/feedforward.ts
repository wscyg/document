import { Matrix } from '../types/index';
import { MatrixOps } from '../math/matrix';

/**
 * Position-wise feedforward network implementation
 */
export class FeedForward {
  private w1: Matrix;  // First linear transformation
  private b1: Matrix;  // First bias
  private w2: Matrix;  // Second linear transformation  
  private b2: Matrix;  // Second bias

  constructor(
    private dModel: number,
    private dFeedforward: number,
    private dropoutRate: number = 0.0
  ) {
    // Initialize weights with Xavier initialization
    this.w1 = MatrixOps.random(dModel, dFeedforward);
    this.b1 = MatrixOps.zeros(1, dFeedforward);
    this.w2 = MatrixOps.random(dFeedforward, dModel);
    this.b2 = MatrixOps.zeros(1, dModel);
  }

  /**
   * Forward pass through the feedforward network
   * FFN(x) = max(0, xW1 + b1)W2 + b2
   */
  forward(input: Matrix): Matrix {
    return this.forwardDetailed(input).output;
  }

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
  } {
    if (input.cols !== this.dModel) {
      throw new Error(`Input dimension ${input.cols} doesn't match expected ${this.dModel}`);
    }

    // First linear transformation: x * W1 + b1
    const linear1 = MatrixOps.multiply(input, this.w1);
    const biased1 = this.addBias(linear1, this.b1);

    // Apply ReLU/GELU activation
    const activated = MatrixOps.gelu(biased1);

    // Apply dropout (in training mode - simplified for visualization)
    const dropped = this.applyDropout(activated, this.dropoutRate);

    // Second linear transformation: activated * W2 + b2
    const linear2 = MatrixOps.multiply(dropped, this.w2);
    const output = this.addBias(linear2, this.b2);

    return { linear1, biased1, activated, dropped, linear2, output };
  }

  /**
   * Add bias to matrix (broadcast bias across all sequence positions)
   */
  private addBias(matrix: Matrix, bias: Matrix): Matrix {
    const result = MatrixOps.create(matrix.rows, matrix.cols);
    
    for (let i = 0; i < matrix.rows; i++) {
      for (let j = 0; j < matrix.cols; j++) {
        result.data[i * matrix.cols + j] = matrix.data[i * matrix.cols + j] + bias.data[j];
      }
    }
    
    return result;
  }

  /**
   * Apply dropout (simplified - in real training this would be stochastic)
   */
  private applyDropout(matrix: Matrix, rate: number): Matrix {
    if (rate === 0.0) {
      return matrix;
    }
    
    // For visualization purposes, we'll just scale by (1 - rate)
    // In real training, this would randomly zero out elements
    return MatrixOps.scale(matrix, 1.0 - rate);
  }

  /**
   * Get the first weight matrix (for visualization)
   */
  getW1(): Matrix {
    return MatrixOps.copy(this.w1);
  }

  /**
   * Get the second weight matrix (for visualization)
   */
  getW2(): Matrix {
    return MatrixOps.copy(this.w2);
  }

  /**
   * Get the first bias vector (for visualization)
   */
  getB1(): Matrix {
    return MatrixOps.copy(this.b1);
  }

  /**
   * Get the second bias vector (for visualization)
   */
  getB2(): Matrix {
    return MatrixOps.copy(this.b2);
  }

  /**
   * Set weights (for training/fine-tuning)
   */
  setWeights(w1: Matrix, b1: Matrix, w2: Matrix, b2: Matrix): void {
    if (w1.rows !== this.dModel || w1.cols !== this.dFeedforward) {
      throw new Error(`W1 dimensions must be ${this.dModel}x${this.dFeedforward}`);
    }
    if (w2.rows !== this.dFeedforward || w2.cols !== this.dModel) {
      throw new Error(`W2 dimensions must be ${this.dFeedforward}x${this.dModel}`);
    }
    if (b1.rows !== 1 || b1.cols !== this.dFeedforward) {
      throw new Error(`B1 dimensions must be 1x${this.dFeedforward}`);
    }
    if (b2.rows !== 1 || b2.cols !== this.dModel) {
      throw new Error(`B2 dimensions must be 1x${this.dModel}`);
    }
    
    this.w1 = MatrixOps.copy(w1);
    this.b1 = MatrixOps.copy(b1);
    this.w2 = MatrixOps.copy(w2);
    this.b2 = MatrixOps.copy(b2);
  }
}