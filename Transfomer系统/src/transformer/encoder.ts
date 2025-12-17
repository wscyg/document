import { Matrix, LayerOutput, EncoderState } from '../types/index';
import { MatrixOps } from '../math/matrix';
import { MultiHeadAttention } from './attention';
import { FeedForward } from './feedforward';
import { LayerNorm } from './layer-norm';

/**
 * Single encoder layer implementation
 */
export class EncoderLayer {
  private attention: MultiHeadAttention;
  private feedforward: FeedForward;
  private norm1: LayerNorm;
  private norm2: LayerNorm;

  constructor(
    dModel: number,
    numHeads: number,
    dFeedforward: number,
    dropoutRate: number = 0.0
  ) {
    this.attention = new MultiHeadAttention(dModel, numHeads, dropoutRate);
    this.feedforward = new FeedForward(dModel, dFeedforward, dropoutRate);
    this.norm1 = new LayerNorm(dModel);
    this.norm2 = new LayerNorm(dModel);
  }

  /**
   * Forward pass through encoder layer
   * Uses pre-norm architecture: norm -> attention -> residual -> norm -> ffn -> residual
   */
  forward(input: Matrix, mask?: Matrix): LayerOutput {
    // Store original input for residual connections
    const originalInput = MatrixOps.copy(input);

    // First sub-layer: Multi-head self-attention with residual connection
    const normed1 = this.norm1.forward(input);
    const attentionOutput = this.attention.forward(normed1, normed1, normed1, mask);
    const afterAttention = MatrixOps.add(originalInput, attentionOutput.output);

    // Second sub-layer: Feedforward with residual connection
    const normed2 = this.norm2.forward(afterAttention);
    const ffn = this.feedforward.forwardDetailed(normed2);
    const finalOutput = MatrixOps.add(afterAttention, ffn.output);

    return {
      input: originalInput,
      attention: attentionOutput,
      feedforward: ffn.output,
      output: finalOutput,
      intermediates: {
        norm1: normed1,
        afterAttention,
        norm2: normed2,
        ffn_linear1: ffn.linear1,
        ffn_biased1: ffn.biased1,
        ffn_activated: ffn.activated,
        ffn_dropped: ffn.dropped,
        ffn_linear2: ffn.linear2
      }
    };
  }

  /**
   * Get attention mechanism (for visualization)
   */
  getAttention(): MultiHeadAttention {
    return this.attention;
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
  getLayerNorms(): { norm1: LayerNorm; norm2: LayerNorm } {
    return {
      norm1: this.norm1,
      norm2: this.norm2
    };
  }
}

/**
 * Complete transformer encoder stack
 */
export class TransformerEncoder {
  private layers: EncoderLayer[];

  constructor(
    private numLayers: number,
    private dModel: number,
    private numHeads: number,
    private dFeedforward: number,
    private dropoutRate: number = 0.0
  ) {
    this.layers = [];
    
    for (let i = 0; i < numLayers; i++) {
      this.layers.push(new EncoderLayer(
        dModel,
        numHeads, 
        dFeedforward,
        dropoutRate
      ));
    }
  }

  /**
   * Forward pass through all encoder layers
   */
  forward(input: Matrix, mask?: Matrix): EncoderState {
    if (input.cols !== this.dModel) {
      throw new Error(`Input dimension ${input.cols} doesn't match model dimension ${this.dModel}`);
    }

    const layerOutputs: LayerOutput[] = [];
    let currentInput = input;
    
    // Pass through each encoder layer
    for (let i = 0; i < this.numLayers; i++) {
      const layerOutput = this.layers[i].forward(currentInput, mask);
      layerOutputs.push(layerOutput);
      currentInput = layerOutput.output;
    }
    
    return {
      layers: layerOutputs,
      finalOutput: currentInput
    };
  }

  /**
   * Get a specific encoder layer (for visualization)
   */
  getLayer(index: number): EncoderLayer {
    if (index < 0 || index >= this.numLayers) {
      throw new Error(`Layer index ${index} out of range [0, ${this.numLayers})`);
    }
    return this.layers[index];
  }

  /**
   * Get all encoder layers (for visualization)
   */
  getAllLayers(): EncoderLayer[] {
    return [...this.layers];
  }

  /**
   * Get encoder configuration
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