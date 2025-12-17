/**
 * Three.js scene setup with isometric camera and cyberpunk environment
 */
import * as THREE from 'three';
export class ThreeScene {
    constructor(config) {
        this.animationId = null;
        this.config = config;
        this.container = config.container;
        // Initialize cyberpunk theme
        this.theme = this.createCyberpunkTheme();
        // Initialize metrics
        this.stats = this.initializeMetrics();
        // Initialize Three.js components
        this.scene = new THREE.Scene();
        this.clock = new THREE.Clock();
        this.setupRenderer();
        this.setupCamera();
        this.setupLighting();
        this.setupEnvironment();
        this.setupPostProcessing();
        // Start render loop
        this.startRenderLoop();
        // Handle window resize
        this.handleResize();
    }
    createCyberpunkTheme() {
        return {
            colors: {
                primary: new THREE.Color(0x00ffff), // Cyan
                secondary: new THREE.Color(0xff0080), // Magenta
                accent: new THREE.Color(0x80ff00), // Lime
                background: new THREE.Color(0x0a0a0a), // Dark
                grid: new THREE.Color(0x333333) // Gray
            },
            materials: {
                emissiveIntensity: 0.3,
                roughness: 0.1,
                metalness: 0.8,
                transmission: 0.0
            },
            glow: {
                intensity: 1.5,
                radius: 2.0,
                color: new THREE.Color(0x00ffff)
            }
        };
    }
    initializeMetrics() {
        return {
            performance: {
                fps: 0,
                frameTime: 0,
                drawCalls: 0,
                triangles: 0,
                geometries: 0,
                textures: 0
            },
            memory: {
                geometries: 0,
                textures: 0,
                total: 0
            },
            interaction: {
                hoveredBlocks: 0,
                clickedBlocks: 0,
                animationsActive: 0
            }
        };
    }
    setupRenderer() {
        this.renderer = new THREE.WebGLRenderer({
            antialias: true,
            alpha: true,
            powerPreference: 'high-performance',
            stencil: false
        });
        // Configure renderer
        this.renderer.setSize(this.container.clientWidth, this.container.clientHeight);
        this.renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
        this.renderer.setClearColor(this.theme.colors.background, 1);
        // Enable features
        this.renderer.shadowMap.enabled = this.config.performance.enableShadows;
        this.renderer.shadowMap.type = THREE.PCFSoftShadowMap;
        this.renderer.outputColorSpace = THREE.SRGBColorSpace;
        this.renderer.toneMapping = THREE.ACESFilmicToneMapping;
        this.renderer.toneMappingExposure = 1.2;
        // WebGL extensions for optimization
        const gl = this.renderer.getContext();
        if (gl.getExtension('EXT_texture_filter_anisotropic')) {
            // Enable anisotropic filtering for better quality
        }
        this.container.appendChild(this.renderer.domElement);
    }
    setupCamera() {
        const aspect = this.container.clientWidth / this.container.clientHeight;
        this.camera = new THREE.PerspectiveCamera(35, aspect, 0.1, 2000);
        // Isometric-style positioning for optimal 2.5D viewing
        const distance = Math.max(this.config.matrixSize.rows, this.config.matrixSize.cols) * 1.5;
        const height = distance * 0.8;
        // Position camera for isometric view
        this.camera.position.set(distance * 0.7, height, distance * 0.7);
        this.camera.lookAt(0, 0, 0);
        // Add camera to scene for light calculations
        this.scene.add(this.camera);
        // Setup camera controls for interaction
        this.setupCameraControls();
    }
    setupCameraControls() {
        // Camera orbit controls for user interaction
        const controls = {
            isMouseDown: false,
            mouseX: 0,
            mouseY: 0,
            targetPosition: this.camera.position.clone(),
            currentPosition: this.camera.position.clone(),
            targetRotation: { x: 0, y: 0 },
            currentRotation: { x: 0, y: 0 }
        };
        const handleMouseDown = (event) => {
            controls.isMouseDown = true;
            controls.mouseX = event.clientX;
            controls.mouseY = event.clientY;
            this.container.style.cursor = 'grabbing';
        };
        const handleMouseMove = (event) => {
            if (!controls.isMouseDown)
                return;
            const deltaX = event.clientX - controls.mouseX;
            const deltaY = event.clientY - controls.mouseY;
            controls.mouseX = event.clientX;
            controls.mouseY = event.clientY;
            // Rotate camera around target (0,0,0)
            const rotationSpeed = 0.005;
            controls.targetRotation.y -= deltaX * rotationSpeed;
            controls.targetRotation.x -= deltaY * rotationSpeed;
            // Clamp vertical rotation
            controls.targetRotation.x = Math.max(-Math.PI / 3, Math.min(Math.PI / 6, controls.targetRotation.x));
            this.updateCameraPosition(controls);
        };
        const handleMouseUp = () => {
            controls.isMouseDown = false;
            this.container.style.cursor = 'grab';
        };
        const handleWheel = (event) => {
            event.preventDefault();
            const zoomSpeed = 0.1;
            const distance = this.camera.position.length();
            const newDistance = Math.max(5, Math.min(100, distance + event.deltaY * zoomSpeed));
            // Scale current position to new distance
            const scale = newDistance / distance;
            controls.targetPosition.copy(this.camera.position).multiplyScalar(scale);
            this.smoothCameraTransition(controls);
        };
        // Add event listeners
        this.container.addEventListener('mousedown', handleMouseDown);
        this.container.addEventListener('mousemove', handleMouseMove);
        this.container.addEventListener('mouseup', handleMouseUp);
        this.container.addEventListener('mouseleave', handleMouseUp);
        this.container.addEventListener('wheel', handleWheel);
        this.container.style.cursor = 'grab';
    }
    updateCameraPosition(controls) {
        const distance = this.camera.position.length();
        // Calculate new position based on rotation
        const x = Math.cos(controls.targetRotation.y) * Math.cos(controls.targetRotation.x) * distance;
        const y = Math.sin(controls.targetRotation.x) * distance;
        const z = Math.sin(controls.targetRotation.y) * Math.cos(controls.targetRotation.x) * distance;
        controls.targetPosition.set(x, y, z);
        this.smoothCameraTransition(controls);
    }
    smoothCameraTransition(controls) {
        // Smooth camera movement using lerp
        const lerp = (start, end, factor) => start + (end - start) * factor;
        const smoothingFactor = 0.1;
        const animate = () => {
            controls.currentPosition.x = lerp(controls.currentPosition.x, controls.targetPosition.x, smoothingFactor);
            controls.currentPosition.y = lerp(controls.currentPosition.y, controls.targetPosition.y, smoothingFactor);
            controls.currentPosition.z = lerp(controls.currentPosition.z, controls.targetPosition.z, smoothingFactor);
            this.camera.position.copy(controls.currentPosition);
            this.camera.lookAt(0, 0, 0);
            // Continue animation if not close enough to target
            const distance = controls.currentPosition.distanceTo(controls.targetPosition);
            if (distance > 0.01) {
                requestAnimationFrame(animate);
            }
        };
        animate();
    }
    setupLighting() {
        // Ambient light for base illumination
        this.ambientLight = new THREE.AmbientLight(this.theme.colors.primary, 0.2);
        this.scene.add(this.ambientLight);
        // Directional light for main illumination (like sun)
        this.directionalLight = new THREE.DirectionalLight(this.theme.colors.primary, 0.8);
        this.directionalLight.position.set(50, 50, 25);
        this.directionalLight.castShadow = this.config.performance.enableShadows;
        if (this.config.performance.enableShadows) {
            this.directionalLight.shadow.mapSize.width = 2048;
            this.directionalLight.shadow.mapSize.height = 2048;
            this.directionalLight.shadow.camera.near = 0.1;
            this.directionalLight.shadow.camera.far = 200;
            this.directionalLight.shadow.camera.left = -50;
            this.directionalLight.shadow.camera.right = 50;
            this.directionalLight.shadow.camera.top = 50;
            this.directionalLight.shadow.camera.bottom = -50;
            this.directionalLight.shadow.bias = -0.001;
        }
        this.scene.add(this.directionalLight);
        // Point light for accent lighting
        this.pointLight = new THREE.PointLight(this.theme.colors.secondary, 1, 100);
        this.pointLight.position.set(0, 20, 0);
        this.scene.add(this.pointLight);
    }
    setupEnvironment() {
        // Add fog for depth
        this.fog = new THREE.Fog(this.theme.colors.background, 50, 200);
        this.scene.fog = this.fog;
        // Create grid helper
        const gridSize = Math.max(this.config.matrixSize.rows, this.config.matrixSize.cols) * 2;
        this.gridHelper = new THREE.GridHelper(gridSize, Math.floor(gridSize / 2), this.theme.colors.grid, this.theme.colors.grid);
        this.gridHelper.material.opacity = 0.3;
        this.gridHelper.material.transparent = true;
        this.scene.add(this.gridHelper);
        // Add subtle background gradient
        this.createBackgroundGradient();
    }
    createBackgroundGradient() {
        const geometry = new THREE.SphereGeometry(500, 32, 16);
        const material = new THREE.ShaderMaterial({
            uniforms: {
                u_color1: { value: this.theme.colors.background },
                u_color2: { value: new THREE.Color().copy(this.theme.colors.background).multiplyScalar(0.3) }
            },
            vertexShader: `
        varying vec3 vWorldPosition;
        void main() {
          vec4 worldPosition = modelMatrix * vec4(position, 1.0);
          vWorldPosition = worldPosition.xyz;
          gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
        }
      `,
            fragmentShader: `
        uniform vec3 u_color1;
        uniform vec3 u_color2;
        varying vec3 vWorldPosition;
        void main() {
          float h = normalize(vWorldPosition).y;
          gl_FragColor = vec4(mix(u_color2, u_color1, max(pow(max(h, 0.0), 0.6), 0.0)), 1.0);
        }
      `,
            side: THREE.BackSide
        });
        const backgroundSphere = new THREE.Mesh(geometry, material);
        this.scene.add(backgroundSphere);
    }
    setupPostProcessing() {
        // Create render target for post-processing
        this.renderTarget = new THREE.WebGLRenderTarget(this.container.clientWidth, this.container.clientHeight, {
            minFilter: THREE.LinearFilter,
            magFilter: THREE.LinearFilter,
            format: THREE.RGBAFormat,
            stencilBuffer: false
        });
    }
    startRenderLoop() {
        const animate = () => {
            this.animationId = requestAnimationFrame(animate);
            const elapsedTime = this.clock.getElapsedTime();
            // Update performance metrics
            this.updateMetrics();
            // Animate lights
            this.animateLights(elapsedTime);
            // Render scene
            this.render();
        };
        animate();
    }
    animateLights(elapsedTime) {
        // Subtle light animation for cyberpunk effect
        this.pointLight.intensity = 1 + Math.sin(elapsedTime * 2) * 0.3;
        this.pointLight.position.y = 20 + Math.sin(elapsedTime * 1.5) * 5;
        // Color shifting for ambient light
        const hue = (elapsedTime * 0.1) % 1;
        this.ambientLight.color.setHSL(hue, 0.8, 0.2);
    }
    updateMetrics() {
        const info = this.renderer.info;
        this.stats.performance = {
            fps: Math.round(1000 / (performance.now() - (this.stats.performance.frameTime || performance.now()))),
            frameTime: performance.now(),
            drawCalls: info.render.calls,
            triangles: info.render.triangles,
            geometries: info.memory.geometries,
            textures: info.memory.textures
        };
        this.stats.memory = {
            geometries: info.memory.geometries,
            textures: info.memory.textures,
            total: info.memory.geometries + info.memory.textures
        };
    }
    render() {
        // Main render pass
        this.renderer.render(this.scene, this.camera);
    }
    handleResize() {
        const resizeHandler = () => {
            const width = this.container.clientWidth;
            const height = this.container.clientHeight;
            this.camera.aspect = width / height;
            this.camera.updateProjectionMatrix();
            this.renderer.setSize(width, height);
            this.renderTarget.setSize(width, height);
        };
        window.addEventListener('resize', resizeHandler);
    }
    // Public methods
    getScene() {
        return this.scene;
    }
    getCamera() {
        return this.camera;
    }
    getRenderer() {
        return this.renderer;
    }
    getTheme() {
        return this.theme;
    }
    getMetrics() {
        return this.stats;
    }
    updateTheme(newTheme) {
        Object.assign(this.theme, newTheme);
        // Update lights
        this.ambientLight.color = this.theme.colors.primary;
        this.directionalLight.color = this.theme.colors.primary;
        this.pointLight.color = this.theme.colors.secondary;
        // Update environment
        this.renderer.setClearColor(this.theme.colors.background);
        this.fog.color = this.theme.colors.background;
    }
    setCameraPosition(position, target) {
        this.camera.position.copy(position);
        this.camera.lookAt(target);
    }
    enableShadows(enabled) {
        this.renderer.shadowMap.enabled = enabled;
        this.directionalLight.castShadow = enabled;
        this.config.performance.enableShadows = enabled;
    }
    dispose() {
        // Stop animation loop
        if (this.animationId) {
            cancelAnimationFrame(this.animationId);
        }
        // Dispose Three.js objects
        this.renderer.dispose();
        this.renderTarget.dispose();
        // Remove from DOM
        if (this.container.contains(this.renderer.domElement)) {
            this.container.removeChild(this.renderer.domElement);
        }
    }
}
