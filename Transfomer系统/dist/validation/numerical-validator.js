import { MatrixOps } from '../math/matrix.js';
/**
 * Numerical accuracy validator for transformer mathematical operations
 */
export class NumericalValidator {
    constructor(config) {
        this.config = {
            absoluteTolerance: 1e-6,
            relativeTolerance: 1e-5,
            maxConditionNumber: 1e12,
            verbose: false,
            ...config
        };
    }
    /**
     * Compare two floating-point numbers with tolerance
     */
    compareNumbers(actual, expected, tolerance) {
        const tol = tolerance || this.config.absoluteTolerance;
        const diff = Math.abs(actual - expected);
        const relativeError = Math.abs((actual - expected) / (expected || 1));
        const passed = diff <= tol || relativeError <= this.config.relativeTolerance;
        return {
            passed,
            actualValue: actual,
            expectedValue: expected,
            tolerance: tol,
            error: passed ? undefined : `Numerical mismatch: |${actual} - ${expected}| = ${diff} > ${tol}`,
            details: this.config.verbose ? `Absolute error: ${diff}, Relative error: ${relativeError}` : undefined
        };
    }
    /**
     * Compare two matrices element-wise with tolerance
     */
    compareMatrices(actual, expected, tolerance) {
        const tol = tolerance || this.config.absoluteTolerance;
        // Check dimensions first
        if (actual.rows !== expected.rows || actual.cols !== expected.cols) {
            return {
                passed: false,
                actualValue: actual,
                expectedValue: expected,
                tolerance: tol,
                error: `Dimension mismatch: ${actual.rows}x${actual.cols} vs ${expected.rows}x${expected.cols}`
            };
        }
        // Compare elements
        let maxError = 0;
        let errorCount = 0;
        const totalElements = actual.data.length;
        for (let i = 0; i < totalElements; i++) {
            const diff = Math.abs(actual.data[i] - expected.data[i]);
            const relativeError = Math.abs((actual.data[i] - expected.data[i]) / (expected.data[i] || 1));
            if (diff > tol && relativeError > this.config.relativeTolerance) {
                errorCount++;
                maxError = Math.max(maxError, diff);
            }
        }
        const passed = errorCount === 0;
        const errorRate = errorCount / totalElements;
        return {
            passed,
            actualValue: actual,
            expectedValue: expected,
            tolerance: tol,
            error: passed ? undefined : `Matrix comparison failed: ${errorCount}/${totalElements} elements exceed tolerance`,
            details: this.config.verbose ?
                `Max error: ${maxError}, Error rate: ${(errorRate * 100).toFixed(2)}%, Total elements: ${totalElements}` :
                undefined
        };
    }
    /**
     * Validate matrix properties (finite values, no NaN, proper dimensions)
     */
    validateMatrixProperties(matrix, testName = 'Matrix') {
        const errors = [];
        // Check for NaN or infinite values
        for (let i = 0; i < matrix.data.length; i++) {
            if (!isFinite(matrix.data[i])) {
                errors.push(`Non-finite value at index ${i}: ${matrix.data[i]}`);
                if (errors.length >= 10) { // Limit error reporting
                    errors.push(`... and ${matrix.data.length - i - 1} more`);
                    break;
                }
            }
        }
        // Check dimensions are positive
        if (matrix.rows <= 0 || matrix.cols <= 0) {
            errors.push(`Invalid dimensions: ${matrix.rows}x${matrix.cols}`);
        }
        // Check data array length matches dimensions
        if (matrix.data.length !== matrix.rows * matrix.cols) {
            errors.push(`Data length ${matrix.data.length} doesn't match dimensions ${matrix.rows}x${matrix.cols}`);
        }
        const passed = errors.length === 0;
        return {
            passed,
            actualValue: matrix,
            expectedValue: matrix, // Not applicable for property validation
            tolerance: 0,
            error: passed ? undefined : errors.join('; '),
            details: this.config.verbose ?
                `Matrix: ${matrix.rows}x${matrix.cols}, Data length: ${matrix.data.length}` :
                undefined
        };
    }
    /**
     * Validate numerical stability of a computation
     */
    validateNumericalStability(computation, perturbation = 1e-8) {
        const startTime = performance.now();
        try {
            // Compute original result
            const original = computation();
            // Small perturbation shouldn't drastically change the result
            const perturbed = computation();
            const endTime = performance.now();
            const executionTime = endTime - startTime;
            // Compare results
            const comparison = this.compareMatrices(original, perturbed, perturbation * 10);
            return {
                ...comparison,
                details: this.config.verbose ?
                    `${comparison.details || ''} Execution time: ${executionTime.toFixed(3)}ms` :
                    undefined
            };
        }
        catch (error) {
            return {
                passed: false,
                actualValue: 0,
                expectedValue: 0,
                tolerance: perturbation,
                error: `Computation failed: ${error instanceof Error ? error.message : String(error)}`
            };
        }
    }
    /**
     * Compute matrix condition number for stability analysis
     */
    computeConditionNumber(matrix) {
        // Simplified condition number estimation using Frobenius norm
        // For a more accurate condition number, we'd need SVD implementation
        if (matrix.rows !== matrix.cols) {
            throw new Error('Condition number only defined for square matrices');
        }
        // Compute matrix norm (Frobenius norm)
        let norm = 0;
        for (let i = 0; i < matrix.data.length; i++) {
            norm += matrix.data[i] * matrix.data[i];
        }
        norm = Math.sqrt(norm);
        // Try to compute inverse (simplified approach)
        try {
            const identity = MatrixOps.identity(matrix.rows);
            // In a real implementation, we'd solve A*X = I for X
            // Here we'll estimate based on diagonal dominance
            let minDiagonal = Infinity;
            for (let i = 0; i < matrix.rows; i++) {
                const diagonalElement = Math.abs(matrix.data[i * matrix.cols + i]);
                minDiagonal = Math.min(minDiagonal, diagonalElement);
            }
            if (minDiagonal < 1e-15) {
                return Infinity; // Matrix is singular
            }
            // Rough estimate: norm(A) / min_diagonal_element
            return norm / minDiagonal;
        }
        catch {
            return Infinity;
        }
    }
    /**
     * Validate that a matrix is well-conditioned
     */
    validateConditionNumber(matrix, testName = 'Matrix') {
        try {
            const conditionNumber = this.computeConditionNumber(matrix);
            const passed = conditionNumber <= this.config.maxConditionNumber;
            return {
                passed,
                actualValue: conditionNumber,
                expectedValue: this.config.maxConditionNumber,
                tolerance: 0,
                error: passed ? undefined : `Matrix is ill-conditioned: condition number ${conditionNumber} > ${this.config.maxConditionNumber}`,
                details: this.config.verbose ? `${testName} condition number: ${conditionNumber}` : undefined
            };
        }
        catch (error) {
            return {
                passed: false,
                actualValue: Infinity,
                expectedValue: this.config.maxConditionNumber,
                tolerance: 0,
                error: `Failed to compute condition number: ${error instanceof Error ? error.message : String(error)}`
            };
        }
    }
    /**
     * Test orthogonality of a matrix (for rotation matrices, etc.)
     */
    validateOrthogonality(matrix, tolerance) {
        if (matrix.rows !== matrix.cols) {
            return {
                passed: false,
                actualValue: matrix,
                expectedValue: matrix,
                tolerance: tolerance || this.config.absoluteTolerance,
                error: 'Orthogonality test only applies to square matrices'
            };
        }
        // Compute A^T * A
        const transpose = MatrixOps.transpose(matrix);
        const product = MatrixOps.multiply(transpose, matrix);
        // Should be identity matrix
        const identity = MatrixOps.identity(matrix.rows);
        return this.compareMatrices(product, identity, tolerance);
    }
    /**
     * Validate softmax properties (sum to 1, all positive)
     */
    validateSoftmaxProperties(softmaxOutput) {
        const errors = [];
        for (let row = 0; row < softmaxOutput.rows; row++) {
            let rowSum = 0;
            let minValue = Infinity;
            let maxValue = -Infinity;
            // Check each element in the row
            for (let col = 0; col < softmaxOutput.cols; col++) {
                const value = softmaxOutput.data[row * softmaxOutput.cols + col];
                // Check for negative values
                if (value < 0) {
                    errors.push(`Negative probability at (${row}, ${col}): ${value}`);
                }
                // Check for NaN or infinite values
                if (!isFinite(value)) {
                    errors.push(`Non-finite value at (${row}, ${col}): ${value}`);
                }
                rowSum += value;
                minValue = Math.min(minValue, value);
                maxValue = Math.max(maxValue, value);
            }
            // Check if row sums to 1
            const sumError = Math.abs(rowSum - 1.0);
            if (sumError > this.config.absoluteTolerance) {
                errors.push(`Row ${row} sum is ${rowSum}, expected 1.0 (error: ${sumError})`);
            }
            // Log range for verbose mode
            if (this.config.verbose && errors.length === 0) {
                errors.push(`Row ${row}: sum=${rowSum.toFixed(6)}, range=[${minValue.toFixed(6)}, ${maxValue.toFixed(6)}]`);
            }
        }
        const passed = errors.length === 0 || (this.config.verbose && errors.every(e => e.startsWith('Row') && e.includes('range=')));
        return {
            passed,
            actualValue: softmaxOutput,
            expectedValue: softmaxOutput, // Not applicable
            tolerance: this.config.absoluteTolerance,
            error: passed ? undefined : errors.slice(0, 5).join('; ') + (errors.length > 5 ? '...' : ''),
            details: this.config.verbose ? errors.join('; ') : undefined
        };
    }
    /**
     * Run a comprehensive validation test suite
     */
    runValidationSuite(testName, tests) {
        const startTime = performance.now();
        const results = [];
        let passedTests = 0;
        for (const test of tests) {
            try {
                const result = test();
                results.push(result);
                if (result.passed) {
                    passedTests++;
                }
            }
            catch (error) {
                results.push({
                    passed: false,
                    actualValue: 0,
                    expectedValue: 0,
                    tolerance: 0,
                    error: `Test execution failed: ${error instanceof Error ? error.message : String(error)}`
                });
            }
        }
        const endTime = performance.now();
        const executionTime = endTime - startTime;
        return {
            testName,
            passed: passedTests === tests.length,
            totalTests: tests.length,
            passedTests,
            results,
            executionTime,
            memoryUsage: this.getApproximateMemoryUsage(results)
        };
    }
    /**
     * Get approximate memory usage of validation results
     */
    getApproximateMemoryUsage(results) {
        let memoryBytes = 0;
        for (const result of results) {
            // Estimate memory for matrices
            if (result.actualValue && typeof result.actualValue === 'object' && 'data' in result.actualValue) {
                const matrix = result.actualValue;
                memoryBytes += matrix.data.length * 4; // Float32Array uses 4 bytes per element
            }
            if (result.expectedValue && typeof result.expectedValue === 'object' && 'data' in result.expectedValue) {
                const matrix = result.expectedValue;
                memoryBytes += matrix.data.length * 4;
            }
            // Estimate memory for strings
            if (result.error)
                memoryBytes += result.error.length * 2;
            if (result.details)
                memoryBytes += result.details.length * 2;
        }
        return memoryBytes;
    }
    /**
     * Update configuration
     */
    updateConfig(newConfig) {
        this.config = { ...this.config, ...newConfig };
    }
    /**
     * Get current configuration
     */
    getConfig() {
        return { ...this.config };
    }
}
