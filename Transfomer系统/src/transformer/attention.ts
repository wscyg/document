import { Matrix, AttentionWeights, AttentionOutput } from '../types/index';
import { MatrixOps } from '../math/matrix';

/**
 * Multi-head self-attention mechanism implementation
 */
export class MultiHeadAttention {
  private wq: Matrix[];  // Query weight matrices for each head
  private wk: Matrix[];  // Key weight matrices for each head
  private wv: Matrix[];  // Value weight matrices for each head
  private wo: Matrix;    // Output projection matrix
  private dHead: number; // Dimension per head

  constructor(
    private dModel: number,
    private numHeads: number,
    private dropoutRate: number = 0.0
  ) {
    if (dModel % numHeads !== 0) {
      throw new Error(`Model dimension ${dModel} must be divisible by number of heads ${numHeads}`);
    }
    
    this.dHead = dModel / numHeads;
    
    // Initialize weight matrices for each head
    this.wq = [];
    this.wk = [];
    this.wv = [];
    
    for (let i = 0; i < numHeads; i++) {
      this.wq.push(MatrixOps.random(dModel, this.dHead));
      this.wk.push(MatrixOps.random(dModel, this.dHead));
      this.wv.push(MatrixOps.random(dModel, this.dHead));
    }
    
    // Output projection matrix
    this.wo = MatrixOps.random(dModel, dModel);
  }

  /**
   * Forward pass through multi-head attention
   */
  forward(
    query: Matrix, 
    key: Matrix, 
    value: Matrix, 
    mask?: Matrix
  ): AttentionOutput {
    if (query.cols !== this.dModel || key.cols !== this.dModel || value.cols !== this.dModel) {
      throw new Error(`All inputs must have dimension ${this.dModel}`);
    }

    const headOutputs: Matrix[] = [];
    const attentionWeights: AttentionWeights[] = [];
    
    // Process each attention head
    for (let h = 0; h < this.numHeads; h++) {
      const { output, weights, details } = this.singleHeadAttention(
        query, key, value, h, mask
      );

      headOutputs.push(output);
      attentionWeights.push({
        weights,
        head: h,
        details
      });
    }

    // Concatenate all head outputs
    const concatenated = this.concatenateHeads(headOutputs);

    // Apply output projection
    const output = MatrixOps.multiply(concatenated, this.wo);

    return {
      output,
      weights: attentionWeights,
      concatenatedHeads: concatenated
    } as unknown as AttentionOutput;
  }

  /**
   * Single head attention computation
   */
  private singleHeadAttention(
    query: Matrix,
    key: Matrix,
    value: Matrix,
    headIndex: number,
    mask?: Matrix
  ): { output: Matrix; weights: Matrix; details: import('../types').AttentionComputationDetails } {
    // Project to query, key, value for this head
    const q = MatrixOps.multiply(query, this.wq[headIndex]);
    const k = MatrixOps.multiply(key, this.wk[headIndex]);
    const v = MatrixOps.multiply(value, this.wv[headIndex]);

    // Compute scaled dot-product attention
    const { output, weights, qkT, scaledScores, maskedScores, softmaxWeights, droppedWeights } = this.scaledDotProductAttention(q, k, v, mask);

    const details = {
      q: MatrixOps.copy(q),
      k: MatrixOps.copy(k),
      v: MatrixOps.copy(v),
      qkT,
      scaledScores,
      maskedScores,
      softmaxWeights,
      droppedWeights,
      headOutput: MatrixOps.copy(output)
    } as import('../types').AttentionComputationDetails;

    return { output, weights, details };
  }

  /**
   * Scaled dot-product attention: Attention(Q,K,V) = softmax(QK^T/√d_k)V
   */
  private scaledDotProductAttention(
    q: Matrix,
    k: Matrix,
    v: Matrix,
    mask?: Matrix
  ): { output: Matrix; weights: Matrix; qkT: Matrix; scaledScores: Matrix; maskedScores?: Matrix; softmaxWeights: Matrix; droppedWeights: Matrix } {
    // Compute QK^T
    const kTransposed = MatrixOps.transpose(k);
    const qkT = MatrixOps.multiply(q, kTransposed);

    // Scale by √d_k
    const scaleFactor = 1.0 / Math.sqrt(this.dHead);
    const scaledScores = MatrixOps.scale(qkT, scaleFactor);

    // Apply mask if provided (for decoder self-attention)
    let maskedScores: Matrix | undefined = undefined;
    if (mask) {
      maskedScores = this.applyMask(scaledScores, mask);
    }
    const scoresForSoftmax = maskedScores || scaledScores;

    // Apply softmax to get attention weights
    const softmaxWeights = MatrixOps.softmax(scoresForSoftmax);

    // Apply dropout (simplified for visualization)
    const droppedWeights = this.applyDropout(softmaxWeights, this.dropoutRate);

    // Compute final output: attention_weights * V
    const output = MatrixOps.multiply(droppedWeights, v);

    return {
      output,
      weights: softmaxWeights,
      qkT,
      scaledScores,
      maskedScores,
      softmaxWeights,
      droppedWeights
    };
  }

  /**
   * Apply attention mask (set masked positions to large negative value)
   */
  private applyMask(scores: Matrix, mask: Matrix): Matrix {
    if (scores.rows !== mask.rows || scores.cols !== mask.cols) {
      throw new Error('Mask dimensions must match scores dimensions');
    }
    
    const result = MatrixOps.copy(scores);
    const maskValue = -1e9;
    
    for (let i = 0; i < result.data.length; i++) {
      if (mask.data[i] === 0) {  // 0 means masked position
        result.data[i] = maskValue;
      }
    }
    
    return result;
  }

  /**
   * Apply dropout to attention weights
   */
  private applyDropout(matrix: Matrix, rate: number): Matrix {
    if (rate === 0.0) {
      return matrix;
    }
    
    // For visualization, just scale by (1 - rate)
    // In real training, this would randomly zero elements
    return MatrixOps.scale(matrix, 1.0 - rate);
  }

  /**
   * Concatenate outputs from all heads
   */
  private concatenateHeads(headOutputs: Matrix[]): Matrix {
    const seqLen = headOutputs[0].rows;
    const result = MatrixOps.zeros(seqLen, this.dModel);
    
    for (let i = 0; i < seqLen; i++) {
      let colOffset = 0;
      for (let h = 0; h < this.numHeads; h++) {
        for (let j = 0; j < this.dHead; j++) {
          result.data[i * this.dModel + colOffset + j] = 
            headOutputs[h].data[i * this.dHead + j];
        }
        colOffset += this.dHead;
      }
    }
    
    return result;
  }

  /**
   * Create causal mask for decoder self-attention
   */
  static createCausalMask(sequenceLength: number): Matrix {
    const mask = MatrixOps.zeros(sequenceLength, sequenceLength);
    
    for (let i = 0; i < sequenceLength; i++) {
      for (let j = 0; j <= i; j++) {
        mask.data[i * sequenceLength + j] = 1.0;
      }
    }
    
    return mask;
  }

  /**
   * Get query weights for a specific head (for visualization)
   */
  getQueryWeights(head: number): Matrix {
    if (head < 0 || head >= this.numHeads) {
      throw new Error(`Head index ${head} out of range [0, ${this.numHeads})`);
    }
    return MatrixOps.copy(this.wq[head]);
  }

  /**
   * Get key weights for a specific head (for visualization)
   */
  getKeyWeights(head: number): Matrix {
    if (head < 0 || head >= this.numHeads) {
      throw new Error(`Head index ${head} out of range [0, ${this.numHeads})`);
    }
    return MatrixOps.copy(this.wk[head]);
  }

  /**
   * Get value weights for a specific head (for visualization)
   */
  getValueWeights(head: number): Matrix {
    if (head < 0 || head >= this.numHeads) {
      throw new Error(`Head index ${head} out of range [0, ${this.numHeads})`);
    }
    return MatrixOps.copy(this.wv[head]);
  }

  /**
   * Get output projection weights (for visualization)
   */
  getOutputWeights(): Matrix {
    return MatrixOps.copy(this.wo);
  }
}