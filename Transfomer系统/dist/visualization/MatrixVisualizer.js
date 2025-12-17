/**
 * MatrixVisualizer: 2.5D Matrix Block Rendering with Cyberpunk Aesthetics
 * Handles efficient instanced rendering of large matrices with interactive features
 */
import * as THREE from 'three';
import { gsap } from 'gsap';
// Load shader source files
const vertexShaderSource = `
// Shader source would be loaded here - using inline for demo
attribute vec3 position;
attribute vec3 normal;
attribute vec2 uv;
attribute vec3 instancePosition;
attribute vec3 instanceScale;
attribute vec4 instanceColor;
attribute float instanceValue;
attribute float instanceGlow;

uniform mat4 modelMatrix;
uniform mat4 viewMatrix;
uniform mat4 projectionMatrix;
uniform mat3 normalMatrix;
uniform float u_time;
uniform vec2 u_mouse;
uniform float u_glowIntensity;

varying vec3 vWorldPosition;
varying vec3 vNormal;
varying vec2 vUv;
varying vec4 vInstanceColor;
varying float vInstanceGlow;
varying float vPulse;

void main() {
  vec3 transformedPosition = position * instanceScale + instancePosition;
  float pulse = 0.5 + 0.5 * sin(u_time * 2.0 + length(instancePosition.xz) * 0.1);
  transformedPosition.y += pulse * instanceGlow * 0.2;
  
  vec4 worldPosition = modelMatrix * vec4(transformedPosition, 1.0);
  vWorldPosition = worldPosition.xyz;
  vNormal = normalize(normalMatrix * normal);
  vUv = uv;
  vInstanceColor = instanceColor;
  vInstanceGlow = instanceGlow * u_glowIntensity;
  vPulse = pulse;
  
  gl_Position = projectionMatrix * viewMatrix * worldPosition;
}
`;
const fragmentShaderSource = `
precision highp float;

varying vec3 vWorldPosition;
varying vec3 vNormal;
varying vec2 vUv;
varying vec4 vInstanceColor;
varying float vInstanceGlow;
varying float vPulse;

uniform float u_time;
uniform vec3 u_primaryColor;
uniform vec3 u_accentColor;
uniform vec3 u_fogColor;
uniform float u_fogNear;
uniform float u_fogFar;

void main() {
  vec3 normal = normalize(vNormal);
  vec3 viewDir = normalize(cameraPosition - vWorldPosition);
  
  // Rim lighting for cyberpunk glow
  float rim = 1.0 - max(0.0, dot(normal, viewDir));
  float rimGlow = pow(rim, 2.0) * vInstanceGlow;
  
  vec3 neonColor = mix(u_primaryColor, u_accentColor, vInstanceGlow);
  neonColor += rimGlow * u_accentColor;
  neonColor *= (1.0 + vPulse * 0.3);
  
  // Fog calculation
  float distance = length(vWorldPosition - cameraPosition);
  float fogFactor = clamp((distance - u_fogNear) / (u_fogFar - u_fogNear), 0.0, 1.0);
  vec3 finalColor = mix(neonColor, u_fogColor, fogFactor);
  
  float alpha = 0.8 + vInstanceGlow * 0.2;
  gl_FragColor = vec4(finalColor, alpha);
}
`;
export class MatrixVisualizer {
    constructor(scene, initialMatrix, maxInstances = 1048576) {
        this.hoveredBlock = null;
        this.animationQueue = [];
        this.currentInstances = 0;
        // Event system
        this.eventListeners = new Map();
        this.scene = scene;
        this.maxInstances = maxInstances;
        // Initialize state
        this.initializeState(initialMatrix);
        // Setup rendering components
        this.createGeometry();
        this.createMaterial();
        this.createInstancedMesh();
        // Initialize interaction system
        this.initializeInteractionSystem();
        // Setup LOD system
        this.setupLOD();
        // Initialize GSAP timeline
        this.gsapTimeline = gsap.timeline({ paused: true });
        // Setup frustum culling
        this.frustum = new THREE.Frustum();
        this.cameraMatrix = new THREE.Matrix4();
        // Add to scene
        this.scene.getScene().add(this.instancedMesh);
        // Start update loop
        this.startUpdateLoop();
    }
    initializeState(matrix) {
        this.state = {
            currentMatrix: matrix,
            blocks: this.createMatrixBlocks(matrix),
            camera: {
                position: new THREE.Vector3(),
                target: new THREE.Vector3(),
                zoom: 1.0
            },
            hover: {
                block: null,
                mousePosition: new THREE.Vector2(),
                content: null
            },
            animations: [],
            performance: {
                fps: 60,
                renderTime: 0,
                triangleCount: 0
            }
        };
    }
    createMatrixBlocks(matrix) {
        const blocks = [];
        const centerX = (matrix.cols - 1) / 2;
        const centerZ = (matrix.rows - 1) / 2;
        for (let row = 0; row < matrix.rows; row++) {
            for (let col = 0; col < matrix.cols; col++) {
                const value = matrix.data[row * matrix.cols + col];
                const normalizedValue = Math.abs(value) / Math.max(...matrix.data.map(Math.abs));
                const block = {
                    position: new THREE.Vector3((col - centerX) * 1.2, 0, (row - centerZ) * 1.2),
                    row,
                    col,
                    value,
                    visual: {
                        color: this.getValueColor(normalizedValue),
                        height: 0.5 + normalizedValue * 2.0,
                        glowIntensity: normalizedValue,
                        isHighlighted: false
                    },
                    animation: {
                        targetHeight: 0.5 + normalizedValue * 2.0,
                        targetColor: this.getValueColor(normalizedValue),
                        animationProgress: 0
                    }
                };
                blocks.push(block);
            }
        }
        return blocks;
    }
    getValueColor(normalizedValue) {
        // Create cyberpunk color gradient based on value
        const theme = this.scene.getTheme();
        if (normalizedValue < 0.3) {
            return theme.colors.primary.clone();
        }
        else if (normalizedValue < 0.7) {
            return new THREE.Color().lerpColors(theme.colors.primary, theme.colors.secondary, (normalizedValue - 0.3) / 0.4);
        }
        else {
            return new THREE.Color().lerpColors(theme.colors.secondary, theme.colors.accent, (normalizedValue - 0.7) / 0.3);
        }
    }
    createGeometry() {
        // Create base geometry for matrix blocks (rounded cube with details)
        this.baseGeometry = new THREE.BoxGeometry(0.8, 1.0, 0.8, 2, 4, 2);
        // Add beveled edges for cyberpunk aesthetic
        const positionAttribute = this.baseGeometry.attributes.position;
        const positions = positionAttribute.array;
        for (let i = 0; i < positions.length; i += 3) {
            const x = positions[i];
            const z = positions[i + 2];
            // Apply subtle bevel by scaling edge vertices
            const edgeFactor = 0.95;
            if (Math.abs(x) > 0.3)
                positions[i] *= edgeFactor;
            if (Math.abs(z) > 0.3)
                positions[i + 2] *= edgeFactor;
        }
        this.baseGeometry.computeVertexNormals();
        this.baseGeometry.computeBoundingSphere();
    }
    createMaterial() {
        const theme = this.scene.getTheme();
        this.shaderMaterial = new THREE.ShaderMaterial({
            vertexShader: vertexShaderSource,
            fragmentShader: fragmentShaderSource,
            uniforms: {
                u_time: { value: 0 },
                u_mouse: { value: new THREE.Vector2() },
                u_glowIntensity: { value: 1.0 },
                u_primaryColor: { value: theme.colors.primary },
                u_secondaryColor: { value: theme.colors.secondary },
                u_accentColor: { value: theme.colors.accent },
                u_fogColor: { value: theme.colors.background },
                u_fogNear: { value: 50.0 },
                u_fogFar: { value: 200.0 }
            },
            transparent: true,
            side: THREE.DoubleSide,
            blending: THREE.AdditiveBlending,
            depthWrite: false
        });
    }
    createInstancedMesh() {
        this.instancedMesh = new THREE.InstancedMesh(this.baseGeometry, this.shaderMaterial, this.maxInstances);
        // Create instance attributes
        const instanceCount = Math.min(this.state.blocks.length, this.maxInstances);
        this.currentInstances = instanceCount;
        // Position attribute (x, y, z for each instance)
        const positions = new Float32Array(instanceCount * 3);
        // Scale attribute (x, y, z scale for each instance)
        const scales = new Float32Array(instanceCount * 3);
        // Color attribute (r, g, b, a for each instance)
        const colors = new Float32Array(instanceCount * 4);
        // Value attribute (single float for each instance)
        const values = new Float32Array(instanceCount);
        // Glow attribute (single float for each instance)
        const glows = new Float32Array(instanceCount);
        // Populate instance data
        for (let i = 0; i < instanceCount; i++) {
            const block = this.state.blocks[i];
            // Position
            positions[i * 3] = block.position.x;
            positions[i * 3 + 1] = block.position.y;
            positions[i * 3 + 2] = block.position.z;
            // Scale
            scales[i * 3] = 1.0;
            scales[i * 3 + 1] = block.visual.height;
            scales[i * 3 + 2] = 1.0;
            // Color
            colors[i * 4] = block.visual.color.r;
            colors[i * 4 + 1] = block.visual.color.g;
            colors[i * 4 + 2] = block.visual.color.b;
            colors[i * 4 + 3] = 1.0;
            // Value
            values[i] = block.value;
            // Glow
            glows[i] = block.visual.glowIntensity;
        }
        // Create buffer attributes
        this.instancePositions = new THREE.InstancedBufferAttribute(positions, 3);
        this.instanceScales = new THREE.InstancedBufferAttribute(scales, 3);
        this.instanceColors = new THREE.InstancedBufferAttribute(colors, 4);
        this.instanceValues = new THREE.InstancedBufferAttribute(values, 1);
        this.instanceGlows = new THREE.InstancedBufferAttribute(glows, 1);
        // Add attributes to geometry
        this.baseGeometry.setAttribute('instancePosition', this.instancePositions);
        this.baseGeometry.setAttribute('instanceScale', this.instanceScales);
        this.baseGeometry.setAttribute('instanceColor', this.instanceColors);
        this.baseGeometry.setAttribute('instanceValue', this.instanceValues);
        this.baseGeometry.setAttribute('instanceGlow', this.instanceGlows);
        // Set instance count
        this.instancedMesh.count = instanceCount;
        // Enable frustum culling
        this.instancedMesh.frustumCulled = true;
    }
    initializeInteractionSystem() {
        this.raycaster = new THREE.Raycaster();
        this.mouse = new THREE.Vector2();
        const container = this.scene.getRenderer().domElement;
        // Mouse move handler
        container.addEventListener('mousemove', (event) => {
            const rect = container.getBoundingClientRect();
            this.mouse.x = ((event.clientX - rect.left) / rect.width) * 2 - 1;
            this.mouse.y = -((event.clientY - rect.top) / rect.height) * 2 + 1;
            this.updateHover();
        });
        // Click handler
        container.addEventListener('click', (_event) => {
            this.handleClick();
        });
        // Touch handlers for mobile
        container.addEventListener('touchstart', (event) => {
            event.preventDefault();
            const touch = event.touches[0];
            const rect = container.getBoundingClientRect();
            this.mouse.x = ((touch.clientX - rect.left) / rect.width) * 2 - 1;
            this.mouse.y = -((touch.clientY - rect.top) / rect.height) * 2 + 1;
            this.handleClick();
        });
    }
    setupLOD() {
        // Create different levels of detail for performance optimization
        // const highDetailGeometry = this.baseGeometry;
        // const mediumDetailGeometry = new THREE.BoxGeometry(0.8, 1.0, 0.8, 1, 2, 1);
        // const lowDetailGeometry = new THREE.BoxGeometry(0.8, 1.0, 0.8, 1, 1, 1);
        // Setup LOD configuration for performance optimization
        // Implementation will be added in future updates
        console.log('LOD setup initialized');
    }
    updateHover() {
        // Raycast to find hovered block
        const camera = this.scene.getCamera();
        this.raycaster.setFromCamera(this.mouse, camera);
        const intersects = this.raycaster.intersectObject(this.instancedMesh);
        if (intersects.length > 0) {
            const intersection = intersects[0];
            const instanceId = intersection.instanceId;
            if (instanceId !== undefined && instanceId < this.state.blocks.length) {
                const block = this.state.blocks[instanceId];
                if (this.hoveredBlock !== block) {
                    // Clear previous hover
                    if (this.hoveredBlock) {
                        this.hoveredBlock.visual.isHighlighted = false;
                        this.updateBlockGlow(this.hoveredBlock, this.hoveredBlock.visual.glowIntensity);
                    }
                    // Set new hover
                    this.hoveredBlock = block;
                    block.visual.isHighlighted = true;
                    this.updateBlockGlow(block, Math.min(block.visual.glowIntensity + 0.5, 1.0));
                    // Update hover state
                    this.state.hover = {
                        block: block,
                        mousePosition: this.mouse.clone(),
                        content: {
                            value: block.value,
                            position: `[${block.row}, ${block.col}]`,
                            metadata: `Glow: ${block.visual.glowIntensity.toFixed(2)}`
                        }
                    };
                    this.emitEvent('block_hover', { block, mouse: this.mouse });
                }
            }
        }
        else {
            if (this.hoveredBlock) {
                this.hoveredBlock.visual.isHighlighted = false;
                this.updateBlockGlow(this.hoveredBlock, this.hoveredBlock.visual.glowIntensity);
                this.hoveredBlock = null;
                this.state.hover = {
                    block: null,
                    mousePosition: this.mouse.clone(),
                    content: null
                };
            }
        }
        // Update shader mouse uniform
        this.shaderMaterial.uniforms.u_mouse.value.copy(this.mouse);
    }
    handleClick() {
        if (this.hoveredBlock) {
            this.emitEvent('block_click', {
                block: this.hoveredBlock,
                mouse: this.mouse
            });
            // Animate click effect
            this.animateBlockClick(this.hoveredBlock);
        }
    }
    updateBlockGlow(block, glow) {
        const index = this.state.blocks.indexOf(block);
        if (index >= 0 && index < this.currentInstances) {
            this.instanceGlows.setX(index, glow);
            this.instanceGlows.needsUpdate = true;
        }
    }
    animateBlockClick(block) {
        const index = this.state.blocks.indexOf(block);
        if (index < 0)
            return;
        // Create GSAP animation for click effect
        const originalScale = [
            this.instanceScales.getX(index),
            this.instanceScales.getY(index),
            this.instanceScales.getZ(index)
        ];
        gsap.to(this.instanceScales.array, {
            duration: 0.3,
            ease: "elastic.out(1, 0.5)",
            [index * 3]: originalScale[0] * 1.2, // x scale
            [index * 3 + 1]: originalScale[1] * 1.4, // y scale  
            [index * 3 + 2]: originalScale[2] * 1.2, // z scale
            onUpdate: () => {
                this.instanceScales.needsUpdate = true;
            },
            onComplete: () => {
                // Return to original scale
                gsap.to(this.instanceScales.array, {
                    duration: 0.4,
                    ease: "bounce.out",
                    [index * 3]: originalScale[0],
                    [index * 3 + 1]: originalScale[1],
                    [index * 3 + 2]: originalScale[2],
                    onUpdate: () => {
                        this.instanceScales.needsUpdate = true;
                    }
                });
            }
        });
    }
    startUpdateLoop() {
        const animate = () => {
            requestAnimationFrame(animate);
            this.update();
        };
        animate();
    }
    update() {
        const time = performance.now() * 0.001;
        // Update shader uniforms
        this.shaderMaterial.uniforms.u_time.value = time;
        // Process animation queue
        this.processAnimations();
        // Update performance metrics
        this.updatePerformanceMetrics();
        // Frustum culling for performance
        this.performFrustumCulling();
    }
    processAnimations() {
        this.animationQueue = this.animationQueue.filter(animation => {
            if (animation.status === 'pending') {
                animation.status = 'running';
            }
            if (animation.status === 'running') {
                animation.progress = Math.min(animation.progress + 0.016, 1.0);
                if (animation.progress >= 1.0) {
                    animation.status = 'completed';
                    this.emitEvent('animation_complete', { animation });
                    return false;
                }
            }
            return animation.status !== 'completed';
        });
    }
    performFrustumCulling() {
        const camera = this.scene.getCamera();
        this.cameraMatrix.multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse);
        this.frustum.setFromProjectionMatrix(this.cameraMatrix);
        // Simple frustum culling - in production you'd want more sophisticated LOD
        let visibleCount = 0;
        for (let i = 0; i < this.currentInstances; i++) {
            const position = new THREE.Vector3(this.instancePositions.getX(i), this.instancePositions.getY(i), this.instancePositions.getZ(i));
            if (this.frustum.containsPoint(position)) {
                visibleCount++;
            }
        }
        // Update instance count for rendering
        this.instancedMesh.count = Math.min(visibleCount, this.currentInstances);
    }
    updatePerformanceMetrics() {
        const info = this.scene.getRenderer().info;
        this.state.performance = {
            fps: Math.round(1000 / 16), // Approximation
            renderTime: performance.now(),
            triangleCount: info.render.triangles
        };
    }
    // Public API
    updateMatrix(newMatrix) {
        this.state.currentMatrix = newMatrix;
        this.state.blocks = this.createMatrixBlocks(newMatrix);
        // Update instance attributes
        this.updateInstanceAttributes();
        this.emitEvent('matrix_update', { matrix: newMatrix });
    }
    updateInstanceAttributes() {
        const instanceCount = Math.min(this.state.blocks.length, this.maxInstances);
        for (let i = 0; i < instanceCount; i++) {
            const block = this.state.blocks[i];
            // Update position
            this.instancePositions.setXYZ(i, block.position.x, block.position.y, block.position.z);
            // Update scale
            this.instanceScales.setXYZ(i, 1.0, block.visual.height, 1.0);
            // Update color
            this.instanceColors.setXYZW(i, block.visual.color.r, block.visual.color.g, block.visual.color.b, 1.0);
            // Update value and glow
            this.instanceValues.setX(i, block.value);
            this.instanceGlows.setX(i, block.visual.glowIntensity);
        }
        // Mark attributes for update
        this.instancePositions.needsUpdate = true;
        this.instanceScales.needsUpdate = true;
        this.instanceColors.needsUpdate = true;
        this.instanceValues.needsUpdate = true;
        this.instanceGlows.needsUpdate = true;
        // Update instance count
        this.instancedMesh.count = instanceCount;
        this.currentInstances = instanceCount;
    }
    animateMatrixTransition(newMatrix, duration = 1.0) {
        return new Promise((resolve) => {
            const oldBlocks = [...this.state.blocks];
            const newBlocks = this.createMatrixBlocks(newMatrix);
            // Create transition animation
            const animation = {
                id: `matrix_transition_${Date.now()}`,
                type: 'matrix_update',
                targets: this.state.blocks,
                params: {
                    duration: duration * 1000,
                    easing: 'power2.out'
                },
                data: { newBlocks },
                progress: 0,
                status: 'pending'
            };
            this.animationQueue.push(animation);
            // Use GSAP for smooth transitions
            gsap.to(this, {
                duration: duration,
                ease: "power2.out",
                onUpdate: () => {
                    const progress = animation.progress;
                    for (let i = 0; i < Math.min(oldBlocks.length, newBlocks.length); i++) {
                        const oldBlock = oldBlocks[i];
                        const newBlock = newBlocks[i];
                        // Interpolate height
                        const height = oldBlock.visual.height + (newBlock.visual.height - oldBlock.visual.height) * progress;
                        this.instanceScales.setY(i, height);
                        // Interpolate color
                        const color = oldBlock.visual.color.clone().lerp(newBlock.visual.color, progress);
                        this.instanceColors.setXYZ(i, color.r, color.g, color.b);
                        // Interpolate glow
                        const glow = oldBlock.visual.glowIntensity + (newBlock.visual.glowIntensity - oldBlock.visual.glowIntensity) * progress;
                        this.instanceGlows.setX(i, glow);
                    }
                    this.instanceScales.needsUpdate = true;
                    this.instanceColors.needsUpdate = true;
                    this.instanceGlows.needsUpdate = true;
                },
                onComplete: () => {
                    this.state.currentMatrix = newMatrix;
                    this.state.blocks = newBlocks;
                    resolve();
                }
            });
        });
    }
    getState() {
        return { ...this.state };
    }
    addEventListener(event, callback) {
        if (!this.eventListeners.has(event)) {
            this.eventListeners.set(event, []);
        }
        this.eventListeners.get(event).push(callback);
    }
    removeEventListener(event, callback) {
        const listeners = this.eventListeners.get(event);
        if (listeners) {
            const index = listeners.indexOf(callback);
            if (index > -1) {
                listeners.splice(index, 1);
            }
        }
    }
    emitEvent(type, data) {
        const event = {
            type: type,
            data,
            timestamp: Date.now()
        };
        const listeners = this.eventListeners.get(type);
        if (listeners) {
            listeners.forEach(callback => callback(event));
        }
    }
    dispose() {
        // Clean up Three.js objects
        this.baseGeometry.dispose();
        this.shaderMaterial.dispose();
        // Kill GSAP animations
        this.gsapTimeline.kill();
        gsap.killTweensOf(this);
        // Remove from scene
        this.scene.getScene().remove(this.instancedMesh);
        // Clear event listeners
        this.eventListeners.clear();
    }
}
