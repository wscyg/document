import { Matrix, LayerOutput, DecoderState } from '../types/index';
import { MatrixOps } from '../math/matrix';
import { MultiHeadAttention } from './attention';
import { FeedForward } from './feedforward';
import { LayerNorm } from './layer-norm';

/**
 * Single decoder layer implementation
 */
export class DecoderLayer {
  private selfAttention: MultiHeadAttention;      // Masked self-attention
  private crossAttention: MultiHeadAttention;     // Encoder-decoder attention
  private feedforward: FeedForward;
  private norm1: LayerNorm;                       // After self-attention
  private norm2: LayerNorm;                       // After cross-attention
  private norm3: LayerNorm;                       // After feedforward

  constructor(
    dModel: number,
    numHeads: number,
    dFeedforward: number,
    dropoutRate: number = 0.0
  ) {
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
  forward(
    input: Matrix, 
    encoderOutput: Matrix, 
    selfAttentionMask?: Matrix,
    crossAttentionMask?: Matrix
  ): LayerOutput {
    // Store original input for residual connections
    const originalInput = MatrixOps.copy(input);
    
    // First sub-layer: Masked self-attention with residual connection
    const normed1 = this.norm1.forward(input);
    const selfAttentionOutput = this.selfAttention.forward(
      normed1, normed1, normed1, selfAttentionMask
    );
    const afterSelfAttention = MatrixOps.add(originalInput, selfAttentionOutput.output);
    
    // Second sub-layer: Cross-attention with encoder output
    const normed2 = this.norm2.forward(afterSelfAttention);
    const crossAttentionOutput = this.crossAttention.forward(
      normed2,        // Query from decoder
      encoderOutput,  // Key from encoder
      encoderOutput,  // Value from encoder
      crossAttentionMask
    );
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
  getSelfAttention(): MultiHeadAttention {
    return this.selfAttention;
  }

  /**
   * Get cross-attention mechanism (for visualization)
   */
  getCrossAttention(): MultiHeadAttention {
    return this.crossAttention;
  }

  /**
   * Get feedforward network (for visualization)
   */
  getFeedforward(): FeedForward {
    return this.feedforward;
  }

  /**
   * Get layer normalization modules (for visualization)
   */
  getLayerNorms(): { norm1: LayerNorm; norm2: LayerNorm; norm3: LayerNorm } {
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
  private layers: DecoderLayer[];

  constructor(
    private numLayers: number,
    private dModel: number,
    private numHeads: number,
    private dFeedforward: number,
    private dropoutRate: number = 0.0
  ) {
    this.layers = [];
    
    for (let i = 0; i < numLayers; i++) {
      this.layers.push(new DecoderLayer(
        dModel,
        numHeads,
        dFeedforward,
        dropoutRate
      ));
    }
  }

  /**
   * Forward pass through all decoder layers
   */
  forward(
    input: Matrix, 
    encoderOutput: Matrix,
    selfAttentionMask?: Matrix,
    crossAttentionMask?: Matrix
  ): DecoderState {
    if (input.cols !== this.dModel) {
      throw new Error(`Input dimension ${input.cols} doesn't match model dimension ${this.dModel}`);
    }

    if (encoderOutput.cols !== this.dModel) {
      throw new Error(`Encoder output dimension ${encoderOutput.cols} doesn't match model dimension ${this.dModel}`);
    }

    const layerOutputs: LayerOutput[] = [];
    let currentInput = input;
    
    // Pass through each decoder layer
    for (let i = 0; i < this.numLayers; i++) {
      const layerOutput = this.layers[i].forward(
        currentInput,
        encoderOutput,
        selfAttentionMask,
        crossAttentionMask
      );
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
  getLayer(index: number): DecoderLayer {
    if (index < 0 || index >= this.numLayers) {
      throw new Error(`Layer index ${index} out of range [0, ${this.numLayers})`);
    }
    return this.layers[index];
  }

  /**
   * Get all decoder layers (for visualization)
   */
  getAllLayers(): DecoderLayer[] {
    return [...this.layers];
  }

  /**
   * Get decoder configuration
   */
  getConfig(): {
    numLayers: number;
    dModel: number;
    numHeads: number;
    dFeedforward: number;
    dropoutRate: number;
  } {
    return {
      numLayers: this.numLayers,
      dModel: this.dModel,
      numHeads: this.numHeads,
      dFeedforward: this.dFeedforward,
      dropoutRate: this.dropoutRate
    };
  }
}