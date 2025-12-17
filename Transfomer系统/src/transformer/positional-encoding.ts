import { Matrix } from '../types/index';
import { MatrixOps } from '../math/matrix';

/**
 * Positional encoding implementation for transformer models
 */
export class PositionalEncoding {
  private encodingMatrix: Matrix;

  constructor(
    private maxLength: number,
    private dModel: number
  ) {
    this.encodingMatrix = this.createPositionalEncoding();
  }

  /**
   * Create the positional encoding matrix
   */
  private createPositionalEncoding(): Matrix {
    const encoding = MatrixOps.zeros(this.maxLength, this.dModel);
    
    for (let pos = 0; pos < this.maxLength; pos++) {
      for (let i = 0; i < this.dModel; i += 2) {
        const angle = pos / Math.pow(10000, i / this.dModel);
        
        // Apply sin to even indices
        encoding.data[pos * this.dModel + i] = Math.sin(angle);
        
        // Apply cos to odd indices (if exists)
        if (i + 1 < this.dModel) {
          encoding.data[pos * this.dModel + (i + 1)] = Math.cos(angle);
        }
      }
    }
    
    return encoding;
  }

  /**
   * Add positional encoding to input embeddings
   */
  encode(embeddings: Matrix): Matrix {
    if (embeddings.rows > this.maxLength) {
      throw new Error(`Sequence length ${embeddings.rows} exceeds maximum ${this.maxLength}`);
    }
    
    if (embeddings.cols !== this.dModel) {
      throw new Error(`Embedding dimension ${embeddings.cols} doesn't match model dimension ${this.dModel}`);
    }

    // Extract the relevant portion of the positional encoding
    const posEncoding = MatrixOps.slice(
      this.encodingMatrix, 
      0, embeddings.rows, 
      0, this.dModel
    );
    
    return MatrixOps.add(embeddings, posEncoding);
  }

  /**
   * Get positional encoding for a specific sequence length
   */
  getEncoding(sequenceLength: number): Matrix {
    if (sequenceLength > this.maxLength) {
      throw new Error(`Sequence length ${sequenceLength} exceeds maximum ${this.maxLength}`);
    }
    
    return MatrixOps.slice(
      this.encodingMatrix, 
      0, sequenceLength, 
      0, this.dModel
    );
  }

  /**
   * Get the full encoding matrix (for visualization)
   */
  getFullEncoding(): Matrix {
    return MatrixOps.copy(this.encodingMatrix);
  }
}