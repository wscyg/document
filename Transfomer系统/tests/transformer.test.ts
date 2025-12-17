import { Transformer } from '../src/transformer/index';
import { TransformerConfig } from '../src/types/index';

describe('Transformer', () => {
  const defaultConfig: TransformerConfig = {
    dModel: 512,
    numHeads: 8,
    numLayers: 6,
    dFeedforward: 2048,
    vocabSize: 1000,
    maxSequenceLength: 100,
    dropoutRate: 0.1
  };

  let transformer: Transformer;

  beforeEach(() => {
    transformer = new Transformer(defaultConfig);
  });

  describe('constructor', () => {
    test('should create transformer with valid config', () => {
      expect(transformer).toBeDefined();
      expect(transformer.getConfig()).toEqual(defaultConfig);
    });

    test('should throw error for invalid dModel/numHeads combination', () => {
      const invalidConfig = { ...defaultConfig, dModel: 513, numHeads: 8 };
      expect(() => new Transformer(invalidConfig)).toThrow('must be divisible by');
    });

    test('should throw error for invalid numLayers', () => {
      const invalidConfig = { ...defaultConfig, numLayers: 0 };
      expect(() => new Transformer(invalidConfig)).toThrow('at least 1');
    });

    test('should throw error for invalid vocabSize', () => {
      const invalidConfig = { ...defaultConfig, vocabSize: 0 };
      expect(() => new Transformer(invalidConfig)).toThrow('at least 1');
    });

    test('should throw error for invalid maxSequenceLength', () => {
      const invalidConfig = { ...defaultConfig, maxSequenceLength: 0 };
      expect(() => new Transformer(invalidConfig)).toThrow('at least 1');
    });
  });

  describe('forward', () => {
    test('should process input and output sequences', () => {
      const inputTokens = [1, 2, 3, 4, 5];
      const outputTokens = [10, 11, 12];
      
      const state = transformer.forward(inputTokens, outputTokens);
      
      // Check state structure
      expect(state.inputEmbeddings.rows).toBe(inputTokens.length);
      expect(state.inputEmbeddings.cols).toBe(defaultConfig.dModel);
      expect(state.outputEmbeddings.rows).toBe(outputTokens.length);
      expect(state.outputEmbeddings.cols).toBe(defaultConfig.dModel);
      
      // Check encoder state
      expect(state.encoder.layers).toHaveLength(defaultConfig.numLayers);
      expect(state.encoder.finalOutput.rows).toBe(inputTokens.length);
      expect(state.encoder.finalOutput.cols).toBe(defaultConfig.dModel);
      
      // Check decoder state
      expect(state.decoder.layers).toHaveLength(defaultConfig.numLayers);
      expect(state.decoder.finalOutput.rows).toBe(outputTokens.length);
      expect(state.decoder.finalOutput.cols).toBe(defaultConfig.dModel);
      
      // Check final logits
      expect(state.logits.rows).toBe(outputTokens.length);
      expect(state.logits.cols).toBe(defaultConfig.vocabSize);
    });

    test('should handle edge cases', () => {
      // Single token sequences
      const singleInput = [0];
      const singleOutput = [1];
      
      const state = transformer.forward(singleInput, singleOutput);
      
      expect(state.encoder.finalOutput.rows).toBe(1);
      expect(state.decoder.finalOutput.rows).toBe(1);
      expect(state.logits.rows).toBe(1);
    });

    test('should throw error for out-of-vocabulary tokens', () => {
      const invalidTokens = [defaultConfig.vocabSize + 1];
      const validTokens = [0];
      
      expect(() => transformer.forward(invalidTokens, validTokens)).toThrow('out of vocabulary range');
      expect(() => transformer.forward(validTokens, invalidTokens)).toThrow('out of vocabulary range');
    });

    test('should throw error for negative token IDs', () => {
      const negativeTokens = [-1];
      const validTokens = [0];
      
      expect(() => transformer.forward(negativeTokens, validTokens)).toThrow('out of vocabulary range');
    });

    test('should throw error for sequences exceeding max length', () => {
      const longSequence = Array.from({ length: defaultConfig.maxSequenceLength + 1 }, (_, i) => i);
      const shortSequence = [0, 1];
      
      expect(() => transformer.forward(longSequence, shortSequence)).toThrow('exceeds maximum');
    });
  });

  describe('generateNextToken', () => {
    test('should generate probability distribution over vocabulary', () => {
      const inputTokens = [1, 2, 3];
      const outputTokens = [10, 11];
      
      const probabilities = transformer.generateNextToken(inputTokens, outputTokens);
      
      expect(probabilities).toHaveLength(defaultConfig.vocabSize);
      
      // Check that probabilities sum to 1
      let sum = 0;
      for (let i = 0; i < probabilities.length; i++) {
        expect(probabilities[i]).toBeGreaterThanOrEqual(0);
        expect(probabilities[i]).toBeLessThanOrEqual(1);
        sum += probabilities[i];
      }
      expect(sum).toBeCloseTo(1.0, 5);
    });

    test('should produce consistent results for same input', () => {
      const inputTokens = [1, 2, 3];
      const outputTokens = [10, 11];
      
      const probs1 = transformer.generateNextToken(inputTokens, outputTokens);
      const probs2 = transformer.generateNextToken(inputTokens, outputTokens);
      
      expect(Array.from(probs1)).toEqual(Array.from(probs2));
    });
  });

  describe('getVisualizationData', () => {
    test('should return step-by-step processing data', () => {
      const inputTokens = [1, 2];
      const outputTokens = [10];
      
      const vizData = transformer.getVisualizationData(inputTokens, outputTokens);
      
      expect(vizData).toHaveLength(5); // 5 main steps
      
      // Check each step
      expect(vizData[0].step).toBe('token_embeddings');
      expect(vizData[1].step).toBe('positional_encoding');
      expect(vizData[2].step).toBe('encoder');
      expect(vizData[3].step).toBe('decoder');
      expect(vizData[4].step).toBe('output_projection');
      
      // Check that each step has matrices
      vizData.forEach(step => {
        expect(step.matrices).toBeDefined();
        expect(step.description).toBeDefined();
        expect(typeof step.description).toBe('string');
      });
    });

    test('should include metadata for encoder and decoder steps', () => {
      const inputTokens = [1];
      const outputTokens = [10];
      
      const vizData = transformer.getVisualizationData(inputTokens, outputTokens);
      
      const encoderStep = vizData.find(step => step.step === 'encoder');
      const decoderStep = vizData.find(step => step.step === 'decoder');
      
      expect(encoderStep?.metadata?.num_layers).toBe(defaultConfig.numLayers);
      expect(encoderStep?.metadata?.layer_outputs).toHaveLength(defaultConfig.numLayers);
      expect(decoderStep?.metadata?.num_layers).toBe(defaultConfig.numLayers);
      expect(decoderStep?.metadata?.layer_outputs).toHaveLength(defaultConfig.numLayers);
    });
  });

  describe('createSequence', () => {
    test('should create sequence with tokens and embeddings', () => {
      const tokens = [1, 2, 3];
      const texts = ['hello', 'world', '!'];
      
      const sequence = transformer.createSequence(tokens, texts);
      
      expect(sequence.tokens).toHaveLength(3);
      sequence.tokens.forEach((token, i) => {
        expect(token.id).toBe(tokens[i]);
        expect(token.text).toBe(texts[i]);
        expect(token.position).toBe(i);
      });
      
      expect(sequence.embeddings.rows).toBe(3);
      expect(sequence.embeddings.cols).toBe(defaultConfig.dModel);
    });

    test('should throw error for mismatched array lengths', () => {
      const tokens = [1, 2, 3];
      const texts = ['hello', 'world']; // Different length
      
      expect(() => transformer.createSequence(tokens, texts)).toThrow('same length');
    });
  });

  describe('component access methods', () => {
    test('should provide access to internal components', () => {
      const embeddings = transformer.getInputEmbeddings();
      expect(embeddings.rows).toBe(defaultConfig.vocabSize);
      expect(embeddings.cols).toBe(defaultConfig.dModel);
      
      const outputEmbeddings = transformer.getOutputEmbeddings();
      expect(outputEmbeddings.rows).toBe(defaultConfig.vocabSize);
      expect(outputEmbeddings.cols).toBe(defaultConfig.dModel);
      
      const posEncoding = transformer.getPositionalEncoding();
      expect(posEncoding).toBeDefined();
      
      const encoder = transformer.getEncoder();
      expect(encoder.getConfig().numLayers).toBe(defaultConfig.numLayers);
      
      const decoder = transformer.getDecoder();
      expect(decoder.getConfig().numLayers).toBe(defaultConfig.numLayers);
    });

    test('should return independent copies of embeddings', () => {
      const emb1 = transformer.getInputEmbeddings();
      const emb2 = transformer.getInputEmbeddings();
      
      expect(emb1.data).not.toBe(emb2.data); // Different array objects
      expect(Array.from(emb1.data)).toEqual(Array.from(emb2.data)); // Same values
    });
  });

  describe('architecture validation', () => {
    test('should maintain proper layer structure', () => {
      const inputTokens = [1, 2, 3];
      const outputTokens = [10, 11];
      
      const state = transformer.forward(inputTokens, outputTokens);
      
      // Each encoder layer should have proper structure
      state.encoder.layers.forEach(layer => {
        expect(layer.input).toBeDefined();
        expect(layer.attention).toBeDefined();
        expect(layer.feedforward).toBeDefined();
        expect(layer.output).toBeDefined();
        
        // Attention should have weights for each head
        expect(layer.attention.weights).toHaveLength(defaultConfig.numHeads);
      });
      
      // Each decoder layer should have proper structure
      state.decoder.layers.forEach(layer => {
        expect(layer.input).toBeDefined();
        expect(layer.attention).toBeDefined(); // Cross-attention
        expect(layer.feedforward).toBeDefined();
        expect(layer.output).toBeDefined();
        
        // Cross-attention should have weights for each head
        expect(layer.attention.weights).toHaveLength(defaultConfig.numHeads);
      });
    });

    test('should preserve dimensions through the network', () => {
      const inputTokens = [1, 2, 3, 4];
      const outputTokens = [10, 11, 12];
      
      const state = transformer.forward(inputTokens, outputTokens);
      
      // Input side dimensions
      expect(state.inputEmbeddings.cols).toBe(defaultConfig.dModel);
      expect(state.inputPositional.cols).toBe(defaultConfig.dModel);
      state.encoder.layers.forEach(layer => {
        expect(layer.output.cols).toBe(defaultConfig.dModel);
      });
      expect(state.encoder.finalOutput.cols).toBe(defaultConfig.dModel);
      
      // Output side dimensions
      expect(state.outputEmbeddings.cols).toBe(defaultConfig.dModel);
      expect(state.outputPositional.cols).toBe(defaultConfig.dModel);
      state.decoder.layers.forEach(layer => {
        expect(layer.output.cols).toBe(defaultConfig.dModel);
      });
      expect(state.decoder.finalOutput.cols).toBe(defaultConfig.dModel);
      
      // Final logits
      expect(state.logits.cols).toBe(defaultConfig.vocabSize);
    });
  });

  describe('small config transformer', () => {
    test('should work with minimal configuration', () => {
      const smallConfig: TransformerConfig = {
        dModel: 64,
        numHeads: 4,
        numLayers: 2,
        dFeedforward: 128,
        vocabSize: 100,
        maxSequenceLength: 20,
        dropoutRate: 0.0
      };
      
      const smallTransformer = new Transformer(smallConfig);
      const inputTokens = [0, 1, 2];
      const outputTokens = [10, 11];
      
      const state = smallTransformer.forward(inputTokens, outputTokens);
      
      expect(state.encoder.layers).toHaveLength(2);
      expect(state.decoder.layers).toHaveLength(2);
      expect(state.logits.cols).toBe(100);
      
      // Should generate valid probabilities
      const probs = smallTransformer.generateNextToken(inputTokens, outputTokens);
      expect(probs).toHaveLength(100);
      
      let sum = 0;
      for (const p of probs) {
        sum += p;
      }
      expect(sum).toBeCloseTo(1.0, 5);
    });
  });
});