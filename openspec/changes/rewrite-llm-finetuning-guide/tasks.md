# Tasks: Rewrite LLM Fine-tuning Guide

## 1. Setup & Foundation
- [ ] 1.1 Create directory structure (`大模型微调1/shared/`)
- [ ] 1.2 Initialize shared CSS variables and reset styles
- [ ] 1.3 Create SVG symbol library for reusable diagram components
- [ ] 1.4 Set up syntax highlighting system (Prism.js or custom)
- [ ] 1.5 Create utility JavaScript module (copy-to-clipboard, section navigation)

## 2. Shared Component Library
- [ ] 2.1 Design and code CSS components:
  - [ ] 2.1.1 Code block with layer tabs (Layer 1/2/3)
  - [ ] 2.1.2 Callout boxes (💡 tip, ⚠️ warning, 🔍 debug, ✅ success)
  - [ ] 2.1.3 Progress bars and stage indicators
  - [ ] 2.1.4 Comparison tables with highlight rows
  - [ ] 2.1.5 Quiz/checkpoint cards with toggle answers
- [ ] 2.2 Create SVG diagram templates:
  - [ ] 2.2.1 Flowchart components (nodes, connectors, decision diamonds)
  - [ ] 2.2.2 Architecture diagrams (boxes, arrows, layers)
  - [ ] 2.2.3 Timeline/roadmap visualizations
  - [ ] 2.2.4 Matrix/heatmap grids
- [ ] 2.3 Document component usage in `shared/README.md`

## 3. Index/Landing Page
- [ ] 3.1 Create visual stage roadmap with SVG
  - [ ] 3.1.1 6-stage progression diagram
  - [ ] 3.1.2 Hover effects showing stage details
  - [ ] 3.1.3 Estimated time badges per stage
- [ ] 3.2 Build prerequisite skill checker
  - [ ] 3.2.1 Interactive checklist (Python, ML, PyTorch, Transformer)
  - [ ] 3.2.2 Skill level indicator (beginner/intermediate/advanced)
  - [ ] 3.2.3 Recommended path suggestion based on skills
- [ ] 3.3 Create hardware compatibility guide
  - [ ] 3.3.1 GPU memory requirement calculator
  - [ ] 3.3.2 Model size selector (BERT → LLaMA 70B)
  - [ ] 3.3.3 Cloud vs local recommendation
- [ ] 3.4 Add "Quick Start" and "Full Journey" navigation buttons

## 4. Stage 0: Foundations (前置准备)
- [ ] 4.1 Rewrite HTML structure with semantic sections
- [ ] 4.2 Create prerequisite checklist with auto-assessment
  - [ ] 4.2.1 Python skills checklist
  - [ ] 4.2.2 Machine learning fundamentals
  - [ ] 4.2.3 PyTorch basics
  - [ ] 4.2.4 Transformer architecture knowledge
- [ ] 4.3 Build hardware requirement comparison table
  - [ ] 4.3.1 Display memory requirements (BERT → LLaMA variants)
  - [ ] 4.3.2 Free vs paid GPU options
- [ ] 4.4 Create environment setup wizard
  - [ ] 4.4.1 OS detection and tailored instructions
  - [ ] 4.4.2 Package installation checklist
  - [ ] 4.4.3 Verification code snippets

## 5. Stage 1: Essentials (基础理解)
- [ ] 5.1 Rewrite core concept explanations
  - [ ] 5.1.1 "What is fine-tuning?" with演员培训 analogy + SVG diagram
  - [ ] 5.1.2 "Why fine-tune?" with 3 real-world scenarios
  - [ ] 5.1.3 Pre-training vs fine-tuning timeline visualization
- [ ] 5.2 Create method comparison section
  - [ ] 5.2.1 Interactive decision tree (Prompt → RAG → LoRA → Full FT)
  - [ ] 5.2.2 Comparison table with data requirements and costs
  - [ ] 5.2.3 Parameter count visualizer (0 → 100M+)
- [ ] 5.3 Build fine-tuning family tree diagram
  - [ ] 5.3.1 Full FT branch (SFT, Instruction Tuning, RLHF)
  - [ ] 5.3.2 PEFT branches (Adapter, Prefix, LoRA, BitFit)
  - [ ] 5.3.3 Interactive expand/collapse nodes
- [ ] 5.4 Add checkpoint quiz (10 questions)

## 6. Stage 2: Practice (实践入门)
- [ ] 6.1 Rewrite sentiment classifier project
  - [ ] 6.1.1 Project overview with expected outcomes
  - [ ] 6.1.2 7-step walkthrough with progress tracker
  - [ ] 6.1.3 Data preparation section with EDA visuals
- [ ] 6.2 Create code examples with 3 layers
  - [ ] 6.2.1 Layer 1: Core logic (5-10 lines)
  - [ ] 6.2.2 Layer 2: Functional version (50-100 lines)
  - [ ] 6.2.3 Layer 3: Production-ready (200+ lines with error handling)
- [ ] 6.3 Build training visualization section
  - [ ] 6.3.1 Loss curve SVG diagram (train vs validation)
  - [ ] 6.3.2 Accuracy progression chart
  - [ ] 6.3.3 Overfitting indicator (gap between curves)
- [ ] 6.4 Create debugging flowchart
  - [ ] 6.4.1 OOM (Out of Memory) diagnostic tree
  - [ ] 6.4.2 Loss not decreasing troubleshooter
  - [ ] 6.4.3 Overfitting solutions checklist
- [ ] 6.5 Add 3 practice exercises with solutions

## 7. Stage 3: Advanced (进阶技术)
- [ ] 7.1 LoRA deep dive
  - [ ] 7.1.1 Low-rank decomposition visual explanation
  - [ ] 7.1.2 Parameter comparison: Full FT vs LoRA (interactive calculator)
  - [ ] 7.1.3 r (rank) value impact simulator
- [ ] 7.2 QLoRA optimization section
  - [ ] 7.2.1 4-bit quantization visualization
  - [ ] 7.2.2 Memory footprint comparison chart
  - [ ] 7.2.3 Double quantization explainer
- [ ] 7.3 LLaMA customer service chatbot project
  - [ ] 7.3.1 Instruction format designer tool
  - [ ] 7.3.2 QKV three-space projection diagram
  - [ ] 7.3.3 Attention weight heatmap visualizer
- [ ] 7.4 Create hyperparameter tuning guide
  - [ ] 7.4.1 Learning rate scheduler comparison
  - [ ] 7.4.2 Batch size vs gradient accumulation explainer
  - [ ] 7.4.3 Warmup steps calculator
- [ ] 7.5 Add catastrophic forgetting mitigation strategies

## 8. Stage 4: Production (生产部署)
- [ ] 8.1 Deployment architecture diagram
  - [ ] 8.1.1 Multi-layer architecture (Load Balancer → API → Model Service)
  - [ ] 8.1.2 Interactive component breakdown
  - [ ] 8.1.3 Scalability considerations annotated
- [ ] 8.2 Model optimization techniques
  - [ ] 8.2.1 Quantization comparison (FP16 → INT8 → INT4)
  - [ ] 8.2.2 Inference speed vs accuracy trade-off chart
  - [ ] 8.2.3 KV cache visualization
- [ ] 8.3 Create API service templates
  - [ ] 8.3.1 FastAPI endpoint code (3-layer format)
  - [ ] 8.3.2 Request/response format examples
  - [ ] 8.3.3 Error handling patterns
- [ ] 8.4 Build monitoring section
  - [ ] 8.4.1 Key metrics dashboard mockup (QPS, latency, GPU usage)
  - [ ] 8.4.2 Alert threshold recommendations
  - [ ] 8.4.3 Log structure examples
- [ ] 8.5 Cost optimization strategies
  - [ ] 8.5.1 Cloud provider comparison table
  - [ ] 8.5.2 Spot instance vs on-demand calculator
  - [ ] 8.5.3 Batch processing efficiency tips

## 9. Stage 5: Research (前沿研究)
- [ ] 9.1 Create research navigation guide
  - [ ] 9.1.1 Top conference roadmap (ACL, NeurIPS, ICML, ICLR)
  - [ ] 9.1.2 arXiv monitoring strategy
  - [ ] 9.1.3 Paper reading template
- [ ] 9.2 Frontier technique tracker
  - [ ] 9.2.1 Recent advances timeline (2023-2025)
  - [ ] 9.2.2 Technique comparison: AdaLoRA, DoRA, LoRA+, QLoRA-XL
  - [ ] 9.2.3 Long-context methods (LongLoRA, ALiBi, RoPE)
- [ ] 9.3 Experiment notebook templates
  - [ ] 9.3.1 Hypothesis → Experiment → Analysis workflow
  - [ ] 9.3.2 Ablation study template
  - [ ] 9.3.3 Result visualization checklist

## 10. Integration & Testing
- [ ] 10.1 Cross-link all stages in navigation
- [ ] 10.2 Test all code examples for syntax errors
- [ ] 10.3 Validate all external links
- [ ] 10.4 Check responsive design on mobile/tablet/desktop
- [ ] 10.5 Run accessibility audit (Lighthouse, aXe)
- [ ] 10.6 Optimize images and SVGs (SVGO, ImageOptim)
- [ ] 10.7 Test page load performance (aim for <2s on 3G)
- [ ] 10.8 Spell check and grammar review (Chinese + English)
- [ ] 10.9 Peer review for technical accuracy

## 11. Documentation & Polish
- [ ] 11.1 Create README.md for the project
- [ ] 11.2 Add "Last Updated" timestamps to each stage
- [ ] 11.3 Create print-friendly CSS variant
- [ ] 11.4 Add social sharing meta tags (Open Graph, Twitter Cards)
- [ ] 11.5 Generate sitemap.xml
- [ ] 11.6 Create feedback/issue reporting mechanism

## 12. Deployment
- [ ] 12.1 Final validation pass
- [ ] 12.2 Backup original files
- [ ] 12.3 Deploy to production
- [ ] 12.4 Monitor analytics and user feedback
- [ ] 12.5 Plan iterative improvements based on feedback
