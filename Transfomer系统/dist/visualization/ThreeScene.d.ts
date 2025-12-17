/**
 * Three.js scene setup with isometric camera and cyberpunk environment
 */
import * as THREE from 'three';
import { VisualizationConfig, CyberpunkTheme, VisualizationMetrics } from '../types/visualization.js';
export declare class ThreeScene {
    private scene;
    private camera;
    private renderer;
    private container;
    private config;
    private theme;
    private stats;
    private ambientLight;
    private directionalLight;
    private pointLight;
    private gridHelper;
    private fog;
    private renderTarget;
    private clock;
    private animationId;
    constructor(config: VisualizationConfig);
    private createCyberpunkTheme;
    private initializeMetrics;
    private setupRenderer;
    private setupCamera;
    private setupCameraControls;
    private updateCameraPosition;
    private smoothCameraTransition;
    private setupLighting;
    private setupEnvironment;
    private createBackgroundGradient;
    private setupPostProcessing;
    private startRenderLoop;
    private animateLights;
    private updateMetrics;
    private render;
    private handleResize;
    getScene(): THREE.Scene;
    getCamera(): THREE.PerspectiveCamera;
    getRenderer(): THREE.WebGLRenderer;
    getTheme(): CyberpunkTheme;
    getMetrics(): VisualizationMetrics;
    updateTheme(newTheme: Partial<CyberpunkTheme>): void;
    setCameraPosition(position: THREE.Vector3, target: THREE.Vector3): void;
    enableShadows(enabled: boolean): void;
    dispose(): void;
}
