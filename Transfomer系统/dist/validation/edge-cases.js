import { MatrixOps } from '../math/matrix.js';
import { NumericalValidator } from './numerical-validator.js';
/**
 * Edge case category
 */
export var EdgeCaseCategory;
(function (EdgeCaseCategory) {
    EdgeCaseCategory["EMPTY_INPUT"] = "empty_input";
    EdgeCaseCategory["EXTREME_VALUES"] = "extreme_values";
    EdgeCaseCategory["BOUNDARY_CONDITIONS"] = "boundary_conditions";
    EdgeCaseCategory["MALFORMED_INPUT"] = "malformed_input";
    EdgeCaseCategory["NUMERICAL_STABILITY"] = "numerical_stability";
})(EdgeCaseCategory || (EdgeCaseCategory = {}));
/**
 * Comprehensive edge case and boundary testing for transformer components
 */
export class EdgeCaseTester {
    constructor(validator, config) {
        this.validator = validator || new NumericalValidator();
        this.config = {
            testEmptyInputs: true,
            testExtremeValues: true,
            testBoundaries: true,
            testMalformedInputs: true,
            maxExtremeValue: 1e6,
            minExtremeValue: 1e-6,
            ...config
        };
    }
    /**
     * Create matrices with extreme values for testing
     */
    createExtremeValueMatrix(rows, cols, type) {
        const matrix = MatrixOps.zeros(rows, cols);
        switch (type) {
            case 'large':
                for (let i = 0; i < matrix.data.length; i++) {
                    matrix.data[i] = (Math.random() * 0.5 + 0.5) * this.config.maxExtremeValue;
                }
                break;
            case 'small':
                for (let i = 0; i < matrix.data.length; i++) {
                    matrix.data[i] = (Math.random() * 0.5 + 0.5) * this.config.minExtremeValue;
                }
                break;
            case 'mixed':
                for (let i = 0; i < matrix.data.length; i++) {
                    if (Math.random() > 0.5) {
                        matrix.data[i] = (Math.random() * 0.5 + 0.5) * this.config.maxExtremeValue;
                    }
                    else {
                        matrix.data[i] = (Math.random() * 0.5 + 0.5) * this.config.minExtremeValue;
                    }
                }
                break;
        }
        return matrix;
    }
    /**
     * Test matrix operations with empty/zero-sized inputs
     */
    testMatrixOperationsEmptyInputs() {
        if (!this.config.testEmptyInputs)
            return [];
        const results = [];
        // Test zero-sized matrix creation
        results.push(this.runEdgeCase(EdgeCaseCategory.EMPTY_INPUT, 'Zero-sized matrix creation', 'error', () => {
            try {
                const matrix = MatrixOps.zeros(0, 5);
                return { behavior: 'success', result: matrix };
            }
            catch (error) {
                return { behavior: 'error', error: error instanceof Error ? error.message : String(error) };
            }
        }));
        // Test matrix multiplication with zero rows/cols
        results.push(this.runEdgeCase(EdgeCaseCategory.EMPTY_INPUT, 'Matrix multiplication with zero dimensions', 'error', () => {
            try {
                const a = MatrixOps.zeros(0, 3);
                const b = MatrixOps.zeros(3, 4);
                const result = MatrixOps.multiply(a, b);
                return { behavior: 'success', result };
            }
            catch (error) {
                return { behavior: 'error', error: error instanceof Error ? error.message : String(error) };
            }
        }));
        // Test operations on 1x1 matrices
        results.push(this.runEdgeCase(EdgeCaseCategory.BOUNDARY_CONDITIONS, '1x1 matrix operations', 'success', () => {
            try {
                const a = MatrixOps.create(1, 1, new Float32Array([5.0]));
                const b = MatrixOps.create(1, 1, new Float32Array([2.0]));
                const result = MatrixOps.multiply(a, b);
                const expected = 10.0;
                const actual = result.data[0];
                const isCorrect = Math.abs(actual - expected) < 1e-6;
                return {
                    behavior: isCorrect ? 'success' : 'degraded',
                    result,
                    validation: { expected, actual, correct: isCorrect }
                };
            }
            catch (error) {
                return { behavior: 'error', error: error instanceof Error ? error.message : String(error) };
            }
        }));
        return results;
    }
    /**
     * Test attention mechanism with edge cases
     */
    testAttentionEdgeCases() {
        const results = [];
        // Test attention with single token
        results.push(this.runEdgeCase(EdgeCaseCategory.BOUNDARY_CONDITIONS, 'Single token attention', 'success', () => {
            try {
                const singleToken = MatrixOps.random(1, 4); // 1 token, 4 dimensions
                // Simulate scaled dot-product attention
                const scale = 1.0 / Math.sqrt(4);
                const keyT = MatrixOps.transpose(singleToken);
                const scores = MatrixOps.multiply(singleToken, keyT);
                const scaledScores = MatrixOps.scale(scores, scale);
                const attention = MatrixOps.softmax(scaledScores);
                const output = MatrixOps.multiply(attention, singleToken);
                // For single token, attention weight should be 1.0
                const attentionWeight = attention.data[0];
                const isCorrect = Math.abs(attentionWeight - 1.0) < 1e-6;
                return {
                    behavior: isCorrect ? 'success' : 'degraded',
                    result: output,
                    validation: { expectedWeight: 1.0, actualWeight: attentionWeight, correct: isCorrect }
                };
            }
            catch (error) {
                return { behavior: 'error', error: error instanceof Error ? error.message : String(error) };
            }
        }));
        // Test attention with very large sequence length
        results.push(this.runEdgeCase(EdgeCaseCategory.EXTREME_VALUES, 'Large sequence attention', 'success', () => {
            try {
                const seqLen = 1024;
                const dModel = 8;
                const query = MatrixOps.random(seqLen, dModel, 0.1);
                const scale = 1.0 / Math.sqrt(dModel);
                const keyT = MatrixOps.transpose(query);
                const scores = MatrixOps.multiply(query, keyT);
                const scaledScores = MatrixOps.scale(scores, scale);
                // Check if computation completed without overflow
                let hasInvalidValues = false;
                for (let i = 0; i < scaledScores.data.length; i++) {
                    if (!isFinite(scaledScores.data[i])) {
                        hasInvalidValues = true;
                        break;
                    }
                }
                return {
                    behavior: hasInvalidValues ? 'degraded' : 'success',
                    result: scaledScores,
                    validation: { hasInvalidValues, matrixSize: `${seqLen}x${seqLen}` }
                };
            }
            catch (error) {
                return { behavior: 'error', error: error instanceof Error ? error.message : String(error) };
            }
        }));
        // Test attention with extreme attention scores
        results.push(this.runEdgeCase(EdgeCaseCategory.EXTREME_VALUES, 'Extreme attention scores softmax', 'success', () => {
            try {
                const extremeScores = MatrixOps.create(3, 3, new Float32Array([
                    100, -100, 50, // Very large positive and negative
                    0, 0, 0, // Zeros
                    1e-10, 1e10, -1e10 // Scientific notation extremes
                ]));
                const softmaxResult = MatrixOps.softmax(extremeScores);
                // Validate softmax properties
                let allRowsSumToOne = true;
                let hasInvalidValues = false;
                for (let i = 0; i < softmaxResult.rows; i++) {
                    let rowSum = 0;
                    for (let j = 0; j < softmaxResult.cols; j++) {
                        const val = softmaxResult.data[i * softmaxResult.cols + j];
                        if (!isFinite(val) || val < 0) {
                            hasInvalidValues = true;
                        }
                        rowSum += val;
                    }
                    if (Math.abs(rowSum - 1.0) > 1e-4) {
                        allRowsSumToOne = false;
                    }
                }
                const isCorrect = allRowsSumToOne && !hasInvalidValues;
                return {
                    behavior: isCorrect ? 'success' : 'degraded',
                    result: softmaxResult,
                    validation: { allRowsSumToOne, hasInvalidValues, correct: isCorrect }
                };
            }
            catch (error) {
                return { behavior: 'error', error: error instanceof Error ? error.message : String(error) };
            }
        }));
        return results;
    }
    /**
     * Test layer normalization with edge cases
     */
    testLayerNormEdgeCases() {
        const results = [];
        // Test layer norm with zero variance
        results.push(this.runEdgeCase(EdgeCaseCategory.BOUNDARY_CONDITIONS, 'Layer norm with zero variance (constant input)', 'success', () => {
            try {
                const constantInput = MatrixOps.create(2, 4, new Float32Array([
                    5, 5, 5, 5, // Row 1: all same values
                    -2, -2, -2, -2 // Row 2: all same values
                ]));
                const epsilon = 1e-5;
                const result = MatrixOps.layerNorm(constantInput, epsilon);
                // For constant inputs, output should be zeros (after normalization)
                let allZeros = true;
                const tolerance = 1e-4;
                for (let i = 0; i < result.data.length; i++) {
                    if (Math.abs(result.data[i]) > tolerance) {
                        allZeros = false;
                        break;
                    }
                }
                return {
                    behavior: allZeros ? 'success' : 'degraded',
                    result,
                    validation: { allZeros, maxValue: Math.max(...Array.from(result.data)) }
                };
            }
            catch (error) {
                return { behavior: 'error', error: error instanceof Error ? error.message : String(error) };
            }
        }));
        // Test layer norm with extreme values
        results.push(this.runEdgeCase(EdgeCaseCategory.EXTREME_VALUES, 'Layer norm with extreme input values', 'success', () => {
            try {
                const extremeInput = MatrixOps.create(2, 4, new Float32Array([
                    1e6, -1e6, 1e-6, -1e-6,
                    1e10, 0, -1e10, 1
                ]));
                const result = MatrixOps.layerNorm(extremeInput);
                // Check if result is well-formed
                let hasInvalidValues = false;
                const resultArray = Array.from(result.data);
                for (let i = 0; i < result.data.length; i++) {
                    if (!isFinite(result.data[i])) {
                        hasInvalidValues = true;
                        break;
                    }
                }
                // Check if each row has approximately zero mean and unit variance
                let validNormalization = true;
                for (let i = 0; i < result.rows; i++) {
                    let mean = 0;
                    let variance = 0;
                    for (let j = 0; j < result.cols; j++) {
                        mean += result.data[i * result.cols + j];
                    }
                    mean /= result.cols;
                    for (let j = 0; j < result.cols; j++) {
                        const diff = result.data[i * result.cols + j] - mean;
                        variance += diff * diff;
                    }
                    variance /= result.cols;
                    if (Math.abs(mean) > 1e-4 || Math.abs(variance - 1.0) > 1e-3) {
                        validNormalization = false;
                        break;
                    }
                }
                const isCorrect = !hasInvalidValues && validNormalization;
                return {
                    behavior: isCorrect ? 'success' : 'degraded',
                    result,
                    validation: { hasInvalidValues, validNormalization, correct: isCorrect }
                };
            }
            catch (error) {
                return { behavior: 'error', error: error instanceof Error ? error.message : String(error) };
            }
        }));
        return results;
    }
    /**
     * Test feedforward network with edge cases
     */
    testFeedforwardEdgeCases() {
        const results = [];
        // Test with zero input
        results.push(this.runEdgeCase(EdgeCaseCategory.BOUNDARY_CONDITIONS, 'Feedforward with zero input', 'success', () => {
            try {
                const zeroInput = MatrixOps.zeros(3, 4);
                const w1 = MatrixOps.random(4, 8);
                const b1 = MatrixOps.random(1, 8);
                const w2 = MatrixOps.random(8, 4);
                const b2 = MatrixOps.random(1, 4);
                // Simulate feedforward: ReLU(input * W1 + b1) * W2 + b2
                const linear1 = MatrixOps.multiply(zeroInput, w1);
                const biased1 = this.addBias(linear1, b1);
                const activated = MatrixOps.relu(biased1);
                const linear2 = MatrixOps.multiply(activated, w2);
                const output = this.addBias(linear2, b2);
                // With zero input, first layer output should just be ReLU(b1)
                // Final output should be ReLU(b1) * W2 + b2
                let hasInvalidValues = false;
                for (let i = 0; i < output.data.length; i++) {
                    if (!isFinite(output.data[i])) {
                        hasInvalidValues = true;
                        break;
                    }
                }
                return {
                    behavior: hasInvalidValues ? 'degraded' : 'success',
                    result: output,
                    validation: { hasInvalidValues, outputShape: `${output.rows}x${output.cols}` }
                };
            }
            catch (error) {
                return { behavior: 'error', error: error instanceof Error ? error.message : String(error) };
            }
        }));
        // Test GELU activation with extreme inputs
        results.push(this.runEdgeCase(EdgeCaseCategory.EXTREME_VALUES, 'GELU activation with extreme values', 'success', () => {
            try {
                const extremeInput = MatrixOps.create(3, 4, new Float32Array([
                    -1e3, 1e3, 0, 1,
                    -10, 10, -1e-6, 1e-6,
                    -100, 100, -0.5, 0.5
                ]));
                const result = MatrixOps.gelu(extremeInput);
                // Validate GELU properties
                let hasInvalidValues = false;
                let validRange = true;
                for (let i = 0; i < result.data.length; i++) {
                    const val = result.data[i];
                    if (!isFinite(val)) {
                        hasInvalidValues = true;
                    }
                    // GELU should output values roughly in reasonable range
                    if (Math.abs(val) > 1e6) {
                        validRange = false;
                    }
                }
                // Check some expected properties:
                // GELU(-∞) ≈ 0, GELU(+∞) ≈ +∞, GELU(0) = 0
                const zeroIndex = 2; // Third element should be 0
                const geluZero = result.data[zeroIndex];
                const zeroCorrect = Math.abs(geluZero) < 1e-6;
                const isCorrect = !hasInvalidValues && validRange && zeroCorrect;
                return {
                    behavior: isCorrect ? 'success' : 'degraded',
                    result,
                    validation: { hasInvalidValues, validRange, zeroCorrect, correct: isCorrect }
                };
            }
            catch (error) {
                return { behavior: 'error', error: error instanceof Error ? error.message : String(error) };
            }
        }));
        return results;
    }
    /**
     * Test numerical stability with pathological inputs
     */
    testNumericalStability() {
        const results = [];
        // Test matrix multiplication with near-singular matrices
        results.push(this.runEdgeCase(EdgeCaseCategory.NUMERICAL_STABILITY, 'Matrix multiplication with near-singular matrices', 'degraded', () => {
            try {
                // Create a nearly singular matrix
                const nearSingular = MatrixOps.create(3, 3, new Float32Array([
                    1, 2, 3,
                    2, 4, 6.000001, // Nearly linearly dependent
                    0.5, 1, 1.5
                ]));
                const b = MatrixOps.random(3, 3);
                const result = MatrixOps.multiply(nearSingular, b);
                // Check condition number approximation
                let maxElement = 0;
                let minNonZeroElement = Infinity;
                for (let i = 0; i < result.data.length; i++) {
                    const val = Math.abs(result.data[i]);
                    maxElement = Math.max(maxElement, val);
                    if (val > 1e-10) {
                        minNonZeroElement = Math.min(minNonZeroElement, val);
                    }
                }
                const conditionEstimate = maxElement / minNonZeroElement;
                const isStable = conditionEstimate < 1e6;
                let hasInvalidValues = false;
                for (let i = 0; i < result.data.length; i++) {
                    if (!isFinite(result.data[i])) {
                        hasInvalidValues = true;
                        break;
                    }
                }
                return {
                    behavior: (!hasInvalidValues && isStable) ? 'success' : 'degraded',
                    result,
                    validation: { conditionEstimate, hasInvalidValues, stable: isStable }
                };
            }
            catch (error) {
                return { behavior: 'error', error: error instanceof Error ? error.message : String(error) };
            }
        }));
        return results;
    }
    /**
     * Helper method to add bias to matrix
     */
    addBias(matrix, bias) {
        const result = MatrixOps.create(matrix.rows, matrix.cols);
        for (let i = 0; i < matrix.rows; i++) {
            for (let j = 0; j < matrix.cols; j++) {
                result.data[i * matrix.cols + j] = matrix.data[i * matrix.cols + j] + bias.data[j];
            }
        }
        return result;
    }
    /**
     * Run a single edge case test
     */
    runEdgeCase(category, description, expectedBehavior, testFunction) {
        try {
            const testResult = testFunction();
            return {
                category,
                description,
                expectedBehavior,
                actualBehavior: testResult.behavior,
                passed: testResult.behavior === expectedBehavior,
                actualValue: testResult.result || testResult.error || 'No result',
                expectedValue: expectedBehavior,
                tolerance: 0,
                error: testResult.behavior !== expectedBehavior ?
                    `Expected ${expectedBehavior}, got ${testResult.behavior}` :
                    testResult.error,
                details: testResult.validation ? JSON.stringify(testResult.validation) : undefined
            };
        }
        catch (error) {
            return {
                category,
                description,
                expectedBehavior,
                actualBehavior: 'error',
                passed: expectedBehavior === 'error',
                actualValue: error instanceof Error ? error.message : String(error),
                expectedValue: expectedBehavior,
                tolerance: 0,
                error: expectedBehavior !== 'error' ?
                    `Expected ${expectedBehavior}, got error: ${error instanceof Error ? error.message : String(error)}` :
                    undefined
            };
        }
    }
    /**
     * Run comprehensive edge case testing
     */
    runComprehensiveEdgeCaseTests() {
        const allResults = [];
        const startTime = performance.now();
        // Run all edge case tests
        if (this.config.testEmptyInputs) {
            allResults.push(...this.testMatrixOperationsEmptyInputs());
        }
        if (this.config.testBoundaries) {
            allResults.push(...this.testAttentionEdgeCases());
            allResults.push(...this.testLayerNormEdgeCases());
            allResults.push(...this.testFeedforwardEdgeCases());
        }
        if (this.config.testExtremeValues) {
            allResults.push(...this.testNumericalStability());
        }
        const endTime = performance.now();
        const executionTime = endTime - startTime;
        // Convert EdgeCaseResults to ValidationResults (filter string values)
        const validationResults = allResults
            .filter(result => typeof result.actualValue !== 'string' && typeof result.expectedValue !== 'string')
            .map(result => ({
            passed: result.passed,
            actualValue: result.actualValue,
            expectedValue: result.expectedValue,
            tolerance: result.tolerance,
            error: result.error,
            details: result.details
        }));
        const passedTests = allResults.filter(r => r.passed).length;
        return {
            testName: 'Comprehensive Edge Case Testing',
            passed: passedTests === allResults.length,
            totalTests: allResults.length,
            passedTests,
            results: validationResults,
            executionTime,
            memoryUsage: this.estimateMemoryUsage(allResults)
        };
    }
    /**
     * Get edge case results grouped by category
     */
    getResultsByCategory(results) {
        const grouped = {
            [EdgeCaseCategory.EMPTY_INPUT]: [],
            [EdgeCaseCategory.EXTREME_VALUES]: [],
            [EdgeCaseCategory.BOUNDARY_CONDITIONS]: [],
            [EdgeCaseCategory.MALFORMED_INPUT]: [],
            [EdgeCaseCategory.NUMERICAL_STABILITY]: []
        };
        for (const result of results) {
            grouped[result.category].push(result);
        }
        return grouped;
    }
    /**
     * Estimate memory usage of edge case results
     */
    estimateMemoryUsage(results) {
        let memoryBytes = 0;
        for (const result of results) {
            // Estimate memory for result data
            if (result.actualValue && typeof result.actualValue === 'object' && 'data' in result.actualValue) {
                const matrix = result.actualValue;
                memoryBytes += matrix.data.length * 4;
            }
            // Estimate memory for strings
            if (result.error)
                memoryBytes += result.error.length * 2;
            if (result.details)
                memoryBytes += result.details.length * 2;
            if (result.description)
                memoryBytes += result.description.length * 2;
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
