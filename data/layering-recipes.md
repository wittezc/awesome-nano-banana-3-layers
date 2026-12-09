**English** · [简体中文](./layering-recipes.zh-CN.md) · [日本語](./layering-recipes.ja.md) · [한국어](./layering-recipes.ko.md) · [Português (BR)](./layering-recipes.pt-BR.md) · [Español](./layering-recipes.es.md) · [Français](./layering-recipes.fr.md) · [Deutsch](./layering-recipes.de.md)

# Nano Banana 3 Layering Prompt Recipes

These 4 production-ready templates are distilled from the official Google Developer documentation (`gemini-nano-banana-3` Interactions API) and community-tested workflows. Copy and adapt them directly.

---

## 1. Poster & E-commerce 4-Layer Decomposition (Z-Order + Background Inpainting)

**Use Case:** Split a poster, e-commerce hero image, or promotional visual into 4 full-canvas-registered RGBA layers in a single pass, ready for background replacement (Layer 0 Swap) or 2.5D parallax compositing in web/design tools.

### Key API Parameters
- `generation_config.thinking_level`: `"high"` (multi-layer spatial planning requires high thinking depth)
- `response_format.background`: keep default or `"auto"` (do not force full transparency on the entire multi-layer decomposition request, or Layer 0 background will be lost)
- `response_format.mime_type`: `"image/png"`

### Ready-to-Copy Prompt

```text
Decompose this image into 4 separate full-canvas registered layers in strict back-to-front Z-order, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer):
(Layer 0 - Background) the clean, fully inpainted background environment with all foreground products, subjects, shadows cast by them, and typography completely removed;
(Layer 1 - Midground Prop) the secondary props or studio pedestal isolated at their exact original position and size on a transparent background;
(Layer 2 - Hero Subject) the primary product/subject isolated at its exact original position and size on a transparent background with crisp, non-fringed edges;
(Layer 3 - Foreground Typography) all headline text, badges, and callout lettering isolated at their exact original position and size on a transparent background.
```

### Pitfalls & Best Practices
- Always include `full-canvas registered` and `do not re-center, enlarge, or crop any layer`. Without these constraints, the model tends to auto-center and scale up isolated subjects, breaking pixel-aligned compositing.
- Explicitly specify `fully inpainted background with all foreground ... removed` for Layer 0 so occluded regions are cleanly reconstructed.

---

## 2. Anime & VTuber Character RGBA Part Splitting (Live2D-Ready)

**Use Case:** Split an anime illustration or VTuber character portrait into in-place transparent RGBA parts ready for WebGL or Live2D skeletal rigging.

### Key API Parameters
- `response_format.background`: `"transparent"` (for single-part in-place splitting or multi-turn extraction via `previous_interaction_id`)
- `response_format.image_size`: `"2K"` (preserves fine hair strands, eyelashes, and facial details)
- `generation_config.thinking_level`: `"high"`

### Ready-to-Copy Prompt (In-Place Part Extraction)

```text
From the exact same 2K character portrait, perform in-place RGBA layer splitting while keeping every anatomical landmark pixel-locked to the original coordinates:
1. Extract the bare clean face base (eggshell head + solid neck) with front bangs, side locks, eyebrows, eyes, and mouth completely removed and skin cleanly inpainted. Extend the solid opaque neck cylinder upward by ~50px behind the jawline—DO NOT fade or feather the top neck edge to semi-transparent.
2. Extract the closed-eye state layer at the exact same eye coordinates: hand-painted closed upper eyelids with slightly upturned cat-eye lashes on a transparent background (for cross-fading over open eyes).
3. Extract the front bangs and twin-tails/back hair as separate full-canvas transparent RGBA layers, cleanly inpainting the occluded shoulders and forehead behind them.
4. Keep all edges sharp and despill-clean; do not add drop shadows, glow halos, or checkerboard patterns.
```

### Pitfalls & Best Practices
- **Preventing Neck Gaps:** Never feather or fade the top edge of the neck to semi-transparent. Extend a solid opaque neck cylinder ~50px upward behind the jawline so head rotation never exposes a gap.
- **Keyframed Closed-Eye Layer:** Generating an independent closed-eye layer at the exact same coordinates and cross-fading with the open-eye layer across openness `[0.18, 0.56]` yields far cleaner results than mesh deformation alone.
- **Edge Despill:** When extracting from a green-screen base (e.g., `#00FF00`), pair post-processing with RGB edge-bleed and green despill to eliminate dark or green fringes.

---

## 3. Layered Editable SVG with Live Text & HEX Lock

**Use Case:** Export editable vector posters, SaaS architecture diagrams, or brand assets with genuine `<text>` nodes and exact brand colors.

### Key API Parameters
- `generation_config.image_config.task`: `"svg_layering"` (note: `svg_layering` requires a **single-turn** request)
- `generation_config.thinking_level`: `"medium"` or `"high"`
- `response_format.mime_type`: `"image/svg+xml"` or standard image format paired with `svg_layering`

### Ready-to-Copy Prompt

```text
Create a minimalist vector graphic poster with clean grouped SVG layers and live editable <text> elements (do not convert text to outlined paths):
- Background layer: solid #0F172A deep navy canvas with subtle geometric grid lines in #1E293B.
- Illustration layer: bold geometric centerpiece using strictly the exact HEX palette #7C3AED (primary accent), #F59E0B (highlight), and #F8FAFC (linework).
- Typography layer: render the exact quoted headline "PARIS JAZZ 2026" in clean geometric sans-serif font (e.g., Inter or Futura Bold) in #F8FAFC, and subtitle "LIVE AT LE DUC" in #94A3B8.
Ensure clean vector grouping by semantic layer with zero raster textures, zero photographic gradients, and high contrast.
```

### Pitfalls & Best Practices
- Do **not** chain multi-turn `previous_interaction_id` calls when using `task: "svg_layering"`. If you need to iterate on layout before locking colors, either finish layout exploration in standard multi-turn mode first or lock exact `#HEX` values, quoted copy, and named typefaces in a single turn.
- Avoid requesting photorealistic lighting, film grain, or complex gradients, which can cause the output to degrade into embedded raster images or fragmented vector paths.

---

## 4. Clean Transparent PNG Cutout & 2D Game Sprite

**Use Case:** Game 2D sprite sheets, UI icons, stickers, and slide/web collage assets requiring a pure alpha channel with zero white or gray edge fringes.

### Key API Parameters
- `response_format.background`: `"transparent"` (let the API parameter control transparency; **do not** describe any background in the prompt)
- `response_format.mime_type`: `"image/png"`
- `response_format.aspect_ratio`: specify as needed (e.g., `"1:1"` or `"16:9"`); **do not** write dimensions or aspect ratios inside the prompt

### Ready-to-Copy Prompt

```text
A crisp 2D pixel-art side-scrolling hero character in an idle stance, facing right, wearing a cyan-trimmed dark tactical coat with a glowing amber visor. Clean silhouette, sharp pixel-aligned outer edges, consistent studio lighting from upper-left, isolated subject only.
```

### Pitfalls & Best Practices (Conflict-Word Blocklist)
- **Never use `checkerboard`, `transparent grid`, or `chessboard`:** The model will literally paint black/white/gray grid squares into the PNG pixels.
- **Never describe any background environment or solid backdrop** (such as `on a white background`, `studio backdrop`, or `minimalist room`): Describing a background introduces semi-transparent color fringes along subject edges, degrading alpha cutout quality.
- **Do not attach a text prompt to `task: "upscale"` requests:** When upscaling transparent assets to 4K/8K, pass only the image input and omit `aspect_ratio`—including text triggers a `400` error. Also avoid setting `max_output_tokens`, which can truncate image output.
