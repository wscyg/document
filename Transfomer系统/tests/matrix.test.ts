import { MatrixOps } from '../src/math/matrix';

describe('MatrixOps', () => {
  describe('create', () => {
    test('should create matrix with correct dimensions', () => {
      const matrix = MatrixOps.create(3, 4);
      expect(matrix.rows).toBe(3);
      expect(matrix.cols).toBe(4);
      expect(matrix.data.length).toBe(12);
    });

    test('should create matrix with provided data', () => {
      const data = new Float32Array([1, 2, 3, 4]);
      const matrix = MatrixOps.create(2, 2, data);
      expect(matrix.data).toBe(data);
    });
  });

  describe('zeros', () => {
    test('should create zero matrix', () => {
      const matrix = MatrixOps.zeros(2, 3);
      expect(matrix.rows).toBe(2);
      expect(matrix.cols).toBe(3);
      expect(Array.from(matrix.data)).toEqual([0, 0, 0, 0, 0, 0]);
    });
  });

  describe('ones', () => {
    test('should create matrix filled with ones', () => {
      const matrix = MatrixOps.ones(2, 2);
      expect(Array.from(matrix.data)).toEqual([1, 1, 1, 1]);
    });
  });

  describe('identity', () => {
    test('should create identity matrix', () => {
      const matrix = MatrixOps.identity(3);
      const expected = [1, 0, 0, 0, 1, 0, 0, 0, 1];
      expect(Array.from(matrix.data)).toEqual(expected);
    });
  });

  describe('multiply', () => {
    test('should multiply compatible matrices', () => {
      const a = MatrixOps.create(2, 3, new Float32Array([1, 2, 3, 4, 5, 6]));
      const b = MatrixOps.create(3, 2, new Float32Array([7, 8, 9, 10, 11, 12]));
      
      const result = MatrixOps.multiply(a, b);
      expect(result.rows).toBe(2);
      expect(result.cols).toBe(2);
      
      // Expected: [58, 64, 139, 154]
      expect(result.data[0]).toBeCloseTo(58);
      expect(result.data[1]).toBeCloseTo(64);
      expect(result.data[2]).toBeCloseTo(139);
      expect(result.data[3]).toBeCloseTo(154);
    });

    test('should throw error for incompatible dimensions', () => {
      const a = MatrixOps.create(2, 3);
      const b = MatrixOps.create(2, 3);
      expect(() => MatrixOps.multiply(a, b)).toThrow('Matrix dimension mismatch');
    });
  });

  describe('add', () => {
    test('should add compatible matrices', () => {
      const a = MatrixOps.create(2, 2, new Float32Array([1, 2, 3, 4]));
      const b = MatrixOps.create(2, 2, new Float32Array([5, 6, 7, 8]));
      
      const result = MatrixOps.add(a, b);
      expect(Array.from(result.data)).toEqual([6, 8, 10, 12]);
    });

    test('should throw error for incompatible dimensions', () => {
      const a = MatrixOps.create(2, 2);
      const b = MatrixOps.create(3, 2);
      expect(() => MatrixOps.add(a, b)).toThrow('Matrix dimension mismatch');
    });
  });

  describe('transpose', () => {
    test('should transpose matrix correctly', () => {
      const matrix = MatrixOps.create(2, 3, new Float32Array([1, 2, 3, 4, 5, 6]));
      const transposed = MatrixOps.transpose(matrix);
      
      expect(transposed.rows).toBe(3);
      expect(transposed.cols).toBe(2);
      expect(Array.from(transposed.data)).toEqual([1, 4, 2, 5, 3, 6]);
    });
  });

  describe('softmax', () => {
    test('should compute softmax correctly', () => {
      const matrix = MatrixOps.create(2, 3, new Float32Array([1, 2, 3, 4, 5, 6]));
      const result = MatrixOps.softmax(matrix);
      
      // Check that each row sums to approximately 1
      for (let i = 0; i < matrix.rows; i++) {
        let rowSum = 0;
        for (let j = 0; j < matrix.cols; j++) {
          rowSum += result.data[i * matrix.cols + j];
        }
        expect(rowSum).toBeCloseTo(1.0, 5);
      }
    });

    test('should handle numerical stability', () => {
      // Test with large values that could cause overflow
      const matrix = MatrixOps.create(1, 3, new Float32Array([1000, 1001, 999]));
      const result = MatrixOps.softmax(matrix);
      
      let sum = 0;
      for (let i = 0; i < result.data.length; i++) {
        sum += result.data[i];
        expect(result.data[i]).toBeGreaterThan(0);
        expect(result.data[i]).toBeLessThan(1);
      }
      expect(sum).toBeCloseTo(1.0, 5);
    });
  });

  describe('layerNorm', () => {
    test('should normalize each row independently', () => {
      const matrix = MatrixOps.create(2, 3, new Float32Array([1, 2, 3, 4, 5, 6]));
      const result = MatrixOps.layerNorm(matrix);
      
      // Check that each row has mean ~0 and std ~1
      for (let i = 0; i < matrix.rows; i++) {
        let mean = 0;
        for (let j = 0; j < matrix.cols; j++) {
          mean += result.data[i * matrix.cols + j];
        }
        mean /= matrix.cols;
        expect(mean).toBeCloseTo(0, 5);
        
        let variance = 0;
        for (let j = 0; j < matrix.cols; j++) {
          const diff = result.data[i * matrix.cols + j] - mean;
          variance += diff * diff;
        }
        variance /= matrix.cols;
        expect(Math.sqrt(variance)).toBeCloseTo(1, 5);
      }
    });
  });

  describe('relu', () => {
    test('should apply ReLU activation', () => {
      const matrix = MatrixOps.create(2, 2, new Float32Array([-1, 2, -3, 4]));
      const result = MatrixOps.relu(matrix);
      expect(Array.from(result.data)).toEqual([0, 2, 0, 4]);
    });
  });

  describe('gelu', () => {
    test('should apply GELU activation', () => {
      const matrix = MatrixOps.create(1, 3, new Float32Array([0, 1, -1]));
      const result = MatrixOps.gelu(matrix);
      
      // GELU(0) ≈ 0, GELU(1) ≈ 0.84, GELU(-1) ≈ -0.16
      expect(result.data[0]).toBeCloseTo(0, 1);
      expect(result.data[1]).toBeCloseTo(0.84, 1);
      expect(result.data[2]).toBeCloseTo(-0.16, 1);
    });
  });

  describe('reshape', () => {
    test('should reshape matrix with same total elements', () => {
      const matrix = MatrixOps.create(2, 3, new Float32Array([1, 2, 3, 4, 5, 6]));
      const reshaped = MatrixOps.reshape(matrix, 3, 2);
      
      expect(reshaped.rows).toBe(3);
      expect(reshaped.cols).toBe(2);
      expect(reshaped.data).toBe(matrix.data); // Same underlying array
    });

    test('should throw error for incompatible dimensions', () => {
      const matrix = MatrixOps.create(2, 3);
      expect(() => MatrixOps.reshape(matrix, 2, 4)).toThrow('Cannot reshape');
    });
  });

  describe('slice', () => {
    test('should extract sub-matrix correctly', () => {
      const matrix = MatrixOps.create(3, 3, new Float32Array([1, 2, 3, 4, 5, 6, 7, 8, 9]));
      const slice = MatrixOps.slice(matrix, 1, 3, 0, 2);
      
      expect(slice.rows).toBe(2);
      expect(slice.cols).toBe(2);
      expect(Array.from(slice.data)).toEqual([4, 5, 7, 8]);
    });
  });

  describe('random', () => {
    test('should create matrix with random values', () => {
      const matrix = MatrixOps.random(3, 3);
      
      expect(matrix.rows).toBe(3);
      expect(matrix.cols).toBe(3);
      
      // Check that not all values are the same (very unlikely with random)
      const values = Array.from(matrix.data);
      const allSame = values.every(val => val === values[0]);
      expect(allSame).toBe(false);
      
      // Check values are within reasonable bounds (Xavier initialization)
      const limit = Math.sqrt(6.0 / (3 + 3));
      values.forEach(val => {
        expect(Math.abs(val)).toBeLessThanOrEqual(limit);
      });
    });
  });

  describe('scale', () => {
    test('should scale matrix by scalar', () => {
      const matrix = MatrixOps.create(2, 2, new Float32Array([1, 2, 3, 4]));
      const scaled = MatrixOps.scale(matrix, 2.5);
      
      expect(Array.from(scaled.data)).toEqual([2.5, 5, 7.5, 10]);
    });
  });

  describe('copy', () => {
    test('should create independent copy', () => {
      const original = MatrixOps.create(2, 2, new Float32Array([1, 2, 3, 4]));
      const copy = MatrixOps.copy(original);
      
      expect(copy.rows).toBe(original.rows);
      expect(copy.cols).toBe(original.cols);
      expect(copy.data).not.toBe(original.data); // Different array objects
      expect(Array.from(copy.data)).toEqual(Array.from(original.data));
      
      // Modify copy, original should be unchanged
      copy.data[0] = 999;
      expect(original.data[0]).toBe(1);
    });
  });
});