/**
 * Matrix operations optimized for browser environments using Float32Array
 */
export class MatrixOps {
    /**
     * Create a new matrix with given dimensions
     */
    static create(rows, cols, data) {
        return {
            data: data || new Float32Array(rows * cols),
            rows,
            cols
        };
    }
    /**
     * Create a zero matrix
     */
    static zeros(rows, cols) {
        return this.create(rows, cols);
    }
    /**
     * Create a matrix filled with ones
     */
    static ones(rows, cols) {
        const matrix = this.create(rows, cols);
        matrix.data.fill(1.0);
        return matrix;
    }
    /**
     * Create an identity matrix
     */
    static identity(size) {
        const matrix = this.zeros(size, size);
        for (let i = 0; i < size; i++) {
            matrix.data[i * size + i] = 1.0;
        }
        return matrix;
    }
    /**
     * Create a matrix with random values (Xavier initialization)
     */
    static random(rows, cols, scale = 1.0) {
        const matrix = this.create(rows, cols);
        const limit = Math.sqrt(6.0 / (rows + cols)) * scale;
        for (let i = 0; i < matrix.data.length; i++) {
            matrix.data[i] = (Math.random() * 2 - 1) * limit;
        }
        return matrix;
    }
    /**
     * Matrix multiplication: C = A * B
     */
    static multiply(a, b) {
        if (a.cols !== b.rows) {
            throw new Error(`Matrix dimension mismatch: ${a.rows}x${a.cols} * ${b.rows}x${b.cols}`);
        }
        const result = this.zeros(a.rows, b.cols);
        for (let i = 0; i < a.rows; i++) {
            for (let j = 0; j < b.cols; j++) {
                let sum = 0;
                for (let k = 0; k < a.cols; k++) {
                    sum += a.data[i * a.cols + k] * b.data[k * b.cols + j];
                }
                result.data[i * b.cols + j] = sum;
            }
        }
        return result;
    }
    /**
     * Element-wise addition: C = A + B
     */
    static add(a, b) {
        if (a.rows !== b.rows || a.cols !== b.cols) {
            throw new Error(`Matrix dimension mismatch for addition: ${a.rows}x${a.cols} + ${b.rows}x${b.cols}`);
        }
        const result = this.create(a.rows, a.cols);
        for (let i = 0; i < a.data.length; i++) {
            result.data[i] = a.data[i] + b.data[i];
        }
        return result;
    }
    /**
     * Scalar multiplication: C = scalar * A
     */
    static scale(matrix, scalar) {
        const result = this.create(matrix.rows, matrix.cols);
        for (let i = 0; i < matrix.data.length; i++) {
            result.data[i] = matrix.data[i] * scalar;
        }
        return result;
    }
    /**
     * Matrix transpose: C = A^T
     */
    static transpose(matrix) {
        const result = this.zeros(matrix.cols, matrix.rows);
        for (let i = 0; i < matrix.rows; i++) {
            for (let j = 0; j < matrix.cols; j++) {
                result.data[j * matrix.rows + i] = matrix.data[i * matrix.cols + j];
            }
        }
        return result;
    }
    /**
     * Apply softmax along the last dimension (rows)
     */
    static softmax(matrix) {
        const result = this.create(matrix.rows, matrix.cols);
        for (let i = 0; i < matrix.rows; i++) {
            // Find max for numerical stability
            let maxVal = -Infinity;
            for (let j = 0; j < matrix.cols; j++) {
                const val = matrix.data[i * matrix.cols + j];
                if (val > maxVal)
                    maxVal = val;
            }
            // Compute exp and sum
            let sum = 0;
            for (let j = 0; j < matrix.cols; j++) {
                const exp = Math.exp(matrix.data[i * matrix.cols + j] - maxVal);
                result.data[i * matrix.cols + j] = exp;
                sum += exp;
            }
            // Normalize
            for (let j = 0; j < matrix.cols; j++) {
                result.data[i * matrix.cols + j] /= sum;
            }
        }
        return result;
    }
    /**
     * Apply ReLU activation
     */
    static relu(matrix) {
        const result = this.create(matrix.rows, matrix.cols);
        for (let i = 0; i < matrix.data.length; i++) {
            result.data[i] = Math.max(0, matrix.data[i]);
        }
        return result;
    }
    /**
     * Apply GELU activation (approximation)
     */
    static gelu(matrix) {
        const result = this.create(matrix.rows, matrix.cols);
        for (let i = 0; i < matrix.data.length; i++) {
            const x = matrix.data[i];
            result.data[i] = 0.5 * x * (1 + Math.tanh(Math.sqrt(2 / Math.PI) * (x + 0.044715 * Math.pow(x, 3))));
        }
        return result;
    }
    /**
     * Reshape matrix to new dimensions
     */
    static reshape(matrix, newRows, newCols) {
        if (matrix.rows * matrix.cols !== newRows * newCols) {
            throw new Error(`Cannot reshape ${matrix.rows}x${matrix.cols} to ${newRows}x${newCols}`);
        }
        return {
            data: matrix.data,
            rows: newRows,
            cols: newCols
        };
    }
    /**
     * Copy a matrix
     */
    static copy(matrix) {
        return {
            data: new Float32Array(matrix.data),
            rows: matrix.rows,
            cols: matrix.cols
        };
    }
    /**
     * Get a sub-matrix (slice)
     */
    static slice(matrix, startRow, endRow, startCol, endCol) {
        const rows = endRow - startRow;
        const cols = endCol - startCol;
        const result = this.zeros(rows, cols);
        for (let i = 0; i < rows; i++) {
            for (let j = 0; j < cols; j++) {
                result.data[i * cols + j] = matrix.data[(startRow + i) * matrix.cols + (startCol + j)];
            }
        }
        return result;
    }
    /**
     * Compute layer normalization
     */
    static layerNorm(matrix, epsilon = 1e-6) {
        const result = this.create(matrix.rows, matrix.cols);
        for (let i = 0; i < matrix.rows; i++) {
            // Compute mean
            let mean = 0;
            for (let j = 0; j < matrix.cols; j++) {
                mean += matrix.data[i * matrix.cols + j];
            }
            mean /= matrix.cols;
            // Compute variance
            let variance = 0;
            for (let j = 0; j < matrix.cols; j++) {
                const diff = matrix.data[i * matrix.cols + j] - mean;
                variance += diff * diff;
            }
            variance /= matrix.cols;
            // Normalize
            const std = Math.sqrt(variance + epsilon);
            for (let j = 0; j < matrix.cols; j++) {
                result.data[i * matrix.cols + j] = (matrix.data[i * matrix.cols + j] - mean) / std;
            }
        }
        return result;
    }
}
