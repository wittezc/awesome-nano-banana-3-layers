[English](./layering-recipes.md) · [简体中文](./layering-recipes.zh-CN.md) · [日本語](./layering-recipes.ja.md) · [한국어](./layering-recipes.ko.md) · [Português (BR)](./layering-recipes.pt-BR.md) · [Español](./layering-recipes.es.md) · [Français](./layering-recipes.fr.md) · **Deutsch**

# Nano Banana 3 Layering-Prompt-Rezepte

Diese 4 produktionsreifen Vorlagen stammen aus der offiziellen Google-Developer-Dokumentation (`gemini-nano-banana-3` Interactions API) sowie praxiserprobten Community-Workflows. Du kannst sie direkt kopieren und anpassen.

---

## 1. Poster- & E-Commerce-4-Ebenen-Zerlegung (Z-Order + Hintergrund-Inpainting)

**Anwendungsfall:** Zerlegt ein Poster, ein E-Commerce-Hero-Bild oder ein Werbemotiv in einem einzigen Durchgang in 4 exakt auf die gesamte Zeichenfläche ausgerichtete (full-canvas-registered) RGBA-Ebenen – bereit für den Hintergrundaustausch (Layer 0 Swap) oder 2.5D-Parallax-Compositing in Web- und Design-Tools.

### Wichtige API-Parameter
- `generation_config.thinking_level`: `"high"` (räumliche Planung über mehrere Ebenen erfordert eine hohe Thinking-Tiefe)
- `response_format.background`: Standard beibehalten oder `"auto"` (erzwinge bei der gesamten Multi-Layer-Zerlegung keine vollständige Transparenz, da sonst der Hintergrund in Layer 0 verloren geht)
- `response_format.mime_type`: `"image/png"`

### Kopierfertiger Prompt

```text
Decompose this image into 4 separate full-canvas registered layers in strict back-to-front Z-order, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer):
(Layer 0 - Background) the clean, fully inpainted background environment with all foreground products, subjects, shadows cast by them, and typography completely removed;
(Layer 1 - Midground Prop) the secondary props or studio pedestal isolated at their exact original position and size on a transparent background;
(Layer 2 - Hero Subject) the primary product/subject isolated at its exact original position and size on a transparent background with crisp, non-fringed edges;
(Layer 3 - Foreground Typography) all headline text, badges, and callout lettering isolated at their exact original position and size on a transparent background.
```

### Fallstricke & Best Practices
- Gib immer `full-canvas registered` und `do not re-center, enlarge, or crop any layer` an. Ohne diese Einschränkungen neigt das Modell dazu, isolierte Motive automatisch zu zentrieren und zu vergrößern, was pixelgenaues Compositing zerstört.
- Spezifiziere für Layer 0 ausdrücklich `fully inpainted background with all foreground ... removed`, damit verdeckte Bereiche sauber rekonstruiert werden.

---

## 2. Anime- & VTuber-Charakter RGBA-Teilezerlegung (Live2D-Ready)

**Anwendungsfall:** Zerlegt eine Anime-Illustration oder ein VTuber-Charakterporträt in positionsgetreue, transparente RGBA-Teile – direkt bereit für WebGL oder Live2D-Skelett-Rigging.

### Wichtige API-Parameter
- `response_format.background`: `"transparent"` (für positionsgetreue Einzelteil-Zerlegung oder Multi-Turn-Extraktion über `previous_interaction_id`)
- `response_format.image_size`: `"2K"` (erhält feine Haarsträhnen, Wimpern und Gesichtsdetails)
- `generation_config.thinking_level`: `"high"`

### Kopierfertiger Prompt (Positionsgetreue Teilextraktion)

```text
From the exact same 2K character portrait, perform in-place RGBA layer splitting while keeping every anatomical landmark pixel-locked to the original coordinates:
1. Extract the bare clean face base (eggshell head + solid neck) with front bangs, side locks, eyebrows, eyes, and mouth completely removed and skin cleanly inpainted. Extend the solid opaque neck cylinder upward by ~50px behind the jawline—DO NOT fade or feather the top neck edge to semi-transparent.
2. Extract the closed-eye state layer at the exact same eye coordinates: hand-painted closed upper eyelids with slightly upturned cat-eye lashes on a transparent background (for cross-fading over open eyes).
3. Extract the front bangs and twin-tails/back hair as separate full-canvas transparent RGBA layers, cleanly inpainting the occluded shoulders and forehead behind them.
4. Keep all edges sharp and despill-clean; do not add drop shadows, glow halos, or checkerboard patterns.
```

### Fallstricke & Best Practices
- **Lücken am Hals vermeiden:** Lass die obere Kante des Halses niemals halbtransparent auslaufen oder weichzeichnen. Verlängere einen deckenden Halszylinder um ~50px nach oben hinter die Kieferlinie, damit bei Kopfdrehungen keine Lücke entsteht.
- **Keyframe-Ebene für geschlossene Augen:** Eine eigenständige Ebene für geschlossene Augen an exakt denselben Koordinaten, die über die Augenöffnung `[0.18, 0.56]` mit den offenen Augen überblendet wird, liefert deutlich sauberere Ergebnisse als reine Mesh-Verformung.
- **Kanten-Despill:** Bei der Extraktion von einem Greenscreen-Hintergrund (z. B. `#00FF00`) empfiehlt sich im Post-Processing eine Kombination aus RGB Edge-Bleed und Green-Despill, um dunkle oder grüne Farbsäume zu entfernen.

---

## 3. Gelayertes editierbares SVG mit Live-Text & HEX-Lock

**Anwendungsfall:** Exportiert editierbare Vektor-Poster, SaaS-Architekturdiagramme oder Marken-Assets mit echten `<text>`-Knoten und exakten Markenfarben.

### Wichtige API-Parameter
- `generation_config.image_config.task`: `"svg_layering"` (Hinweis: `svg_layering` erfordert einen **Single-Turn**-Request)
- `generation_config.thinking_level`: `"medium"` oder `"high"`
- `response_format.mime_type`: `"image/svg+xml"` oder ein Standard-Bildformat in Kombination mit `svg_layering`

### Kopierfertiger Prompt

```text
Create a minimalist vector graphic poster with clean grouped SVG layers and live editable <text> elements (do not convert text to outlined paths):
- Background layer: solid #0F172A deep navy canvas with subtle geometric grid lines in #1E293B.
- Illustration layer: bold geometric centerpiece using strictly the exact HEX palette #7C3AED (primary accent), #F59E0B (highlight), and #F8FAFC (linework).
- Typography layer: render the exact quoted headline "PARIS JAZZ 2026" in clean geometric sans-serif font (e.g., Inter or Futura Bold) in #F8FAFC, and subtitle "LIVE AT LE DUC" in #94A3B8.
Ensure clean vector grouping by semantic layer with zero raster textures, zero photographic gradients, and high contrast.
```

### Fallstricke & Best Practices
- Kette bei `task: "svg_layering"` **keine** Multi-Turn-Aufrufe mit `previous_interaction_id` aneinander. Wenn du vor dem Festlegen der Farben am Layout iterieren möchtest, schließe die Layout-Exploration zuerst im normalen Multi-Turn-Modus ab oder fixiere exakte `#HEX`-Werte, zitierte Texte und benannte Schriftarten in einem einzigen Turn.
- Vermeide Angaben wie fotorealistische Beleuchtung, Filmkorn oder komplexe Farbverläufe – diese führen oft dazu, dass die Ausgabe in eingebettete Rasterbilder oder fragmentierte Vektorpfade zerfällt.

---

## 4. Sauberer transparenter PNG-Cutout & 2D-Game-Sprite

**Anwendungsfall:** 2D-Game-Sprite-Sheets, UI-Icons, Sticker sowie Folien-/Web-Collagen-Assets, die einen reinen Alpha-Kanal ohne weiße oder graue Farbsäume erfordern.

### Wichtige API-Parameter
- `response_format.background`: `"transparent"` (überlass die Transparenzsteuerung dem API-Parameter; beschreibe im Prompt **keinen** Hintergrund)
- `response_format.mime_type`: `"image/png"`
- `response_format.aspect_ratio`: nach Bedarf angeben (z. B. `"1:1"` oder `"16:9"`); schreibe **keine** Abmessungen oder Seitenverhältnisse in den Prompt

### Kopierfertiger Prompt

```text
A crisp 2D pixel-art side-scrolling hero character in an idle stance, facing right, wearing a cyan-trimmed dark tactical coat with a glowing amber visor. Clean silhouette, sharp pixel-aligned outer edges, consistent studio lighting from upper-left, isolated subject only.
```

### Fallstricke & Best Practices (Konfliktwort-Sperrliste)
- **Verwende niemals `checkerboard`, `transparent grid` oder `chessboard`:** Das Modell malt sonst buchstäblich schwarz-weiß-graue Schachbrettmuster in die PNG-Pixel.
- **Beschreibe keine Hintergrundumgebung und keinen einfarbigen Backdrop** (wie `on a white background`, `studio backdrop` oder `minimalist room`): Jede Hintergrundbeschreibung erzeugt halbtransparente Farbsäume an den Motivkanten und verschlechtert die Cutout-Qualität.
- **Hänge bei `task: "upscale"`-Requests keinen Text-Prompt an:** Übergib beim Hochskalieren transparenter Assets auf 4K/8K ausschließlich das Eingabebild und lasse `aspect_ratio` weg – ein Text-Prompt löst einen `400`-Fehler aus. Vermeide außerdem `max_output_tokens`, da dies die Bildausgabe abschneiden kann.
