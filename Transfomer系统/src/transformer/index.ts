import { 
  Matrix, 
  TransformerConfig, 
  TransformerState, 
  Token, 
  Sequence,
  VisualizationData 
} from '../types/index';
import { MatrixOps } from '../math/matrix';
import { PositionalEncoding } from './positional-encoding';
import { TransformerEncoder } from './encoder';
import { TransformerDecoder } from './decoder';
import { MultiHeadAttention } from './attention';

/**
 * Complete transformer model implementation
 */
export class Transformer {
  private config: TransformerConfig;
  private inputEmbeddings!: Matrix;      // Input vocabulary embeddings
  private outputEmbeddings!: Matrix;     // Output vocabulary embeddings
  private positionalEncoding!: PositionalEncoding;
  private encoder!: TransformerEncoder;
  private decoder!: TransformerDecoder;
  private outputProjection!: Matrix;     // Final linear layer for vocabulary

  constructor(config: TransformerConfig) {
    this.config = config;
    this.validateConfig();
    this.initializeModel();
  }

  /**
   * Validate transformer configuration
   */
  private validateConfig(): void {
    const { dModel, numHeads, numLayers, vocabSize, maxSequenceLength } = this.config;
    
    if (dModel % numHeads !== 0) {
      throw new Error(`Model dimension ${dModel} must be divisible by number of heads ${numHeads}`);
    }
    
    if (numLayers < 1) {
      throw new Error(`Number of layers must be at least 1, got ${numLayers}`);
    }
    
    if (vocabSize < 1) {
      throw new Error(`Vocabulary size must be at least 1, got ${vocabSize}`);
    }
    
    if (maxSequenceLength < 1) {
      throw new Error(`Max sequence length must be at least 1, got ${maxSequenceLength}`);
    }
  }

  /**
   * Initialize all model components
   */
  private initializeModel(): void {
    const { dModel, numHeads, numLayers, dFeedforward, vocabSize, maxSequenceLength, dropoutRate } = this.config;
    
    // Initialize embedding matrices
    this.inputEmbeddings = MatrixOps.random(vocabSize, dModel, Math.sqrt(dModel));
    this.outputEmbeddings = MatrixOps.random(vocabSize, dModel, Math.sqrt(dModel));
    
    // Initialize positional encoding
    this.positionalEncoding = new PositionalEncoding(maxSequenceLength, dModel);
    
    // Initialize encoder and decoder
    this.encoder = new TransformerEncoder(numLayers, dModel, numHeads, dFeedforward, dropoutRate);
    this.decoder = new TransformerDecoder(numLayers, dModel, numHeads, dFeedforward, dropoutRate);
    
    // Initialize output projection (shared with output embeddings for weight tying)
    this.outputProjection = MatrixOps.transpose(this.outputEmbeddings);
  }

  /**
   * Forward pass through the complete transformer
   */
  forward(inputTokens: number[], outputTokens: number[]): TransformerState {
    // Convert token IDs to embeddings
    const inputEmbedded = this.embedTokens(inputTokens, this.inputEmbeddings);
    const outputEmbedded = this.embedTokens(outputTokens, this.outputEmbeddings);
    
    // Add positional encodings
    const inputWithPosition = this.positionalEncoding.encode(inputEmbedded);
    const outputWithPosition = this.positionalEncoding.encode(outputEmbedded);
    
    // Create attention masks
    const decoderSelfMask = MultiHeadAttention.createCausalMask(outputTokens.length);
    
    // Pass through encoder
    const encoderState = this.encoder.forward(inputWithPosition);
    
    // Pass through decoder
    const decoderState = this.decoder.forward(
      outputWithPosition,
      encoderState.finalOutput,
      decoderSelfMask
    );
    
    // Apply final linear layer to get vocabulary logits
    const logits = MatrixOps.multiply(decoderState.finalOutput, this.outputProjection);
    
    return {
      inputEmbeddings: inputEmbedded,
      outputEmbeddings: outputEmbedded,
      inputPositional: inputWithPosition,
      outputPositional: outputWithPosition,
      encoder: encoderState,
      decoder: decoderState,
      logits
    };
  }

  /**
   * Convert token IDs to embeddings
   */
  private embedTokens(tokens: number[], embeddingMatrix: Matrix): Matrix {
    const sequenceLength = tokens.length;
    const result = MatrixOps.zeros(sequenceLength, this.config.dModel);
    
    for (let i = 0; i < sequenceLength; i++) {
      const tokenId = tokens[i];
      if (tokenId < 0 || tokenId >= this.config.vocabSize) {
        throw new Error(`Token ID ${tokenId} out of vocabulary range [0, ${this.config.vocabSize})`);
      }
      
      // Copy embedding vector for this token
      for (let j = 0; j < this.config.dModel; j++) {
        result.data[i * this.config.dModel + j] = embeddingMatrix.data[tokenId * this.config.dModel + j];
      }
    }
    
    return result;
  }

  /**
   * Generate next token probabilities
   */
  generateNextToken(inputTokens: number[], outputTokens: number[]): Float32Array {
    const state = this.forward(inputTokens, outputTokens);
    const lastPosition = state.logits.rows - 1;
    
    // Extract logits for the last position
    const logits = new Float32Array(this.config.vocabSize);
    for (let i = 0; i < this.config.vocabSize; i++) {
      logits[i] = state.logits.data[lastPosition * this.config.vocabSize + i];
    }
    
    // Apply softmax to get probabilities
    const maxLogit = Math.max(...logits);
    let sumExp = 0;
    for (let i = 0; i < logits.length; i++) {
      logits[i] = Math.exp(logits[i] - maxLogit);
      sumExp += logits[i];
    }
    
    for (let i = 0; i < logits.length; i++) {
      logits[i] /= sumExp;
    }
    
    return logits;
  }

  /**
   * Get step-by-step visualization data
   */
  getVisualizationData(inputTokens: number[], outputTokens: number[]): VisualizationData[] {
    const visualizationSteps: VisualizationData[] = [];
    
    // Step 1: Token embeddings
    const inputEmbedded = this.embedTokens(inputTokens, this.inputEmbeddings);
    const outputEmbedded = this.embedTokens(outputTokens, this.outputEmbeddings);
    
    visualizationSteps.push({
      step: "token_embeddings",
      description: "Convert token IDs to dense vector representations",
      matrices: {
        input_embeddings: inputEmbedded,
        output_embeddings: outputEmbedded
      }
    });
    
    // Step 2: Positional encoding
    const inputWithPosition = this.positionalEncoding.encode(inputEmbedded);
    const outputWithPosition = this.positionalEncoding.encode(outputEmbedded);
    
    visualizationSteps.push({
      step: "positional_encoding",
      description: "Add positional information to embeddings",
      matrices: {
        input_with_position: inputWithPosition,
        output_with_position: outputWithPosition,
        positional_encoding: this.positionalEncoding.getEncoding(Math.max(inputTokens.length, outputTokens.length))
      }
    });
    
    // Step 3: Encoder processing
    const encoderState = this.encoder.forward(inputWithPosition);
    
    visualizationSteps.push({
      step: "encoder",
      description: "Process input sequence through encoder layers",
      matrices: {
        encoder_output: encoderState.finalOutput
      },
      metadata: {
        num_layers: encoderState.layers.length,
        layer_outputs: encoderState.layers.map(layer => layer.output)
      }
    });
    
    // Step 4: Decoder processing
    const decoderSelfMask = MultiHeadAttention.createCausalMask(outputTokens.length);
    const decoderState = this.decoder.forward(
      outputWithPosition,
      encoderState.finalOutput,
      decoderSelfMask
    );
    
    visualizationSteps.push({
      step: "decoder",
      description: "Generate output sequence through decoder layers",
      matrices: {
        decoder_output: decoderState.finalOutput,
        causal_mask: decoderSelfMask
      },
      metadata: {
        num_layers: decoderState.layers.length,
        layer_outputs: decoderState.layers.map(layer => layer.output)
      }
    });
    
    // Step 5: Output projection
    const logits = MatrixOps.multiply(decoderState.finalOutput, this.outputProjection);
    const probabilities = MatrixOps.softmax(logits);
    
    visualizationSteps.push({
      step: "output_projection",
      description: "Project decoder output to vocabulary space and compute probabilities",
      matrices: {
        logits,
        probabilities
      }
    });
    
    return visualizationSteps;
  }

  /**
   * Get model configuration
   */
  getConfig(): TransformerConfig {
    return { ...this.config };
  }

  /**
   * Get input embeddings matrix (for visualization)
   */
  getInputEmbeddings(): Matrix {
    return MatrixOps.copy(this.inputEmbeddings);
  }

  /**
   * Get output embeddings matrix (for visualization)
   */
  getOutputEmbeddings(): Matrix {
    return MatrixOps.copy(this.outputEmbeddings);
  }

  /**
   * Get positional encoding (for visualization)
   */
  getPositionalEncoding(): PositionalEncoding {
    return this.positionalEncoding;
  }

  /**
   * Get encoder (for visualization)
   */
  getEncoder(): TransformerEncoder {
    return this.encoder;
  }

  /**
   * Get decoder (for visualization)
   */
  getDecoder(): TransformerDecoder {
    return this.decoder;
  }

  /**
   * Create a sequence object from tokens
   */
  createSequence(tokens: number[], texts: string[]): Sequence {
    if (tokens.length !== texts.length) {
      throw new Error("Tokens and texts arrays must have the same length");
    }
    
    const tokenObjects: Token[] = tokens.map((id, index) => ({
      id,
      text: texts[index],
      position: index
    }));
    
    const embeddings = this.embedTokens(tokens, this.inputEmbeddings);
    
    return {
      tokens: tokenObjects,
      embeddings
    };
  }
}

// Export all components for external use
export * from '../types/index';
export * from '../math/matrix';
export * from './attention';
export * from './positional-encoding';
export * from './layer-norm';
export * from './feedforward';
export * from './encoder';
export * from './decoder';