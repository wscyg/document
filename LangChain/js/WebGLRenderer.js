/**
 * WebGL 3D渲染系统
 * 使用Three.js实现硬件加速的3D可视化
 */

import stateManager from './StateManager.js';

export default class WebGLRenderer {
    constructor(canvas) {
        this.canvas = canvas;
        this.scene = null;
        this.camera = null;
        this.renderer = null;
        this.controls = null;
        
        // 3D对象存储
        this.layerMeshes = new Map();
        this.connectionLines = [];
        this.particles = [];
        this.dataFlowLines = [];
        
        // 动画相关
        this.animationMixer = null;
        this.animations = [];
        this.clock = new THREE.Clock();
        
        // 性能优化
        this.frameCount = 0;
        this.lastFrameTime = 0;
        
        // 材质库
        this.materials = new Map();
        
        // 几何体库（重用以提高性能）
        this.geometries = new Map();
        
        // 光照系统
        this.lights = new Map();
        
        this.init();
        this.setupEventListeners();
    }
    
    init() {
        try {
            // 初始化场景
            this.scene = new THREE.Scene();
            this.scene.background = null; // 透明背景
            
            // 初始化相机
            const rect = this.canvas.getBoundingClientRect();
            this.camera = new THREE.PerspectiveCamera(
                75,
                rect.width / rect.height,
                0.1,
                1000
            );
            
            this.camera.position.set(0, 0, 500);
            this.camera.lookAt(0, 0, 0);
            
            // 初始化渲染器
            this.renderer = new THREE.WebGLRenderer({
                canvas: this.canvas,
                alpha: true,
                antialias: true,
                powerPreference: 'high-performance'
            });
            
            this.renderer.setSize(rect.width, rect.height);
            this.renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
            this.renderer.shadowMap.enabled = true;
            this.renderer.shadowMap.type = THREE.PCFSoftShadowMap;
            this.renderer.outputEncoding = THREE.sRGBEncoding;
            this.renderer.toneMapping = THREE.ACESFilmicToneMapping;
            this.renderer.toneMappingExposure = 1.0;
            
            // 初始化控制器
            this.controls = new THREE.OrbitControls(this.camera, this.canvas);
            this.controls.enableDamping = true;
            this.controls.dampingFactor = 0.05;
            this.controls.screenSpacePanning = false;
            this.controls.minDistance = 100;
            this.controls.maxDistance = 1000;
            this.controls.maxPolarAngle = Math.PI;
            
            // 初始化材质和几何体
            this.initializeMaterials();
            this.initializeGeometries();
            
            // 初始化光照
            this.initializeLighting();
            
            // 创建3D场景
            this.create3DScene();
            
            console.log('✅ WebGL Renderer initialized successfully');
            
        } catch (error) {
            console.error('❌ Failed to initialize WebGL Renderer:', error);
            throw error;
        }
    }
    
    initializeMaterials() {
        const materials = {
            // 层级材质
            embedding: new THREE.MeshPhongMaterial({
                color: 0x10b981,
                transparent: true,
                opacity: 0.8,
                shininess: 30
            }),
            
            attention: new THREE.MeshPhongMaterial({
                color: 0x6366f1,
                transparent: true,
                opacity: 0.8,
                shininess: 30
            }),
            
            feedforward: new THREE.MeshPhongMaterial({
                color: 0x8b5cf6,
                transparent: true,
                opacity: 0.8,
                shininess: 30
            }),
            
            normalization: new THREE.MeshPhongMaterial({
                color: 0xec4899,
                transparent: true,
                opacity: 0.8,
                shininess: 30
            }),
            
            output: new THREE.MeshPhongMaterial({
                color: 0xf59e0b,
                transparent: true,
                opacity: 0.8,
                shininess: 30
            }),
            
            // 连接线材质
            connection: new THREE.LineBasicMaterial({
                color: 0x6366f1,
                transparent: true,
                opacity: 0.3,
                linewidth: 2
            }),
            
            // 数据流材质
            dataFlow: new THREE.MeshBasicMaterial({
                color: 0x00ffff,
                transparent: true,
                opacity: 0.7
            }),
            
            // 粒子材质
            particle: new THREE.PointsMaterial({
                color: 0xffffff,
                size: 2,
                transparent: true,
                opacity: 0.8,
                blending: THREE.AdditiveBlending,
                vertexColors: true
            }),
            
            // 高亮材质
            highlight: new THREE.MeshPhongMaterial({
                color: 0xffff00,
                transparent: true,
                opacity: 0.9,
                emissive: 0xffff00,
                emissiveIntensity: 0.2
            }),
            
            // 全息材质
            hologram: new THREE.ShaderMaterial({
                uniforms: {
                    time: { value: 0 },
                    color: { value: new THREE.Color(0x00ffff) },
                    opacity: { value: 0.5 }
                },
                vertexShader: `
                    varying vec3 vPosition;
                    varying vec3 vNormal;
                    uniform float time;
                    
                    void main() {
                        vPosition = position;
                        vNormal = normal;
                        
                        vec3 pos = position;
                        pos.y += sin(time + position.x * 0.01) * 5.0;
                        
                        gl_Position = projectionMatrix * modelViewMatrix * vec4(pos, 1.0);
                    }
                `,
                fragmentShader: `
                    uniform float time;
                    uniform vec3 color;
                    uniform float opacity;
                    varying vec3 vPosition;
                    varying vec3 vNormal;
                    
                    void main() {
                        float fresnel = pow(1.0 + dot(vNormal, vec3(0.0, 0.0, 1.0)), 2.0);
                        float scanline = sin(vPosition.y * 0.1 + time * 2.0) * 0.5 + 0.5;
                        
                        vec3 finalColor = color * (fresnel + scanline);
                        gl_FragColor = vec4(finalColor, opacity * fresnel);
                    }
                `,
                transparent: true,
                side: THREE.DoubleSide
            })
        };
        
        Object.entries(materials).forEach(([name, material]) => {
            this.materials.set(name, material);
        });
    }
    
    initializeGeometries() {
        const geometries = {
            // 基础几何体
            box: new THREE.BoxGeometry(1, 1, 1),
            sphere: new THREE.SphereGeometry(1, 32, 32),
            cylinder: new THREE.CylinderGeometry(1, 1, 1, 32),
            plane: new THREE.PlaneGeometry(1, 1),
            
            // 层级专用几何体
            layerBox: new THREE.BoxGeometry(200, 60, 30),
            connectionCylinder: new THREE.CylinderGeometry(1, 1, 1, 8),
            particleSphere: new THREE.SphereGeometry(2, 8, 8),
            
            // 数据流几何体
            flowTube: new THREE.TubeGeometry(
                new THREE.CatmullRomCurve3([
                    new THREE.Vector3(0, 0, 0),
                    new THREE.Vector3(0, 50, 0),
                    new THREE.Vector3(0, 100, 0)
                ]),
                20, 2, 8, false
            )
        };
        
        Object.entries(geometries).forEach(([name, geometry]) => {
            this.geometries.set(name, geometry);
        });
    }
    
    initializeLighting() {
        // 环境光
        const ambientLight = new THREE.AmbientLight(0x404040, 0.4);
        this.scene.add(ambientLight);
        this.lights.set('ambient', ambientLight);
        
        // 主光源
        const directionalLight = new THREE.DirectionalLight(0xffffff, 0.8);
        directionalLight.position.set(100, 100, 50);
        directionalLight.castShadow = true;
        directionalLight.shadow.mapSize.width = 2048;
        directionalLight.shadow.mapSize.height = 2048;
        directionalLight.shadow.camera.near = 0.1;
        directionalLight.shadow.camera.far = 500;
        this.scene.add(directionalLight);
        this.lights.set('main', directionalLight);
        
        // 填充光
        const fillLight = new THREE.DirectionalLight(0x6366f1, 0.3);
        fillLight.position.set(-100, -100, -50);
        this.scene.add(fillLight);
        this.lights.set('fill', fillLight);
        
        // 动态点光源（跟随数据流）
        const pointLight = new THREE.PointLight(0x00ffff, 1, 100);
        pointLight.position.set(0, 0, 0);
        this.scene.add(pointLight);
        this.lights.set('dynamic', pointLight);
    }
    
    create3DScene() {
        // 创建Transformer层级
        const layers = [
            { name: 'embedding', position: { x: 0, y: -200, z: 0 }, type: 'embedding' },
            { name: 'attention', position: { x: 0, y: -100, z: 0 }, type: 'attention' },
            { name: 'norm1', position: { x: 0, y: -50, z: 0 }, type: 'normalization' },
            { name: 'feedforward', position: { x: 0, y: 0, z: 0 }, type: 'feedforward' },
            { name: 'norm2', position: { x: 0, y: 50, z: 0 }, type: 'normalization' },
            { name: 'output', position: { x: 0, y: 100, z: 0 }, type: 'output' }
        ];
        
        layers.forEach((layerConfig, index) => {
            const mesh = this.createLayerMesh(layerConfig);
            this.scene.add(mesh);
            this.layerMeshes.set(layerConfig.name, mesh);
            
            // 创建连接线到下一层
            if (index < layers.length - 1) {
                const connectionLine = this.createConnectionLine(
                    layerConfig.position,
                    layers[index + 1].position
                );
                this.scene.add(connectionLine);
                this.connectionLines.push(connectionLine);
            }
            
            // 创建残差连接
            if (layerConfig.name === 'norm1' || layerConfig.name === 'norm2') {
                const residualStart = layerConfig.name === 'norm1' 
                    ? layers[1].position // from attention
                    : layers[3].position; // from feedforward
                    
                const residualLine = this.createResidualConnection(
                    residualStart,
                    layerConfig.position
                );
                this.scene.add(residualLine);
                this.connectionLines.push(residualLine);
            }
        });
        
        // 创建数据流粒子系统
        this.createParticleSystem();
        
        // 创建信息面板
        this.createInfoPanels();
    }
    
    createLayerMesh(layerConfig) {
        const geometry = this.geometries.get('layerBox').clone();
        const material = this.materials.get(layerConfig.type).clone();
        
        const mesh = new THREE.Mesh(geometry, material);
        mesh.position.set(
            layerConfig.position.x,
            layerConfig.position.y,
            layerConfig.position.z
        );
        
        mesh.castShadow = true;
        mesh.receiveShadow = true;
        
        // 添加用户数据
        mesh.userData = {
            layerName: layerConfig.name,
            layerType: layerConfig.type,
            isInteractive: true
        };
        
        // 添加边缘高光
        const edges = new THREE.EdgesGeometry(geometry);
        const edgeMaterial = new THREE.LineBasicMaterial({ 
            color: 0xffffff, 
            transparent: true, 
            opacity: 0.2 
        });
        const edgeLines = new THREE.LineSegments(edges, edgeMaterial);
        mesh.add(edgeLines);
        
        return mesh;
    }
    
    createConnectionLine(start, end) {
        const points = [
            new THREE.Vector3(start.x, start.y + 30, start.z),
            new THREE.Vector3(end.x, end.y - 30, end.z)
        ];
        
        const geometry = new THREE.BufferGeometry().setFromPoints(points);
        const material = this.materials.get('connection').clone();
        
        const line = new THREE.Line(geometry, material);
        line.userData = { type: 'connection' };
        
        return line;
    }
    
    createResidualConnection(start, end) {
        // 创建弯曲的残差连接
        const curve = new THREE.QuadraticBezierCurve3(
            new THREE.Vector3(start.x + 30, start.y, start.z),
            new THREE.Vector3(start.x + 80, (start.y + end.y) / 2, start.z),
            new THREE.Vector3(end.x + 30, end.y, end.z)
        );
        
        const points = curve.getPoints(20);
        const geometry = new THREE.BufferGeometry().setFromPoints(points);
        const material = new THREE.LineBasicMaterial({
            color: 0xec4899,
            transparent: true,
            opacity: 0.6,
            linewidth: 3
        });
        
        const line = new THREE.Line(geometry, material);
        line.userData = { type: 'residual' };
        
        return line;
    }
    
    createParticleSystem() {
        const particleCount = 100;
        const positions = new Float32Array(particleCount * 3);
        const colors = new Float32Array(particleCount * 3);
        const velocities = new Float32Array(particleCount * 3);
        
        for (let i = 0; i < particleCount; i++) {
            const i3 = i * 3;
            
            // 随机位置
            positions[i3] = (Math.random() - 0.5) * 400;
            positions[i3 + 1] = (Math.random() - 0.5) * 400;
            positions[i3 + 2] = (Math.random() - 0.5) * 200;
            
            // 随机颜色
            const color = new THREE.Color();
            color.setHSL(0.6 + Math.random() * 0.2, 1, 0.5);
            colors[i3] = color.r;
            colors[i3 + 1] = color.g;
            colors[i3 + 2] = color.b;
            
            // 随机速度
            velocities[i3] = (Math.random() - 0.5) * 2;
            velocities[i3 + 1] = Math.random() * 2 + 1;
            velocities[i3 + 2] = (Math.random() - 0.5) * 2;
        }
        
        const geometry = new THREE.BufferGeometry();
        geometry.setAttribute('position', new THREE.BufferAttribute(positions, 3));
        geometry.setAttribute('color', new THREE.BufferAttribute(colors, 3));
        geometry.setAttribute('velocity', new THREE.BufferAttribute(velocities, 3));
        
        const material = this.materials.get('particle');
        const particles = new THREE.Points(geometry, material);
        particles.userData = { type: 'particles', velocities };
        
        this.scene.add(particles);
        this.particles.push(particles);
    }
    
    createInfoPanels() {
        // 创建3D文本面板（可选）
        // 这里可以添加3D文本显示层信息
    }
    
    setupEventListeners() {
        // 状态管理器监听
        stateManager.subscribe('ui.currentView', (view) => {
            this.handleViewChange(view);
        });
        
        stateManager.subscribe('ui.currentStep', (step) => {
            this.highlightCurrentStep(step);
        });
        
        stateManager.subscribe('modelParams', (params) => {
            this.updateModelVisualization(params);
        });
        
        stateManager.subscribe('ui.isPlaying', (isPlaying) => {
            this.handlePlayStateChange(isPlaying);
        });
        
        // 鼠标事件
        this.canvas.addEventListener('click', this.handleClick.bind(this));
        this.canvas.addEventListener('mousemove', this.handleMouseMove.bind(this));
        
        // 窗口大小变化
        window.addEventListener('resize', this.handleResize.bind(this));
    }
    
    handleViewChange(view) {
        if (view === '3d' || view === 'architecture') {
            this.canvas.style.opacity = '1';
            this.canvas.style.pointerEvents = 'auto';
            this.startRenderLoop();
        } else {
            this.canvas.style.opacity = '0';
            this.canvas.style.pointerEvents = 'none';
            this.stopRenderLoop();
        }
    }
    
    highlightCurrentStep(step) {
        // 重置所有高亮
        this.layerMeshes.forEach((mesh) => {
            mesh.material.emissive.setHex(0x000000);
            mesh.material.emissiveIntensity = 0;
        });
        
        // 获取当前步骤对应的层
        const stepToLayer = {
            0: 'embedding', 1: 'embedding', 2: 'embedding',
            3: 'attention', 4: 'attention', 5: 'attention',
            6: 'attention', 7: 'attention', 8: 'attention',
            9: 'norm1',
            10: 'feedforward', 11: 'feedforward', 12: 'feedforward',
            13: 'norm2',
            14: 'output'
        };
        
        const currentLayer = stepToLayer[step];
        if (currentLayer && this.layerMeshes.has(currentLayer)) {
            const mesh = this.layerMeshes.get(currentLayer);
            mesh.material.emissive.setHex(0xffffff);
            mesh.material.emissiveIntensity = 0.3;
            
            // 创建高亮动画
            this.animateHighlight(mesh);
        }
    }
    
    animateHighlight(mesh) {
        const originalIntensity = mesh.material.emissiveIntensity;
        const targetIntensity = 0.6;
        
        const animate = () => {
            mesh.material.emissiveIntensity = originalIntensity + 
                (targetIntensity - originalIntensity) * 
                (Math.sin(Date.now() * 0.005) * 0.5 + 0.5);
        };
        
        const animationId = setInterval(animate, 16);
        
        // 5秒后停止动画
        setTimeout(() => {
            clearInterval(animationId);
            mesh.material.emissiveIntensity = originalIntensity;
        }, 5000);
    }
    
    updateModelVisualization(params) {
        // 根据参数更新可视化
        this.layerMeshes.forEach((mesh, name) => {
            if (name === 'attention') {
                // 根据注意力头数调整可视化
                const scale = Math.log2(params.numHeads) / 4;
                mesh.scale.setScalar(1 + scale * 0.2);
            }
            
            if (name === 'feedforward') {
                // 根据FFN维度调整可视化
                const scale = params.dff / 2048;
                mesh.scale.y = scale;
            }
        });
    }
    
    handlePlayStateChange(isPlaying) {
        if (isPlaying) {
            this.startDataFlowAnimation();
        } else {
            this.stopDataFlowAnimation();
        }
    }
    
    startDataFlowAnimation() {
        // 启动数据流动画
        this.particles.forEach(particleSystem => {
            particleSystem.userData.animate = true;
        });
        
        // 动态点光源跟随动画
        const dynamicLight = this.lights.get('dynamic');
        if (dynamicLight) {
            dynamicLight.userData.animate = true;
        }
    }
    
    stopDataFlowAnimation() {
        // 停止数据流动画
        this.particles.forEach(particleSystem => {
            particleSystem.userData.animate = false;
        });
        
        const dynamicLight = this.lights.get('dynamic');
        if (dynamicLight) {
            dynamicLight.userData.animate = false;
        }
    }
    
    handleClick(event) {
        const rect = this.canvas.getBoundingClientRect();
        const mouse = new THREE.Vector2(
            ((event.clientX - rect.left) / rect.width) * 2 - 1,
            -((event.clientY - rect.top) / rect.height) * 2 + 1
        );
        
        const raycaster = new THREE.Raycaster();
        raycaster.setFromCamera(mouse, this.camera);
        
        const intersects = raycaster.intersectObjects(
            Array.from(this.layerMeshes.values())
        );
        
        if (intersects.length > 0) {
            const clickedObject = intersects[0].object;
            if (clickedObject.userData.isInteractive) {
                this.handleLayerClick(clickedObject.userData.layerName);
            }
        }
    }
    
    handleLayerClick(layerName) {
        // 触发状态变化，跳转到对应步骤
        const layerToStep = {
            'embedding': 0,
            'attention': 3,
            'norm1': 9,
            'feedforward': 10,
            'norm2': 13,
            'output': 14
        };
        
        if (layerToStep[layerName] !== undefined) {
            stateManager.set('ui.currentStep', layerToStep[layerName]);
        }
    }
    
    handleMouseMove(event) {
        // 处理鼠标悬停效果
        const rect = this.canvas.getBoundingClientRect();
        const mouse = new THREE.Vector2(
            ((event.clientX - rect.left) / rect.width) * 2 - 1,
            -((event.clientY - rect.top) / rect.height) * 2 + 1
        );
        
        const raycaster = new THREE.Raycaster();
        raycaster.setFromCamera(mouse, this.camera);
        
        const intersects = raycaster.intersectObjects(
            Array.from(this.layerMeshes.values())
        );
        
        // 重置所有hover状态
        this.layerMeshes.forEach(mesh => {
            if (mesh.userData.isHovered) {
                mesh.material.opacity = 0.8;
                mesh.userData.isHovered = false;
            }
        });
        
        // 设置hover状态
        if (intersects.length > 0) {
            const hoveredObject = intersects[0].object;
            if (hoveredObject.userData.isInteractive) {
                hoveredObject.material.opacity = 1.0;
                hoveredObject.userData.isHovered = true;
                this.canvas.style.cursor = 'pointer';
            }
        } else {
            this.canvas.style.cursor = 'grab';
        }
    }
    
    handleResize() {
        const rect = this.canvas.getBoundingClientRect();
        
        this.camera.aspect = rect.width / rect.height;
        this.camera.updateProjectionMatrix();
        
        this.renderer.setSize(rect.width, rect.height);
        this.renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    }
    
    // 渲染循环
    startRenderLoop() {
        if (this.renderLoopId) return;
        
        const render = () => {
            const deltaTime = this.clock.getDelta();
            
            // 更新控制器
            this.controls.update();
            
            // 更新动画
            this.updateAnimations(deltaTime);
            
            // 更新粒子系统
            this.updateParticles(deltaTime);
            
            // 更新材质动画
            this.updateMaterials(deltaTime);
            
            // 渲染场景
            this.renderer.render(this.scene, this.camera);
            
            // 性能监控
            this.frameCount++;
            const currentTime = performance.now();
            if (currentTime - this.lastFrameTime >= 1000) {
                stateManager.set('performance.fps', this.frameCount, { saveHistory: false });
                stateManager.set('performance.renderTime', 
                    (currentTime - this.lastFrameTime) / this.frameCount, 
                    { saveHistory: false }
                );
                
                this.frameCount = 0;
                this.lastFrameTime = currentTime;
            }
            
            this.renderLoopId = requestAnimationFrame(render);
        };
        
        render();
    }
    
    stopRenderLoop() {
        if (this.renderLoopId) {
            cancelAnimationFrame(this.renderLoopId);
            this.renderLoopId = null;
        }
    }
    
    updateAnimations(deltaTime) {
        if (this.animationMixer) {
            this.animationMixer.update(deltaTime);
        }
        
        // 更新全息材质
        const hologramMaterial = this.materials.get('hologram');
        if (hologramMaterial) {
            hologramMaterial.uniforms.time.value += deltaTime;
        }
    }
    
    updateParticles(deltaTime) {
        const playSpeed = stateManager.get('ui.playSpeed') || 1;
        
        this.particles.forEach(particleSystem => {
            if (!particleSystem.userData.animate) return;
            
            const positions = particleSystem.geometry.attributes.position.array;
            const velocities = particleSystem.userData.velocities;
            
            for (let i = 0; i < positions.length; i += 3) {
                positions[i] += velocities[i] * deltaTime * playSpeed * 10;
                positions[i + 1] += velocities[i + 1] * deltaTime * playSpeed * 10;
                positions[i + 2] += velocities[i + 2] * deltaTime * playSpeed * 10;
                
                // 边界检查和重置
                if (positions[i + 1] > 200) {
                    positions[i] = (Math.random() - 0.5) * 400;
                    positions[i + 1] = -200;
                    positions[i + 2] = (Math.random() - 0.5) * 200;
                }
            }
            
            particleSystem.geometry.attributes.position.needsUpdate = true;
        });
    }
    
    updateMaterials(deltaTime) {
        // 更新动态点光源
        const dynamicLight = this.lights.get('dynamic');
        if (dynamicLight && dynamicLight.userData.animate) {
            const time = this.clock.elapsedTime;
            dynamicLight.position.y = Math.sin(time) * 100;
            dynamicLight.intensity = 0.5 + Math.sin(time * 2) * 0.3;
        }
    }
    
    // 公共方法
    setVisible(visible) {
        this.canvas.style.display = visible ? 'block' : 'none';
        if (visible) {
            this.startRenderLoop();
        } else {
            this.stopRenderLoop();
        }
    }
    
    dispose() {
        this.stopRenderLoop();
        
        // 清理Three.js资源
        this.scene.traverse((child) => {
            if (child.geometry) child.geometry.dispose();
            if (child.material) {
                if (Array.isArray(child.material)) {
                    child.material.forEach(material => material.dispose());
                } else {
                    child.material.dispose();
                }
            }
        });
        
        this.renderer.dispose();
        this.controls.dispose();
        
        // 清理缓存
        this.materials.clear();
        this.geometries.clear();
        this.layerMeshes.clear();
        this.connectionLines = [];
        this.particles = [];
    }
}