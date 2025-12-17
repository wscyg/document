/**
 * MatrixVisualizer: 2.5D Matrix Block Rendering with Cyberpunk Aesthetics
 * Handles efficient instanced rendering of large matrices with interactive features
 */
import { ThreeScene } from './ThreeScene.js';
import { VisualizationState } from '../types/visualization.js';
import { Matrix } from '../types/index.js';
export declare class MatrixVisualizer {
    private scene;
    private state;
    private instancedMesh;
    private baseGeometry;
    private shaderMaterial;
    private instancePositions;
    private instanceScales;
    private instanceColors;
    private instanceValues;
    private instanceGlows;
    private raycaster;
    private mouse;
    private hoveredBlock;
    private gsapTimeline;
    private animationQueue;
    private maxInstances;
    private currentInstances;
    private frustum;
    private cameraMatrix;
    private eventListeners;
    constructor(scene: ThreeScene, initialMatrix: Matrix, maxInstances?: number);
    private initializeState;
    private createMatrixBlocks;
    private getValueColor;
    private createGeometry;
    private createMaterial;
    private createInstancedMesh;
    private initializeInteractionSystem;
    private setupLOD;
    private updateHover;
    private handleClick;
    private updateBlockGlow;
    private animateBlockClick;
    private startUpdateLoop;
    private update;
    private processAnimations;
    private performFrustumCulling;
    private updatePerformanceMetrics;
    updateMatrix(newMatrix: Matrix): void;
    private updateInstanceAttributes;
    animateMatrixTransition(newMatrix: Matrix, duration?: number): Promise<void>;
    getState(): VisualizationState;
    addEventListener(event: string, callback: Function): void;
    removeEventListener(event: string, callback: Function): void;
    private emitEvent;
    dispose(): void;
}
