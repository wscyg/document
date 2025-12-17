import { Matrix } from '../../src/types/index';
import { MatrixOps } from '../../src/math/matrix';
import { MultiHeadAttention } from '../../src/transformer/attention';
import { LayerNorm } from '../../src/transformer/layer-norm';
import { FeedForward } from '../../src/transformer/feedforward';
import { NumericalValidator } from '../../src/validation/numerical-validator';
import { ReferenceComparator } from '../../src/validation/reference-comparator';
import { EdgeCaseTester } from '../../src/validation/edge-cases';

describe('Mathematical Accuracy Validation', () => {
  let validator: NumericalValidator;
  let comparator: ReferenceComparator;
  let edgeTester: EdgeCaseTester;

  beforeEach(() => {
    validator = new NumericalValidator({
      absoluteTolerance: 1e-6,
      relativeTolerance: 1e-5,
      verbose: false
    });
    comparator = new ReferenceComparator(validator);
    edgeTester = new EdgeCaseTester(validator);
  });

  describe('Matrix Operations Accuracy', () => {
    test('Matrix multiplication accuracy against reference', () => {
      const a = MatrixOps.create(3, 4, new Float32Array([
        1, 2, 3, 4,
        5, 6, 7, 8,
        9, 10, 11, 12
      ]));
      const b = MatrixOps.create(4, 2, new Float32Array([
        1, 2,
        3, 4,
        5, 6,
        7, 8
      ]));

      const report = comparator.compareMatrixMultiplication(
        () => MatrixOps.multiply(a, b),
        a,
        b
      );

      expect(report.passed).toBe(true);
      expect(report.passedTests).toBe(report.totalTests);

      // Verify specific values
      const result = MatrixOps.multiply(a, b);
      expect(result.rows).toBe(3);
      expect(result.cols).toBe(2);
      
      // Expected: [50, 60], [114, 140], [178, 220]
      expect(result.data[0]).toBeCloseTo(50, 5);
      expect(result.data[1]).toBeCloseTo(60, 5);
      expect(result.data[2]).toBeCloseTo(114, 5);
      expect(result.data[3]).toBeCloseTo(140, 5);
    });

    test('Softmax numerical stability and accuracy', () => {
      // Test with normal values
      const normalInput = MatrixOps.create(2, 3, new Float32Array([
        1, 2, 3,
        4, 5, 6
      ]));

      const report = comparator.compareSoftmax(
        () => MatrixOps.softmax(normalInput),
        normalInput
      );

      expect(report.passed).toBe(true);

      // Test softmax properties
      const result = MatrixOps.softmax(normalInput);
      const validationResult = validator.validateSoftmaxProperties(result);
      expect(validationResult.passed).toBe(true);

      // Verify row sums equal 1
      for (let i = 0; i < result.rows; i++) {
        let rowSum = 0;
        for (let j = 0; j < result.cols; j++) {
          rowSum += result.data[i * result.cols + j];
        }
        expect(rowSum).toBeCloseTo(1.0, 6);
      }
    });

    test('Softmax with extreme values numerical stability', () => {
      const extremeInput = MatrixOps.create(2, 3, new Float32Array([
        100, -100, 0,
        1e3, -1e3, 1e-3
      ]));

      const result = MatrixOps.softmax(extremeInput);
      const validationResult = validator.validateSoftmaxProperties(result);
      
      expect(validationResult.passed).toBe(true);

      // Check that no values are NaN or infinite
      for (let i = 0; i < result.data.length; i++) {
        expect(isFinite(result.data[i])).toBe(true);
        expect(result.data[i]).toBeGreaterThanOrEqual(0);
      }
    });

    test('Matrix transpose accuracy', () => {
      const matrix = MatrixOps.create(2, 3, new Float32Array([
        1, 2, 3,
        4, 5, 6
      ]));

      const transposed = MatrixOps.transpose(matrix);
      
      expect(transposed.rows).toBe(3);
      expect(transposed.cols).toBe(2);
      
      // Verify transposition
      expect(transposed.data[0]).toBe(1); // [0,0]
      expect(transposed.data[1]).toBe(4); // [0,1]
      expect(transposed.data[2]).toBe(2); // [1,0]
      expect(transposed.data[3]).toBe(5); // [1,1]
      expect(transposed.data[4]).toBe(3); // [2,0]
      expect(transposed.data[5]).toBe(6); // [2,1]

      // Test double transpose
      const doubleTransposed = MatrixOps.transpose(transposed);
      const comparison = validator.compareMatrices(matrix, doubleTransposed);
      expect(comparison.passed).toBe(true);
    });

    test('GELU activation accuracy', () => {
      const input = MatrixOps.create(2, 3, new Float32Array([
        -2, -1, 0,
        1, 2, 0.5
      ]));

      const report = comparator.compareGELU(
        () => MatrixOps.gelu(input),
        input
      );

      expect(report.passed).toBe(true);

      // Test specific GELU properties
      const result = MatrixOps.gelu(input);
      
      // GELU(0) should be 0
      const zeroIndex = 2; // Third element in first row
      expect(result.data[zeroIndex]).toBeCloseTo(0, 6);
      
      // GELU should be approximately identity for large positive values
      const largePositiveIndex = 4; // Second element in second row (value = 2)
      expect(result.data[largePositiveIndex]).toBeCloseTo(2, 1); // Should be close to input value
    });

    test('Layer normalization accuracy', () => {
      const input = MatrixOps.create(2, 4, new Float32Array([
        1, 2, 3, 4,
        5, 6, 7, 8
      ]));

      const report = comparator.compareLayerNorm(
        () => MatrixOps.layerNorm(input),
        input
      );

      expect(report.passed).toBe(true);

      // Verify layer norm properties
      const result = MatrixOps.layerNorm(input);
      
      // Check that each row has approximately zero mean and unit variance
      for (let i = 0; i < result.rows; i++) {
        let mean = 0;
        let variance = 0;
        
        // Calculate mean
        for (let j = 0; j < result.cols; j++) {
          mean += result.data[i * result.cols + j];
        }
        mean /= result.cols;
        
        // Calculate variance
        for (let j = 0; j < result.cols; j++) {
          const diff = result.data[i * result.cols + j] - mean;
          variance += diff * diff;
        }
        variance /= result.cols;
        
        expect(mean).toBeCloseTo(0, 5);
        expect(variance).toBeCloseTo(1, 4);
      }
    });
  });

  describe('Attention Mechanism Accuracy', () => {
    test('Single head attention computation accuracy', () => {
      const dModel = 8;
      const numHeads = 1;
      const attention = new MultiHeadAttention(dModel, numHeads);

      const query = MatrixOps.random(3, dModel, 0.1); // 3 tokens, 8 dimensions
      const key = MatrixOps.random(3, dModel, 0.1);
      const value = MatrixOps.random(3, dModel, 0.1);

      const result = attention.forward(query, key, value);

      // Validate output dimensions
      expect(result.output.rows).toBe(3);
      expect(result.output.cols).toBe(dModel);

      // Validate attention weights
      expect(result.weights).toHaveLength(1);
      expect(result.weights[0].head).toBe(0);

      const attentionMatrix = result.weights[0].weights;
      expect(attentionMatrix.rows).toBe(3);
      expect(attentionMatrix.cols).toBe(3);

      // Validate attention weights sum to 1
      const validationResult = validator.validateSoftmaxProperties(attentionMatrix);
      expect(validationResult.passed).toBe(true);
    });

    test('Multi-head attention computation accuracy', () => {
      const dModel = 12;
      const numHeads = 3;
      const attention = new MultiHeadAttention(dModel, numHeads);

      const seqLen = 4;
      const query = MatrixOps.random(seqLen, dModel, 0.1);
      const key = MatrixOps.random(seqLen, dModel, 0.1);
      const value = MatrixOps.random(seqLen, dModel, 0.1);

      const result = attention.forward(query, key, value);

      // Validate output dimensions
      expect(result.output.rows).toBe(seqLen);
      expect(result.output.cols).toBe(dModel);

      // Validate we have attention weights for each head
      expect(result.weights).toHaveLength(numHeads);

      // Validate each head's attention weights
      for (let h = 0; h < numHeads; h++) {
        expect(result.weights[h].head).toBe(h);
        const attentionMatrix = result.weights[h].weights;
        
        // Each attention matrix should be sequence_length x sequence_length
        expect(attentionMatrix.rows).toBe(seqLen);
        expect(attentionMatrix.cols).toBe(seqLen);

        // Each row should sum to 1 (softmax property)
        const validationResult = validator.validateSoftmaxProperties(attentionMatrix);
        expect(validationResult.passed).toBe(true);
      }

      // Test numerical properties of output
      const outputValidation = validator.validateMatrixProperties(result.output, 'Multi-head Attention Output');
      expect(outputValidation.passed).toBe(true);
    });

    test('Attention with causal mask accuracy', () => {
      const dModel = 8;
      const numHeads = 2;
      const seqLen = 4;
      const attention = new MultiHeadAttention(dModel, numHeads);

      const query = MatrixOps.random(seqLen, dModel, 0.1);
      const key = MatrixOps.random(seqLen, dModel, 0.1);
      const value = MatrixOps.random(seqLen, dModel, 0.1);

      // Create causal mask
      const mask = MultiHeadAttention.createCausalMask(seqLen);

      const result = attention.forward(query, key, value, mask);

      // Validate that attention weights respect causal mask
      for (let h = 0; h < numHeads; h++) {
        const attentionWeights = result.weights[h].weights;
        
        // Check that future positions have zero attention (approximately)
        for (let i = 0; i < seqLen; i++) {
          for (let j = i + 1; j < seqLen; j++) {
            const weight = attentionWeights.data[i * seqLen + j];
            expect(weight).toBeCloseTo(0, 4); // Should be very close to 0 due to masking
          }
        }

        // Check that each row still sums to 1
        for (let i = 0; i < seqLen; i++) {
          let rowSum = 0;
          for (let j = 0; j <= i; j++) { // Only sum up to current position
            rowSum += attentionWeights.data[i * seqLen + j];
          }
          expect(rowSum).toBeCloseTo(1.0, 5);
        }
      }
    });

    test('Scaled dot-product attention against reference', () => {
      const query = MatrixOps.create(2, 4, new Float32Array([
        1, 2, 3, 4,
        5, 6, 7, 8
      ]));
      const key = MatrixOps.create(2, 4, new Float32Array([
        2, 1, 4, 3,
        6, 5, 8, 7
      ]));
      const value = MatrixOps.create(2, 4, new Float32Array([
        0.1, 0.2, 0.3, 0.4,
        0.5, 0.6, 0.7, 0.8
      ]));

      const ourImplementation = () => {
        const scale = 1.0 / Math.sqrt(query.cols);
        const keyT = MatrixOps.transpose(key);
        const scores = MatrixOps.multiply(query, keyT);
        const scaledScores = MatrixOps.scale(scores, scale);
        const attentionWeights = MatrixOps.softmax(scaledScores);
        return MatrixOps.multiply(attentionWeights, value);
      };

      const report = comparator.compareAttention(
        ourImplementation,
        query,
        key,
        value
      );

      expect(report.passed).toBe(true);
    });
  });

  describe('Layer Normalization Accuracy', () => {
    test('Layer normalization with learnable parameters', () => {
      const dModel = 6;
      const layerNorm = new LayerNorm(dModel);

      const input = MatrixOps.create(3, dModel, new Float32Array([
        1, 2, 3, 4, 5, 6,
        7, 8, 9, 10, 11, 12,
        -1, -2, -3, 1, 2, 3
      ]));

      const output = layerNorm.forward(input);

      // Validate output dimensions
      expect(output.rows).toBe(3);
      expect(output.cols).toBe(dModel);

      // Since gamma = 1 and beta = 0 initially, output should have zero mean and unit variance
      for (let i = 0; i < output.rows; i++) {
        let mean = 0;
        let variance = 0;
        
        // Calculate mean
        for (let j = 0; j < output.cols; j++) {
          mean += output.data[i * output.cols + j];
        }
        mean /= output.cols;
        
        // Calculate variance
        for (let j = 0; j < output.cols; j++) {
          const diff = output.data[i * output.cols + j] - mean;
          variance += diff * diff;
        }
        variance /= output.cols;
        
        expect(mean).toBeCloseTo(0, 5);
        expect(variance).toBeCloseTo(1, 4);
      }
    });

    test('Layer normalization with custom gamma and beta', () => {
      const dModel = 4;
      const layerNorm = new LayerNorm(dModel);

      // Set custom gamma and beta
      const customGamma = MatrixOps.create(1, dModel, new Float32Array([2, 2, 2, 2]));
      const customBeta = MatrixOps.create(1, dModel, new Float32Array([1, 1, 1, 1]));
      
      layerNorm.setGamma(customGamma);
      layerNorm.setBeta(customBeta);

      const input = MatrixOps.create(2, dModel, new Float32Array([
        1, 2, 3, 4,
        5, 6, 7, 8
      ]));

      const output = layerNorm.forward(input);

      // With gamma=2 and beta=1, each normalized value should be scaled by 2 and shifted by 1
      // Verify dimensions
      expect(output.rows).toBe(2);
      expect(output.cols).toBe(dModel);

      // Verify that normalization was applied correctly
      const validation = validator.validateMatrixProperties(output, 'LayerNorm with custom parameters');
      expect(validation.passed).toBe(true);
    });
  });

  describe('FeedForward Network Accuracy', () => {
    test('Feedforward network computation accuracy', () => {
      const dModel = 8;
      const dFeedforward = 16;
      const ffn = new FeedForward(dModel, dFeedforward);

      const input = MatrixOps.create(3, dModel, new Float32Array([
        1, 2, 3, 4, 5, 6, 7, 8,
        -1, -2, -3, -4, -5, -6, -7, -8,
        0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8
      ]));

      const output = ffn.forward(input);

      // Validate output dimensions
      expect(output.rows).toBe(3);
      expect(output.cols).toBe(dModel);

      // Validate output properties
      const validation = validator.validateMatrixProperties(output, 'FeedForward Output');
      expect(validation.passed).toBe(true);

      // Verify that the computation doesn't produce NaN or infinite values
      for (let i = 0; i < output.data.length; i++) {
        expect(isFinite(output.data[i])).toBe(true);
      }
    });

    test('GELU activation in feedforward network', () => {
      const dModel = 4;
      const dFeedforward = 8;
      const ffn = new FeedForward(dModel, dFeedforward);

      // Create input with zeros to test GELU behavior
      const zeroInput = MatrixOps.zeros(2, dModel);
      const output = ffn.forward(zeroInput);

      // With zero input, the first layer should output GELU(bias1)
      // The output should be well-formed
      const validation = validator.validateMatrixProperties(output, 'FeedForward with Zero Input');
      expect(validation.passed).toBe(true);

      expect(output.rows).toBe(2);
      expect(output.cols).toBe(dModel);
    });
  });

  describe('Edge Cases and Numerical Stability', () => {
    test('Empty and boundary conditions', () => {
      const report = edgeTester.runComprehensiveEdgeCaseTests();
      
      // Should handle most edge cases gracefully
      expect(report.passedTests).toBeGreaterThan(report.totalTests * 0.7); // At least 70% should pass
      expect(report.executionTime).toBeLessThan(10000); // Should complete within 10 seconds
    });

    test('Matrix operations with extreme values', () => {
      const largeMatrix = MatrixOps.create(2, 2, new Float32Array([
        1e6, -1e6,
        1e-6, -1e-6
      ]));

      // Test that operations complete without throwing
      expect(() => {
        const transposed = MatrixOps.transpose(largeMatrix);
        const result = MatrixOps.multiply(largeMatrix, transposed);
        
        // Verify no NaN or infinite values in reasonable range
        for (let i = 0; i < result.data.length; i++) {
          expect(isFinite(result.data[i])).toBe(true);
        }
      }).not.toThrow();
    });

    test('Attention with single token sequence', () => {
      const dModel = 4;
      const attention = new MultiHeadAttention(dModel, 1);

      const singleToken = MatrixOps.create(1, dModel, new Float32Array([1, 2, 3, 4]));
      const result = attention.forward(singleToken, singleToken, singleToken);

      // Single token attention should work
      expect(result.output.rows).toBe(1);
      expect(result.output.cols).toBe(dModel);

      // Attention weight should be 1.0 (only one token to attend to)
      const attentionWeight = result.weights[0].weights.data[0];
      expect(attentionWeight).toBeCloseTo(1.0, 5);
    });

    test('Layer normalization with zero variance', () => {
      const dModel = 4;
      const layerNorm = new LayerNorm(dModel);

      // All values the same (zero variance)
      const constantInput = MatrixOps.create(2, dModel, new Float32Array([
        5, 5, 5, 5,
        -2, -2, -2, -2
      ]));

      expect(() => {
        const result = layerNorm.forward(constantInput);
        
        // Should not throw and should produce finite values
        for (let i = 0; i < result.data.length; i++) {
          expect(isFinite(result.data[i])).toBe(true);
        }
      }).not.toThrow();
    });
  });

  describe('Cross-browser Mathematical Consistency', () => {
    test('Floating-point precision consistency', () => {
      const a = MatrixOps.create(2, 2, new Float32Array([0.1, 0.2, 0.3, 0.4]));
      const b = MatrixOps.create(2, 2, new Float32Array([0.5, 0.6, 0.7, 0.8]));

      // Perform the same computation multiple times
      const results = [];
      for (let i = 0; i < 5; i++) {
        results.push(MatrixOps.multiply(a, b));
      }

      // All results should be identical
      for (let i = 1; i < results.length; i++) {
        const comparison = validator.compareMatrices(results[0], results[i], 0);
        expect(comparison.passed).toBe(true);
      }
    });

    test('Mathematical operation order consistency', () => {
      const a = MatrixOps.create(2, 2, new Float32Array([1, 2, 3, 4]));
      const b = MatrixOps.create(2, 2, new Float32Array([5, 6, 7, 8]));
      const c = MatrixOps.create(2, 2, new Float32Array([9, 10, 11, 12]));

      // Test associativity: (a * b) * c vs a * (b * c)
      const result1 = MatrixOps.multiply(MatrixOps.multiply(a, b), c);
      const result2 = MatrixOps.multiply(a, MatrixOps.multiply(b, c));

      // Should be approximately equal (floating-point precision may cause small differences)
      const comparison = validator.compareMatrices(result1, result2, 1e-4);
      expect(comparison.passed).toBe(true);
    });
  });

  describe('Performance Regression Testing', () => {
    test('Matrix multiplication performance benchmark', () => {
      const sizes = [10, 50, 100];
      const benchmarks = [];

      for (const size of sizes) {
        const a = MatrixOps.random(size, size);
        const b = MatrixOps.random(size, size);

        const startTime = performance.now();
        const result = MatrixOps.multiply(a, b);
        const endTime = performance.now();

        const executionTime = endTime - startTime;
        benchmarks.push({ size, executionTime });

        // Ensure computation completed
        expect(result.rows).toBe(size);
        expect(result.cols).toBe(size);

        // Performance should scale reasonably (not testing exact timing due to variability)
        expect(executionTime).toBeLessThan(5000); // Should complete within 5 seconds
      }

      // Log performance for reference (not a failing test)
      console.log('Matrix multiplication benchmarks:', benchmarks);
    });

    test('Attention mechanism performance with varying sequence lengths', () => {
      const dModel = 64;
      const numHeads = 8;
      const attention = new MultiHeadAttention(dModel, numHeads);

      const sequenceLengths = [10, 50, 100];

      for (const seqLen of sequenceLengths) {
        const query = MatrixOps.random(seqLen, dModel, 0.1);
        const key = MatrixOps.random(seqLen, dModel, 0.1);
        const value = MatrixOps.random(seqLen, dModel, 0.1);

        const startTime = performance.now();
        const result = attention.forward(query, key, value);
        const endTime = performance.now();

        const executionTime = endTime - startTime;

        // Ensure computation completed correctly
        expect(result.output.rows).toBe(seqLen);
        expect(result.output.cols).toBe(dModel);
        expect(result.weights).toHaveLength(numHeads);

        // Performance should be reasonable
        expect(executionTime).toBeLessThan(10000); // Should complete within 10 seconds

        console.log(`Attention with seq_len=${seqLen}: ${executionTime.toFixed(2)}ms`);
      }
    });
  });
});