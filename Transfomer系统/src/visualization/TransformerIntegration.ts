/**
 * TransformerIntegration: Bridge between Transformer Engine and 2.5D Visualization
 * Provides real-time data binding and synchronized updates
 */

import { Transformer } from '../transformer/index.js';
import { Matrix } from '../types/index.js';
import { ThreeScene } from './ThreeScene.js';
import { MatrixVisualizer } from './MatrixVisualizer.js';
import { VisualizationConfig, VisualizationEvent, MatrixBlock } from '../types/visualization.js';

export interface TransformerVisualizationConfig extends VisualizationConfig {
  /** Update frequency for real-time visualization */
  updateFrequency: number;
  /** Which transformer components to visualize */
  visualizedComponents: {
    attentionWeights: boolean;
    embeddings: boolean;
    feedForwardWeights: boolean;
    layerOutputs: boolean;
  };
  /** Animation settings for transformer updates */
  transformerAnimations: {
    layerTransitionDuration: number;
    attentionUpdateDuration: number;
    embeddingUpdateDuration: number;
  };
}

export interface TransformerVisualizationState {
  /** Current transformer instance */
  transformer: Transformer | null;
  /** Current processing step */
  currentStep: number;
  /** Total processing steps */
  totalSteps: number;
  /** Current layer being processed */
  currentLayer: number;
  /** Current attention head being shown */
  currentHead: number;
  /** Processing status */
  isProcessing: boolean;
  /** Input tokens */
  inputTokens: string[];
  /** Output predictions */
  outputPredictions: Array<{ token: string; probability: number; rank: number }>;
}

export class TransformerIntegration {
  private config: TransformerVisualizationConfig;
  private scene: ThreeScene;
  private visualizers: Map<string, MatrixVisualizer> = new Map();
  private state: TransformerVisualizationState;
  private updateInterval: number | null = null;
  private animationQueue: Array<{ type: string; data: any; timestamp: number }> = [];

  constructor(config: TransformerVisualizationConfig) {
    this.config = config;
    
    // Initialize visualization state
    this.state = {
      transformer: null,
      currentStep: 0,
      totalSteps: 0,
      currentLayer: 0,
      currentHead: 0,
      isProcessing: false,
      inputTokens: [],
      outputPredictions: []
    };

    // Initialize Three.js scene
    this.scene = new ThreeScene(config);
    
    // Setup visualizers for different components
    this.initializeVisualizers();
    
    // Start update loop
    if (config.updateFrequency > 0) {
      this.startUpdateLoop();
    }
  }

  private initializeVisualizers(): void {
    const maxInstances = Math.floor(this.config.performance.maxInstances / 4);

    if (this.config.visualizedComponents.attentionWeights) {
      const attentionVisualizer = new MatrixVisualizer(
        this.scene,
        this.createEmptyMatrix(8, 8), // Default attention matrix size
        maxInstances
      );
      this.visualizers.set('attention', attentionVisualizer);
    }

    if (this.config.visualizedComponents.embeddings) {
      const embeddingVisualizer = new MatrixVisualizer(
        this.scene,
        this.createEmptyMatrix(512, 64), // Default embedding dimensions
        maxInstances
      );
      this.visualizers.set('embeddings', embeddingVisualizer);
    }

    if (this.config.visualizedComponents.feedForwardWeights) {
      const feedForwardVisualizer = new MatrixVisualizer(
        this.scene,
        this.createEmptyMatrix(512, 2048), // Default feed-forward dimensions
        maxInstances
      );
      this.visualizers.set('feedforward', feedForwardVisualizer);
    }

    if (this.config.visualizedComponents.layerOutputs) {
      const layerVisualizer = new MatrixVisualizer(
        this.scene,
        this.createEmptyMatrix(6, 512), // Default layer output dimensions
        maxInstances
      );
      this.visualizers.set('layers', layerVisualizer);
    }

    // Setup event listeners
    this.setupVisualizationEvents();
  }

  private createEmptyMatrix(rows: number, cols: number): Matrix {
    return {
      rows,
      cols,
      data: new Float32Array(rows * cols).map(() => Math.random() * 0.1)
    };
  }

  private setupVisualizationEvents(): void {
    this.visualizers.forEach((visualizer, key) => {
      visualizer.addEventListener('block_hover', (event: VisualizationEvent) => {
        this.handleBlockInteraction(key, event);
      });

      visualizer.addEventListener('block_click', (event: VisualizationEvent) => {
        this.handleBlockClick(key, event);
      });

      visualizer.addEventListener('matrix_update', (event: VisualizationEvent) => {
        this.handleMatrixUpdate(key, event);
      });
    });
  }

  private handleBlockInteraction(visualizerType: string, event: VisualizationEvent): void {
    const block = event.data.block as MatrixBlock;
    
    // Create contextual information based on visualizer type
    let contextInfo = '';
    switch (visualizerType) {
      case 'attention':
        contextInfo = `Attention weight from token ${block.col} to token ${block.row}`;
        break;
      case 'embeddings':
        contextInfo = `Embedding dimension ${block.col} for token ${block.row}`;
        break;
      case 'feedforward':
        contextInfo = `Feed-forward weight [${block.row}, ${block.col}]`;
        break;
      case 'layers':
        contextInfo = `Layer ${block.row} output dimension ${block.col}`;
        break;
      default:
        contextInfo = `Matrix element [${block.row}, ${block.col}]`;
    }

    // Update tooltip or info panel
    this.updateInfoDisplay({
      type: visualizerType,
      position: [block.row, block.col],
      value: block.value,
      context: contextInfo,
      timestamp: Date.now()
    });
  }

  private handleBlockClick(visualizerType: string, event: VisualizationEvent): void {
    const block = event.data.block as MatrixBlock;
    
    // Highlight related elements based on interaction
    switch (visualizerType) {
      case 'attention':
        this.highlightAttentionPattern(block.row, block.col);
        break;
      case 'embeddings':
        this.highlightEmbeddingDimension(block.col);
        break;
      case 'layers':
        this.highlightLayerFlow(block.row);
        break;
    }

    // Emit custom event for external listeners
    this.emitIntegrationEvent('block_selected', {
      visualizer: visualizerType,
      block: block,
      timestamp: Date.now()
    });
  }

  private handleMatrixUpdate(visualizerType: string, event: VisualizationEvent): void {
    // Log matrix updates for debugging and analytics
    console.log(`Matrix updated: ${visualizerType}`, {
      size: event.data.matrix ? `${event.data.matrix.rows}x${event.data.matrix.cols}` : 'unknown',
      timestamp: Date.now()
    });
  }

  private highlightAttentionPattern(queryPos: number, keyPos: number): void {
    // Highlight attention flow from query to key
    const attentionVisualizer = this.visualizers.get('attention');
    if (attentionVisualizer) {
      // Create highlighting animation
      this.animationQueue.push({
        type: 'attention_highlight',
        data: { queryPos, keyPos },
        timestamp: Date.now()
      });
    }
  }

  private highlightEmbeddingDimension(dimension: number): void {
    // Highlight specific embedding dimension across all tokens
    const embeddingVisualizer = this.visualizers.get('embeddings');
    if (embeddingVisualizer) {
      this.animationQueue.push({
        type: 'embedding_highlight',
        data: { dimension },
        timestamp: Date.now()
      });
    }
  }

  private highlightLayerFlow(layer: number): void {
    // Highlight data flow through specific transformer layer
    this.animationQueue.push({
      type: 'layer_flow',
      data: { layer },
      timestamp: Date.now()
    });
  }

  private updateInfoDisplay(info: any): void {
    // Update info display (would connect to UI elements)
    const event = new CustomEvent('visualizationInfo', { detail: info });
    window.dispatchEvent(event);
  }

  private emitIntegrationEvent(type: string, data: any): void {
    const event = new CustomEvent('transformerVisualization', {
      detail: { type, data }
    });
    window.dispatchEvent(event);
  }

  private startUpdateLoop(): void {
    this.updateInterval = window.setInterval(() => {
      this.update();
    }, 1000 / this.config.updateFrequency);
  }

  private update(): void {
    // Process animation queue
    this.processAnimationQueue();
    
    // Update transformer processing visualization
    if (this.state.isProcessing && this.state.transformer) {
      this.updateProcessingVisualization();
    }
  }

  private processAnimationQueue(): void {
    const now = Date.now();
    this.animationQueue = this.animationQueue.filter(animation => {
      const age = now - animation.timestamp;
      if (age > 5000) return false; // Remove old animations
      
      // Process animation based on type
      switch (animation.type) {
        case 'attention_highlight':
          this.processAttentionHighlight(animation.data);
          break;
        case 'embedding_highlight':
          this.processEmbeddingHighlight(animation.data);
          break;
        case 'layer_flow':
          this.processLayerFlow(animation.data);
          break;
      }
      
      return true;
    });
  }

  private processAttentionHighlight(_data: any): void {
    // Implementation for attention highlighting animation
  }

  private processEmbeddingHighlight(_data: any): void {
    // Implementation for embedding highlighting animation
  }

  private processLayerFlow(_data: any): void {
    // Implementation for layer flow animation
  }

  private updateProcessingVisualization(): void {
    // Update visualization based on current transformer processing state
    const progress = this.state.currentStep / this.state.totalSteps;
    
    // Update scene theme colors based on processing progress
    const theme = this.scene.getTheme();
    theme.glow.intensity = 1.0 + progress * 0.5;
    this.scene.updateTheme(theme);
  }

  // Public API

  public connectTransformer(transformer: Transformer): void {
    this.state.transformer = transformer;
    
    // Extract transformer configuration
    const config = transformer.getConfig ? transformer.getConfig() : {
      numLayers: 6,
      numHeads: 8,
      hiddenDim: 512,
      vocabularySize: 10000
    };

    // Update visualizers based on transformer architecture
    this.updateVisualizersForTransformer(config);
  }

  private updateVisualizersForTransformer(config: any): void {
    // Update attention visualizer for multi-head attention
    const attentionVisualizer = this.visualizers.get('attention');
    if (attentionVisualizer && config.numHeads) {
      // Create square matrix for attention weights
      const seqLength = 8; // Default sequence length
      const attentionMatrix = this.createEmptyMatrix(seqLength, seqLength);
      attentionVisualizer.updateMatrix(attentionMatrix);
    }

    // Update embedding visualizer
    const embeddingVisualizer = this.visualizers.get('embeddings');
    if (embeddingVisualizer && config.hiddenDim) {
      const embeddingMatrix = this.createEmptyMatrix(32, config.hiddenDim / 16);
      embeddingVisualizer.updateMatrix(embeddingMatrix);
    }

    // Update layer visualizer
    const layerVisualizer = this.visualizers.get('layers');
    if (layerVisualizer && config.numLayers) {
      const layerMatrix = this.createEmptyMatrix(config.numLayers, 64);
      layerVisualizer.updateMatrix(layerMatrix);
    }
  }

  public async visualizeForwardPass(inputText: string): Promise<void> {
    if (!this.state.transformer) {
      throw new Error('No transformer connected');
    }

    this.state.isProcessing = true;
    this.state.currentStep = 0;
    this.state.inputTokens = inputText.split(' ');
    
    try {
      // Tokenize input (simplified)
      const tokens = this.state.inputTokens.map((_, i) => i);
      this.state.totalSteps = this.state.transformer.getConfig ? 
        this.state.transformer.getConfig().numLayers * 3 : 18; // Estimate

      // Process through transformer with visualization
      const result = await this.processWithVisualization(tokens);
      
      // Update output predictions
      this.state.outputPredictions = result.predictions || [];
      
      // Animate results
      await this.animateResults(result);
      
    } catch (error) {
      console.error('Visualization forward pass failed:', error);
    } finally {
      this.state.isProcessing = false;
    }
  }

  private async processWithVisualization(tokens: number[]): Promise<any> {
    // Simulate transformer processing with step-by-step visualization
    const steps = [
      { name: 'embedding', duration: 500 },
      { name: 'positional_encoding', duration: 300 },
      { name: 'attention_layers', duration: 1000 },
      { name: 'feed_forward', duration: 800 },
      { name: 'output_projection', duration: 400 }
    ];

    for (const step of steps) {
      this.state.currentStep++;
      
      // Update visualization for current step
      await this.visualizeProcessingStep(step.name, tokens);
      
      // Animate step transition
      await new Promise(resolve => setTimeout(resolve, step.duration));
    }

    // Return mock results for demonstration
    return {
      tokens: tokens,
      predictions: [
        { token: 'technology', probability: 0.23, rank: 1 },
        { token: 'innovation', probability: 0.19, rank: 2 },
        { token: 'future', probability: 0.15, rank: 3 },
        { token: 'society', probability: 0.12, rank: 4 },
        { token: 'advancement', probability: 0.08, rank: 5 }
      ]
    };
  }

  private async visualizeProcessingStep(stepName: string, tokens: number[]): Promise<void> {
    switch (stepName) {
      case 'embedding':
        await this.visualizeEmbeddingStep(tokens);
        break;
      case 'attention_layers':
        await this.visualizeAttentionStep(tokens);
        break;
      case 'feed_forward':
        await this.visualizeFeedForwardStep();
        break;
      default:
        // Generic visualization step
        break;
    }
  }

  private async visualizeEmbeddingStep(tokens: number[]): Promise<void> {
    const embeddingVisualizer = this.visualizers.get('embeddings');
    if (!embeddingVisualizer) return;

    // Create embedding matrix based on tokens
    const hiddenDim = 32; // Simplified for visualization
    const embeddingMatrix = {
      rows: tokens.length,
      cols: hiddenDim,
      data: new Float32Array(tokens.length * hiddenDim)
    };

    // Fill with mock embedding values
    for (let i = 0; i < embeddingMatrix.data.length; i++) {
      embeddingMatrix.data[i] = (Math.random() - 0.5) * 2;
    }

    await embeddingVisualizer.animateMatrixTransition(
      embeddingMatrix,
      this.config.transformerAnimations.embeddingUpdateDuration / 1000
    );
  }

  private async visualizeAttentionStep(tokens: number[]): Promise<void> {
    const attentionVisualizer = this.visualizers.get('attention');
    if (!attentionVisualizer) return;

    // Create attention weight matrix
    const seqLength = tokens.length;
    const attentionMatrix = {
      rows: seqLength,
      cols: seqLength,
      data: new Float32Array(seqLength * seqLength)
    };

    // Fill with mock attention weights
    for (let i = 0; i < seqLength; i++) {
      for (let j = 0; j < seqLength; j++) {
        // Create realistic attention pattern (higher weights for closer positions)
        const distance = Math.abs(i - j);
        const weight = Math.exp(-distance * 0.5) + Math.random() * 0.1;
        attentionMatrix.data[i * seqLength + j] = weight;
      }
    }

    await attentionVisualizer.animateMatrixTransition(
      attentionMatrix,
      this.config.transformerAnimations.attentionUpdateDuration / 1000
    );
  }

  private async visualizeFeedForwardStep(): Promise<void> {
    const feedForwardVisualizer = this.visualizers.get('feedforward');
    if (!feedForwardVisualizer) return;

    // Create simplified feed-forward weight matrix
    const inputDim = 16;
    const hiddenDim = 64;
    const feedForwardMatrix = {
      rows: inputDim,
      cols: hiddenDim,
      data: new Float32Array(inputDim * hiddenDim)
    };

    // Fill with mock weights
    for (let i = 0; i < feedForwardMatrix.data.length; i++) {
      feedForwardMatrix.data[i] = (Math.random() - 0.5) * 0.5;
    }

    await feedForwardVisualizer.animateMatrixTransition(
      feedForwardMatrix,
      this.config.transformerAnimations.layerTransitionDuration / 1000
    );
  }

  private async animateResults(result: any): Promise<void> {
    // Create results visualization animation
    this.emitIntegrationEvent('processing_complete', {
      predictions: result.predictions,
      processingTime: Date.now(),
      visualizationState: this.getVisualizationSummary()
    });
  }

  public setCurrentAttentionHead(headIndex: number): void {
    this.state.currentHead = headIndex;
    
    // Update attention visualization for specific head
    const attentionVisualizer = this.visualizers.get('attention');
    if (attentionVisualizer) {
      // Would implement head-specific visualization here
    }
  }

  public setCurrentLayer(layerIndex: number): void {
    this.state.currentLayer = layerIndex;
    
    // Update layer-specific visualizations
    this.emitIntegrationEvent('layer_changed', {
      layer: layerIndex,
      timestamp: Date.now()
    });
  }

  public getVisualizationSummary(): any {
    return {
      state: this.state,
      visualizers: Array.from(this.visualizers.keys()),
      performance: this.scene.getMetrics(),
      config: this.config
    };
  }

  public getVisualizerByType(type: string): MatrixVisualizer | null {
    return this.visualizers.get(type) || null;
  }

  public updateVisualizationConfig(newConfig: Partial<TransformerVisualizationConfig>): void {
    Object.assign(this.config, newConfig);
    
    // Update scene configuration
    this.scene.updateTheme(newConfig as any);
    
    // Update visualizers
    this.visualizers.forEach((_visualizer) => {
      // Update visualizer configurations
    });
  }

  public dispose(): void {
    // Stop update loop
    if (this.updateInterval) {
      clearInterval(this.updateInterval);
    }

    // Dispose all visualizers
    this.visualizers.forEach((visualizer) => {
      visualizer.dispose();
    });
    this.visualizers.clear();

    // Dispose scene
    this.scene.dispose();

    // Clear state
    this.state.transformer = null;
    this.animationQueue.length = 0;
  }
}