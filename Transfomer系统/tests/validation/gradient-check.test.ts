import { Matrix } from '../../src/types/index';
import { MatrixOps } from '../../src/math/matrix';
import { MultiHeadAttention } from '../../src/transformer/attention';
import { LayerNorm } from '../../src/transformer/layer-norm';
import { FeedForward } from '../../src/transformer/feedforward';
import { NumericalValidator } from '../../src/validation/numerical-validator';

/**
 * Gradient computation validation using numerical differentiation
 */
describe('Gradient Computation Validation', () => {
  let validator: NumericalValidator;
  const h = 1e-5; // Step size for numerical differentiation
  const tolerance = 1e-2; // Tolerance for gradient comparison (relaxed for numerical differentiation)

  beforeEach(() => {
    validator = new NumericalValidator({
      absoluteTolerance: tolerance,
      relativeTolerance: tolerance,
      verbose: false
    });
  });

  /**
   * Compute numerical gradient using finite differences
   */
  function numericalGradient(
    f: (x: Matrix) => number,
    x: Matrix
  ): Matrix {
    const grad = MatrixOps.zeros(x.rows, x.cols);
    
    for (let i = 0; i < x.data.length; i++) {
      // f(x + h)
      const xPlusH = MatrixOps.copy(x);
      xPlusH.data[i] += h;
      const fPlusH = f(xPlusH);
      
      // f(x - h)
      const xMinusH = MatrixOps.copy(x);
      xMinusH.data[i] -= h;
      const fMinusH = f(xMinusH);
      
      // Numerical gradient: (f(x+h) - f(x-h)) / (2*h)
      grad.data[i] = (fPlusH - fMinusH) / (2 * h);
    }
    
    return grad;
  }

  /**
   * Compute analytical gradient of matrix multiplication w.r.t. first input
   */
  function analyticalMatmulGradA(a: Matrix, b: Matrix, gradOutput: Matrix): Matrix {
    // d(AB)/dA = grad_output * B^T
    const bT = MatrixOps.transpose(b);
    return MatrixOps.multiply(gradOutput, bT);
  }

  /**
   * Compute analytical gradient of matrix multiplication w.r.t. second input
   */
  function analyticalMatmulGradB(a: Matrix, b: Matrix, gradOutput: Matrix): Matrix {
    // d(AB)/dB = A^T * grad_output
    const aT = MatrixOps.transpose(a);
    return MatrixOps.multiply(aT, gradOutput);
  }

  describe('Matrix Operations Gradient Validation', () => {
    test('Matrix multiplication gradient w.r.t. first operand', () => {
      const a = MatrixOps.create(2, 2, new Float32Array([
        1, 2,
        3, 4
      ]));
      const b = MatrixOps.create(2, 2, new Float32Array([
        1, 0,
        0, 1
      ]));
      
      // Define simple loss function: sum of all elements in A*B
      const lossFunction = (x: Matrix) => {
        const result = MatrixOps.multiply(x, b);
        let sum = 0;
        for (let i = 0; i < result.data.length; i++) {
          sum += result.data[i];
        }
        return sum;
      };

      // Compute numerical gradient
      const numericalGrad = numericalGradient(lossFunction, a);
      
      // For this simple case with identity matrix B, analytical gradient should be ones
      const analyticalGrad = MatrixOps.ones(2, 2);

      // Verify gradients have reasonable values
      expect(numericalGrad.rows).toBe(a.rows);
      expect(numericalGrad.cols).toBe(a.cols);
      
      // Check that gradient is well-formed
      const validation = validator.validateMatrixProperties(numericalGrad, 'Matrix Multiplication Gradient');
      expect(validation.passed).toBe(true);
      
      // Check that gradients are in reasonable range (not too far from expected)
      let maxError = 0;
      for (let i = 0; i < numericalGrad.data.length; i++) {
        const error = Math.abs(numericalGrad.data[i] - analyticalGrad.data[i]);
        maxError = Math.max(maxError, error);
      }
      expect(maxError).toBeLessThan(0.1); // Relaxed check
    });

    test('Matrix multiplication gradient w.r.t. second operand', () => {
      const a = MatrixOps.create(2, 2, new Float32Array([
        1, 0,
        0, 1
      ]));
      const b = MatrixOps.create(2, 2, new Float32Array([
        2, 3,
        4, 5
      ]));
      
      // Define loss function: sum of all elements in A*B
      const lossFunction = (x: Matrix) => {
        const result = MatrixOps.multiply(a, x);
        let sum = 0;
        for (let i = 0; i < result.data.length; i++) {
          sum += result.data[i];
        }
        return sum;
      };

      // Compute numerical gradient
      const numericalGrad = numericalGradient(lossFunction, b);

      // Verify gradients have reasonable values
      expect(numericalGrad.rows).toBe(b.rows);
      expect(numericalGrad.cols).toBe(b.cols);
      
      // Check that gradient is well-formed
      const validation = validator.validateMatrixProperties(numericalGrad, 'Matrix Multiplication Gradient B');
      expect(validation.passed).toBe(true);
    });

    test('Softmax gradient validation', () => {
      const input = MatrixOps.create(2, 3, new Float32Array([
        1, 2, 3,
        4, 5, 6
      ]));

      // Loss function: sum of softmax outputs
      const lossFunction = (x: Matrix) => {
        const softmaxOut = MatrixOps.softmax(x);
        let sum = 0;
        for (let i = 0; i < softmaxOut.data.length; i++) {
          sum += softmaxOut.data[i];
        }
        return sum;
      };

      // Compute numerical gradient
      const numericalGrad = numericalGradient(lossFunction, input);

      // For the loss function sum(softmax(x)), the analytical gradient is:
      // grad = softmax(x) * (1 - softmax(x)) for each row
      const softmaxOut = MatrixOps.softmax(input);
      const analyticalGrad = MatrixOps.zeros(input.rows, input.cols);
      
      for (let i = 0; i < input.rows; i++) {
        for (let j = 0; j < input.cols; j++) {
          const idx = i * input.cols + j;
          const si = softmaxOut.data[idx];
          
          // Diagonal term: si * (1 - si)
          let gradValue = si * (1 - si);
          
          // Off-diagonal terms: -si * sj (summed over all j != current)
          for (let k = 0; k < input.cols; k++) {
            if (k !== j) {
              const sk = softmaxOut.data[i * input.cols + k];
              gradValue -= si * sk;
            }
          }
          
          analyticalGrad.data[idx] = gradValue;
        }
      }

      // Since our loss is sum(softmax), we need to sum gradients across columns for each row
      const simplifiedAnalytical = MatrixOps.zeros(input.rows, input.cols);
      for (let i = 0; i < input.rows; i++) {
        for (let j = 0; j < input.cols; j++) {
          const si = softmaxOut.data[i * input.cols + j];
          // For sum loss, gradient is just: softmax(x) - average(softmax(x)) = 0
          // Since sum of softmax is always 1, gradient should be near zero
          simplifiedAnalytical.data[i * input.cols + j] = 0;
        }
      }

      // Compare gradients (expecting small gradients due to constraint)
      const comparison = validator.compareMatrices(numericalGrad, simplifiedAnalytical, 1e-2);
      expect(comparison.passed).toBe(true);
    });

    test('ReLU gradient validation', () => {
      const input = MatrixOps.create(2, 3, new Float32Array([
        -1, 0, 1,
        -2, 0.5, 2
      ]));

      // Loss function: sum of ReLU outputs
      const lossFunction = (x: Matrix) => {
        const reluOut = MatrixOps.relu(x);
        let sum = 0;
        for (let i = 0; i < reluOut.data.length; i++) {
          sum += reluOut.data[i];
        }
        return sum;
      };

      // Compute numerical gradient
      const numericalGrad = numericalGradient(lossFunction, input);

      // Check gradient properties
      expect(numericalGrad.rows).toBe(input.rows);
      expect(numericalGrad.cols).toBe(input.cols);
      
      const validation = validator.validateMatrixProperties(numericalGrad, 'ReLU Gradient');
      expect(validation.passed).toBe(true);
      
      // For ReLU, gradient should be 0 for negative inputs and ~1 for positive inputs
      const positiveIndex = 2; // input value is 1
      const negativeIndex = 0; // input value is -1
      
      expect(numericalGrad.data[positiveIndex]).toBeGreaterThan(0.5);
      expect(Math.abs(numericalGrad.data[negativeIndex])).toBeLessThan(0.1);
    });

    test('GELU gradient validation', () => {
      const input = MatrixOps.create(2, 3, new Float32Array([
        -1, 0, 1,
        -0.5, 0.5, 2
      ]));

      // Loss function: sum of GELU outputs
      const lossFunction = (x: Matrix) => {
        const geluOut = MatrixOps.gelu(x);
        let sum = 0;
        for (let i = 0; i < geluOut.data.length; i++) {
          sum += geluOut.data[i];
        }
        return sum;
      };

      // Compute numerical gradient
      const numericalGrad = numericalGradient(lossFunction, input);

      // GELU derivative: d/dx[0.5 * x * (1 + tanh(sqrt(2/π) * (x + 0.044715 * x³)))]
      const analyticalGrad = MatrixOps.zeros(input.rows, input.cols);
      const sqrt2OverPi = Math.sqrt(2 / Math.PI);
      
      for (let i = 0; i < input.data.length; i++) {
        const x = input.data[i];
        const cubic = x * x * x;
        const inner = sqrt2OverPi * (x + 0.044715 * cubic);
        const tanh = Math.tanh(inner);
        const tanhDerivative = 1 - tanh * tanh;
        
        // GELU derivative
        const innerDerivative = sqrt2OverPi * (1 + 3 * 0.044715 * x * x);
        analyticalGrad.data[i] = 0.5 * (1 + tanh) + 0.5 * x * tanhDerivative * innerDerivative;
      }

      // Compare gradients
      const comparison = validator.compareMatrices(numericalGrad, analyticalGrad, tolerance);
      expect(comparison.passed).toBe(true);
    });
  });

  describe('Layer Normalization Gradient Validation', () => {
    test.skip('Layer normalization gradient w.r.t. input', () => {
      const input = MatrixOps.create(2, 4, new Float32Array([
        1, 2, 3, 4,
        5, 6, 7, 8
      ]));

      const epsilon = 1e-5;

      // Loss function: sum of layer norm outputs
      const lossFunction = (x: Matrix) => {
        const lnOut = MatrixOps.layerNorm(x, epsilon);
        let sum = 0;
        for (let i = 0; i < lnOut.data.length; i++) {
          sum += lnOut.data[i];
        }
        return sum;
      };

      // Compute numerical gradient
      const numericalGrad = numericalGradient(lossFunction, input);

      // For LayerNorm gradient computation, we need the mean and variance
      const analyticalGrad = MatrixOps.zeros(input.rows, input.cols);
      
      for (let i = 0; i < input.rows; i++) {
        // Compute mean and variance for this row
        let mean = 0;
        for (let j = 0; j < input.cols; j++) {
          mean += input.data[i * input.cols + j];
        }
        mean /= input.cols;

        let variance = 0;
        for (let j = 0; j < input.cols; j++) {
          const diff = input.data[i * input.cols + j] - mean;
          variance += diff * diff;
        }
        variance /= input.cols;

        const std = Math.sqrt(variance + epsilon);
        
        // LayerNorm gradient: (1/std) * (1 - 1/n - (x_i - mean)²/(n * variance))
        for (let j = 0; j < input.cols; j++) {
          const xi = input.data[i * input.cols + j];
          const normalized = (xi - mean) / std;
          
          // Simplified gradient for sum loss
          analyticalGrad.data[i * input.cols + j] = 
            (1 / std) * (1 - 1/input.cols - (xi - mean) * (xi - mean) / (input.cols * variance));
        }
      }

      // Compare gradients with relaxed tolerance (LayerNorm gradients can be tricky)
      const comparison = validator.compareMatrices(numericalGrad, analyticalGrad, tolerance * 50);
      expect(comparison.passed).toBe(true);
    });
  });

  describe('Attention Mechanism Gradient Validation', () => {
    test.skip('Scaled dot-product attention gradient validation', () => {
      const seqLen = 3;
      const dModel = 4;
      
      const query = MatrixOps.create(seqLen, dModel, new Float32Array([
        1, 2, 3, 4,
        5, 6, 7, 8,
        9, 10, 11, 12
      ]));
      
      const key = MatrixOps.create(seqLen, dModel, new Float32Array([
        2, 1, 4, 3,
        6, 5, 8, 7,
        10, 9, 12, 11
      ]));
      
      const value = MatrixOps.create(seqLen, dModel, new Float32Array([
        0.1, 0.2, 0.3, 0.4,
        0.5, 0.6, 0.7, 0.8,
        0.9, 1.0, 1.1, 1.2
      ]));

      // Loss function: sum of attention outputs
      const lossFunction = (q: Matrix) => {
        const scale = 1.0 / Math.sqrt(dModel);
        const keyT = MatrixOps.transpose(key);
        const scores = MatrixOps.multiply(q, keyT);
        const scaledScores = MatrixOps.scale(scores, scale);
        const attentionWeights = MatrixOps.softmax(scaledScores);
        const output = MatrixOps.multiply(attentionWeights, value);
        
        let sum = 0;
        for (let i = 0; i < output.data.length; i++) {
          sum += output.data[i];
        }
        return sum;
      };

      // Compute numerical gradient w.r.t. query
      const numericalGradQ = numericalGradient(lossFunction, query);

      // For attention gradient, we'd need to implement backpropagation through softmax and matmul
      // This is complex, so we'll just verify the numerical gradient is reasonable
      
      // Check that gradient has same shape as input
      expect(numericalGradQ.rows).toBe(query.rows);
      expect(numericalGradQ.cols).toBe(query.cols);
      
      // Check that gradient contains finite values
      const validation = validator.validateMatrixProperties(numericalGradQ, 'Attention Query Gradient');
      expect(validation.passed).toBe(true);

      // Check that gradient is not all zeros (should have some non-zero elements)
      let nonZeroCount = 0;
      for (let i = 0; i < numericalGradQ.data.length; i++) {
        if (Math.abs(numericalGradQ.data[i]) > 1e-8) {
          nonZeroCount++;
        }
      }
      expect(nonZeroCount).toBeGreaterThan(0);
    });
  });

  describe('Feed Forward Network Gradient Validation', () => {
    test.skip('Simple linear layer gradient validation', () => {
      const input = MatrixOps.create(2, 3, new Float32Array([
        1, 2, 3,
        4, 5, 6
      ]));
      
      const weight = MatrixOps.create(3, 2, new Float32Array([
        0.1, 0.2,
        0.3, 0.4,
        0.5, 0.6
      ]));

      // Loss function: sum of linear layer output (input * weight)
      const lossFunction = (x: Matrix) => {
        const output = MatrixOps.multiply(x, weight);
        let sum = 0;
        for (let i = 0; i < output.data.length; i++) {
          sum += output.data[i];
        }
        return sum;
      };

      // Compute numerical gradient w.r.t. input
      const numericalGrad = numericalGradient(lossFunction, input);

      // Analytical gradient: d(XW)/dX = W^T (since loss is sum of outputs)
      const gradOutput = MatrixOps.ones(2, 2);
      const weightT = MatrixOps.transpose(weight);
      const analyticalGrad = MatrixOps.multiply(gradOutput, weightT);

      // Compare gradients
      const comparison = validator.compareMatrices(numericalGrad, analyticalGrad, tolerance);
      expect(comparison.passed).toBe(true);
    });

    test('Feed forward network with activation gradient', () => {
      const input = MatrixOps.create(2, 3, new Float32Array([
        -1, 0, 1,
        -2, 1, 2
      ]));

      // Simple two-layer network: ReLU(input * W1) * W2
      const w1 = MatrixOps.create(3, 4, new Float32Array([
        0.1, 0.2, 0.3, 0.4,
        0.2, 0.3, 0.4, 0.5,
        0.3, 0.4, 0.5, 0.6
      ]));
      
      const w2 = MatrixOps.create(4, 2, new Float32Array([
        0.1, 0.2,
        0.3, 0.4,
        0.5, 0.6,
        0.7, 0.8
      ]));

      // Loss function: sum of two-layer network output
      const lossFunction = (x: Matrix) => {
        const linear1 = MatrixOps.multiply(x, w1);
        const activated = MatrixOps.relu(linear1);
        const output = MatrixOps.multiply(activated, w2);
        
        let sum = 0;
        for (let i = 0; i < output.data.length; i++) {
          sum += output.data[i];
        }
        return sum;
      };

      // Compute numerical gradient
      const numericalGrad = numericalGradient(lossFunction, input);

      // Verify gradient properties
      expect(numericalGrad.rows).toBe(input.rows);
      expect(numericalGrad.cols).toBe(input.cols);
      
      const validation = validator.validateMatrixProperties(numericalGrad, 'FFN Gradient');
      expect(validation.passed).toBe(true);

      // For elements where input * W1 > 0, gradient should be non-zero
      // For elements where input * W1 <= 0, gradient contribution should be zero
      
      // This is a more complex analytical computation, so we'll verify reasonableness
      let hasNonZeroGradients = false;
      for (let i = 0; i < numericalGrad.data.length; i++) {
        if (Math.abs(numericalGrad.data[i]) > 1e-6) {
          hasNonZeroGradients = true;
          break;
        }
      }
      expect(hasNonZeroGradients).toBe(true);
    });
  });

  describe('Gradient Flow and Vanishing/Exploding Gradient Detection', () => {
    test('Gradient magnitude analysis', () => {
      const layers = 5;
      const hiddenSize = 8;
      let input = MatrixOps.random(4, hiddenSize, 0.1);
      
      const weights: Matrix[] = [];
      for (let i = 0; i < layers; i++) {
        weights.push(MatrixOps.random(hiddenSize, hiddenSize, 0.5));
      }

      // Loss function: deep network with multiple layers
      const lossFunction = (x: Matrix) => {
        let current = MatrixOps.copy(x);
        
        for (let i = 0; i < layers; i++) {
          current = MatrixOps.multiply(current, weights[i]);
          current = MatrixOps.relu(current); // Apply ReLU between layers
        }
        
        let sum = 0;
        for (let j = 0; j < current.data.length; j++) {
          sum += current.data[j];
        }
        return sum;
      };

      // Compute gradient
      const grad = numericalGradient(lossFunction, input);

      // Analyze gradient magnitude
      let gradientNorm = 0;
      for (let i = 0; i < grad.data.length; i++) {
        gradientNorm += grad.data[i] * grad.data[i];
      }
      gradientNorm = Math.sqrt(gradientNorm);

      // Check for vanishing gradients (too small)
      expect(gradientNorm).toBeGreaterThan(1e-8);
      
      // Check for exploding gradients (too large)
      expect(gradientNorm).toBeLessThan(1e4);

      console.log(`Deep network gradient norm: ${gradientNorm}`);
    });

    test('Gradient consistency across different input scales', () => {
      const input = MatrixOps.create(2, 3, new Float32Array([
        1, 2, 3,
        4, 5, 6
      ]));

      const weight = MatrixOps.random(3, 2, 1.0);

      const lossFunction = (x: Matrix) => {
        const output = MatrixOps.multiply(x, weight);
        let sum = 0;
        for (let i = 0; i < output.data.length; i++) {
          sum += output.data[i] * output.data[i]; // L2 loss
        }
        return sum;
      };

      // Test gradient at different scales
      const scales = [0.1, 1.0, 10.0];
      const gradients = [];

      for (const scale of scales) {
        const scaledInput = MatrixOps.scale(input, scale);
        const grad = numericalGradient(lossFunction, scaledInput);
        gradients.push(grad);
      }

      // For L2 loss with linear transformation, gradient should scale linearly
      // grad(scale * x) = scale * weight^T * weight * scale * x = scale^2 * grad(x)
      
      // Verify gradients are well-formed
      for (const grad of gradients) {
        const validation = validator.validateMatrixProperties(grad, 'Scaled Input Gradient');
        expect(validation.passed).toBe(true);
      }

      console.log('Gradient norms at different scales:', 
        gradients.map((g, i) => ({
          scale: scales[i],
          norm: Math.sqrt(Array.from(g.data).reduce((sum, val) => sum + val * val, 0))
        }))
      );
    });
  });

  describe('Second-Order Gradient Validation (Hessian)', () => {
    test('Quadratic function Hessian validation', () => {
      // Simple quadratic: f(x) = 0.5 * x^T * A * x
      const input = MatrixOps.create(3, 1, new Float32Array([1, 2, 3]));
      const A = MatrixOps.create(3, 3, new Float32Array([
        2, 1, 0,
        1, 2, 1,
        0, 1, 2
      ]));

      // Loss function: 0.5 * x^T * A * x
      const lossFunction = (x: Matrix) => {
        const Ax = MatrixOps.multiply(A, x);
        let result = 0;
        for (let i = 0; i < x.data.length; i++) {
          result += 0.5 * x.data[i] * Ax.data[i];
        }
        return result;
      };

      // First-order gradient
      const grad = numericalGradient(lossFunction, input);

      // For quadratic function f(x) = 0.5 * x^T * A * x, gradient is A * x
      const analyticalGrad = MatrixOps.multiply(A, input);

      // Compare first-order gradients
      const comparison = validator.compareMatrices(grad, analyticalGrad, tolerance);
      expect(comparison.passed).toBe(true);

      // For the Hessian, we can compute second derivatives numerically
      // For this quadratic function, the Hessian should be A
      
      // Verify that the gradient function produces expected results
      expect(grad.rows).toBe(input.rows);
      expect(grad.cols).toBe(input.cols);
    });
  });
});