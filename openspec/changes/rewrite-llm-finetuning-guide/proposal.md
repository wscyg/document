# Proposal: Rewrite LLM Fine-tuning Guide (大模型微调从0到专家)

## Why

The current "大模型微调1" content exists as separate stage files but needs comprehensive enhancement to create a cohesive, visually stunning, and pedagogically effective learning pathway from beginner to expert in LLM fine-tuning. The requirements document (`要求.html`) outlines a detailed 6-stage learning path with specific skill checkpoints, hardware requirements, and time estimates. The reference format (`参考格式.html`) provides templates for interactive visualizations, code demonstrations, and multi-layered explanations.

**Problem**: The current content lacks:
- Unified visual design system across all stages
- Interactive visualizations for complex concepts (QLoRA, attention mechanisms, loss curves)
- Progressive code examples (Layer 1: core logic → Layer 3: production-ready)
- Embedded capability checks and practical exercises
- Cohesive narrative connecting all 6 stages

## What Changes

### Core Deliverables
1. **6 Enhanced Stage Files** (stage0-5) with:
   - Unified dark theme with cyan/purple/emerald gradient accents
   - SVG-based interactive diagrams (no external chart libraries initially)
   - Multi-layer code examples with syntax highlighting
   - Embedded quiz/checkpoint sections
   - Progress tracking visualizations

2. **Index/Landing Page** (`index.html`):
   - Visual stage roadmap with completion indicators
   - Skill prerequisite checker
   - Hardware compatibility guide
   - Estimated time investment calculator

3. **Shared Component Library**:
   - Reusable CSS classes for code blocks, diagrams, callouts
   - SVG template library (flowcharts, architecture diagrams, timelines)
   - Pure CSS animation patterns (no GSAP initially)

### Visual Design System
- **Color Palette**:
  - Background: `#0b1020` (dark blue-black)
  - Primary accent: `#22d3ee` (cyan)
  - Secondary: `#8b5cf6` (purple)
  - Tertiary: `#34d399` (emerald)
  - Warning/highlight: `#f97316` (orange)
- **Typography**:
  - Chinese: 'Noto Sans SC'
  - English: 'Inter' / 'Poppins'
  - Code: 'JetBrains Mono' / monospace
- **Spacing**: Generous whitespace (24-88px padding)
- **Borders**: Rounded (14-36px radius) with subtle gradients

### Content Structure per Stage

**Stage 0 - Foundations** (3-5 days):
- Prerequisites checklist with auto-assessment
- Python/ML/PyTorch skill validators
- Hardware requirement calculator
- Environment setup wizard

**Stage 1 - Essentials** (5-7 days):
- What is fine-tuning? (演员培训/房屋装修 analogies)
- Why fine-tune? (Domain specificity, format control, safety)
- Methods comparison (Prompt Engineering → RAG → LoRA → Full FT)
- Interactive parameter calculator (batch size, learning rate impacts)

**Stage 2 - Practice** (10-14 days):
- First project: Sentiment classifier walkthrough
- BERT/DistilBERT comparison tool
- Training curve visualization (loss/accuracy plots)
- Debugging flowchart for common issues (OOM, overfitting)

**Stage 3 - Advanced** (14-21 days):
- LoRA/QLoRA deep dive with visual parameter comparison
- LLaMA fine-tuning project (customer service chatbot)
- Instruction format designer
- Attention mechanism visualizer

**Stage 4 - Production** (7-14 days):
- Deployment architecture diagram (interactive)
- Model optimization techniques comparison (INT8/INT4 quantization)
- API service templates with FastAPI
- Monitoring dashboard mockup

**Stage 5 - Research** (ongoing):
- Paper reading guide
- Frontier technique tracker (AdaLoRA, DoRA, LongLoRA)
- Experiment notebook templates

### Technical Implementation Details
- **File size target**: 30-45KB per stage (800-1200 lines HTML)
- **Browser support**: Modern browsers (Chrome 90+, Firefox 88+, Safari 14+)
- **Responsive**: Mobile-friendly breakpoints (768px, 1024px, 1440px)
- **Accessibility**: ARIA labels, keyboard navigation, color contrast WCAG AA

## Impact

### Affected Specs
- **Educational Content Capability** (NEW): Defines requirements for interactive technical tutorials with progressive disclosure, visual pedagogy, and skill assessment

### Affected Code
**New Files** (to be created in `/Users/wangshi05/WebstormProjects/正则化/大模型微调1/`):
- `index.html` (landing page)
- `stage0_foundations.html` (rewrite)
- `stage1_essentials.html` (rewrite)
- `stage2_practice.html` (rewrite)
- `stage3_advanced.html` (rewrite)
- `stage4_production.html` (rewrite)
- `stage5_research.html` (rewrite)
- `shared/styles.css` (component library)
- `shared/diagrams.svg` (SVG templates)
- `shared/code-examples.js` (syntax highlighting, copy-to-clipboard)

**Reference Files** (preserved for pattern guidance):
- `要求.html` (requirements doc - read-only reference)
- `参考格式.html` (format template - read-only reference)

### Dependencies
- **Required**: None (pure HTML/CSS/vanilla JS)
- **Optional** (for future enhancements):
  - Chart.js (for advanced training curve visualizations)
  - KaTeX (for mathematical formula rendering)
  - Ace Editor (for interactive code editing)

### Migration Path
1. Preserve existing `stage*.html` files as `.bak` backups
2. Create new versions incrementally (stage0 → stage5)
3. Test each stage in isolation before integration
4. Final: create index.html to tie all stages together

### Success Metrics
- **Visual consistency**: All stages use unified color palette and component library
- **Code quality**: All code examples runnable with clear Layer 1/2/3 progression
- **Pedagogical effectiveness**: Each stage has 3+ checkpoint quizzes and hands-on exercises
- **Performance**: Page load < 2s on 3G connection, Lighthouse score > 90
- **Accessibility**: WCAG AA compliance, keyboard navigable

### Risks & Mitigation
**Risk**: File size bloat if SVG diagrams are too complex
- **Mitigation**: Use symbol/defs for reusable SVG components, optimize paths with SVGO

**Risk**: Browser compatibility issues with CSS animations
- **Mitigation**: Progressive enhancement, graceful degradation for older browsers

**Risk**: Content becoming outdated (e.g., new PEFT methods)
- **Mitigation**: Modular content blocks, clear update timestamps, "Last updated" badges

### Timeline Estimate
- **Stage 0**: 4-6 hours (prerequisites, setup wizard)
- **Stage 1**: 6-8 hours (concept explanations, comparison tables)
- **Stage 2**: 8-10 hours (walkthrough project, debugging guide)
- **Stage 3**: 10-12 hours (LoRA visualizer, attention demo)
- **Stage 4**: 8-10 hours (architecture diagrams, deployment templates)
- **Stage 5**: 4-6 hours (resource curation, paper guide)
- **Index + Shared Library**: 6-8 hours
- **Testing & Refinement**: 8-10 hours
- **Total**: ~60-80 hours

## Next Steps
1. Review and approve this proposal
2. Create detailed `tasks.md` with implementation checklist
3. Create `design.md` with component architecture and data flow
4. Begin implementation starting with shared component library
5. Validate with `openspec validate rewrite-llm-finetuning-guide --strict`
