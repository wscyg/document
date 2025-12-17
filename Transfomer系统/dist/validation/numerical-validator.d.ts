import { Matrix } from '../types/index';
/**
 * Numerical validation configuration
 */
export interface ValidationConfig {
    /** Absolute tolerance for floating-point comparisons */
    absoluteTolerance: number;
    /** Relative tolerance for floating-point comparisons */
    relativeTolerance: number;
    /** Maximum allowed condition number for well-conditioned matrices */
    maxConditionNumber: number;
    /** Enable detailed validation reports */
    verbose: boolean;
}
/**
 * Validation result for a single test
 */
export interface ValidationResult {
    passed: boolean;
    actualValue: number | Matrix;
    expectedValue: number | Matrix;
    tolerance: number;
    error?: string;
    details?: string;
}
/**
 * Comprehensive validation report
 */
export interface ValidationReport {
    testName: string;
    passed: boolean;
    totalTests: number;
    passedTests: number;
    results: ValidationResult[];
    executionTime: number;
    memoryUsage?: number;
}
/**
 * Numerical accuracy validator for transformer mathematical operations
 */
export declare class NumericalValidator {
    private config;
    constructor(config?: Partial<ValidationConfig>);
    /**
     * Compare two floating-point numbers with tolerance
     */
    compareNumbers(actual: number, expected: number, tolerance?: number): ValidationResult;
    /**
     * Compare two matrices element-wise with tolerance
     */
    compareMatrices(actual: Matrix, expected: Matrix, tolerance?: number): ValidationResult;
    /**
     * Validate matrix properties (finite values, no NaN, proper dimensions)
     */
    validateMatrixProperties(matrix: Matrix, testName?: string): ValidationResult;
    /**
     * Validate numerical stability of a computation
     */
    validateNumericalStability(computation: () => Matrix, perturbation?: number): ValidationResult;
    /**
     * Compute matrix condition number for stability analysis
     */
    computeConditionNumber(matrix: Matrix): number;
    /**
     * Validate that a matrix is well-conditioned
     */
    validateConditionNumber(matrix: Matrix, testName?: string): ValidationResult;
    /**
     * Test orthogonality of a matrix (for rotation matrices, etc.)
     */
    validateOrthogonality(matrix: Matrix, tolerance?: number): ValidationResult;
    /**
     * Validate softmax properties (sum to 1, all positive)
     */
    validateSoftmaxProperties(softmaxOutput: Matrix): ValidationResult;
    /**
     * Run a comprehensive validation test suite
     */
    runValidationSuite(testName: string, tests: Array<() => ValidationResult>): ValidationReport;
    /**
     * Get approximate memory usage of validation results
     */
    private getApproximateMemoryUsage;
    /**
     * Update configuration
     */
    updateConfig(newConfig: Partial<ValidationConfig>): void;
    /**
     * Get current configuration
     */
    getConfig(): ValidationConfig;
}
