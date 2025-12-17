/**
 * 2.5D Matrix Visualization System - Main Export Module
 * Complete Three.js based visualization system with cyberpunk aesthetics
 */
// Core visualization components
export { ThreeScene } from './ThreeScene.js';
export { MatrixVisualizer } from './MatrixVisualizer.js';
export { TransformerIntegration } from './TransformerIntegration.js';
// Type definitions
export * from '../types/visualization.js';
// Utility functions for creating visualization configurations
export function createCyberpunkVisualizationConfig(container, matrixSize = { rows: 16, cols: 16 }) {
    return {
        container,
        matrixSize,
        theme: 'cyberpunk',
        performance: {
            maxInstances: 65536,
            useLOD: true,
            enableShadows: false
        },
        animation: {
            enableAnimations: true,
            transitionSpeed: 1.0,
            glowIntensity: 1.0
        }
    };
}
export function createTransformerVisualizationConfig(container, _transformerConfig) {
    return {
        ...createCyberpunkVisualizationConfig(container),
        updateFrequency: 30, // 30 FPS updates
        visualizedComponents: {
            attentionWeights: true,
            embeddings: true,
            feedForwardWeights: true,
            layerOutputs: true
        },
        transformerAnimations: {
            layerTransitionDuration: 1000,
            attentionUpdateDuration: 800,
            embeddingUpdateDuration: 600
        }
    };
}
// Factory function for quick setup
export async function createMatrixVisualization(container, initialMatrix, options = {}) {
    const config = createCyberpunkVisualizationConfig(container);
    // Apply options
    if (options.theme)
        config.theme = options.theme;
    if (options.maxInstances)
        config.performance.maxInstances = options.maxInstances;
    if (options.enableAnimations !== undefined)
        config.animation.enableAnimations = options.enableAnimations;
    // Create scene
    const scene = new (await import('./ThreeScene.js')).ThreeScene(config);
    // Create matrix visualizer
    const matrix = initialMatrix || {
        rows: config.matrixSize.rows,
        cols: config.matrixSize.cols,
        data: new Float32Array(config.matrixSize.rows * config.matrixSize.cols)
            .map(() => Math.random())
    };
    const visualizer = new (await import('./MatrixVisualizer.js')).MatrixVisualizer(scene, matrix, config.performance.maxInstances);
    return {
        scene,
        visualizer,
        config,
        // Convenience methods
        updateMatrix: (newMatrix) => visualizer.updateMatrix(newMatrix),
        animateTransition: (newMatrix, duration) => visualizer.animateMatrixTransition(newMatrix, duration),
        dispose: () => {
            visualizer.dispose();
            scene.dispose();
        }
    };
}
// Factory function for transformer integration
export async function createTransformerVisualization(container, transformer, options = {}) {
    const config = createTransformerVisualizationConfig(container);
    // Apply options
    if (options.updateFrequency)
        config.updateFrequency = options.updateFrequency;
    if (options.components) {
        // Reset all to false, then enable specified components
        Object.keys(config.visualizedComponents).forEach(key => {
            config.visualizedComponents[key] = false;
        });
        options.components.forEach(component => {
            if (component in config.visualizedComponents) {
                config.visualizedComponents[component] = true;
            }
        });
    }
    const integration = new (await import('./TransformerIntegration.js')).TransformerIntegration(config);
    if (transformer) {
        integration.connectTransformer(transformer);
    }
    return {
        integration,
        config,
        // Convenience methods
        connectTransformer: (t) => integration.connectTransformer(t),
        visualizeForwardPass: (input) => integration.visualizeForwardPass(input),
        setAttentionHead: (head) => integration.setCurrentAttentionHead(head),
        setLayer: (layer) => integration.setCurrentLayer(layer),
        getState: () => integration.getVisualizationSummary(),
        dispose: () => integration.dispose()
    };
}
// Version and build info
export const VERSION = '1.0.0';
export const BUILD_DATE = new Date().toISOString();
// Debug utilities
export const debug = {
    logVisualizationState: (visualizer) => {
        console.log('Matrix Visualizer State:', {
            state: visualizer.getState(),
            timestamp: Date.now()
        });
    },
    measurePerformance: (scene) => {
        const metrics = scene.getMetrics();
        console.table(metrics);
        return metrics;
    },
    exportVisualizationData: (integration) => {
        const summary = integration.getVisualizationSummary();
        const blob = new Blob([JSON.stringify(summary, null, 2)], { type: 'application/json' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `visualization-data-${Date.now()}.json`;
        a.click();
        URL.revokeObjectURL(url);
    }
};
// WebGL compatibility check
export function checkWebGLSupport() {
    try {
        const canvas = document.createElement('canvas');
        const gl = canvas.getContext('webgl2') || canvas.getContext('webgl');
        if (!gl) {
            return {
                supported: false,
                version: 'none',
                extensions: [],
                limitations: ['WebGL not supported by this browser/device']
            };
        }
        const version = gl.getParameter(gl.VERSION);
        const extensions = gl.getSupportedExtensions() || [];
        const limitations = [];
        // Check for important extensions
        if (!extensions.includes('OES_element_index_uint')) {
            limitations.push('Large matrix support limited (no OES_element_index_uint)');
        }
        if (!extensions.includes('ANGLE_instanced_arrays') && !gl.getExtension('WEBGL_multi_draw')) {
            limitations.push('Instanced rendering may not be available');
        }
        const maxTextureSize = gl.getParameter(gl.MAX_TEXTURE_SIZE);
        if (maxTextureSize < 4096) {
            limitations.push(`Maximum texture size limited to ${maxTextureSize}px`);
        }
        return {
            supported: true,
            version,
            extensions,
            limitations: limitations.length > 0 ? limitations : undefined
        };
    }
    catch (error) {
        return {
            supported: false,
            version: 'error',
            extensions: [],
            limitations: [`WebGL check failed: ${error}`]
        };
    }
}
// Performance optimization utilities
export const optimization = {
    // Calculate optimal instance count based on device capabilities
    calculateOptimalInstanceCount: () => {
        const gpu = checkWebGLSupport();
        if (!gpu.supported)
            return 256;
        // Rough heuristic based on device capabilities
        const baseInstanceCount = 16384;
        let multiplier = 1;
        // Increase for high-end devices
        if (gpu.extensions.includes('EXT_disjoint_timer_query'))
            multiplier *= 2;
        if (gpu.extensions.includes('WEBGL_compressed_texture_s3tc'))
            multiplier *= 1.5;
        // Decrease for mobile devices
        if (/Mobi|Android/i.test(navigator.userAgent))
            multiplier *= 0.5;
        return Math.floor(baseInstanceCount * multiplier);
    },
    // Get recommended LOD settings
    getRecommendedLODSettings: () => {
        const isMobile = /Mobi|Android/i.test(navigator.userAgent);
        const isLowPower = navigator.hardwareConcurrency && navigator.hardwareConcurrency < 4;
        return {
            enableLOD: isMobile || isLowPower,
            distances: isMobile ? [20, 40, 80] : [50, 100, 200],
            enableShadows: !isMobile && !isLowPower,
            maxInstances: isMobile ? 4096 : 32768
        };
    }
};
console.log(`🚀 Matrix Visualization System v${VERSION} loaded`);
console.log(`📊 WebGL Support:`, checkWebGLSupport().supported ? '✅' : '❌');
console.log(`⚡ Recommended max instances:`, optimization.calculateOptimalInstanceCount());
