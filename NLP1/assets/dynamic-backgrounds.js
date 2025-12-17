/**
 * Dynamic Backgrounds System
 * For NLP Tutorial Project
 * Version: 2.0
 *
 * Features:
 * - Starry background (200 stars, 3 sizes)
 * - Floating particles (50 particles)
 * - Neural network visualization (30 nodes + 20 connections)
 * - Ripple effects
 * - Matrix rain effect
 */

class DynamicBackgrounds {
    constructor(containerId = 'dynamicBackground') {
        this.container = document.getElementById(containerId);
        if (!this.container) {
            this.container = document.createElement('div');
            this.container.id = containerId;
            document.body.prepend(this.container);
        }

        this.init();
    }

    init() {
        this.createStars(200);
        this.createParticles(50);
        this.createNeuralNetwork(30, 20);
        this.setupRipples();
    }

    /**
     * 创建星空背景
     * @param {number} count - 星星数量
     */
    createStars(count = 200) {
        const starsContainer = document.createElement('div');
        starsContainer.className = 'stars-container';

        for (let i = 0; i < count; i++) {
            const star = document.createElement('div');
            star.className = 'star';

            // 随机大小
            const sizeClass = ['small', 'medium', 'large'][Math.floor(Math.random() * 3)];
            star.classList.add(sizeClass);

            // 随机位置
            star.style.left = Math.random() * 100 + '%';
            star.style.top = Math.random() * 100 + '%';

            // 随机延迟动画
            star.style.animationDelay = Math.random() * 3 + 's';

            starsContainer.appendChild(star);
        }

        this.container.appendChild(starsContainer);
    }

    /**
     * 创建浮动粒子
     * @param {number} count - 粒子数量
     */
    createParticles(count = 50) {
        const particlesContainer = document.createElement('div');
        particlesContainer.className = 'particles-container';

        for (let i = 0; i < count; i++) {
            const particle = document.createElement('div');
            particle.className = 'particle';

            // 随机位置
            particle.style.left = Math.random() * 100 + '%';
            particle.style.top = Math.random() * 100 + '%';

            // 随机动画持续时间和延迟
            particle.style.animationDuration = (10 + Math.random() * 10) + 's';
            particle.style.animationDelay = Math.random() * 5 + 's';

            // 随机大小
            const size = 2 + Math.random() * 4;
            particle.style.width = size + 'px';
            particle.style.height = size + 'px';

            particlesContainer.appendChild(particle);
        }

        this.container.appendChild(particlesContainer);
    }

    /**
     * 创建神经网络可视化
     * @param {number} nodeCount - 节点数量
     * @param {number} connectionCount - 连接线数量
     */
    createNeuralNetwork(nodeCount = 30, connectionCount = 20) {
        const neuralContainer = document.createElement('div');
        neuralContainer.className = 'neural-network';

        // 创建节点
        const nodes = [];
        for (let i = 0; i < nodeCount; i++) {
            const node = document.createElement('div');
            node.className = 'neural-node';

            const x = Math.random() * 100;
            const y = Math.random() * 100;
            node.style.left = x + '%';
            node.style.top = y + '%';

            // 随机延迟
            node.style.animationDelay = Math.random() * 2 + 's';

            nodes.push({ element: node, x, y });
            neuralContainer.appendChild(node);
        }

        // 创建连接线
        for (let i = 0; i < connectionCount; i++) {
            const node1 = nodes[Math.floor(Math.random() * nodes.length)];
            const node2 = nodes[Math.floor(Math.random() * nodes.length)];

            if (node1 === node2) continue;

            const connection = this.createConnection(node1, node2);
            if (connection) {
                neuralContainer.appendChild(connection);
            }
        }

        this.container.appendChild(neuralContainer);
    }

    /**
     * 创建两个节点之间的连接线
     * @param {Object} node1 - 第一个节点
     * @param {Object} node2 - 第二个节点
     * @returns {HTMLElement|null}
     */
    createConnection(node1, node2) {
        const connection = document.createElement('div');
        connection.className = 'neural-connection';

        const dx = node2.x - node1.x;
        const dy = node2.y - node1.y;
        const length = Math.sqrt(dx * dx + dy * dy);
        const angle = Math.atan2(dy, dx) * 180 / Math.PI;

        connection.style.left = node1.x + '%';
        connection.style.top = node1.y + '%';
        connection.style.width = length + '%';
        connection.style.transform = `rotate(${angle}deg)`;
        connection.style.animationDelay = Math.random() * 3 + 's';

        return connection;
    }

    /**
     * 设置涟漪效果
     */
    setupRipples() {
        this.container.addEventListener('click', (e) => {
            this.createRipple(e.clientX, e.clientY);
        });
    }

    /**
     * 创建涟漪效果
     * @param {number} x - X坐标
     * @param {number} y - Y坐标
     */
    createRipple(x, y) {
        for (let i = 0; i < 3; i++) {
            const ripple = document.createElement('div');
            ripple.className = 'ripple';
            ripple.style.left = x + 'px';
            ripple.style.top = y + 'px';
            ripple.style.animationDelay = i * 0.2 + 's';

            // 添加CSS样式
            ripple.style.position = 'absolute';
            ripple.style.width = '10px';
            ripple.style.height = '10px';
            ripple.style.border = '2px solid rgba(99, 102, 241, 0.6)';
            ripple.style.borderRadius = '50%';
            ripple.style.transform = 'translate(-50%, -50%)';
            ripple.style.animation = 'ripple-expand 1.5s ease-out forwards';

            this.container.appendChild(ripple);

            // 动画结束后移除
            setTimeout(() => ripple.remove(), 1500 + i * 200);
        }
    }

    /**
     * 销毁背景
     */
    destroy() {
        if (this.container) {
            this.container.remove();
        }
    }
}

/**
 * 矩阵雨效果
 */
class MatrixRain {
    constructor(canvasId = 'matrixRainCanvas') {
        this.canvas = document.getElementById(canvasId);
        if (!this.canvas) {
            this.canvas = document.createElement('canvas');
            this.canvas.id = canvasId;
            this.canvas.style.position = 'fixed';
            this.canvas.style.top = '0';
            this.canvas.style.left = '0';
            this.canvas.style.width = '100%';
            this.canvas.style.height = '100%';
            this.canvas.style.zIndex = '0';
            this.canvas.style.pointerEvents = 'none';
            this.canvas.style.opacity = '0.15';
            document.body.prepend(this.canvas);
        }

        this.ctx = this.canvas.getContext('2d');
        this.columns = 0;
        this.drops = [];
        this.chars = '01アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲン';

        this.resize();
        this.animate();

        window.addEventListener('resize', () => this.resize());
    }

    resize() {
        this.canvas.width = window.innerWidth;
        this.canvas.height = window.innerHeight;
        this.columns = Math.floor(this.canvas.width / 20);
        this.drops = Array(this.columns).fill(1);
    }

    draw() {
        // 半透明黑色背景，创建尾迹效果
        this.ctx.fillStyle = 'rgba(15, 23, 42, 0.05)';
        this.ctx.fillRect(0, 0, this.canvas.width, this.canvas.height);

        // 绘制字符
        this.ctx.fillStyle = '#6366f1';
        this.ctx.font = '15px monospace';

        for (let i = 0; i < this.drops.length; i++) {
            const char = this.chars[Math.floor(Math.random() * this.chars.length)];
            const x = i * 20;
            const y = this.drops[i] * 20;

            this.ctx.fillText(char, x, y);

            // 随机重置
            if (y > this.canvas.height && Math.random() > 0.975) {
                this.drops[i] = 0;
            }

            this.drops[i]++;
        }
    }

    animate() {
        this.draw();
        requestAnimationFrame(() => this.animate());
    }

    destroy() {
        if (this.canvas) {
            this.canvas.remove();
        }
    }
}

// 添加涟漪动画CSS
const rippleStyle = document.createElement('style');
rippleStyle.textContent = `
    @keyframes ripple-expand {
        to {
            width: 300px;
            height: 300px;
            opacity: 0;
        }
    }
`;
document.head.appendChild(rippleStyle);

// 自动初始化（可选）
if (typeof window !== 'undefined') {
    window.DynamicBackgrounds = DynamicBackgrounds;
    window.MatrixRain = MatrixRain;

    // 页面加载完成后自动初始化
    window.addEventListener('DOMContentLoaded', () => {
        // 默认不自动初始化，由各个页面决定是否启用
        // new DynamicBackgrounds();
        // new MatrixRain();
    });
}
