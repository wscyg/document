/**
 * Type definitions for 3D visualization system
 */
import * as THREE from 'three';
import { Matrix } from './index.js';
export interface VisualizationConfig {
    /** Canvas container element */
    container: HTMLElement;
    /** Matrix dimensions for visualization */
    matrixSize: {
        rows: number;
        cols: number;
    };
    /** Visualization theme */
    theme: 'cyberpunk' | 'matrix' | 'neon';
    /** Performance settings */
    performance: {
        maxInstances: number;
        useLOD: boolean;
        enableShadows: boolean;
    };
    /** Animation settings */
    animation: {
        enableAnimations: boolean;
        transitionSpeed: number;
        glowIntensity: number;
    };
}
export interface MatrixBlock {
    /** Position in 3D space */
    position: THREE.Vector3;
    /** Matrix row index */
    row: number;
    /** Matrix column index */
    col: number;
    /** Current value */
    value: number;
    /** Visual properties */
    visual: {
        color: THREE.Color;
        height: number;
        glowIntensity: number;
        isHighlighted: boolean;
    };
    /** Animation state */
    animation: {
        targetHeight: number;
        targetColor: THREE.Color;
        animationProgress: number;
    };
}
export interface HoverInfo {
    /** Block being hovered */
    block: MatrixBlock | null;
    /** Mouse position */
    mousePosition: THREE.Vector2;
    /** Tooltip content */
    content: {
        value: number;
        position: string;
        metadata?: string;
    } | null;
}
export interface CyberpunkTheme {
    /** Primary colors */
    colors: {
        primary: THREE.Color;
        secondary: THREE.Color;
        accent: THREE.Color;
        background: THREE.Color;
        grid: THREE.Color;
    };
    /** Material properties */
    materials: {
        emissiveIntensity: number;
        roughness: number;
        metalness: number;
        transmission: number;
    };
    /** Glow effects */
    glow: {
        intensity: number;
        radius: number;
        color: THREE.Color;
    };
}
export interface VisualizationState {
    /** Current matrix being displayed */
    currentMatrix: Matrix;
    /** All matrix blocks */
    blocks: MatrixBlock[];
    /** Camera state */
    camera: {
        position: THREE.Vector3;
        target: THREE.Vector3;
        zoom: number;
    };
    /** Hover state */
    hover: HoverInfo;
    /** Animation queue */
    animations: VisualizationAnimation[];
    /** Performance metrics */
    performance: {
        fps: number;
        renderTime: number;
        triangleCount: number;
    };
}
export interface VisualizationAnimation {
    /** Unique animation ID */
    id: string;
    /** Animation type */
    type: 'matrix_update' | 'highlight' | 'camera_move' | 'color_change';
    /** Target blocks or camera */
    targets: MatrixBlock[] | 'camera';
    /** Animation parameters */
    params: {
        duration: number;
        easing: string;
        delay?: number;
    };
    /** Animation data */
    data: any;
    /** Current progress [0-1] */
    progress: number;
    /** Animation status */
    status: 'pending' | 'running' | 'completed' | 'cancelled';
}
export interface ShaderUniforms {
    /** Time for animations */
    u_time: THREE.Uniform<number>;
    /** Mouse position */
    u_mouse: THREE.Uniform<THREE.Vector2>;
    /** Glow intensity */
    u_glowIntensity: THREE.Uniform<number>;
    /** Primary color */
    u_primaryColor: THREE.Uniform<THREE.Color>;
    /** Secondary color */
    u_secondaryColor: THREE.Uniform<THREE.Color>;
    /** Matrix value */
    u_value: THREE.Uniform<number>;
    /** Highlight state */
    u_highlighted: THREE.Uniform<boolean>;
    /** Animation progress */
    u_animationProgress: THREE.Uniform<number>;
}
export interface RaycastResult {
    /** Intersected block */
    block: MatrixBlock | null;
    /** Intersection point */
    point: THREE.Vector3 | null;
    /** Distance from camera */
    distance: number;
    /** Face normal */
    normal: THREE.Vector3 | null;
}
export interface VisualizationEvent {
    /** Event type */
    type: 'block_hover' | 'block_click' | 'matrix_update' | 'animation_complete';
    /** Event data */
    data: {
        block?: MatrixBlock;
        matrix?: Matrix;
        animation?: VisualizationAnimation;
        mouse?: THREE.Vector2;
    };
    /** Timestamp */
    timestamp: number;
}
export interface VisualizationMetrics {
    /** Rendering performance */
    performance: {
        fps: number;
        frameTime: number;
        drawCalls: number;
        triangles: number;
        geometries: number;
        textures: number;
    };
    /** Memory usage */
    memory: {
        geometries: number;
        textures: number;
        total: number;
    };
    /** Interaction stats */
    interaction: {
        hoveredBlocks: number;
        clickedBlocks: number;
        animationsActive: number;
    };
}
export interface LODConfig {
    /** Distance thresholds for level of detail */
    distances: number[];
    /** Geometry complexity levels */
    geometryLevels: {
        high: THREE.BufferGeometry;
        medium: THREE.BufferGeometry;
        low: THREE.BufferGeometry;
    };
    /** Material quality levels */
    materialLevels: {
        high: THREE.Material;
        medium: THREE.Material;
        low: THREE.Material;
    };
}
