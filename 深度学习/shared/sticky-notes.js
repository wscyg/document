/**
 * ========================================
 * 深度学习课程 - 便签组件库
 * Sticky Notes Components for Deep Learning Course
 * ========================================
 *
 * 包含：便签生成器、动画效果、拖拽功能、3D效果
 * Version: 1.0.0
 * Last Updated: 2024-12-16
 */

// ========================================
// 1. 便签生成器 (Sticky Note Generator)
// ========================================

class StickyNoteGenerator {
    /**
     * 创建便签
     * @param {Object} options - 配置选项
     * @param {string} options.containerId - 容器ID
     * @param {string} options.text - 便签文本
     * @param {string} options.signature - 署名
     * @param {string} options.color - 颜色 ('pink', 'yellow', 'green', 'blue', 'purple', 'cream')
     * @param {boolean} options.folded - 是否有折角
     * @param {string} options.rotation - 旋转角度 (如 '-1deg', '2deg')
     * @param {Array} options.pins - 图钉配置 [{color: 'red', position: 'left'}]
     * @param {boolean} options.tape - 是否使用胶带
     */
    constructor(options) {
        this.container = document.getElementById(options.containerId);
        this.text = options.text || '';
        this.signature = options.signature || '';
        this.color = options.color || 'cream';
        this.folded = options.folded || false;
        this.rotation = options.rotation || '-1deg';
        this.pins = options.pins || [{color: 'red', position: 'left'}, {color: 'blue', position: 'right'}];
        this.tape = options.tape || false;
        this.draggable = options.draggable !== false;

        this.id = `sticky-note-${Date.now()}`;
        this.render();

        if (this.draggable) {
            this.enableDragging();
        }
    }

    render() {
        const foldedClass = this.folded ? 'folded' : '';
        const pinsHtml = this.pins.map(pin => this.renderPin(pin)).join('');
        const tapeHtml = this.tape ? this.renderTape() : '';

        const noteHtml = `
            <div class="sticky-note" id="${this.id}" style="transform: rotate(${this.rotation})">
                ${pinsHtml}
                ${tapeHtml}
                <div class="note-paper ${this.color} ${foldedClass}">
                    <div class="note-content">
                        <p class="note-text">${this.text}</p>
                        ${this.signature ? `<p class="note-signature">${this.signature}</p>` : ''}
                    </div>
                </div>
            </div>
        `;

        this.container.innerHTML += noteHtml;
        this.element = document.getElementById(this.id);

        // 添加3D悬停效果
        this.add3DHoverEffect();
    }

    renderPin(pin) {
        const position = pin.position === 'left' ? 'left: 50px' :
                        pin.position === 'right' ? 'right: 50px' :
                        pin.position === 'center' ? 'left: 50%; transform: translateX(-50%)' : '';

        return `<div class="pin ${pin.color}" style="${position}"></div>`;
    }

    renderTape() {
        return `
            <div class="tape top-left"></div>
            <div class="tape top-right"></div>
        `;
    }

    add3DHoverEffect() {
        const note = this.element;
        const paper = note.querySelector('.note-paper');

        note.addEventListener('mousemove', (e) => {
            const rect = note.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;

            const centerX = rect.width / 2;
            const centerY = rect.height / 2;

            const rotateX = (y - centerY) / 20;
            const rotateY = (centerX - x) / 20;

            paper.style.transform = `
                rotateX(${rotateX}deg)
                rotateY(${rotateY}deg)
                translateZ(10px)
            `;
        });

        note.addEventListener('mouseleave', () => {
            paper.style.transform = 'rotateX(0) rotateY(0) translateZ(0)';
        });
    }

    enableDragging() {
        let isDragging = false;
        let currentX, currentY, initialX, initialY;

        const dragStart = (e) => {
            if (e.type === 'touchstart') {
                initialX = e.touches[0].clientX - this.element.offsetLeft;
                initialY = e.touches[0].clientY - this.element.offsetTop;
            } else {
                initialX = e.clientX - this.element.offsetLeft;
                initialY = e.clientY - this.element.offsetTop;
            }

            isDragging = true;
            this.element.style.cursor = 'grabbing';
        };

        const drag = (e) => {
            if (!isDragging) return;

            e.preventDefault();

            if (e.type === 'touchmove') {
                currentX = e.touches[0].clientX - initialX;
                currentY = e.touches[0].clientY - initialY;
            } else {
                currentX = e.clientX - initialX;
                currentY = e.clientY - initialY;
            }

            this.element.style.left = `${currentX}px`;
            this.element.style.top = `${currentY}px`;
            this.element.style.position = 'absolute';
        };

        const dragEnd = () => {
            isDragging = false;
            this.element.style.cursor = 'grab';
        };

        this.element.addEventListener('mousedown', dragStart);
        this.element.addEventListener('mousemove', drag);
        this.element.addEventListener('mouseup', dragEnd);
        this.element.addEventListener('touchstart', dragStart);
        this.element.addEventListener('touchmove', drag);
        this.element.addEventListener('touchend', dragEnd);
    }

    setText(text) {
        this.text = text;
        const textElement = this.element.querySelector('.note-text');
        textElement.innerHTML = text;
    }

    setColor(color) {
        this.color = color;
        const paper = this.element.querySelector('.note-paper');
        paper.className = `note-paper ${color}`;
    }

    remove() {
        if (this.element) {
            this.element.remove();
        }
    }
}

// ========================================
// 2. 便签墙 (Sticky Note Board)
// ========================================

class StickyNoteBoard {
    /**
     * 创建便签墙
     * @param {Object} options - 配置选项
     * @param {string} options.containerId - 容器ID
     * @param {Array} options.notes - 便签配置数组
     * @param {string} options.layout - 布局方式 ('grid', 'masonry', 'scattered')
     */
    constructor(options) {
        this.container = document.getElementById(options.containerId);
        this.notes = options.notes || [];
        this.layout = options.layout || 'grid';
        this.stickyNotes = [];

        this.render();
    }

    render() {
        this.container.innerHTML = `
            <div class="sticky-note-board ${this.layout}-layout"></div>
        `;

        const board = this.container.querySelector('.sticky-note-board');

        this.notes.forEach((noteConfig, index) => {
            const noteContainer = document.createElement('div');
            noteContainer.id = `note-container-${index}`;
            board.appendChild(noteContainer);

            // 自动添加随机旋转（如果是散乱布局）
            if (this.layout === 'scattered' && !noteConfig.rotation) {
                noteConfig.rotation = `${Math.random() * 6 - 3}deg`;
            }

            const note = new StickyNoteGenerator({
                ...noteConfig,
                containerId: noteContainer.id
            });

            this.stickyNotes.push(note);
        });
    }

    addNote(noteConfig) {
        const noteContainer = document.createElement('div');
        noteContainer.id = `note-container-${this.stickyNotes.length}`;
        const board = this.container.querySelector('.sticky-note-board');
        board.appendChild(noteContainer);

        const note = new StickyNoteGenerator({
            ...noteConfig,
            containerId: noteContainer.id
        });

        this.stickyNotes.push(note);

        // 添加淡入动画
        note.element.style.opacity = '0';
        note.element.style.transform = 'scale(0.8)';
        setTimeout(() => {
            note.element.style.transition = 'all 0.5s ease';
            note.element.style.opacity = '1';
            note.element.style.transform = 'scale(1)';
        }, 50);
    }

    removeNote(index) {
        if (this.stickyNotes[index]) {
            this.stickyNotes[index].remove();
            this.stickyNotes.splice(index, 1);
        }
    }

    clear() {
        this.stickyNotes.forEach(note => note.remove());
        this.stickyNotes = [];
    }
}

// ========================================
// 3. 便签动画库 (Sticky Note Animations)
// ========================================

const StickyNoteAnimations = {
    /**
     * 飞入动画
     * @param {HTMLElement} element - 便签元素
     * @param {string} direction - 方向 ('left', 'right', 'top', 'bottom')
     */
    flyIn(element, direction = 'bottom') {
        const translations = {
            left: 'translateX(-100vw)',
            right: 'translateX(100vw)',
            top: 'translateY(-100vh)',
            bottom: 'translateY(100vh)'
        };

        element.style.transform = translations[direction];
        element.style.opacity = '0';

        setTimeout(() => {
            element.style.transition = 'all 0.8s cubic-bezier(0.34, 1.56, 0.64, 1)';
            element.style.transform = 'translate(0, 0) rotate(-1deg)';
            element.style.opacity = '1';
        }, 50);
    },

    /**
     * 贴上去动画
     * @param {HTMLElement} element - 便签元素
     */
    stick(element) {
        element.style.transform = 'scale(0) rotate(45deg)';
        element.style.opacity = '0';

        setTimeout(() => {
            element.style.transition = 'all 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275)';
            element.style.transform = 'scale(1) rotate(-1deg)';
            element.style.opacity = '1';
        }, 50);
    },

    /**
     * 撕下来动画
     * @param {HTMLElement} element - 便签元素
     * @param {Function} callback - 完成回调
     */
    tearOff(element, callback) {
        element.style.transition = 'all 0.5s ease';
        element.style.transform = 'rotate(10deg) translateY(100vh)';
        element.style.opacity = '0';

        setTimeout(() => {
            if (callback) callback();
        }, 500);
    },

    /**
     * 摇晃动画
     * @param {HTMLElement} element - 便签元素
     */
    wiggle(element) {
        element.style.animation = 'none';
        setTimeout(() => {
            element.style.animation = 'wiggle 0.5s ease';
        }, 10);
    },

    /**
     * 高亮闪烁
     * @param {HTMLElement} element - 便签元素
     */
    highlight(element) {
        const paper = element.querySelector('.note-paper');
        paper.style.transition = 'all 0.3s ease';
        paper.style.boxShadow = '0 0 30px rgba(251, 191, 36, 0.8)';

        setTimeout(() => {
            paper.style.boxShadow = '';
        }, 1000);
    },

    /**
     * 翻转动画
     * @param {HTMLElement} element - 便签元素
     */
    flip(element) {
        element.style.transition = 'transform 0.6s';
        element.style.transformStyle = 'preserve-3d';
        element.style.transform = 'rotateY(180deg)';

        setTimeout(() => {
            element.style.transform = 'rotateY(0deg)';
        }, 600);
    }
};

// ========================================
// 4. 便签工具函数 (Utility Functions)
// ========================================

const StickyNoteUtils = {
    /**
     * 创建快速便签
     * @param {string} text - 文本内容
     * @param {string} containerId - 容器ID
     * @param {string} color - 颜色
     */
    quickNote(text, containerId, color = 'yellow') {
        return new StickyNoteGenerator({
            containerId,
            text,
            color,
            pins: [{color: 'red', position: 'left'}],
            rotation: `${Math.random() * 4 - 2}deg`
        });
    },

    /**
     * 创建引用便签（带署名）
     * @param {string} quote - 引用文本
     * @param {string} author - 作者
     * @param {string} containerId - 容器ID
     */
    quoteNote(quote, author, containerId) {
        return new StickyNoteGenerator({
            containerId,
            text: `"${quote}"`,
            signature: `— ${author}`,
            color: 'pink',
            pins: [{color: 'red', position: 'left'}, {color: 'blue', position: 'right'}],
            rotation: '-1deg'
        });
    },

    /**
     * 创建代码便签
     * @param {string} code - 代码内容
     * @param {string} containerId - 容器ID
     */
    codeNote(code, containerId) {
        return new StickyNoteGenerator({
            containerId,
            text: `<code style="font-family: monospace; font-size: 0.9em;">${code}</code>`,
            color: 'blue',
            pins: [{color: 'blue', position: 'center'}],
            folded: true,
            rotation: '1deg'
        });
    },

    /**
     * 创建警告便签
     * @param {string} warning - 警告文本
     * @param {string} containerId - 容器ID
     */
    warningNote(warning, containerId) {
        return new StickyNoteGenerator({
            containerId,
            text: `⚠️ ${warning}`,
            color: 'yellow',
            pins: [{color: 'red', position: 'left'}, {color: 'red', position: 'right'}],
            rotation: '0deg'
        });
    },

    /**
     * 创建成功便签
     * @param {string} message - 消息文本
     * @param {string} containerId - 容器ID
     */
    successNote(message, containerId) {
        return new StickyNoteGenerator({
            containerId,
            text: `✓ ${message}`,
            color: 'green',
            pins: [{color: 'green', position: 'center'}],
            rotation: '-2deg'
        });
    },

    /**
     * 批量创建便签
     * @param {Array} notes - 便签配置数组
     * @param {string} containerId - 容器ID
     */
    createBatch(notes, containerId) {
        return notes.map((config, index) => {
            setTimeout(() => {
                const note = new StickyNoteGenerator({
                    containerId,
                    ...config
                });
                StickyNoteAnimations.flyIn(note.element, 'bottom');
            }, index * 200);
        });
    }
};

// ========================================
// 5. 便签互动效果 (Interactive Effects)
// ========================================

class StickyNoteInteractive {
    /**
     * 为便签添加互动效果
     * @param {HTMLElement} element - 便签元素
     * @param {Object} effects - 效果配置
     */
    constructor(element, effects = {}) {
        this.element = element;
        this.effects = {
            hover3D: effects.hover3D !== false,
            clickFlip: effects.clickFlip || false,
            doubleClickEdit: effects.doubleClickEdit || false,
            shake: effects.shake || false
        };

        this.applyEffects();
    }

    applyEffects() {
        if (this.effects.hover3D) {
            this.add3DHover();
        }

        if (this.effects.clickFlip) {
            this.addClickFlip();
        }

        if (this.effects.doubleClickEdit) {
            this.addDoubleClickEdit();
        }

        if (this.effects.shake) {
            this.addShake();
        }
    }

    add3DHover() {
        const paper = this.element.querySelector('.note-paper');

        this.element.addEventListener('mousemove', (e) => {
            const rect = this.element.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            const centerX = rect.width / 2;
            const centerY = rect.height / 2;
            const rotateX = (y - centerY) / 15;
            const rotateY = (centerX - x) / 15;

            paper.style.transform = `
                perspective(1000px)
                rotateX(${rotateX}deg)
                rotateY(${rotateY}deg)
                translateZ(20px)
            `;
        });

        this.element.addEventListener('mouseleave', () => {
            paper.style.transform = '';
        });
    }

    addClickFlip() {
        this.element.addEventListener('click', () => {
            StickyNoteAnimations.flip(this.element);
        });
    }

    addDoubleClickEdit() {
        this.element.addEventListener('dblclick', () => {
            const textElement = this.element.querySelector('.note-text');
            const currentText = textElement.textContent;

            const input = document.createElement('textarea');
            input.value = currentText;
            input.style.cssText = `
                width: 100%;
                height: 100px;
                font-family: var(--font-handwriting);
                font-size: 1.5rem;
                background: transparent;
                border: 2px dashed rgba(0,0,0,0.3);
                padding: 0.5rem;
                resize: none;
            `;

            textElement.innerHTML = '';
            textElement.appendChild(input);
            input.focus();

            input.addEventListener('blur', () => {
                textElement.textContent = input.value;
            });

            input.addEventListener('keydown', (e) => {
                if (e.key === 'Enter' && e.ctrlKey) {
                    input.blur();
                }
            });
        });
    }

    addShake() {
        setInterval(() => {
            if (Math.random() < 0.1) { // 10% 概率
                StickyNoteAnimations.wiggle(this.element);
            }
        }, 5000);
    }
}

// ========================================
// 导出所有组件
// ========================================

if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        StickyNoteGenerator,
        StickyNoteBoard,
        StickyNoteAnimations,
        StickyNoteUtils,
        StickyNoteInteractive
    };
}
