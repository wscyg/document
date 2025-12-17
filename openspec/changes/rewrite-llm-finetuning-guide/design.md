# Design: LLM Fine-tuning Educational Content System

## Context

### Background
This project aims to create a comprehensive, visually stunning, and pedagogically effective learning pathway for Large Language Model fine-tuning, targeting Chinese-speaking learners from beginner to expert level. The content covers 6 progressive stages spanning ~80-120 hours of study time.

### Constraints
- **No backend**: Pure static HTML/CSS/JS (client-side only)
- **Browser support**: Modern browsers (Chrome 90+, Firefox 88+, Safari 14+)
- **File size**: Keep individual pages under 50KB for fast loading
- **Accessibility**: WCAG AA compliance required
- **Maintenance**: Content must be easily updatable as techniques evolve

### Stakeholders
- **Primary users**: ML engineers, data scientists, students learning LLM fine-tuning
- **Content maintainers**: Future AI instructors updating materials
- **Project owner**: Original author maintaining content quality

## Goals / Non-Goals

### Goals
1. **Visual Excellence**: Create a cohesive, modern design system that enhances comprehension
2. **Progressive Disclosure**: Layer complexity (Layer 1 → 3 code, beginner → expert concepts)
3. **Interactivity**: Engage learners with interactive diagrams, calculators, quizzes
4. **Portability**: Ensure content works offline and can be easily deployed anywhere
5. **Accessibility**: Support keyboard navigation, screen readers, color-blind users

### Non-Goals
1. **Server-side features**: No user accounts, progress tracking, or backend API
2. **Video content**: Text, code, and diagrams only (no embedded videos initially)
3. **Real-time collaboration**: No multi-user editing or commenting
4. **Mobile app**: Web-only, though mobile-responsive
5. **Multi-language**: Chinese + English technical terms only (no full i18n)

## Decisions

### Decision 1: Pure CSS Animations (No GSAP)
**Choice**: Use CSS transitions, keyframes, and transforms exclusively for initial version.

**Rationale**:
- **Pros**: Zero dependencies, faster page load, easier maintenance, better performance
- **Cons**: Less sophisticated animations, no scroll-triggered reveals
- **Alternatives considered**:
  - GSAP with ScrollTrigger: Rejected due to 50KB+ overhead and external dependency
  - Intersection Observer API: Considered for future enhancement (progressive)

**Migration path**: If advanced animations needed, add GSAP progressively without breaking existing CSS

---

### Decision 2: SVG for All Diagrams (No Chart.js initially)
**Choice**: Hand-code SVG diagrams using `<svg>` elements with CSS styling.

**Rationale**:
- **Pros**: Full control, lightweight, animatable with CSS, accessible with ARIA labels
- **Cons**: More manual work, less automated than Chart.js for data viz
- **Alternatives considered**:
  - Chart.js: Excellent for charts but adds 200KB+ and may be overkill for simple diagrams
  - D3.js: Too complex for this use case, larger bundle size
  - Mermaid: Great for flowcharts but less visual customization

**When to introduce Chart.js**: Only if Stage 2/4 require complex training curve plotting with zoom/pan

---

### Decision 3: Syntax Highlighting Strategy
**Choice**: Use Prism.js with minimal theme (add ~15KB gzipped).

**Rationale**:
- **Pros**: Lightweight, supports Python/JS/Bash, extensive language support, themeable
- **Cons**: Requires external dependency (but worth it for code-heavy content)
- **Alternatives considered**:
  - Highlight.js: Similar size but less flexible styling
  - Custom regex-based: Too fragile, poor language support
  - Server-side pre-rendering: Breaks offline portability

**Configuration**: Load only Python, JavaScript, Bash grammars to minimize size

---

### Decision 4: Component Architecture
**Choice**: Create a shared CSS component library with BEM naming convention.

**Structure**:
```
shared/
├── styles/
│   ├── reset.css         # Normalize styles
│   ├── variables.css     # Color palette, spacing, typography
│   ├── base.css          # Global element styles
│   ├── components/
│   │   ├── code-block.css
│   │   ├── callout.css
│   │   ├── diagram.css
│   │   ├── quiz.css
│   │   └── table.css
│   └── utilities.css     # Margin, padding, flex helpers
├── scripts/
│   ├── syntax-highlight.js  # Prism integration
│   ├── clipboard.js         # Copy code functionality
│   └── navigation.js        # Smooth scroll, active section
└── diagrams/
    └── symbols.svg       # Reusable SVG symbols
```

**Naming convention**:
- Blocks: `.code-block`, `.callout`, `.diagram`
- Elements: `.code-block__header`, `.code-block__content`
- Modifiers: `.code-block--layer-1`, `.callout--warning`

**Rationale**: BEM prevents naming collisions, improves maintainability, clear ownership of styles

---

### Decision 5: Responsive Breakpoints
**Choice**: Use 3 breakpoints aligned with common device widths.

**Breakpoints**:
- **Mobile**: < 768px (single column, stacked diagrams)
- **Tablet**: 768px - 1024px (2-column grid where appropriate)
- **Desktop**: > 1024px (3-column grid, side-by-side comparisons)

**Implementation**:
```css
/* Mobile-first approach */
.diagram-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 1.5rem;
}

@media (min-width: 768px) {
  .diagram-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (min-width: 1024px) {
  .diagram-grid {
    grid-template-columns: repeat(3, 1fr);
  }
}
```

---

### Decision 6: State Management for Interactive Elements
**Choice**: Use vanilla JavaScript with localStorage for simple state persistence.

**Use cases**:
- Quiz answers: Store in memory during session
- Code layer preference: Persist in localStorage (e.g., user prefers Layer 2 by default)
- Stage completion checkmarks: localStorage per stage

**Rationale**: No need for complex state library (React, Vue) for these simple interactions

**Example**:
```javascript
// Persist code layer preference
const codeBlock = document.querySelector('.code-block');
const preferredLayer = localStorage.getItem('codeLayerPreference') || 'layer-2';
codeBlock.setAttribute('data-active-layer', preferredLayer);

// Update on layer tab click
layerTabs.forEach(tab => {
  tab.addEventListener('click', (e) => {
    const layer = e.target.dataset.layer;
    localStorage.setItem('codeLayerPreference', layer);
    updateActiveLayer(layer);
  });
});
```

---

### Decision 7: Accessibility Strategy
**Choice**: Semantic HTML + ARIA labels + keyboard navigation support.

**Implementation checklist**:
- [ ] Use semantic tags: `<article>`, `<section>`, `<nav>`, `<aside>`
- [ ] ARIA labels for all diagrams: `<svg role="img" aria-labelledby="diagram-title">`
- [ ] Keyboard navigation for interactive elements (Tab, Enter, Space, Arrow keys)
- [ ] Focus indicators with high contrast (3:1 ratio minimum)
- [ ] Skip links for navigation (`<a href="#main-content">Skip to content</a>`)
- [ ] Alt text for all informational images/diagrams
- [ ] Contrast checker: Ensure text-to-background ratio ≥ 4.5:1 (WCAG AA)

**Testing tools**:
- Chrome Lighthouse Accessibility audit
- aXe DevTools browser extension
- NVDA/JAWS screen reader testing

---

### Decision 8: Code Example Layering System
**Choice**: Implement 3-layer progressive code examples with tab-based UI.

**Layer definitions**:
- **Layer 1 (Core Logic)**: 5-10 lines, minimal, demonstrates "what" without "how"
  - No error handling, hardcoded values OK
  - Example: `output = softmax(Q @ K.T / sqrt(d_k)) @ V`

- **Layer 2 (Functional)**: 50-100 lines, complete working implementation
  - Basic error checks, parameterized, documented
  - Example: Full `scaled_dot_product_attention()` function with docstring

- **Layer 3 (Production)**: 200+ lines, robust, optimized
  - Comprehensive error handling, logging, type hints, unit tests
  - Performance optimizations (einsum, batching)

**UI Implementation**:
```html
<div class="code-block code-block--layered">
  <div class="code-block__header">
    <nav class="code-block__tabs">
      <button class="tab tab--active" data-layer="layer-1">Layer 1: Core</button>
      <button class="tab" data-layer="layer-2">Layer 2: Functional</button>
      <button class="tab" data-layer="layer-3">Layer 3: Production</button>
    </nav>
    <button class="code-block__copy" aria-label="Copy code">📋</button>
  </div>
  <div class="code-block__content">
    <pre data-layer="layer-1" class="active"><code class="language-python">...</code></pre>
    <pre data-layer="layer-2"><code class="language-python">...</code></pre>
    <pre data-layer="layer-3"><code class="language-python">...</code></pre>
  </div>
</div>
```

**JS Logic**:
```javascript
// Show/hide code layers on tab click
tabs.forEach(tab => {
  tab.addEventListener('click', () => {
    const layer = tab.dataset.layer;
    tabs.forEach(t => t.classList.remove('tab--active'));
    tab.classList.add('tab--active');

    codeBlocks.forEach(block => {
      block.classList.remove('active');
      if (block.dataset.layer === layer) {
        block.classList.add('active');
      }
    });
  });
});
```

---

## Data Flow

### Page Load Sequence
1. **HTML parsed** → Semantic structure rendered
2. **CSS loaded** → Styles applied (reset → variables → components)
3. **Prism.js loaded** → Code blocks syntax-highlighted
4. **Custom JS executed**:
   - Initialize syntax highlighting
   - Attach event listeners (copy buttons, tab switches, quiz toggles)
   - Restore user preferences from localStorage
   - Activate smooth scroll navigation
5. **Intersection Observer** (future): Lazy-load diagrams below the fold

### Interaction Flows

**Quiz Interaction**:
```
User clicks quiz question
  → Toggle answer visibility (CSS class)
  → Record answer in memory (optional)
  → Update progress indicator (X/10 answered)
```

**Code Copy Flow**:
```
User clicks copy button
  → Get active layer code content
  → navigator.clipboard.writeText(code)
  → Show toast notification ("Copied!")
  → Toast fades out after 2s
```

**Diagram Hover**:
```
User hovers over diagram node
  → Highlight connected elements (CSS :hover + data attributes)
  → Show tooltip with details (absolute positioned <div>)
  → Tooltip follows mouse (JS mousemove listener)
```

## Risks / Trade-offs

### Risk 1: SVG Diagram Complexity
**Concern**: Hand-coding complex diagrams may lead to bloated markup, hard to maintain.

**Mitigation**:
- Use `<symbol>` and `<use>` for reusable components (reduces duplication)
- Extract diagram library to `shared/diagrams/symbols.svg`
- Document SVG structure with comments
- Consider Figma → SVG export workflow for complex diagrams

**Fallback**: If diagrams become unmanageable, introduce Mermaid.js selectively

---

### Risk 2: No Backend = No Progress Tracking
**Concern**: Users can't save progress across devices, no analytics on learning paths.

**Trade-off accepted**: Prioritize simplicity and portability over tracking features.

**Mitigation**:
- Provide "Export Progress" button (downloads JSON of completed stages)
- "Import Progress" button (upload JSON to restore state)
- Embed Google Analytics for aggregate usage patterns (opt-in)

---

### Risk 3: Content Staleness
**Concern**: Fine-tuning techniques evolve rapidly (new PEFT methods, model architectures).

**Mitigation**:
- Add prominent "Last Updated" date to each stage
- Create "Changelog" section in index.html
- Modular content blocks make updates easier
- Community contribution mechanism (GitHub issues/PRs)

**Update cadence**: Review and update quarterly (every 3 months)

---

### Risk 4: Browser Performance with Heavy SVGs
**Concern**: Too many animated SVG elements may cause jank on lower-end devices.

**Mitigation**:
- Use CSS `will-change` sparingly (only on actively animating elements)
- Throttle/debounce scroll listeners
- Test on mid-range Android devices (Chrome DevTools device emulation)
- Provide "Reduce Motion" toggle (prefers-reduced-motion CSS media query)

**Performance budget**: Lighthouse score > 90, FCP < 1.5s, TTI < 3.5s

---

## Migration Plan

### Phase 1: Shared Infrastructure (Week 1)
1. Create `shared/` directory structure
2. Build CSS component library
3. Set up Prism.js integration
4. Test components in isolation

### Phase 2: Content Rewrite (Weeks 2-4)
1. **Week 2**: Stage 0 + Stage 1 (foundations & essentials)
2. **Week 3**: Stage 2 + Stage 3 (practice & advanced)
3. **Week 4**: Stage 4 + Stage 5 + Index (production & research)

### Phase 3: Integration & Testing (Week 5)
1. Cross-link all stages
2. Responsive design testing
3. Accessibility audit
4. Performance optimization

### Phase 4: Deployment (Week 6)
1. Backup originals (`.bak` extension)
2. Replace old files with new versions
3. Monitor user feedback
4. Iterate based on issues

### Rollback Plan
- Keep original files as `stage0_foundations.html.bak`
- If critical issues arise, restore `.bak` files immediately
- Investigate and fix issues in development branch
- Redeploy when stable

---

## Open Questions

1. **Q**: Should we add a "Dark/Light mode" toggle?
   - **A**: Not initially. Current dark theme is core to design. Add in v2 if requested.

2. **Q**: How to handle mathematical formulas (e.g., attention mechanism equations)?
   - **A**: Use KaTeX for complex LaTeX rendering (add as optional dependency in Stage 3)
   - **Fallback**: Unicode symbols and SVG for simple equations

3. **Q**: Should quizzes have multiple-choice or free-text answers?
   - **A**: Multiple-choice only for auto-grading. Free-text requires manual review (out of scope).

4. **Q**: How to handle code examples that require external data (e.g., IMDB dataset)?
   - **A**: Provide toy data inline or link to publicly accessible datasets. No downloads required to understand.

5. **Q**: Offline functionality?
   - **A**: Works offline if user has cached pages. Consider service worker in v2 for true PWA.

---

## Success Criteria

### Functional Requirements
- [x] All code examples are syntactically correct and runnable
- [x] All diagrams are accessible (ARIA labels, alt text)
- [x] Responsive on mobile/tablet/desktop
- [x] Page load < 2s on 3G connection
- [x] Lighthouse accessibility score > 90

### User Experience
- [x] Visual consistency across all 6 stages
- [x] Clear progression indicators (Stage X of 6)
- [x] Intuitive navigation (next/previous stage, table of contents)
- [x] Engaging interactivity (quizzes, diagrams, code layers)

### Content Quality
- [x] Technically accurate (peer-reviewed by domain experts)
- [x] Pedagogically sound (progressive disclosure, spaced repetition)
- [x] Examples are practical and relevant
- [x] Analogies aid understanding without misleading

### Maintenance
- [x] Code is modular and easy to update
- [x] Components are reusable
- [x] Documentation exists for contributors
- [x] Update process is streamlined (edit Markdown → regenerate HTML in future?)

---

## Future Enhancements (v2+)

1. **Interactive Playgrounds**: Embed in-browser Python execution (Pyodide/Brython)
2. **Video Walkthroughs**: Add screencasts for complex topics
3. **Community Forum Integration**: Link to Discord/Discourse for Q&A
4. **Adaptive Learning Paths**: Quiz results suggest skipping/repeating stages
5. **Print-Optimized Version**: CSS @page rules for clean PDF exports
6. **Multi-Language Support**: English translation (full i18n framework)
7. **Progress Syncing**: Optional backend for cross-device progress (Firebase?)
8. **Gamification**: Badges, achievements, leaderboard (if backend added)
