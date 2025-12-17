import { Transformer } from '../src/transformer/index';
import { MatrixOps } from '../src/math/matrix';
import { TransformerConfig } from '../src/types/index';

describe('Component Integration Tests', () => {
  const config: TransformerConfig = {
    dModel: 256,
    numHeads: 8,
    numLayers: 3,
    dFeedforward: 512,
    vocabSize: 100,
    maxSequenceLength: 50,
    dropoutRate: 0.0
  };

  let transformer: Transformer;

  beforeEach(() => {
    transformer = new Transformer(config);
  });

  describe('End-to-End Processing', () => {
    test('should process complete translation task', () => {
      // Simulate a translation task: English -> French
      const inputTokens = [1, 5, 10, 15, 2]; // "Hello world !"
      const outputTokens = [3, 7, 12]; // "Bonjour monde"
      
      const state = transformer.forward(inputTokens, outputTokens);
      
      // Verify complete pipeline
      expect(state.inputEmbeddings.rows).toBe(inputTokens.length);
      expect(state.outputEmbeddings.rows).toBe(outputTokens.length);
      expect(state.encoder.finalOutput.rows).toBe(inputTokens.length);
      expect(state.decoder.finalOutput.rows).toBe(outputTokens.length);
      expect(state.logits.rows).toBe(outputTokens.length);
      expect(state.logits.cols).toBe(config.vocabSize);
      
      // Check that all intermediate states are preserved
      expect(state.encoder.layers).toHaveLength(config.numLayers);
      expect(state.decoder.layers).toHaveLength(config.numLayers);
    });

    test('should generate next token probabilities', () => {
      const inputTokens = [1, 5, 10];
      const outputTokens = [3, 7];
      
      const probabilities = transformer.generateNextToken(inputTokens, outputTokens);
      
      expect(probabilities).toHaveLength(config.vocabSize);
      
      // Probabilities should sum to 1
      let sum = 0;
      for (let i = 0; i < probabilities.length; i++) {
        expect(probabilities[i]).toBeGreaterThanOrEqual(0);
        sum += probabilities[i];
      }
      expect(sum).toBeCloseTo(1.0, 5);
      
      // Should have some variation (not all equal)
      const values = Array.from(probabilities);
      const allEqual = values.every(val => Math.abs(val - values[0]) < 1e-10);
      expect(allEqual).toBe(false);
    });

    test('should provide detailed visualization data', () => {
      const inputTokens = [1, 2];
      const outputTokens = [10];
      
      const vizData = transformer.getVisualizationData(inputTokens, outputTokens);
      
      expect(vizData).toHaveLength(5);
      
      // Check token embeddings step
      const embeddingStep = vizData[0];
      expect(embeddingStep.step).toBe('token_embeddings');
      expect(embeddingStep.matrices.input_embeddings.rows).toBe(2);
      expect(embeddingStep.matrices.output_embeddings.rows).toBe(1);
      
      // Check positional encoding step
      const posStep = vizData[1];
      expect(posStep.step).toBe('positional_encoding');
      expect(posStep.matrices.positional_encoding).toBeDefined();
      
      // Check encoder step
      const encoderStep = vizData[2];
      expect(encoderStep.step).toBe('encoder');
      expect(encoderStep.metadata?.num_layers).toBe(config.numLayers);
      
      // Check decoder step
      const decoderStep = vizData[3];
      expect(decoderStep.step).toBe('decoder');
      expect(decoderStep.matrices.causal_mask).toBeDefined();
      
      // Check output projection step
      const outputStep = vizData[4];
      expect(outputStep.step).toBe('output_projection');
      expect(outputStep.matrices.logits).toBeDefined();
      expect(outputStep.matrices.probabilities).toBeDefined();
    });
  });

  describe('Cross-Component Data Flow', () => {
    test('should maintain dimension consistency across components', () => {
      const inputTokens = [1, 2, 3, 4];
      const outputTokens = [10, 11, 12];
      
      const state = transformer.forward(inputTokens, outputTokens);
      
      // Input side consistency
      expect(state.inputEmbeddings.cols).toBe(config.dModel);
      expect(state.inputPositional.cols).toBe(config.dModel);
      state.encoder.layers.forEach(layer => {
        expect(layer.output.cols).toBe(config.dModel);
      });
      
      // Output side consistency
      expect(state.outputEmbeddings.cols).toBe(config.dModel);
      expect(state.outputPositional.cols).toBe(config.dModel);
      state.decoder.layers.forEach(layer => {
        expect(layer.output.cols).toBe(config.dModel);
      });
      
      // Cross-attention consistency (decoder uses encoder output)
      expect(state.encoder.finalOutput.cols).toBe(config.dModel);
      expect(state.decoder.finalOutput.cols).toBe(config.dModel);
    });

    test('should properly handle attention mechanisms', () => {
      const inputTokens = [1, 2, 3];
      const outputTokens = [10, 11];
      
      const state = transformer.forward(inputTokens, outputTokens);
      
      // Encoder self-attention
      state.encoder.layers.forEach(layer => {
        expect(layer.attention.weights).toHaveLength(config.numHeads);
        layer.attention.weights.forEach(headWeights => {
          expect(headWeights.weights.rows).toBe(inputTokens.length);
          expect(headWeights.weights.cols).toBe(inputTokens.length);
        });
      });
      
      // Decoder cross-attention
      state.decoder.layers.forEach(layer => {
        expect(layer.attention.weights).toHaveLength(config.numHeads);
        layer.attention.weights.forEach(headWeights => {
          expect(headWeights.weights.rows).toBe(outputTokens.length);
          expect(headWeights.weights.cols).toBe(inputTokens.length); // Attending to encoder
        });
      });
    });

    test('should preserve causality in decoder', () => {
      const inputTokens = [1, 2];
      const outputTokens = [10, 11, 12, 13];
      
      const vizData = transformer.getVisualizationData(inputTokens, outputTokens);
      const decoderStep = vizData.find(step => step.step === 'decoder');
      
      expect(decoderStep?.matrices.causal_mask).toBeDefined();
      const mask = decoderStep!.matrices.causal_mask;
      
      // Verify lower triangular structure
      for (let i = 0; i < outputTokens.length; i++) {
        for (let j = i + 1; j < outputTokens.length; j++) {
          expect(mask.data[i * outputTokens.length + j]).toBe(0);
        }
        for (let j = 0; j <= i; j++) {
          expect(mask.data[i * outputTokens.length + j]).toBe(1);
        }
      }
    });
  });

  describe('Memory Efficiency Tests', () => {
    test('should handle reasonable sequence lengths efficiently', () => {
      const inputTokens = Array.from({ length: 20 }, (_, i) => i % config.vocabSize);
      const outputTokens = Array.from({ length: 15 }, (_, i) => (i + 50) % config.vocabSize);
      
      // This should complete without memory issues
      const state = transformer.forward(inputTokens, outputTokens);
      expect(state.logits.rows).toBe(15);
      expect(state.logits.cols).toBe(config.vocabSize);
    });

    test('should use Float32Array consistently', () => {
      const inputTokens = [1, 2, 3];
      const outputTokens = [10, 11];
      
      const state = transformer.forward(inputTokens, outputTokens);
      
      // Check that all matrices use Float32Array
      expect(state.inputEmbeddings.data).toBeInstanceOf(Float32Array);
      expect(state.outputEmbeddings.data).toBeInstanceOf(Float32Array);
      expect(state.encoder.finalOutput.data).toBeInstanceOf(Float32Array);
      expect(state.decoder.finalOutput.data).toBeInstanceOf(Float32Array);
      expect(state.logits.data).toBeInstanceOf(Float32Array);
      
      state.encoder.layers.forEach(layer => {
        expect(layer.output.data).toBeInstanceOf(Float32Array);
        expect(layer.feedforward.data).toBeInstanceOf(Float32Array);
        expect(layer.attention.output.data).toBeInstanceOf(Float32Array);
      });
    });
  });

  describe('Stress Tests', () => {
    test('should handle maximum sequence length', () => {
      const maxInputTokens = Array.from(
        { length: config.maxSequenceLength }, 
        (_, i) => i % config.vocabSize
      );
      const maxOutputTokens = Array.from(
        { length: config.maxSequenceLength }, 
        (_, i) => (i + 1) % config.vocabSize
      );
      
      const state = transformer.forward(maxInputTokens, maxOutputTokens);
      
      expect(state.encoder.finalOutput.rows).toBe(config.maxSequenceLength);
      expect(state.decoder.finalOutput.rows).toBe(config.maxSequenceLength);
      expect(state.logits.rows).toBe(config.maxSequenceLength);
    });

    test('should handle edge cases gracefully', () => {
      // Single tokens
      expect(() => transformer.forward([0], [1])).not.toThrow();
      
      // Different sequence lengths
      expect(() => transformer.forward([1, 2], [10, 11, 12, 13])).not.toThrow();
      
      // Boundary vocabulary tokens
      const maxToken = config.vocabSize - 1;
      expect(() => transformer.forward([0, maxToken], [maxToken, 0])).not.toThrow();
    });
  });

  describe('Numerical Stability', () => {
    test('should produce valid probability distributions', () => {
      const inputTokens = [1, 2, 3];
      const outputTokens = [10, 11];
      
      const probs = transformer.generateNextToken(inputTokens, outputTokens);
      
      // All probabilities should be finite and positive
      for (let i = 0; i < probs.length; i++) {
        expect(isFinite(probs[i])).toBe(true);
        expect(probs[i]).toBeGreaterThanOrEqual(0);
        expect(probs[i]).toBeLessThanOrEqual(1);
      }
      
      // No NaN values
      const hasNaN = Array.from(probs).some(val => isNaN(val));
      expect(hasNaN).toBe(false);
    });

    test('should handle repeated inference calls', () => {
      const inputTokens = [1, 2];
      const outputTokens = [10];
      
      // Multiple calls should be consistent
      const probs1 = transformer.generateNextToken(inputTokens, outputTokens);
      const probs2 = transformer.generateNextToken(inputTokens, outputTokens);
      const probs3 = transformer.generateNextToken(inputTokens, outputTokens);
      
      expect(Array.from(probs1)).toEqual(Array.from(probs2));
      expect(Array.from(probs2)).toEqual(Array.from(probs3));
    });

    test('should maintain attention weight normalization', () => {
      const inputTokens = [1, 2, 3, 4];
      const outputTokens = [10, 11, 12];
      
      const state = transformer.forward(inputTokens, outputTokens);
      
      // Check all attention weights sum to 1
      [...state.encoder.layers, ...state.decoder.layers].forEach(layer => {
        layer.attention.weights.forEach(headWeights => {
          for (let i = 0; i < headWeights.weights.rows; i++) {
            let rowSum = 0;
            for (let j = 0; j < headWeights.weights.cols; j++) {
              const weight = headWeights.weights.data[i * headWeights.weights.cols + j];
              expect(isFinite(weight)).toBe(true);
              expect(weight).toBeGreaterThanOrEqual(0);
              rowSum += weight;
            }
            expect(rowSum).toBeCloseTo(1.0, 5);
          }
        });
      });
    });
  });

  describe('Component Isolation', () => {
    test('should allow independent component access', () => {
      const encoder = transformer.getEncoder();
      const decoder = transformer.getDecoder();
      const posEncoding = transformer.getPositionalEncoding();
      
      expect(encoder).toBeDefined();
      expect(decoder).toBeDefined();
      expect(posEncoding).toBeDefined();
      
      // Should be able to use components independently
      const input = MatrixOps.random(5, config.dModel);
      const encoderState = encoder.forward(input);
      expect(encoderState.finalOutput.rows).toBe(5);
      
      const posEncoded = posEncoding.encode(input);
      expect(posEncoded.rows).toBe(5);
    });

    test('should provide immutable access to embeddings', () => {
      const emb1 = transformer.getInputEmbeddings();
      const emb2 = transformer.getInputEmbeddings();
      
      // Should be different array objects
      expect(emb1.data).not.toBe(emb2.data);
      
      // Modifying one shouldn't affect the other
      emb1.data[0] = 999;
      expect(emb2.data[0]).not.toBe(999);
      
      // And shouldn't affect future calls
      const emb3 = transformer.getInputEmbeddings();
      expect(emb3.data[0]).not.toBe(999);
    });
  });
});