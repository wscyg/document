import { Matrix } from '../types/index.js';
/**
 * Matrix operations optimized for browser environments using Float32Array
 */
export declare class MatrixOps {
    /**
     * Create a new matrix with given dimensions
     */
    static create(rows: number, cols: number, data?: Float32Array): Matrix;
    /**
     * Create a zero matrix
     */
    static zeros(rows: number, cols: number): Matrix;
    /**
     * Create a matrix filled with ones
     */
    static ones(rows: number, cols: number): Matrix;
    /**
     * Create an identity matrix
     */
    static identity(size: number): Matrix;
    /**
     * Create a matrix with random values (Xavier initialization)
     */
    static random(rows: number, cols: number, scale?: number): Matrix;
    /**
     * Matrix multiplication: C = A * B
     */
    static multiply(a: Matrix, b: Matrix): Matrix;
    /**
     * Element-wise addition: C = A + B
     */
    static add(a: Matrix, b: Matrix): Matrix;
    /**
     * Scalar multiplication: C = scalar * A
     */
    static scale(matrix: Matrix, scalar: number): Matrix;
    /**
     * Matrix transpose: C = A^T
     */
    static transpose(matrix: Matrix): Matrix;
    /**
     * Apply softmax along the last dimension (rows)
     */
    static softmax(matrix: Matrix): Matrix;
    /**
     * Apply ReLU activation
     */
    static relu(matrix: Matrix): Matrix;
    /**
     * Apply GELU activation (approximation)
     */
    static gelu(matrix: Matrix): Matrix;
    /**
     * Reshape matrix to new dimensions
     */
    static reshape(matrix: Matrix, newRows: number, newCols: number): Matrix;
    /**
     * Copy a matrix
     */
    static copy(matrix: Matrix): Matrix;
    /**
     * Get a sub-matrix (slice)
     */
    static slice(matrix: Matrix, startRow: number, endRow: number, startCol: number, endCol: number): Matrix;
    /**
     * Compute layer normalization
     */
    static layerNorm(matrix: Matrix, epsilon?: number): Matrix;
}
