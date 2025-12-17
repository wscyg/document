import { TransformerEncoder, EncoderLayer } from '../src/transformer/encoder';
import { MatrixOps } from '../src/math/matrix';

describe('EncoderLayer', () => {
  const dModel = 512;
  const numHeads = 8;
  const dFeedforward = 2048;
  const seqLen = 10;

  let encoderLayer: EncoderLayer;

  beforeEach(() => {
    encoderLayer = new EncoderLayer(dModel, numHeads, dFeedforward);
  });

  describe('constructor', () => {
    test('should create encoder layer with correct configuration', () => {
      expect(encoderLayer).toBeDefined();
      
      const attention = encoderLayer.getAttention();
      const feedforward = encoderLayer.getFeedforward();
      const { norm1, norm2 } = encoderLayer.getLayerNorms();
      
      expect(attention).toBeDefined();
      expect(feedforward).toBeDefined();
      expect(norm1).toBeDefined();
      expect(norm2).toBeDefined();
    });
  });

  describe('forward', () => {
    test('should process input through encoder layer', () => {
      const input = MatrixOps.random(seqLen, dModel);
      const output = encoderLayer.forward(input);
      
      expect(output.input.rows).toBe(seqLen);
      expect(output.input.cols).toBe(dModel);
      expect(output.attention.output.rows).toBe(seqLen);
      expect(output.attention.output.cols).toBe(dModel);
      expect(output.feedforward.rows).toBe(seqLen);
      expect(output.feedforward.cols).toBe(dModel);
      expect(output.output.rows).toBe(seqLen);
      expect(output.output.cols).toBe(dModel);
    });

    test('should apply attention mask if provided', () => {
      const input = MatrixOps.random(seqLen, dModel);
      const mask = MatrixOps.ones(seqLen, seqLen);
      
      // Mask out some positions
      for (let i = 0; i < seqLen; i++) {
        for (let j = i + 1; j < seqLen; j++) {
          mask.data[i * seqLen + j] = 0; // Upper triangular mask
        }
      }
      
      const output = encoderLayer.forward(input, mask);
      
      expect(output.attention.weights).toHaveLength(numHeads);
      // Each head should respect the mask
      output.attention.weights.forEach(headWeights => {
        for (let i = 0; i < seqLen; i++) {
          for (let j = i + 1; j < seqLen; j++) {
            expect(headWeights.weights.data[i * seqLen + j]).toBeCloseTo(0, 3);
          }
        }
      });
    });

    test('should preserve residual connections', () => {
      const input = MatrixOps.random(seqLen, dModel);
      const output = encoderLayer.forward(input);
      
      // Input should be preserved in the output structure
      expect(Array.from(output.input.data)).toEqual(Array.from(input.data));
    });

    test('should handle different sequence lengths', () => {
      const shortSeq = MatrixOps.random(3, dModel);
      const longSeq = MatrixOps.random(20, dModel);
      
      const shortOutput = encoderLayer.forward(shortSeq);
      const longOutput = encoderLayer.forward(longSeq);
      
      expect(shortOutput.output.rows).toBe(3);
      expect(longOutput.output.rows).toBe(20);
      expect(shortOutput.output.cols).toBe(dModel);
      expect(longOutput.output.cols).toBe(dModel);
    });
  });
});

describe('TransformerEncoder', () => {
  const numLayers = 6;
  const dModel = 512;
  const numHeads = 8;
  const dFeedforward = 2048;
  const seqLen = 10;

  let encoder: TransformerEncoder;

  beforeEach(() => {
    encoder = new TransformerEncoder(numLayers, dModel, numHeads, dFeedforward);
  });

  describe('constructor', () => {
    test('should create encoder with correct number of layers', () => {
      expect(encoder).toBeDefined();
      expect(encoder.getAllLayers()).toHaveLength(numLayers);
      
      const config = encoder.getConfig();
      expect(config.numLayers).toBe(numLayers);
      expect(config.dModel).toBe(dModel);
      expect(config.numHeads).toBe(numHeads);
      expect(config.dFeedforward).toBe(dFeedforward);
    });

    test('should initialize all layers correctly', () => {
      for (let i = 0; i < numLayers; i++) {
        const layer = encoder.getLayer(i);
        expect(layer).toBeDefined();
        
        const attention = layer.getAttention();
        const feedforward = layer.getFeedforward();
        
        expect(attention).toBeDefined();
        expect(feedforward).toBeDefined();
      }
    });
  });

  describe('forward', () => {
    test('should process input through all encoder layers', () => {
      const input = MatrixOps.random(seqLen, dModel);
      const state = encoder.forward(input);
      
      expect(state.layers).toHaveLength(numLayers);
      expect(state.finalOutput.rows).toBe(seqLen);
      expect(state.finalOutput.cols).toBe(dModel);
      
      // Each layer should have proper structure
      state.layers.forEach((layer) => {
        expect(layer.input.rows).toBe(seqLen);
        expect(layer.input.cols).toBe(dModel);
        expect(layer.attention.output.rows).toBe(seqLen);
        expect(layer.attention.output.cols).toBe(dModel);
        expect(layer.feedforward.rows).toBe(seqLen);
        expect(layer.feedforward.cols).toBe(dModel);
        expect(layer.output.rows).toBe(seqLen);
        expect(layer.output.cols).toBe(dModel);
        
        expect(layer.attention.weights).toHaveLength(numHeads);
      });
    });

    test('should throw error for mismatched input dimension', () => {
      const wrongDimInput = MatrixOps.random(seqLen, dModel - 1);
      
      expect(() => encoder.forward(wrongDimInput)).toThrow("doesn't match model dimension");
    });

    test('should apply mask to all layers if provided', () => {
      const input = MatrixOps.random(seqLen, dModel);
      const mask = MatrixOps.ones(seqLen, seqLen);
      
      // Create causal mask
      for (let i = 0; i < seqLen; i++) {
        for (let j = i + 1; j < seqLen; j++) {
          mask.data[i * seqLen + j] = 0;
        }
      }
      
      const state = encoder.forward(input, mask);
      
      // All layers should respect the mask
      state.layers.forEach(layer => {
        layer.attention.weights.forEach(headWeights => {
          for (let i = 0; i < seqLen; i++) {
            for (let j = i + 1; j < seqLen; j++) {
              expect(headWeights.weights.data[i * seqLen + j]).toBeCloseTo(0, 3);
            }
          }
        });
      });
    });

    test('should process layers sequentially', () => {
      const input = MatrixOps.random(seqLen, dModel);
      const state = encoder.forward(input);
      
      // First layer input should be the original input
      expect(Array.from(state.layers[0].input.data)).toEqual(Array.from(input.data));
      
      // Each subsequent layer input should be the previous layer output
      for (let i = 1; i < numLayers; i++) {
        expect(Array.from(state.layers[i].input.data)).toEqual(
          Array.from(state.layers[i - 1].output.data)
        );
      }
      
      // Final output should be the last layer output
      expect(Array.from(state.finalOutput.data)).toEqual(
        Array.from(state.layers[numLayers - 1].output.data)
      );
    });

    test('should handle edge cases', () => {
      // Single token
      const singleToken = MatrixOps.random(1, dModel);
      const singleState = encoder.forward(singleToken);
      expect(singleState.finalOutput.rows).toBe(1);
      expect(singleState.layers).toHaveLength(numLayers);
      
      // Long sequence
      const longSeq = MatrixOps.random(50, dModel);
      const longState = encoder.forward(longSeq);
      expect(longState.finalOutput.rows).toBe(50);
      expect(longState.layers).toHaveLength(numLayers);
    });
  });

  describe('getLayer', () => {
    test('should return correct layer by index', () => {
      for (let i = 0; i < numLayers; i++) {
        const layer = encoder.getLayer(i);
        expect(layer).toBeDefined();
      }
    });

    test('should throw error for invalid layer index', () => {
      expect(() => encoder.getLayer(-1)).toThrow('out of range');
      expect(() => encoder.getLayer(numLayers)).toThrow('out of range');
    });
  });

  describe('getAllLayers', () => {
    test('should return all layers as array', () => {
      const layers = encoder.getAllLayers();
      expect(layers).toHaveLength(numLayers);
      
      // Should be independent array (not reference to internal array)
      layers.push({} as any);
      expect(encoder.getAllLayers()).toHaveLength(numLayers); // Original unchanged
    });
  });

  describe('different configurations', () => {
    test('should work with different layer counts', () => {
      const singleLayerEncoder = new TransformerEncoder(1, dModel, numHeads, dFeedforward);
      const input = MatrixOps.random(5, dModel);
      const state = singleLayerEncoder.forward(input);
      
      expect(state.layers).toHaveLength(1);
      expect(state.finalOutput.rows).toBe(5);
    });

    test('should work with different model dimensions', () => {
      const smallEncoder = new TransformerEncoder(2, 128, 4, 256);
      const input = MatrixOps.random(5, 128);
      const state = smallEncoder.forward(input);
      
      expect(state.finalOutput.rows).toBe(5);
      expect(state.finalOutput.cols).toBe(128);
      expect(state.layers).toHaveLength(2);
    });

    test('should work with dropout', () => {
      const dropoutEncoder = new TransformerEncoder(2, dModel, numHeads, dFeedforward, 0.1);
      const input = MatrixOps.random(5, dModel);
      const state = dropoutEncoder.forward(input);
      
      expect(state.finalOutput.rows).toBe(5);
      expect(state.finalOutput.cols).toBe(dModel);
      expect(state.layers).toHaveLength(2);
    });
  });

  describe('deterministic behavior', () => {
    test('should produce consistent results for same input', () => {
      const input = MatrixOps.ones(3, dModel); // Use ones for deterministic input
      
      const state1 = encoder.forward(input);
      const state2 = encoder.forward(input);
      
      // Results should be identical (assuming no randomness in forward pass)
      expect(Array.from(state1.finalOutput.data)).toEqual(Array.from(state2.finalOutput.data));
    });
  });
});