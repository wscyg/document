(function () {
    const NS = 'http://www.w3.org/2000/svg';

    function svg(width, height) {
        const el = document.createElementNS(NS, 'svg');
        el.setAttribute('viewBox', `0 0 ${width} ${height}`);
        el.setAttribute('preserveAspectRatio', 'xMidYMid meet');
        return el;
    }

    function el(name, attrs = {}) {
        const node = document.createElementNS(NS, name);
        Object.entries(attrs).forEach(([key, value]) => node.setAttribute(key, value));
        return node;
    }

    function gradient(svgEl, id, stops) {
        let defs = svgEl.querySelector('defs');
        if (!defs) {
            defs = el('defs');
            svgEl.appendChild(defs);
        }
        const grad = el('linearGradient', { id, x1: '0%', y1: '0%', x2: '100%', y2: '0%' });
        stops.forEach(([offset, color, opacity = 1]) => {
            grad.appendChild(el('stop', { offset, 'stop-color': color, 'stop-opacity': opacity }));
        });
        defs.appendChild(grad);
        return `url(#${id})`;
    }

    function renderTimeline(container, config) {
        const width = 920;
        const height = 280;
        const svgEl = svg(width, height);
        const events = config.events || [];

        const base = el('rect', {
            x: 40,
            y: 70,
            width: width - 80,
            height: 140,
            rx: 28,
            fill: 'rgba(8,16,36,0.82)',
            stroke: 'rgba(0,255,255,0.25)'
        });
        svgEl.appendChild(base);

        const line = el('path', {
            d: `M80 ${height / 2} H${width - 80}`,
            stroke: 'rgba(0,255,255,0.45)',
            'stroke-width': 3,
            'stroke-linecap': 'round'
        });
        svgEl.appendChild(line);

        gradient(svgEl, 'timeline-glow', [
            ['0%', '#00ffff'],
            ['100%', '#ff00ff']
        ]);

        const spacing = (width - 160) / Math.max(1, events.length - 1);
        events.forEach((evt, idx) => {
            const cx = 80 + spacing * idx;
            const cy = height / 2;

            const glow = el('circle', {
                cx,
                cy,
                r: 32,
                fill: 'rgba(0,255,255,0.1)'
            });
            svgEl.appendChild(glow);

            const circle = el('circle', {
                cx,
                cy,
                r: 14,
                fill: 'url(#timeline-glow)'
            });
            svgEl.appendChild(circle);

            const topY = cy - 70;
            const bottomY = cy + 70;
            const title = el('text', {
                x: cx,
                y: topY,
                'text-anchor': 'middle',
                'font-size': 16,
                'font-weight': '600',
                fill: 'rgba(255,255,255,0.85)'
            });
            title.textContent = evt.title || `阶段 ${idx + 1}`;
            svgEl.appendChild(title);

            if (evt.subtitle) {
                const subtitle = el('text', {
                    x: cx,
                    y: topY + 20,
                    'text-anchor': 'middle',
                    'font-size': 12,
                    fill: 'rgba(0, 255, 255, 0.7)'
                });
                subtitle.textContent = evt.subtitle;
                svgEl.appendChild(subtitle);
            }

            if (evt.detail) {
                const detail = el('text', {
                    x: cx,
                    y: bottomY,
                    'text-anchor': 'middle',
                    'font-size': 12,
                    fill: 'rgba(204,214,235,0.75)'
                });
                const lines = Array.isArray(evt.detail) ? evt.detail : [evt.detail];
                lines.forEach((lineText, lineIdx) => {
                    const t = detail.cloneNode();
                    t.setAttribute('y', bottomY + lineIdx * 16);
                    t.textContent = lineText;
                    svgEl.appendChild(t);
                });
            }
        });

        container.innerHTML = '';
        container.appendChild(svgEl);
    }

    function renderFlow(container, config) {
        const width = 920;
        const height = 260;
        const svgEl = svg(width, height);
        const stages = config.stages || [];
        const stepWidth = (width - 160) / Math.max(stages.length, 1);

        stages.forEach((stage, idx) => {
            const x = 80 + idx * stepWidth;
            const y = 70;
            const rect = el('rect', {
                x,
                y,
                width: stepWidth - 20,
                height: 140,
                rx: 20,
                fill: 'rgba(8,18,40,0.82)',
                stroke: 'rgba(0,255,255,0.28)'
            });
            svgEl.appendChild(rect);

            const title = el('text', {
                x: x + (stepWidth - 20) / 2,
                y: y + 32,
                'text-anchor': 'middle',
                'font-size': 16,
                fill: 'rgba(0,255,255,0.85)'
            });
            title.textContent = stage.title || `步骤 ${idx + 1}`;
            svgEl.appendChild(title);

            const details = Array.isArray(stage.detail) ? stage.detail : [stage.detail];
            details.filter(Boolean).forEach((text, jdx) => {
                const detail = el('text', {
                    x: x + (stepWidth - 20) / 2,
                    y: y + 60 + jdx * 18,
                    'text-anchor': 'middle',
                    'font-size': 12,
                    fill: 'rgba(204,214,235,0.7)'
                });
                detail.textContent = text;
                svgEl.appendChild(detail);
            });

            if (idx < stages.length - 1) {
                const arrow = el('path', {
                    d: `M ${x + stepWidth - 20} ${y + 70} L ${x + stepWidth + 12} ${y + 70}`,
                    stroke: 'rgba(0,255,255,0.6)',
                    'stroke-width': 4,
                    'stroke-linecap': 'round'
                });
                svgEl.appendChild(arrow);
                const head = el('polygon', {
                    points: `${x + stepWidth + 12},${y + 66} ${x + stepWidth + 24},${y + 70} ${x + stepWidth + 12},${y + 74}`,
                    fill: 'rgba(0,255,255,0.6)'
                });
                svgEl.appendChild(head);
            }
        });

        container.innerHTML = '';
        container.appendChild(svgEl);
    }

    function renderMatrix(container, config) {
        const rows = config.rows || [];
        const cols = config.cols || [];
        const data = config.values || [];
        const cellSize = 46;
        const width = Math.max(cols.length * cellSize + 160, 320);
        const height = Math.max(rows.length * cellSize + 160, 320);
        const svgEl = svg(width, height);

        const background = el('rect', {
            x: 60,
            y: 60,
            width: width - 120,
            height: height - 120,
            rx: 24,
            fill: 'rgba(8,16,36,0.85)',
            stroke: 'rgba(0,255,255,0.25)'
        });
        svgEl.appendChild(background);

        rows.forEach((row, rIdx) => {
            const text = el('text', {
                x: 80,
                y: 110 + rIdx * cellSize,
                'text-anchor': 'end',
                'font-size': 12,
                fill: 'rgba(0,255,255,0.7)'
            });
            text.textContent = row;
            svgEl.appendChild(text);
        });

        cols.forEach((col, cIdx) => {
            const text = el('text', {
                x: 120 + cIdx * cellSize,
                y: 90,
                'text-anchor': 'middle',
                'font-size': 11,
                fill: 'rgba(204,214,235,0.7)'
            });
            text.textContent = col;
            svgEl.appendChild(text);
        });

        rows.forEach((_, rIdx) => {
            cols.forEach((_, cIdx) => {
                const intensity = data[rIdx]?.[cIdx] ?? Math.random();
                const cell = el('rect', {
                    x: 100 + cIdx * cellSize,
                    y: 120 + rIdx * cellSize,
                    width: cellSize - 12,
                    height: cellSize - 12,
                    rx: 10,
                    fill: `rgba(0,255,255,${0.15 + intensity * 0.7})`
                });
                svgEl.appendChild(cell);
            });
        });

        container.innerHTML = '';
        container.appendChild(svgEl);
    }

    function renderNetwork(container, config) {
        const nodes = config.nodes || [];
        const links = config.links || [];
        const width = 900;
        const height = 320;
        const svgEl = svg(width, height);

        links.forEach(link => {
            const source = nodes.find(n => n.id === link.source);
            const target = nodes.find(n => n.id === link.target);
            if (!(source && target)) return;
            const path = el('path', {
                d: `M ${source.x} ${source.y} Q ${(source.x + target.x) / 2} ${(source.y + target.y) / 2 - 40} ${target.x} ${target.y}`,
                stroke: 'rgba(0,255,255,0.25)',
                'stroke-width': 2,
                fill: 'none'
            });
            svgEl.appendChild(path);
        });

        nodes.forEach(node => {
            const circle = el('circle', {
                cx: node.x,
                cy: node.y,
                r: node.size || 26,
                fill: node.fill || 'rgba(8,16,36,0.82)',
                stroke: node.stroke || 'rgba(0,255,255,0.45)',
                'stroke-width': 2
            });
            svgEl.appendChild(circle);

            const label = el('text', {
                x: node.x,
                y: node.y + 4,
                'text-anchor': 'middle',
                'font-size': 13,
                fill: 'rgba(200, 238, 255, 0.88)'
            });
            label.textContent = node.label;
            svgEl.appendChild(label);
        });

        container.innerHTML = '';
        container.appendChild(svgEl);
    }

    const renderers = {
        timeline: renderTimeline,
        flow: renderFlow,
        matrix: renderMatrix,
        network: renderNetwork
    };

    function mount(id, config) {
        const container = document.getElementById(id);
        if (!container) return;
        const renderer = renderers[config.type];
        if (renderer) {
            renderer(container, config);
        }
    }

    document.addEventListener('DOMContentLoaded', () => {
        const diagrams = window.GENESIS_DIAGRAMS || {};
        Object.entries(diagrams).forEach(([id, config]) => mount(id, config));
    });
})();
