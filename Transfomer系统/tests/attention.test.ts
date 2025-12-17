import { MultiHeadAttention } from '../src/transformer/attention';
import { MatrixOps } from '../src/math/matrix';

describe('MultiHeadAttention', () => {
  const dModel = 512;
  const numHeads = 8;
  const seqLen = 10;

  let attention: MultiHeadAttention;

  beforeEach(() => {
    attention = new MultiHeadAttention(dModel, numHeads);
  });

  describe('constructor', () => {
    test('should create attention with correct configuration', () => {
      expect(attention).toBeDefined();
    });

    test('should throw error if dModel not divisible by numHeads', () => {
      expect(() => new MultiHeadAttention(513, 8)).toThrow('must be divisible by');
    });

    test('should initialize weight matrices correctly', () => {
      // Test that we can access weight matrices
      for (let head = 0; head < numHeads; head++) {
        const wq = attention.getQueryWeights(head);
        const wk = attention.getKeyWeights(head);
        const wv = attention.getValueWeights(head);
        
        expect(wq.rows).toBe(dModel);
        expect(wq.cols).toBe(dModel / numHeads);
        expect(wk.rows).toBe(dModel);
        expect(wk.cols).toBe(dModel / numHeads);
        expect(wv.rows).toBe(dModel);
        expect(wv.cols).toBe(dModel / numHeads);
      }
      
      const wo = attention.getOutputWeights();
      expect(wo.rows).toBe(dModel);
      expect(wo.cols).toBe(dModel);
    });
  });

  describe('forward', () => {
    test('should process input through multi-head attention', () => {
      const input = MatrixOps.random(seqLen, dModel);
      const result = attention.forward(input, input, input);
      
      expect(result.output.rows).toBe(seqLen);
      expect(result.output.cols).toBe(dModel);
      expect(result.weights).toHaveLength(numHeads);
      
      // Check that each attention head produced weights
      result.weights.forEach((headWeights, headIndex) => {
        expect(headWeights.head).toBe(headIndex);
        expect(headWeights.weights.rows).toBe(seqLen);
        expect(headWeights.weights.cols).toBe(seqLen);
        
        // Attention weights should sum to 1 for each query position
        for (let i = 0; i < seqLen; i++) {
          let rowSum = 0;
          for (let j = 0; j < seqLen; j++) {
            rowSum += headWeights.weights.data[i * seqLen + j];
          }
          expect(rowSum).toBeCloseTo(1.0, 5);
        }
      });
    });

    test('should handle different query, key, value matrices', () => {
      const query = MatrixOps.random(seqLen, dModel);
      const key = MatrixOps.random(seqLen + 5, dModel); // Different sequence length
      const value = MatrixOps.random(seqLen + 5, dModel);
      
      const result = attention.forward(query, key, value);
      
      expect(result.output.rows).toBe(seqLen);
      expect(result.output.cols).toBe(dModel);
      
      // Attention weights should be [query_len x key_len]
      result.weights.forEach(headWeights => {
        expect(headWeights.weights.rows).toBe(seqLen);
        expect(headWeights.weights.cols).toBe(seqLen + 5);
      });
    });

    test('should apply causal mask correctly', () => {
      const input = MatrixOps.random(seqLen, dModel);
      const mask = MultiHeadAttention.createCausalMask(seqLen);
      
      const result = attention.forward(input, input, input, mask);
      
      // Check that attention weights respect causal mask
      result.weights.forEach(headWeights => {
        for (let i = 0; i < seqLen; i++) {
          for (let j = i + 1; j < seqLen; j++) {
            // Future positions should have near-zero attention
            expect(headWeights.weights.data[i * seqLen + j]).toBeCloseTo(0, 3);
          }
        }
      });
    });

    test('should throw error for mismatched dimensions', () => {
      const query = MatrixOps.random(seqLen, dModel);
      const key = MatrixOps.random(seqLen, dModel - 1); // Wrong dimension
      const value = MatrixOps.random(seqLen, dModel);
      
      expect(() => attention.forward(query, key, value)).toThrow('must have dimension');
    });
  });

  describe('createCausalMask', () => {
    test('should create lower triangular mask', () => {
      const mask = MultiHeadAttention.createCausalMask(4);
      
      expect(mask.rows).toBe(4);
      expect(mask.cols).toBe(4);
      
      // Check that mask is lower triangular
      const expected = [
        1, 0, 0, 0,
        1, 1, 0, 0,
        1, 1, 1, 0,
        1, 1, 1, 1
      ];
      
      expect(Array.from(mask.data)).toEqual(expected);
    });
  });

  describe('weight access methods', () => {
    test('should throw error for invalid head index', () => {
      expect(() => attention.getQueryWeights(-1)).toThrow('out of range');
      expect(() => attention.getQueryWeights(numHeads)).toThrow('out of range');
      expect(() => attention.getKeyWeights(-1)).toThrow('out of range');
      expect(() => attention.getValueWeights(numHeads)).toThrow('out of range');
    });

    test('should return independent copies of weight matrices', () => {
      const wq1 = attention.getQueryWeights(0);
      const wq2 = attention.getQueryWeights(0);
      
      expect(wq1.data).not.toBe(wq2.data); // Different array objects
      expect(Array.from(wq1.data)).toEqual(Array.from(wq2.data)); // Same values
    });
  });

  describe('attention computation properties', () => {
    test('should preserve sequence length', () => {
      const shortSeq = MatrixOps.random(3, dModel);
      const longSeq = MatrixOps.random(15, dModel);
      
      const shortResult = attention.forward(shortSeq, shortSeq, shortSeq);
      const longResult = attention.forward(longSeq, longSeq, longSeq);
      
      expect(shortResult.output.rows).toBe(3);
      expect(longResult.output.rows).toBe(15);
    });

    test('should produce deterministic results for same input', () => {
      // Create fixed attention with known weights for deterministic testing
      const input = MatrixOps.ones(3, dModel);
      
      const result1 = attention.forward(input, input, input);
      const result2 = attention.forward(input, input, input);
      
      // Results should be identical (assuming no dropout)
      expect(Array.from(result1.output.data)).toEqual(Array.from(result2.output.data));
    });

    test('should handle edge cases', () => {
      // Single token sequence
      const singleToken = MatrixOps.random(1, dModel);
      const result = attention.forward(singleToken, singleToken, singleToken);
      
      expect(result.output.rows).toBe(1);
      expect(result.output.cols).toBe(dModel);
      
      // Attention weight should be 1 (only attending to self)
      result.weights.forEach(headWeights => {
        expect(headWeights.weights.data[0]).toBeCloseTo(1.0, 5);
      });
    });
  });

  describe('attention patterns', () => {
    test('should show different attention patterns across heads', () => {
      const input = MatrixOps.random(seqLen, dModel);
      const result = attention.forward(input, input, input);
      
      // Check that different heads produce different attention patterns
      const head0Weights = result.weights[0].weights.data;
      const head1Weights = result.weights[1].weights.data;
      
      // They should not be identical (very unlikely with random initialization)
      const identical = Array.from(head0Weights).every((val, idx) => 
        Math.abs(val - head1Weights[idx]) < 1e-10
      );
      expect(identical).toBe(false);
    });

    test('should attend to all positions when no mask is applied', () => {
      const input = MatrixOps.random(4, dModel);
      const result = attention.forward(input, input, input);
      
      // Each query should attend to all key positions (weights > 0)
      result.weights.forEach(headWeights => {
        for (let i = 0; i < 4; i++) {
          for (let j = 0; j < 4; j++) {
            expect(headWeights.weights.data[i * 4 + j]).toBeGreaterThan(0);
          }
        }
      });
    });
  });
});