import { Matrix } from '../types/index';
import { NumericalValidator, ValidationReport } from './numerical-validator';
/**
 * Edge case test configuration
 */
export interface EdgeCaseConfig {
    /** Test empty/zero-sized inputs */
    testEmptyInputs: boolean;
    /** Test extreme values (very large/small numbers) */
    testExtremeValues: boolean;
    /** Test boundary conditions */
    testBoundaries: boolean;
    /** Test malformed inputs */
    testMalformedInputs: boolean;
    /** Maximum value for extreme testing */
    maxExtremeValue: number;
    /** Minimum value for extreme testing */
    minExtremeValue: number;
}
/**
 * Edge case category
 */
export declare enum EdgeCaseCategory {
    EMPTY_INPUT = "empty_input",
    EXTREME_VALUES = "extreme_values",
    BOUNDARY_CONDITIONS = "boundary_conditions",
    MALFORMED_INPUT = "malformed_input",
    NUMERICAL_STABILITY = "numerical_stability"
}
/**
 * Edge case test result
 */
export interface EdgeCaseResult {
    category: EdgeCaseCategory;
    description: string;
    expectedBehavior: 'error' | 'success' | 'degraded';
    actualBehavior: 'error' | 'success' | 'degraded';
    passed: boolean;
    actualValue: number | Matrix | string;
    expectedValue: number | Matrix | string;
    tolerance: number;
    error?: string;
    details?: string;
}
/**
 * Comprehensive edge case and boundary testing for transformer components
 */
export declare class EdgeCaseTester {
    private validator;
    private config;
    constructor(validator?: NumericalValidator, config?: Partial<EdgeCaseConfig>);
    /**
     * Create matrices with extreme values for testing
     */
    private createExtremeValueMatrix;
    /**
     * Test matrix operations with empty/zero-sized inputs
     */
    testMatrixOperationsEmptyInputs(): EdgeCaseResult[];
    /**
     * Test attention mechanism with edge cases
     */
    testAttentionEdgeCases(): EdgeCaseResult[];
    /**
     * Test layer normalization with edge cases
     */
    testLayerNormEdgeCases(): EdgeCaseResult[];
    /**
     * Test feedforward network with edge cases
     */
    testFeedforwardEdgeCases(): EdgeCaseResult[];
    /**
     * Test numerical stability with pathological inputs
     */
    testNumericalStability(): EdgeCaseResult[];
    /**
     * Helper method to add bias to matrix
     */
    private addBias;
    /**
     * Run a single edge case test
     */
    private runEdgeCase;
    /**
     * Run comprehensive edge case testing
     */
    runComprehensiveEdgeCaseTests(): ValidationReport;
    /**
     * Get edge case results grouped by category
     */
    getResultsByCategory(results: EdgeCaseResult[]): Record<EdgeCaseCategory, EdgeCaseResult[]>;
    /**
     * Estimate memory usage of edge case results
     */
    private estimateMemoryUsage;
    /**
     * Update configuration
     */
    updateConfig(newConfig: Partial<EdgeCaseConfig>): void;
    /**
     * Get current configuration
     */
    getConfig(): EdgeCaseConfig;
}
