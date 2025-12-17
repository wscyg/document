## Why
We need a textbook-level, highly visual deep dive on Transformer encoder/decoder internals and masking mechanisms (padding and look-ahead), matching the provided 27-SVG plan. This is a new educational capability beyond the current overview in `docs/transformer.md`.

## What Changes
- Add a new deep-dive document `docs/transformer_masks.md` focused on encoder/decoder and mask mechanics with step-by-step visuals.
- Add at least 27 high-quality, consistent SVGs under `docs/assets/svg/transformer-masks/` following the specified color palette and annotations.
- Start incremental delivery SVG-by-SVG (begin with SVG 1) to ensure correctness and consistency.
- Update static site builder to publish `transformer_masks.html`.

## Impact
- Affected docs: `docs/transformer_masks.md`, `docs/svg_templates.md` (palette addition), `docs/assets/svg/transformer-masks/*`.
- Affected tooling: `scripts/build_site.py` (add page).
- No runtime code or model training code affected.

