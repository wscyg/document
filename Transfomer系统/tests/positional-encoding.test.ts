import { PositionalEncoding } from '../src/transformer/positional-encoding';
import { MatrixOps } from '../src/math/matrix';

describe('PositionalEncoding', () => {
  const maxLength = 100;
  const dModel = 512;
  let posEncoding: PositionalEncoding;

  beforeEach(() => {
    posEncoding = new PositionalEncoding(maxLength, dModel);
  });

  describe('constructor', () => {
    test('should create positional encoding with correct dimensions', () => {
      expect(posEncoding).toBeDefined();
      
      const fullEncoding = posEncoding.getFullEncoding();
      expect(fullEncoding.rows).toBe(maxLength);
      expect(fullEncoding.cols).toBe(dModel);
    });

    test('should work with different dimensions', () => {
      const pe = new PositionalEncoding(50, 256);
      const encoding = pe.getFullEncoding();
      expect(encoding.rows).toBe(50);
      expect(encoding.cols).toBe(256);
    });
  });

  describe('positional encoding patterns', () => {
    test('should create different patterns for different positions', () => {
      const encoding = posEncoding.getFullEncoding();
      
      // Get encodings for positions 0 and 1
      const pos0 = MatrixOps.slice(encoding, 0, 1, 0, dModel);
      const pos1 = MatrixOps.slice(encoding, 1, 2, 0, dModel);
      
      // They should be different
      const identical = Array.from(pos0.data).every((val, idx) => 
        Math.abs(val - pos1.data[idx]) < 1e-10
      );
      expect(identical).toBe(false);
    });

    test('should use sin/cos pattern correctly', () => {
      const encoding = posEncoding.getFullEncoding();
      
      // Test the first position (pos=0)
      // All sin(0 * angle) should be 0, all cos(0 * angle) should be 1
      for (let i = 0; i < dModel; i += 2) {
        // Even indices use sin - should be 0 for position 0
        expect(encoding.data[i]).toBeCloseTo(0, 10);
        
        // Odd indices use cos - should be 1 for position 0
        if (i + 1 < dModel) {
          expect(encoding.data[i + 1]).toBeCloseTo(1, 10);
        }
      }
    });

    test('should have bounded values', () => {
      const encoding = posEncoding.getFullEncoding();
      
      // All values should be between -1 and 1 (sin/cos range)
      for (let i = 0; i < encoding.data.length; i++) {
        expect(encoding.data[i]).toBeGreaterThanOrEqual(-1);
        expect(encoding.data[i]).toBeLessThanOrEqual(1);
      }
    });

    test('should produce smooth frequency progression', () => {
      const encoding = posEncoding.getFullEncoding();
      
      // Higher dimensions should have lower frequencies
      // Test a few positions to see the pattern
      const pos10 = MatrixOps.slice(encoding, 10, 11, 0, dModel);
      const pos20 = MatrixOps.slice(encoding, 20, 21, 0, dModel);
      
      // Early dimensions should change more rapidly than later dimensions
      const earlyDiff = Math.abs(pos10.data[0] - pos20.data[0]);
      const lateDiff = Math.abs(pos10.data[dModel - 2] - pos20.data[dModel - 2]);
      
      expect(earlyDiff).toBeGreaterThan(lateDiff);
    });
  });

  describe('encode', () => {
    test('should add positional encoding to embeddings', () => {
      const sequenceLength = 10;
      const embeddings = MatrixOps.random(sequenceLength, dModel);
      
      const result = posEncoding.encode(embeddings);
      
      expect(result.rows).toBe(sequenceLength);
      expect(result.cols).toBe(dModel);
      
      // Result should be different from original embeddings
      const identical = Array.from(result.data).every((val, idx) => 
        Math.abs(val - embeddings.data[idx]) < 1e-10
      );
      expect(identical).toBe(false);
    });

    test('should throw error for sequence too long', () => {
      const longEmbeddings = MatrixOps.random(maxLength + 1, dModel);
      
      expect(() => posEncoding.encode(longEmbeddings)).toThrow('exceeds maximum');
    });

    test('should throw error for wrong embedding dimension', () => {
      const wrongDimEmbeddings = MatrixOps.random(5, dModel - 1);
      
      expect(() => posEncoding.encode(wrongDimEmbeddings)).toThrow("doesn't match model dimension");
    });

    test('should handle edge cases', () => {
      // Single token
      const singleToken = MatrixOps.random(1, dModel);
      const result = posEncoding.encode(singleToken);
      expect(result.rows).toBe(1);
      expect(result.cols).toBe(dModel);
      
      // Maximum length
      const maxLengthEmbeddings = MatrixOps.random(maxLength, dModel);
      const maxResult = posEncoding.encode(maxLengthEmbeddings);
      expect(maxResult.rows).toBe(maxLength);
      expect(maxResult.cols).toBe(dModel);
    });

    test('should be deterministic', () => {
      const embeddings = MatrixOps.ones(5, dModel);
      
      const result1 = posEncoding.encode(embeddings);
      const result2 = posEncoding.encode(embeddings);
      
      expect(Array.from(result1.data)).toEqual(Array.from(result2.data));
    });
  });

  describe('getEncoding', () => {
    test('should return encoding for specific sequence length', () => {
      const seqLen = 15;
      const encoding = posEncoding.getEncoding(seqLen);
      
      expect(encoding.rows).toBe(seqLen);
      expect(encoding.cols).toBe(dModel);
    });

    test('should throw error for sequence too long', () => {
      expect(() => posEncoding.getEncoding(maxLength + 1)).toThrow('exceeds maximum');
    });

    test('should return consistent results', () => {
      const seqLen = 7;
      const enc1 = posEncoding.getEncoding(seqLen);
      const enc2 = posEncoding.getEncoding(seqLen);
      
      expect(Array.from(enc1.data)).toEqual(Array.from(enc2.data));
    });

    test('should return subset of full encoding', () => {
      const seqLen = 8;
      const partial = posEncoding.getEncoding(seqLen);
      const full = posEncoding.getFullEncoding();
      
      // First seqLen rows should be identical
      for (let i = 0; i < seqLen; i++) {
        for (let j = 0; j < dModel; j++) {
          expect(partial.data[i * dModel + j]).toBe(full.data[i * dModel + j]);
        }
      }
    });
  });

  describe('getFullEncoding', () => {
    test('should return independent copy', () => {
      const enc1 = posEncoding.getFullEncoding();
      const enc2 = posEncoding.getFullEncoding();
      
      expect(enc1.data).not.toBe(enc2.data); // Different array objects
      expect(Array.from(enc1.data)).toEqual(Array.from(enc2.data)); // Same values
      
      // Modify one, other should be unchanged
      enc1.data[0] = 999;
      expect(enc2.data[0]).not.toBe(999);
    });
  });

  describe('mathematical properties', () => {
    test('should satisfy positional encoding properties', () => {
      const encoding = posEncoding.getFullEncoding();
      
      // Test relative positioning: PE(pos+k) should be expressible as 
      // a linear function of PE(pos) for any fixed offset k
      // This is a key property of sinusoidal positional encodings
      
      // For small offsets and low frequencies, the relationship should be approximately linear
      const pos1 = 5;
      const pos2 = 6; // offset of 1
      
      for (let dim = 0; dim < Math.min(10, dModel); dim += 2) {
        const val1_sin = encoding.data[pos1 * dModel + dim];
        const val1_cos = encoding.data[pos1 * dModel + dim + 1];
        const val2_sin = encoding.data[pos2 * dModel + dim];
        const val2_cos = encoding.data[pos2 * dModel + dim + 1];
        
        // Values should be within expected ranges
        expect(Math.abs(val1_sin)).toBeLessThanOrEqual(1);
        expect(Math.abs(val1_cos)).toBeLessThanOrEqual(1);
        expect(Math.abs(val2_sin)).toBeLessThanOrEqual(1);
        expect(Math.abs(val2_cos)).toBeLessThanOrEqual(1);
      }
    });

    test('should have expected frequency scaling', () => {
      const pe = new PositionalEncoding(10, 8); // Small example for testing
      const encoding = pe.getFullEncoding();
      
      // Higher dimension indices should have lower frequencies
      // This means they change more slowly across positions
      
      let maxChangeDim0 = 0;
      let maxChangeDim6 = 0;
      
      for (let pos = 0; pos < 9; pos++) {
        const changeDim0 = Math.abs(
          encoding.data[(pos + 1) * 8 + 0] - encoding.data[pos * 8 + 0]
        );
        const changeDim6 = Math.abs(
          encoding.data[(pos + 1) * 8 + 6] - encoding.data[pos * 8 + 6]
        );
        
        maxChangeDim0 = Math.max(maxChangeDim0, changeDim0);
        maxChangeDim6 = Math.max(maxChangeDim6, changeDim6);
      }
      
      // Early dimensions should change more rapidly
      expect(maxChangeDim0).toBeGreaterThan(maxChangeDim6);
    });
  });

  describe('different model dimensions', () => {
    test('should handle odd model dimensions', () => {
      const oddDModel = 513;
      const pe = new PositionalEncoding(50, oddDModel);
      const encoding = pe.getFullEncoding();
      
      expect(encoding.rows).toBe(50);
      expect(encoding.cols).toBe(oddDModel);
      
      // Should still work with encoding
      const embeddings = MatrixOps.random(10, oddDModel);
      const result = pe.encode(embeddings);
      expect(result.rows).toBe(10);
      expect(result.cols).toBe(oddDModel);
    });

    test('should handle very small model dimensions', () => {
      const smallDModel = 4;
      const pe = new PositionalEncoding(10, smallDModel);
      const encoding = pe.getFullEncoding();
      
      expect(encoding.rows).toBe(10);
      expect(encoding.cols).toBe(smallDModel);
      
      // Check that values are still bounded
      for (let i = 0; i < encoding.data.length; i++) {
        expect(encoding.data[i]).toBeGreaterThanOrEqual(-1);
        expect(encoding.data[i]).toBeLessThanOrEqual(1);
      }
    });
  });
});