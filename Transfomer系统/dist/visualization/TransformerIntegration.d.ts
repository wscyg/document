/**
 * TransformerIntegration: Bridge between Transformer Engine and 2.5D Visualization
 * Provides real-time data binding and synchronized updates
 */
import { Transformer } from '../transformer/index.js';
import { MatrixVisualizer } from './MatrixVisualizer.js';
import { VisualizationConfig } from '../types/visualization.js';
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
    outputPredictions: Array<{
        token: string;
        probability: number;
        rank: number;
    }>;
}
export declare class TransformerIntegration {
    private config;
    private scene;
    private visualizers;
    private state;
    private updateInterval;
    private animationQueue;
    constructor(config: TransformerVisualizationConfig);
    private initializeVisualizers;
    private createEmptyMatrix;
    private setupVisualizationEvents;
    private handleBlockInteraction;
    private handleBlockClick;
    private handleMatrixUpdate;
    private highlightAttentionPattern;
    private highlightEmbeddingDimension;
    private highlightLayerFlow;
    private updateInfoDisplay;
    private emitIntegrationEvent;
    private startUpdateLoop;
    private update;
    private processAnimationQueue;
    private processAttentionHighlight;
    private processEmbeddingHighlight;
    private processLayerFlow;
    private updateProcessingVisualization;
    connectTransformer(transformer: Transformer): void;
    private updateVisualizersForTransformer;
    visualizeForwardPass(inputText: string): Promise<void>;
    private processWithVisualization;
    private visualizeProcessingStep;
    private visualizeEmbeddingStep;
    private visualizeAttentionStep;
    private visualizeFeedForwardStep;
    private animateResults;
    setCurrentAttentionHead(headIndex: number): void;
    setCurrentLayer(layerIndex: number): void;
    getVisualizationSummary(): any;
    getVisualizerByType(type: string): MatrixVisualizer | null;
    updateVisualizationConfig(newConfig: Partial<TransformerVisualizationConfig>): void;
    dispose(): void;
}
