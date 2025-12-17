(function() {
    const SVG_NS = 'http://www.w3.org/2000/svg';
    const trackedContainers = new Map();
    const paletteTokens = [
        '--accent-cyan',
        '--accent-purple',
        '--accent-pink',
        '--accent-orange',
        '--accent-green',
        '--accent-blue',
        '--accent-emerald',
        '--accent-yellow'
    ];
    const fallbackColors = {
        '--accent-cyan': '#22d3ee',
        '--accent-purple': '#c084fc',
        '--accent-pink': '#f472b6',
        '--accent-orange': '#fb923c',
        '--accent-green': '#4ade80',
        '--accent-blue': '#60a5fa',
        '--accent-emerald': '#34d399',
        '--accent-yellow': '#facc15',
        '--accent-red': '#f87171'
    };

    let uidCounter = 0;
    let cachedRootStyle = null;

    const throttle = (fn, delay) => {
        let lastRun = 0;
        let timer = null;
        return function(...args) {
            const now = Date.now();
            if (now - lastRun >= delay) {
                lastRun = now;
                fn.apply(this, args);
            } else {
                clearTimeout(timer);
                timer = setTimeout(() => {
                    lastRun = Date.now();
                    fn.apply(this, args);
                }, delay - (now - lastRun));
            }
        };
    };

    function getRootStyle() {
        if (!cachedRootStyle) {
            cachedRootStyle = getComputedStyle(document.documentElement);
        }
        return cachedRootStyle;
    }

    function resolveColor(token, fallback) {
        if (!token) {
            return fallback || '#38bdf8';
        }
        if (token.startsWith('rgba') || token.startsWith('#')) {
            return token;
        }
        if (token.startsWith('--')) {
            const value = getRootStyle().getPropertyValue(token);
            if (value && value.trim()) {
                return value.trim();
            }
            return fallbackColors[token] || fallback || '#38bdf8';
        }
        return token;
    }

    function uniqueId(prefix) {
        uidCounter += 1;
        return `${prefix}-${uidCounter}`;
    }

    function ensureOverlay(container, state) {
        if (!state.svg) {
            const svg = document.createElementNS(SVG_NS, 'svg');
            svg.classList.add('svg-overlay');
            svg.setAttribute('role', 'presentation');
            svg.setAttribute('aria-hidden', 'true');
            container.classList.add('svg-enhanced');
            container.insertBefore(svg, container.firstChild);
            state.svg = svg;
        }
        return state.svg;
    }

    function ensureDefs(svg) {
        let defs = svg.querySelector('defs');
        if (!defs) {
            defs = document.createElementNS(SVG_NS, 'defs');
            svg.appendChild(defs);
        }
        return defs;
    }

    function clearSvg(svg) {
        if (!svg) return;
        const defs = svg.querySelector('defs');
        svg.innerHTML = '';
        if (defs) {
            svg.appendChild(defs);
        }
    }

    function setSvgSize(svg, rect) {
        svg.setAttribute('viewBox', `0 0 ${rect.width} ${rect.height}`);
        svg.setAttribute('preserveAspectRatio', 'none');
    }

    function getRelativeRect(element, containerRect) {
        const rect = element.getBoundingClientRect();
        return {
            x: rect.left - containerRect.left,
            y: rect.top - containerRect.top,
            width: rect.width,
            height: rect.height,
            cx: rect.left - containerRect.left + rect.width / 2,
            cy: rect.top - containerRect.top + rect.height / 2
        };
    }

    function createLinearGradient(defs, stops, orientation) {
        const gradientId = uniqueId('gradient');
        const gradient = document.createElementNS(SVG_NS, 'linearGradient');
        gradient.setAttribute('id', gradientId);
        gradient.setAttribute('gradientUnits', 'userSpaceOnUse');

        const { x1 = '0%', y1 = '0%', x2 = '100%', y2 = '100%' } = orientation || {};
        gradient.setAttribute('x1', x1);
        gradient.setAttribute('y1', y1);
        gradient.setAttribute('x2', x2);
        gradient.setAttribute('y2', y2);

        stops.forEach(({ offset, color, opacity }) => {
            const stop = document.createElementNS(SVG_NS, 'stop');
            stop.setAttribute('offset', offset);
            stop.setAttribute('stop-color', resolveColor(color, '#38bdf8'));
            if (typeof opacity === 'number') {
                stop.setAttribute('stop-opacity', opacity);
            }
            gradient.appendChild(stop);
        });

        defs.appendChild(gradient);
        return gradientId;
    }

    function createArrowMarker(defs, color) {
        const markerId = uniqueId('marker');
        const marker = document.createElementNS(SVG_NS, 'marker');
        marker.setAttribute('id', markerId);
        marker.setAttribute('markerWidth', '12');
        marker.setAttribute('markerHeight', '12');
        marker.setAttribute('refX', '10');
        marker.setAttribute('refY', '6');
        marker.setAttribute('orient', 'auto');
        marker.setAttribute('markerUnits', 'strokeWidth');

        const path = document.createElementNS(SVG_NS, 'path');
        path.setAttribute('d', 'M0 0 L12 6 L0 12 Z');
        path.setAttribute('fill', resolveColor(color, '#38bdf8'));
        path.setAttribute('opacity', '0.9');

        marker.appendChild(path);
        defs.appendChild(marker);
        return markerId;
    }

    function createBackgroundGlow(svg, rect, colors) {
        const defs = ensureDefs(svg);
        const gradientId = createLinearGradient(defs, [
            { offset: '0%', color: colors[0], opacity: 0.9 },
            { offset: '100%', color: colors[1], opacity: 0.9 }
        ], { x1: '0%', y1: '0%', x2: '100%', y2: '0%' });

        const background = document.createElementNS(SVG_NS, 'rect');
        background.setAttribute('x', 0);
        background.setAttribute('y', 0);
        background.setAttribute('width', rect.width);
        background.setAttribute('height', rect.height);
        background.setAttribute('rx', Math.min(32, rect.height * 0.1));
        background.setAttribute('fill', `url(#${gradientId})`);
        background.setAttribute('class', 'svg-gradient-bg');

        svg.appendChild(background);
        return { gradientId };
    }

    function paletteColor(index) {
        return paletteTokens[index % paletteTokens.length];
    }

    function drawConceptNetwork(container, svg, containerRect) {
        const cards = Array.from(container.querySelectorAll('.concept-card'));
        if (!cards.length) return;

        const colors = [paletteColor(0), paletteColor(1)];
        const { gradientId } = createBackgroundGlow(svg, containerRect, colors);
        const defs = ensureDefs(svg);

        const centerPoint = cards.reduce((acc, card) => {
            const rect = getRelativeRect(card, containerRect);
            acc.x += rect.cx;
            acc.y += rect.cy;
            return acc;
        }, { x: 0, y: 0 });

        centerPoint.x /= cards.length;
        centerPoint.y /= cards.length;

        const hubGradientId = createLinearGradient(defs, [
            { offset: '0%', color: paletteColor(2), opacity: 0.9 },
            { offset: '100%', color: paletteColor(4), opacity: 0.9 }
        ]);

        const hubGlow = document.createElementNS(SVG_NS, 'circle');
        hubGlow.setAttribute('cx', centerPoint.x);
        hubGlow.setAttribute('cy', centerPoint.y);
        hubGlow.setAttribute('r', Math.min(containerRect.width, containerRect.height) * 0.12 + 36);
        hubGlow.setAttribute('fill', resolveColor('--bg-card', 'rgba(15,23,42,0.8)'));
        hubGlow.setAttribute('opacity', '0.35');
        svg.appendChild(hubGlow);

        const centerCircle = document.createElementNS(SVG_NS, 'circle');
        centerCircle.setAttribute('cx', centerPoint.x);
        centerCircle.setAttribute('cy', centerPoint.y);
        centerCircle.setAttribute('r', 28);
        centerCircle.setAttribute('fill', `url(#${hubGradientId})`);
        centerCircle.setAttribute('class', 'svg-node svg-highlight');
        svg.appendChild(centerCircle);

        cards.forEach((card, index) => {
            const rect = getRelativeRect(card, containerRect);

            const highlight = document.createElementNS(SVG_NS, 'rect');
            highlight.setAttribute('x', rect.x - 16);
            highlight.setAttribute('y', rect.y - 16);
            highlight.setAttribute('width', rect.width + 32);
            highlight.setAttribute('height', rect.height + 32);
            highlight.setAttribute('rx', 24);
            highlight.setAttribute('fill', 'none');
            highlight.setAttribute('stroke', `url(#${gradientId})`);
            highlight.setAttribute('stroke-width', 2.5);
            highlight.setAttribute('class', 'svg-connector');
            highlight.setAttribute('opacity', '0.35');
            svg.appendChild(highlight);

            const line = document.createElementNS(SVG_NS, 'path');
            const midX = (rect.cx + centerPoint.x) / 2;
            const offsetY = (rect.cy < centerPoint.y ? -1 : 1) * Math.max(60, Math.abs(rect.cy - centerPoint.y) * 0.25);
            line.setAttribute('d', `M ${rect.cx} ${rect.cy} Q ${midX} ${centerPoint.y + offsetY} ${centerPoint.x} ${centerPoint.y}`);
            line.setAttribute('stroke', resolveColor(paletteColor(index + 2), '#3b82f6'));
            line.setAttribute('stroke-width', 2);
            line.setAttribute('fill', 'none');
            line.setAttribute('class', 'svg-connector');
            line.setAttribute('opacity', '0.45');
            svg.appendChild(line);

            const node = document.createElementNS(SVG_NS, 'circle');
            node.setAttribute('cx', rect.cx);
            node.setAttribute('cy', rect.cy);
            node.setAttribute('r', Math.min(rect.width, rect.height) * 0.18 + 12);
            node.setAttribute('fill', resolveColor(paletteColor(index), '#38bdf8'));
            node.setAttribute('class', 'svg-node svg-highlight');
            node.setAttribute('opacity', '0.4');
            svg.appendChild(node);
        });
    }

    function drawFlowSequence(container, svg, containerRect) {
        const steps = Array.from(container.querySelectorAll('.problem-step, .flow-step'));
        if (!steps.length) return;

        const defs = ensureDefs(svg);
        const gradientId = createLinearGradient(defs, [
            { offset: '0%', color: paletteColor(3), opacity: 0.9 },
            { offset: '100%', color: paletteColor(5), opacity: 0.9 }
        ], { x1: '0%', y1: '50%', x2: '100%', y2: '50%' });

        const markerId = createArrowMarker(defs, paletteColor(3));

        const background = document.createElementNS(SVG_NS, 'rect');
        background.setAttribute('x', 0);
        background.setAttribute('y', containerRect.height * 0.2);
        background.setAttribute('width', containerRect.width);
        background.setAttribute('height', containerRect.height * 0.6);
        background.setAttribute('rx', 28);
        background.setAttribute('fill', resolveColor('--bg-card', 'rgba(15,23,42,0.8)'));
        background.setAttribute('opacity', '0.2');
        svg.appendChild(background);

        const stepRects = steps.map(step => getRelativeRect(step, containerRect));

        stepRects.forEach((rect, index) => {
            const highlight = document.createElementNS(SVG_NS, 'rect');
            highlight.setAttribute('x', rect.x - 12);
            highlight.setAttribute('y', rect.y - 12);
            highlight.setAttribute('width', rect.width + 24);
            highlight.setAttribute('height', rect.height + 24);
            highlight.setAttribute('rx', 24);
            highlight.setAttribute('fill', `url(#${gradientId})`);
            highlight.setAttribute('opacity', '0.18');
            svg.appendChild(highlight);

            const circle = document.createElementNS(SVG_NS, 'circle');
            circle.setAttribute('cx', rect.cx);
            circle.setAttribute('cy', rect.cy);
            circle.setAttribute('r', Math.min(rect.width, rect.height) * 0.12 + 10);
            circle.setAttribute('fill', resolveColor(paletteColor(index + 1), '#60a5fa'));
            circle.setAttribute('opacity', '0.3');
            circle.setAttribute('class', 'svg-node');
            svg.appendChild(circle);
        });

        for (let i = 0; i < stepRects.length - 1; i += 1) {
            const current = stepRects[i];
            const next = stepRects[i + 1];
            const path = document.createElementNS(SVG_NS, 'path');

            const startX = current.x + current.width;
            const startY = current.cy;
            const endX = next.x;
            const endY = next.cy;
            const deltaX = Math.max((endX - startX) * 0.45, 80);

            path.setAttribute('d', `M ${startX} ${startY} C ${startX + deltaX} ${startY} ${endX - deltaX} ${endY} ${endX} ${endY}`);
            path.setAttribute('stroke', `url(#${gradientId})`);
            path.setAttribute('stroke-width', 4);
            path.setAttribute('fill', 'none');
            path.setAttribute('class', 'svg-connector');
            path.setAttribute('marker-end', `url(#${markerId})`);
            path.setAttribute('opacity', '0.65');
            svg.appendChild(path);
        }
    }

    function drawTimeline(container, svg, containerRect) {
        const items = Array.from(container.querySelectorAll('.timeline-item'));
        if (!items.length) return;

        const defs = ensureDefs(svg);
        const gradientId = createLinearGradient(defs, [
            { offset: '0%', color: paletteColor(0), opacity: 0.9 },
            { offset: '100%', color: paletteColor(4), opacity: 0.9 }
        ], { x1: '0%', y1: '0%', x2: '0%', y2: '100%' });

        const centerX = containerRect.width / 2;

        const line = document.createElementNS(SVG_NS, 'line');
        line.setAttribute('x1', centerX);
        line.setAttribute('x2', centerX);
        line.setAttribute('y1', 0);
        line.setAttribute('y2', containerRect.height);
        line.setAttribute('stroke', `url(#${gradientId})`);
        line.setAttribute('stroke-width', 3);
        line.setAttribute('class', 'svg-connector');
        line.setAttribute('opacity', '0.45');
        svg.appendChild(line);

        const itemRects = items.map(item => {
            const dot = item.querySelector('.timeline-dot') || item;
            return getRelativeRect(dot, containerRect);
        });

        for (let i = 0; i < itemRects.length - 1; i += 1) {
            const current = itemRects[i];
            const next = itemRects[i + 1];

            const path = document.createElementNS(SVG_NS, 'path');
            const controlOffset = (next.cy - current.cy) / 2;
            path.setAttribute('d', `M ${current.cx} ${current.cy} Q ${centerX} ${current.cy + controlOffset} ${next.cx} ${next.cy}`);
            path.setAttribute('stroke', `url(#${gradientId})`);
            path.setAttribute('stroke-width', 2.5);
            path.setAttribute('fill', 'none');
            path.setAttribute('opacity', '0.5');
            path.setAttribute('class', 'svg-connector');
            svg.appendChild(path);
        }

        itemRects.forEach((rect, index) => {
            const pulse = document.createElementNS(SVG_NS, 'circle');
            pulse.setAttribute('cx', rect.cx);
            pulse.setAttribute('cy', rect.cy);
            pulse.setAttribute('r', 26);
            pulse.setAttribute('fill', resolveColor(paletteColor(index), '#22d3ee'));
            pulse.setAttribute('opacity', '0.18');
            svg.appendChild(pulse);

            const node = document.createElementNS(SVG_NS, 'circle');
            node.setAttribute('cx', rect.cx);
            node.setAttribute('cy', rect.cy);
            node.setAttribute('r', 12);
            node.setAttribute('fill', resolveColor(paletteColor(index + 2), '#6366f1'));
            node.setAttribute('class', 'svg-node svg-highlight');
            node.setAttribute('opacity', '0.7');
            svg.appendChild(node);
        });
    }

    function drawArchitecture(container, svg, containerRect) {
        const layers = Array.from(container.querySelectorAll('.architecture-layer'));
        if (!layers.length) return;

        const defs = ensureDefs(svg);
        const colorA = paletteColor(1);
        const colorB = paletteColor(4);
        const { gradientId } = createBackgroundGlow(svg, containerRect, [colorA, colorB]);
        const markerId = createArrowMarker(defs, paletteColor(5));

        const layerRects = layers.map(layer => getRelativeRect(layer, containerRect));
        const columnX = containerRect.width / 2;

        const spine = document.createElementNS(SVG_NS, 'path');
        spine.setAttribute('d', `M ${columnX} 0 L ${columnX} ${containerRect.height}`);
        spine.setAttribute('stroke', `url(#${gradientId})`);
        spine.setAttribute('stroke-width', 3);
        spine.setAttribute('opacity', '0.35');
        spine.setAttribute('class', 'svg-connector');
        svg.appendChild(spine);

        layerRects.forEach((rect, index) => {
            const highlight = document.createElementNS(SVG_NS, 'rect');
            highlight.setAttribute('x', rect.x - 16);
            highlight.setAttribute('y', rect.y - 12);
            highlight.setAttribute('width', rect.width + 32);
            highlight.setAttribute('height', rect.height + 24);
            highlight.setAttribute('rx', 28);
            highlight.setAttribute('fill', resolveColor(paletteColor(index + 1), '#4ade80'));
            highlight.setAttribute('class', 'svg-node');
            highlight.setAttribute('opacity', '0.18');
            svg.appendChild(highlight);

            const connector = document.createElementNS(SVG_NS, 'path');
            const startX = columnX;
            const startY = (index === 0) ? rect.y + rect.height / 2 : layerRects[index - 1].y + layerRects[index - 1].height;
            const endX = rect.cx;
            const endY = rect.y;
            connector.setAttribute('d', `M ${startX} ${startY} Q ${startX} ${(startY + endY) / 2} ${endX} ${endY}`);
            connector.setAttribute('stroke', resolveColor(paletteColor(index + 2), '#38bdf8'));
            connector.setAttribute('stroke-width', 3);
            connector.setAttribute('fill', 'none');
            connector.setAttribute('marker-end', `url(#${markerId})`);
            connector.setAttribute('opacity', '0.45');
            connector.setAttribute('class', 'svg-connector');
            svg.appendChild(connector);
        });
    }

    function selectEnhancer(selector, draw) {
        document.querySelectorAll(selector).forEach(container => {
            if (trackedContainers.has(container)) {
                return;
            }
            const state = {
                draw,
                svg: null,
                pending: false,
                observer: null
            };

            const observer = new ResizeObserver(() => scheduleRender(container));
            observer.observe(container);
            state.observer = observer;
            trackedContainers.set(container, state);
            scheduleRender(container);
        });
    }

    function scheduleRender(container) {
        const state = trackedContainers.get(container);
        if (!state || state.pending) {
            return;
        }
        state.pending = true;
        requestAnimationFrame(() => {
            state.pending = false;
            renderContainer(container);
        });
    }

    function renderContainer(container) {
        const state = trackedContainers.get(container);
        if (!state || !container.isConnected) {
            return;
        }
        const rect = container.getBoundingClientRect();
        if (!rect.width || !rect.height) {
            // Try again later if the element is collapsed.
            setTimeout(() => scheduleRender(container), 200);
            return;
        }

        const svg = ensureOverlay(container, state);
        clearSvg(svg);
        setSvgSize(svg, rect);
        try {
            state.draw(container, svg, rect);
        } catch (error) {
            console.warn('[SVG Enhancer] Failed to render diagram for', container, error);
        }
    }

    const redrawAll = throttle(() => {
        cachedRootStyle = null;
        trackedContainers.forEach((_, container) => scheduleRender(container));
    }, 120);

    function initEnhancer() {
        selectEnhancer('.concept-grid', drawConceptNetwork);
        selectEnhancer('.problem-flow', drawFlowSequence);
        selectEnhancer('.flow-diagram', drawFlowSequence);
        selectEnhancer('.timeline', drawTimeline);
        selectEnhancer('.architecture-diagram', drawArchitecture);

        window.addEventListener('resize', redrawAll);

        const themeObserver = new MutationObserver(mutations => {
            if (mutations.some(mutation => mutation.type === 'attributes' && mutation.attributeName === 'data-theme')) {
                redrawAll();
            }
        });
        themeObserver.observe(document.documentElement, { attributes: true });
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', () => {
            requestAnimationFrame(initEnhancer);
        });
    } else {
        requestAnimationFrame(initEnhancer);
    }
}());
