# Transformer Interactive Visualization Engine

A complete, browser-optimized implementation of the transformer architecture designed for educational visualization and interactive learning.

## Features

- **Complete Transformer Architecture**: Full 6-layer encoder-decoder implementation
- **Multi-Head Attention**: 8-head attention mechanism with visualization support
- **Browser Optimized**: Uses Float32Array for memory efficiency
- **Modular Design**: Each component can be used independently
- **Comprehensive Testing**: Full test coverage for all components
- **Visualization Ready**: All intermediate states exposed for educational visualization

## Architecture Components

### Core Components
- **Matrix Operations** (`src/math/matrix.ts`): Optimized linear algebra operations
- **Positional Encoding** (`src/transformer/positional-encoding.ts`): Sinusoidal position embeddings
- **Multi-Head Attention** (`src/transformer/attention.ts`): Scaled dot-product attention
- **Layer Normalization** (`src/transformer/layer-norm.ts`): Pre-norm architecture support
- **Feed-Forward Network** (`src/transformer/feedforward.ts`): Position-wise FFN with GELU
- **Encoder/Decoder** (`src/transformer/encoder.ts`, `src/transformer/decoder.ts`): Transformer blocks
- **Main Transformer** (`src/transformer/index.ts`): Complete model with all components

### Type Definitions
- Comprehensive TypeScript interfaces in `src/types/index.ts`
- Support for visualization data structures
- Memory-efficient matrix representations

## Installation

```bash
npm install
```

## Building

```bash
npm run build
```

## Testing

```bash
npm test
```

## Usage Example

```typescript
import { Transformer, TransformerConfig } from './src/transformer/index';

// Configure the transformer
const config: TransformerConfig = {
  dModel: 512,
  numHeads: 8,
  numLayers: 6,
  dFeedforward: 2048,
  vocabSize: 10000,
  maxSequenceLength: 100,
  dropoutRate: 0.1
};

// Create transformer instance
const transformer = new Transformer(config);

// Process sequences
const inputTokens = [1, 2, 3, 4, 5];
const outputTokens = [10, 11, 12];
const state = transformer.forward(inputTokens, outputTokens);

// Generate next token probabilities
const probabilities = transformer.generateNextToken(inputTokens, outputTokens);

// Get visualization data for educational purposes
const vizData = transformer.getVisualizationData(inputTokens, outputTokens);
```

## Key Design Decisions

### Browser Optimization
- **Float32Array**: All matrices use Float32Array for memory efficiency and browser compatibility
- **No External Dependencies**: Pure TypeScript implementation for minimal bundle size
- **Modular Architecture**: Components can be loaded separately to reduce initial bundle size

### Educational Focus
- **State Preservation**: All intermediate computations preserved for visualization
- **Step-by-Step Processing**: `getVisualizationData()` provides detailed processing steps
- **Component Access**: Individual components accessible for focused learning
- **Comprehensive Documentation**: Every method and concept explained

### Mathematical Accuracy
- **Proper Initialization**: Xavier initialization for weight matrices
- **Numerical Stability**: Softmax with temperature scaling, layer normalization with epsilon
- **Attention Masking**: Support for causal and custom attention masks
- **Residual Connections**: Proper residual connections throughout the architecture

## Test Coverage

The implementation includes comprehensive tests for:

- **Matrix Operations**: All linear algebra operations with edge cases
- **Attention Mechanisms**: Multi-head attention with masking
- **Positional Encoding**: Sinusoidal encoding properties
- **Layer Components**: Individual layer functionality
- **Integration Tests**: End-to-end processing validation
- **Numerical Stability**: NaN detection, probability normalization
- **Memory Efficiency**: Float32Array usage verification

## File Structure

```
src/
├── types/index.ts              # Type definitions
├── math/matrix.ts              # Matrix operations
└── transformer/
    ├── attention.ts            # Multi-head attention
    ├── positional-encoding.ts  # Positional encoding
    ├── layer-norm.ts          # Layer normalization
    ├── feedforward.ts         # Feed-forward network
    ├── encoder.ts             # Encoder implementation
    ├── decoder.ts             # Decoder implementation
    └── index.ts               # Main transformer class

tests/
├── matrix.test.ts             # Matrix operations tests
├── attention.test.ts          # Attention mechanism tests
├── positional-encoding.test.ts # Positional encoding tests
├── encoder.test.ts            # Encoder tests
├── transformer.test.ts        # Main transformer tests
└── component-integration.test.ts # Integration tests
```

## Performance Characteristics

- **Memory Usage**: Optimized for browser environments with Float32Array
- **Sequence Length**: Supports up to configured maximum sequence length
- **Model Size**: Configurable model dimensions for different use cases
- **Attention Complexity**: O(n²) attention complexity as expected for transformers

## License

MIT License - See LICENSE file for details.