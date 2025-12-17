/**
 * 2.5D Matrix Visualization System - Main Export Module
 * Complete Three.js based visualization system with cyberpunk aesthetics
 */
export { ThreeScene } from './ThreeScene.js';
export { MatrixVisualizer } from './MatrixVisualizer.js';
export { TransformerIntegration } from './TransformerIntegration.js';
export * from '../types/visualization.js';
export declare function createCyberpunkVisualizationConfig(container: HTMLElement, matrixSize?: {
    rows: number;
    cols: number;
}): {
    container: HTMLElement;
    matrixSize: {
        rows: number;
        cols: number;
    };
    theme: "cyberpunk";
    performance: {
        maxInstances: number;
        useLOD: boolean;
        enableShadows: boolean;
    };
    animation: {
        enableAnimations: boolean;
        transitionSpeed: number;
        glowIntensity: number;
    };
};
export declare function createTransformerVisualizationConfig(container: HTMLElement, _transformerConfig?: any): {
    updateFrequency: number;
    visualizedComponents: {
        attentionWeights: boolean;
        embeddings: boolean;
        feedForwardWeights: boolean;
        layerOutputs: boolean;
    };
    transformerAnimations: {
        layerTransitionDuration: number;
        attentionUpdateDuration: number;
        embeddingUpdateDuration: number;
    };
    container: HTMLElement;
    matrixSize: {
        rows: number;
        cols: number;
    };
    theme: "cyberpunk";
    performance: {
        maxInstances: number;
        useLOD: boolean;
        enableShadows: boolean;
    };
    animation: {
        enableAnimations: boolean;
        transitionSpeed: number;
        glowIntensity: number;
    };
};
export declare function createMatrixVisualization(container: HTMLElement, initialMatrix?: any, options?: {
    theme?: 'cyberpunk' | 'matrix' | 'neon';
    maxInstances?: number;
    enableAnimations?: boolean;
    enableInteractions?: boolean;
}): Promise<{
    scene: import("./ThreeScene.js").ThreeScene;
    visualizer: import("./MatrixVisualizer.js").MatrixVisualizer;
    config: {
        container: HTMLElement;
        matrixSize: {
            rows: number;
            cols: number;
        };
        theme: "cyberpunk";
        performance: {
            maxInstances: number;
            useLOD: boolean;
            enableShadows: boolean;
        };
        animation: {
            enableAnimations: boolean;
            transitionSpeed: number;
            glowIntensity: number;
        };
    };
    updateMatrix: (newMatrix: any) => void;
    animateTransition: (newMatrix: any, duration?: number) => Promise<void>;
    dispose: () => void;
}>;
export declare function createTransformerVisualization(container: HTMLElement, transformer?: any, options?: {
    updateFrequency?: number;
    enableRealTime?: boolean;
    components?: string[];
}): Promise<{
    integration: import("./TransformerIntegration.js").TransformerIntegration;
    config: {
        updateFrequency: number;
        visualizedComponents: {
            attentionWeights: boolean;
            embeddings: boolean;
            feedForwardWeights: boolean;
            layerOutputs: boolean;
        };
        transformerAnimations: {
            layerTransitionDuration: number;
            attentionUpdateDuration: number;
            embeddingUpdateDuration: number;
        };
        container: HTMLElement;
        matrixSize: {
            rows: number;
            cols: number;
        };
        theme: "cyberpunk";
        performance: {
            maxInstances: number;
            useLOD: boolean;
            enableShadows: boolean;
        };
        animation: {
            enableAnimations: boolean;
            transitionSpeed: number;
            glowIntensity: number;
        };
    };
    connectTransformer: (t: any) => void;
    visualizeForwardPass: (input: string) => Promise<void>;
    setAttentionHead: (head: number) => void;
    setLayer: (layer: number) => void;
    getState: () => any;
    dispose: () => void;
}>;
export declare const VERSION = "1.0.0";
export declare const BUILD_DATE: string;
export declare const debug: {
    logVisualizationState: (visualizer: any) => void;
    measurePerformance: (scene: any) => any;
    exportVisualizationData: (integration: any) => void;
};
export declare function checkWebGLSupport(): {
    supported: boolean;
    version: string;
    extensions: string[];
    limitations?: string[];
};
export declare const optimization: {
    calculateOptimalInstanceCount: () => number;
    getRecommendedLODSettings: () => {
        enableLOD: boolean | 0;
        distances: number[];
        enableShadows: boolean;
        maxInstances: number;
    };
};
