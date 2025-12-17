## ADDED Requirements

### Requirement: Transformer Mask Deep-Dive Documentation
The system SHALL provide a comprehensive deep-dive documentation page that explains Transformer encoder/decoder internals and masking (padding and look-ahead), with step-by-step visuals and annotated explanations.

#### Scenario: New page available
- **WHEN** the site is built
- **THEN** a page `docs/site/transformer_masks.html` exists with the deep-dive content

#### Scenario: Visual consistency
- **WHEN** viewing any deep-dive SVG
- **THEN** the specified color palette and labels (dims, flow arrows, legends) are present

### Requirement: 27 SVG Visuals
The system MUST include at least 27 SVGs covering encoder stack, encoder layer, attention flows, padding mask, look-ahead mask, decoder stack, generation steps, math relations, and debugging visuals.

#### Scenario: SVG 1 present
- **WHEN** the assets are inspected
- **THEN** `docs/assets/svg/transformer-masks/svg01-encoder-stack.svg` exists with size 900×800 and required annotations

#### Scenario: Incremental delivery
- **WHEN** the site is built before all SVGs are done
- **THEN** the existing implemented SVGs are visible, and remaining items are tracked in `openspec/changes/update-transformer-mask-visuals/tasks.md`

