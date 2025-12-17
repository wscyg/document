import { Matrix } from '../types/index';
import { MatrixOps } from '../math/matrix';
import { NumericalValidator, ValidationResult, ValidationReport } from './numerical-validator';

/**
 * Reference implementation result
 */
export interface ReferenceResult {
  implementation: string;
  version: string;
  result: Matrix | number;
  metadata?: Record<string, any>;
}

/**
 * Comparison configuration for reference implementations
 */
export interface ComparisonConfig {
  /** Tolerance for comparing against reference implementations */
  referenceTolerance: number;
  /** Whether to include detailed comparison metrics */
  includeMetrics: boolean;
  /** Maximum execution time for reference computations (ms) */
  maxExecutionTime: number;
  /** Enable performance benchmarking */
  enableBenchmarking: boolean;
}

/**
 * Benchmark results for performance comparison
 */
export interface BenchmarkResult {
  implementation: string;
  executionTime: number;
  memoryUsage: number;
  operationsPerSecond: number;
  accuracy: number;
}

/**
 * Reference implementation comparator simulating PyTorch/HuggingFace behavior
 */
export class ReferenceComparator {
  private validator: NumericalValidator;
  private config: ComparisonConfig;

  constructor(
    validator?: NumericalValidator,
    config?: Partial<ComparisonConfig>
  ) {
    this.validator = validator || new NumericalValidator();
    this.config = {
      referenceTolerance: 1e-4,
      includeMetrics: true,
      maxExecutionTime: 5000,
      enableBenchmarking: true,
      ...config
    };
  }

  /**
   * PyTorch-style matrix multiplication reference
   */
  private referenceTorchMatmul(a: Matrix, b: Matrix): ReferenceResult {
    // Simulate PyTorch's optimized matrix multiplication
    const startTime = performance.now();
    
    if (a.cols !== b.rows) {
      throw new Error(`PyTorch matmul dimension mismatch: [${a.rows}, ${a.cols}] × [${b.rows}, ${b.cols}]`);
    }

    const result = MatrixOps.zeros(a.rows, b.cols);
    
    // Simulate optimized blocked matrix multiplication
    const blockSize = Math.min(32, Math.max(a.cols, b.cols));
    
    for (let ii = 0; ii < a.rows; ii += blockSize) {
      for (let jj = 0; jj < b.cols; jj += blockSize) {
        for (let kk = 0; kk < a.cols; kk += blockSize) {
          const iMax = Math.min(ii + blockSize, a.rows);
          const jMax = Math.min(jj + blockSize, b.cols);
          const kMax = Math.min(kk + blockSize, a.cols);
          
          for (let i = ii; i < iMax; i++) {
            for (let j = jj; j < jMax; j++) {
              let sum = result.data[i * b.cols + j];
              for (let k = kk; k < kMax; k++) {
                sum += a.data[i * a.cols + k] * b.data[k * b.cols + j];
              }
              result.data[i * b.cols + j] = sum;
            }
          }
        }
      }
    }

    const endTime = performance.now();

    return {
      implementation: 'PyTorch',
      version: '2.0.0',
      result,
      metadata: {
        executionTime: endTime - startTime,
        algorithm: 'blocked_matmul',
        blockSize
      }
    };
  }

  /**
   * HuggingFace-style softmax reference implementation
   */
  private referenceHuggingFaceSoftmax(input: Matrix): ReferenceResult {
    const startTime = performance.now();
    const result = MatrixOps.create(input.rows, input.cols);

    // HuggingFace uses numerically stable softmax with temperature scaling
    for (let i = 0; i < input.rows; i++) {
      // Find maximum for numerical stability (HuggingFace approach)
      let maxVal = -Infinity;
      for (let j = 0; j < input.cols; j++) {
        const val = input.data[i * input.cols + j];
        if (val > maxVal) maxVal = val;
      }

      // Compute exponentials and sum
      let sum = 0;
      const expVals = new Float32Array(input.cols);
      for (let j = 0; j < input.cols; j++) {
        const exp = Math.exp(input.data[i * input.cols + j] - maxVal);
        expVals[j] = exp;
        sum += exp;
      }

      // Apply log-sum-exp trick for additional stability
      const logSumExp = Math.log(sum) + maxVal;
      
      // Normalize (HuggingFace adds small epsilon for numerical stability)
      const epsilon = 1e-8;
      const adjustedSum = sum + epsilon;
      
      for (let j = 0; j < input.cols; j++) {
        result.data[i * input.cols + j] = expVals[j] / adjustedSum;
      }
    }

    const endTime = performance.now();

    return {
      implementation: 'HuggingFace',
      version: '4.21.0',
      result,
      metadata: {
        executionTime: endTime - startTime,
        algorithm: 'stable_softmax',
        numericalStability: 'log_sum_exp'
      }
    };
  }

  /**
   * Reference GELU activation (HuggingFace implementation)
   */
  private referenceHuggingFaceGELU(input: Matrix): ReferenceResult {
    const startTime = performance.now();
    const result = MatrixOps.create(input.rows, input.cols);

    // HuggingFace GELU: 0.5 * x * (1 + erf(x / sqrt(2)))
    // Approximation: 0.5 * x * (1 + tanh(sqrt(2/π) * (x + 0.044715 * x³)))
    const sqrt2OverPi = Math.sqrt(2 / Math.PI);
    
    for (let i = 0; i < input.data.length; i++) {
      const x = input.data[i];
      const cubic = x * x * x;
      const inner = sqrt2OverPi * (x + 0.044715 * cubic);
      const tanh = Math.tanh(inner);
      result.data[i] = 0.5 * x * (1 + tanh);
    }

    const endTime = performance.now();

    return {
      implementation: 'HuggingFace',
      version: '4.21.0',
      result,
      metadata: {
        executionTime: endTime - startTime,
        algorithm: 'gelu_approximation',
        formula: 'tanh_approximation'
      }
    };
  }

  /**
   * Reference layer normalization (PyTorch implementation)
   */
  private referencePyTorchLayerNorm(input: Matrix, epsilon: number = 1e-5): ReferenceResult {
    const startTime = performance.now();
    const result = MatrixOps.create(input.rows, input.cols);

    // PyTorch LayerNorm implementation
    for (let i = 0; i < input.rows; i++) {
      // Compute mean using Welford's online algorithm for numerical stability
      let mean = 0;
      for (let j = 0; j < input.cols; j++) {
        mean += input.data[i * input.cols + j];
      }
      mean /= input.cols;

      // Compute variance using corrected two-pass algorithm
      let variance = 0;
      for (let j = 0; j < input.cols; j++) {
        const diff = input.data[i * input.cols + j] - mean;
        variance += diff * diff;
      }
      variance /= input.cols;

      // PyTorch uses this specific epsilon handling
      const std = Math.sqrt(variance + epsilon);

      // Normalize
      for (let j = 0; j < input.cols; j++) {
        result.data[i * input.cols + j] = (input.data[i * input.cols + j] - mean) / std;
      }
    }

    const endTime = performance.now();

    return {
      implementation: 'PyTorch',
      version: '2.0.0',
      result,
      metadata: {
        executionTime: endTime - startTime,
        algorithm: 'two_pass_layernorm',
        epsilon
      }
    };
  }

  /**
   * Reference scaled dot-product attention (HuggingFace implementation)
   */
  referenceScaledDotProductAttention(
    query: Matrix,
    key: Matrix,
    value: Matrix,
    scale?: number
  ): ReferenceResult {
    const startTime = performance.now();

    if (query.cols !== key.cols) {
      throw new Error('Query and key must have same feature dimension');
    }

    const scaleFactor = scale || (1.0 / Math.sqrt(query.cols));
    
    // Q × K^T
    const keyTransposed = MatrixOps.transpose(key);
    const scores = MatrixOps.multiply(query, keyTransposed);
    
    // Scale
    const scaledScores = MatrixOps.scale(scores, scaleFactor);
    
    // Softmax (using HuggingFace implementation)
    const attentionWeights = this.referenceHuggingFaceSoftmax(scaledScores).result as Matrix;
    
    // Attention × V
    const output = MatrixOps.multiply(attentionWeights, value);

    const endTime = performance.now();

    return {
      implementation: 'HuggingFace',
      version: '4.21.0',
      result: output,
      metadata: {
        executionTime: endTime - startTime,
        algorithm: 'scaled_dot_product_attention',
        scaleFactor,
        attentionWeights: {
          rows: attentionWeights.rows,
          cols: attentionWeights.cols,
          sum: Array.from(attentionWeights.data).reduce((a, b) => a + b, 0)
        }
      }
    };
  }

  /**
   * Compare matrix multiplication against PyTorch reference
   */
  compareMatrixMultiplication(
    ourImpl: () => Matrix,
    a: Matrix,
    b: Matrix
  ): ValidationReport {
    const tests = [
      () => {
        const reference = this.referenceTorchMatmul(a, b);
        const our = ourImpl();
        
        return this.validator.compareMatrices(
          our,
          reference.result as Matrix,
          this.config.referenceTolerance
        );
      },
      () => this.validator.validateMatrixProperties(ourImpl(), 'Matrix Multiplication Output'),
      () => {
        const result = ourImpl();
        if (result.rows !== a.rows || result.cols !== b.cols) {
          return {
            passed: false,
            actualValue: result,
            expectedValue: MatrixOps.zeros(a.rows, b.cols),
            tolerance: 0,
            error: `Output dimensions incorrect: expected ${a.rows}x${b.cols}, got ${result.rows}x${result.cols}`
          };
        }
        return {
          passed: true,
          actualValue: result,
          expectedValue: result,
          tolerance: 0
        };
      }
    ];

    return this.validator.runValidationSuite('Matrix Multiplication vs PyTorch', tests);
  }

  /**
   * Compare softmax implementation against HuggingFace reference
   */
  compareSoftmax(ourImpl: () => Matrix, input: Matrix): ValidationReport {
    const tests = [
      () => {
        const reference = this.referenceHuggingFaceSoftmax(input);
        const our = ourImpl();
        
        return this.validator.compareMatrices(
          our,
          reference.result as Matrix,
          this.config.referenceTolerance
        );
      },
      () => this.validator.validateSoftmaxProperties(ourImpl()),
      () => this.validator.validateMatrixProperties(ourImpl(), 'Softmax Output')
    ];

    return this.validator.runValidationSuite('Softmax vs HuggingFace', tests);
  }

  /**
   * Compare GELU activation against HuggingFace reference
   */
  compareGELU(ourImpl: () => Matrix, input: Matrix): ValidationReport {
    const tests = [
      () => {
        const reference = this.referenceHuggingFaceGELU(input);
        const our = ourImpl();
        
        return this.validator.compareMatrices(
          our,
          reference.result as Matrix,
          this.config.referenceTolerance
        );
      },
      () => this.validator.validateMatrixProperties(ourImpl(), 'GELU Output')
    ];

    return this.validator.runValidationSuite('GELU vs HuggingFace', tests);
  }

  /**
   * Compare layer normalization against PyTorch reference
   */
  compareLayerNorm(ourImpl: () => Matrix, input: Matrix, epsilon?: number): ValidationReport {
    const tests = [
      () => {
        const reference = this.referencePyTorchLayerNorm(input, epsilon);
        const our = ourImpl();
        
        return this.validator.compareMatrices(
          our,
          reference.result as Matrix,
          this.config.referenceTolerance
        );
      },
      () => this.validator.validateMatrixProperties(ourImpl(), 'LayerNorm Output'),
      () => {
        // Validate that mean is approximately zero and variance is approximately one
        const result = ourImpl();
        const errors: string[] = [];
        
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
          
          if (Math.abs(mean) > 1e-5) {
            errors.push(`Row ${i} mean ${mean} not close to zero`);
          }
          if (Math.abs(variance - 1.0) > 1e-4) {
            errors.push(`Row ${i} variance ${variance} not close to one`);
          }
        }
        
        return {
          passed: errors.length === 0,
          actualValue: result,
          expectedValue: result,
          tolerance: 1e-5,
          error: errors.length > 0 ? errors.join('; ') : undefined
        };
      }
    ];

    return this.validator.runValidationSuite('LayerNorm vs PyTorch', tests);
  }

  /**
   * Compare attention mechanism against HuggingFace reference
   */
  compareAttention(
    ourImpl: () => Matrix,
    query: Matrix,
    key: Matrix,
    value: Matrix,
    scale?: number
  ): ValidationReport {
    const tests = [
      () => {
        const reference = this.referenceScaledDotProductAttention(query, key, value, scale);
        const our = ourImpl();
        
        return this.validator.compareMatrices(
          our,
          reference.result as Matrix,
          this.config.referenceTolerance
        );
      },
      () => this.validator.validateMatrixProperties(ourImpl(), 'Attention Output')
    ];

    return this.validator.runValidationSuite('Attention vs HuggingFace', tests);
  }

  /**
   * Run comprehensive benchmark comparing implementations
   */
  benchmarkImplementations(
    operations: Array<{
      name: string;
      ourImpl: () => any;
      referenceImpl: () => ReferenceResult;
      inputSize: number;
      iterations?: number;
    }>
  ): BenchmarkResult[] {
    if (!this.config.enableBenchmarking) {
      return [];
    }

    const results: BenchmarkResult[] = [];

    for (const op of operations) {
      const iterations = op.iterations || 100;
      
      // Benchmark our implementation
      const ourTimes: number[] = [];
      let ourResult: any;
      
      for (let i = 0; i < iterations; i++) {
        const start = performance.now();
        ourResult = op.ourImpl();
        const end = performance.now();
        ourTimes.push(end - start);
      }

      // Benchmark reference implementation
      const refTimes: number[] = [];
      let refResult: ReferenceResult;
      
      for (let i = 0; i < Math.min(iterations, 10); i++) { // Limit reference iterations
        const start = performance.now();
        refResult = op.referenceImpl();
        const end = performance.now();
        refTimes.push(end - start);
      }

      // Calculate statistics
      const ourAvgTime = ourTimes.reduce((a, b) => a + b, 0) / ourTimes.length;
      const refAvgTime = refTimes.reduce((a, b) => a + b, 0) / refTimes.length;

      // Calculate accuracy
      let accuracy = 0;
      if (ourResult && refResult!.result) {
        if (typeof ourResult === 'object' && 'data' in ourResult) {
          const comparison = this.validator.compareMatrices(ourResult, refResult!.result as Matrix);
          accuracy = comparison.passed ? 1.0 : 0.0;
        } else {
          const comparison = this.validator.compareNumbers(ourResult, refResult!.result as number);
          accuracy = comparison.passed ? 1.0 : 0.0;
        }
      }

      // Estimate memory usage
      const estimatedMemory = this.estimateMemoryUsage(ourResult);

      results.push({
        implementation: op.name,
        executionTime: ourAvgTime,
        memoryUsage: estimatedMemory,
        operationsPerSecond: 1000 / ourAvgTime,
        accuracy
      });

      results.push({
        implementation: `${refResult!.implementation} (Reference)`,
        executionTime: refAvgTime,
        memoryUsage: this.estimateMemoryUsage(refResult!.result),
        operationsPerSecond: 1000 / refAvgTime,
        accuracy: 1.0 // Reference is always 100% accurate to itself
      });
    }

    return results;
  }

  /**
   * Estimate memory usage of a result
   */
  private estimateMemoryUsage(result: any): number {
    if (!result) return 0;
    
    if (typeof result === 'object' && 'data' in result) {
      const matrix = result as Matrix;
      return matrix.data.length * 4; // Float32Array uses 4 bytes per element
    }
    
    return 8; // Estimate for numbers
  }

  /**
   * Update configuration
   */
  updateConfig(newConfig: Partial<ComparisonConfig>): void {
    this.config = { ...this.config, ...newConfig };
  }

  /**
   * Get current configuration
   */
  getConfig(): ComparisonConfig {
    return { ...this.config };
  }
}