import { Matrix } from '../types/index';
import { NumericalValidator, ValidationReport } from './numerical-validator';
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
export declare class ReferenceComparator {
    private validator;
    private config;
    constructor(validator?: NumericalValidator, config?: Partial<ComparisonConfig>);
    /**
     * PyTorch-style matrix multiplication reference
     */
    private referenceTorchMatmul;
    /**
     * HuggingFace-style softmax reference implementation
     */
    private referenceHuggingFaceSoftmax;
    /**
     * Reference GELU activation (HuggingFace implementation)
     */
    private referenceHuggingFaceGELU;
    /**
     * Reference layer normalization (PyTorch implementation)
     */
    private referencePyTorchLayerNorm;
    /**
     * Reference scaled dot-product attention (HuggingFace implementation)
     */
    referenceScaledDotProductAttention(query: Matrix, key: Matrix, value: Matrix, scale?: number): ReferenceResult;
    /**
     * Compare matrix multiplication against PyTorch reference
     */
    compareMatrixMultiplication(ourImpl: () => Matrix, a: Matrix, b: Matrix): ValidationReport;
    /**
     * Compare softmax implementation against HuggingFace reference
     */
    compareSoftmax(ourImpl: () => Matrix, input: Matrix): ValidationReport;
    /**
     * Compare GELU activation against HuggingFace reference
     */
    compareGELU(ourImpl: () => Matrix, input: Matrix): ValidationReport;
    /**
     * Compare layer normalization against PyTorch reference
     */
    compareLayerNorm(ourImpl: () => Matrix, input: Matrix, epsilon?: number): ValidationReport;
    /**
     * Compare attention mechanism against HuggingFace reference
     */
    compareAttention(ourImpl: () => Matrix, query: Matrix, key: Matrix, value: Matrix, scale?: number): ValidationReport;
    /**
     * Run comprehensive benchmark comparing implementations
     */
    benchmarkImplementations(operations: Array<{
        name: string;
        ourImpl: () => any;
        referenceImpl: () => ReferenceResult;
        inputSize: number;
        iterations?: number;
    }>): BenchmarkResult[];
    /**
     * Estimate memory usage of a result
     */
    private estimateMemoryUsage;
    /**
     * Update configuration
     */
    updateConfig(newConfig: Partial<ComparisonConfig>): void;
    /**
     * Get current configuration
     */
    getConfig(): ComparisonConfig;
}
