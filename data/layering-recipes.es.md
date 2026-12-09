[English](./layering-recipes.md) · [简体中文](./layering-recipes.zh-CN.md) · [日本語](./layering-recipes.ja.md) · [한국어](./layering-recipes.ko.md) · [Português (BR)](./layering-recipes.pt-BR.md) · **Español** · [Français](./layering-recipes.fr.md) · [Deutsch](./layering-recipes.de.md)

# Recetas de prompts para capas en Nano Banana 3

Estas 4 plantillas listas para producción están destiladas de la documentación oficial de Google Developers (`gemini-nano-banana-3` Interactions API) y de flujos de trabajo probados por la comunidad. Cópialas y adáptalas directamente.

---

## 1. Descomposición de póster y e-commerce en 4 capas (Orden Z + Inpainting de fondo)

**Caso de uso:** Divide un póster, una imagen principal de e-commerce o una pieza promocional en 4 capas RGBA registradas a lienzo completo en una sola pasada, listas para reemplazo de fondo (intercambio de Layer 0) o composición parallax 2.5D en herramientas web o de diseño.

### Parámetros clave de la API
- `generation_config.thinking_level`: `"high"` (la planificación espacial multicapa requiere una profundidad de razonamiento alta)
- `response_format.background`: mantener el valor predeterminado o `"auto"` (no fuerces transparencia total en toda la solicitud de descomposición multicapa, o se perderá el fondo de Layer 0)
- `response_format.mime_type`: `"image/png"`

### Prompt listo para copiar

```text
Decompose this image into 4 separate full-canvas registered layers in strict back-to-front Z-order, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer):
(Layer 0 - Background) the clean, fully inpainted background environment with all foreground products, subjects, shadows cast by them, and typography completely removed;
(Layer 1 - Midground Prop) the secondary props or studio pedestal isolated at their exact original position and size on a transparent background;
(Layer 2 - Hero Subject) the primary product/subject isolated at its exact original position and size on a transparent background with crisp, non-fringed edges;
(Layer 3 - Foreground Typography) all headline text, badges, and callout lettering isolated at their exact original position and size on a transparent background.
```

### Errores comunes y mejores prácticas
- Incluye siempre `full-canvas registered` y `do not re-center, enlarge, or crop any layer`. Sin estas restricciones, el modelo tiende a centrar automáticamente y escalar los sujetos aislados, rompiendo la composición alineada al píxel.
- Especifica explícitamente `fully inpainted background with all foreground ... removed` para Layer 0 de modo que las regiones ocluidas se reconstruyan limpiamente.

---

## 2. División de personajes anime y VTuber en partes RGBA (Listo para Live2D)

**Caso de uso:** Divide una ilustración anime o un retrato de personaje VTuber en partes RGBA transparentes en su posición original, listas para rigging esquelético en WebGL o Live2D.

### Parámetros clave de la API
- `response_format.background`: `"transparent"` (para división en sitio de una sola parte o extracción multiturno mediante `previous_interaction_id`)
- `response_format.image_size`: `"2K"` (preserva mechones finos de cabello, pestañas y detalles faciales)
- `generation_config.thinking_level`: `"high"`

### Prompt listo para copiar (Extracción de partes en su posición)

```text
From the exact same 2K character portrait, perform in-place RGBA layer splitting while keeping every anatomical landmark pixel-locked to the original coordinates:
1. Extract the bare clean face base (eggshell head + solid neck) with front bangs, side locks, eyebrows, eyes, and mouth completely removed and skin cleanly inpainted. Extend the solid opaque neck cylinder upward by ~50px behind the jawline—DO NOT fade or feather the top neck edge to semi-transparent.
2. Extract the closed-eye state layer at the exact same eye coordinates: hand-painted closed upper eyelids with slightly upturned cat-eye lashes on a transparent background (for cross-fading over open eyes).
3. Extract the front bangs and twin-tails/back hair as separate full-canvas transparent RGBA layers, cleanly inpainting the occluded shoulders and forehead behind them.
4. Keep all edges sharp and despill-clean; do not add drop shadows, glow halos, or checkerboard patterns.
```

### Errores comunes y mejores prácticas
- **Evitar huecos en el cuello:** Nunca difumines ni desvanezcas el borde superior del cuello a semitransparente. Extiende un cilindro de cuello sólido y opaco ~50px hacia arriba detrás de la línea de la mandíbula para que la rotación de la cabeza nunca deje ver un hueco.
- **Capa de ojos cerrados por fotograma clave:** Generar una capa independiente de ojos cerrados exactamente en las mismas coordenadas y hacer un fundido cruzado con la capa de ojos abiertos en el rango de apertura `[0.18, 0.56]` da resultados mucho más limpios que la deformación de malla por sí sola.
- **Limpieza de bordes (Despill):** Al extraer desde una base con pantalla verde (por ejemplo, `#00FF00`), combina el posprocesamiento con sangrado de bordes RGB y despill de verde para eliminar halos oscuros o verdosos.

---

## 3. SVG editable por capas con texto vivo y bloqueo HEX

**Caso de uso:** Exporta pósters vectoriales editables, diagramas de arquitectura SaaS o recursos de marca con nodos `<text>` reales y colores de marca exactos.

### Parámetros clave de la API
- `generation_config.image_config.task`: `"svg_layering"` (nota: `svg_layering` requiere una solicitud de **un solo turno**)
- `generation_config.thinking_level`: `"medium"` o `"high"`
- `response_format.mime_type`: `"image/svg+xml"` o formato de imagen estándar combinado con `svg_layering`

### Prompt listo para copiar

```text
Create a minimalist vector graphic poster with clean grouped SVG layers and live editable <text> elements (do not convert text to outlined paths):
- Background layer: solid #0F172A deep navy canvas with subtle geometric grid lines in #1E293B.
- Illustration layer: bold geometric centerpiece using strictly the exact HEX palette #7C3AED (primary accent), #F59E0B (highlight), and #F8FAFC (linework).
- Typography layer: render the exact quoted headline "PARIS JAZZ 2026" in clean geometric sans-serif font (e.g., Inter or Futura Bold) in #F8FAFC, and subtitle "LIVE AT LE DUC" in #94A3B8.
Ensure clean vector grouping by semantic layer with zero raster textures, zero photographic gradients, and high contrast.
```

### Errores comunes y mejores prácticas
- **No** encadenes llamadas multiturno con `previous_interaction_id` cuando uses `task: "svg_layering"`. Si necesitas iterar sobre el diseño antes de fijar los colores, termina primero la exploración de diseño en modo multiturno estándar o fija los valores `#HEX` exactos, el texto entrecomillado y las tipografías nombradas en un solo turno.
- Evita pedir iluminación fotorrealista, grano de película o degradados complejos, ya que pueden hacer que la salida se degrade en imágenes raster incrustadas o trazados vectoriales fragmentados.

---

## 4. Recorte PNG transparente limpio y sprite de juego 2D

**Caso de uso:** Hojas de sprites 2D para videojuegos, íconos de UI, stickers y recursos para collages web o diapositivas que requieren un canal alfa puro sin bordes blancos ni grises.

### Parámetros clave de la API
- `response_format.background`: `"transparent"` (deja que el parámetro de la API controle la transparencia; **no** describas ningún fondo en el prompt)
- `response_format.mime_type`: `"image/png"`
- `response_format.aspect_ratio`: especifícalo según sea necesario (por ejemplo, `"1:1"` o `"16:9"`); **no** escribas dimensiones ni relaciones de aspecto dentro del prompt

### Prompt listo para copiar

```text
A crisp 2D pixel-art side-scrolling hero character in an idle stance, facing right, wearing a cyan-trimmed dark tactical coat with a glowing amber visor. Clean silhouette, sharp pixel-aligned outer edges, consistent studio lighting from upper-left, isolated subject only.
```

### Errores comunes y mejores prácticas (Lista de palabras conflictivas)
- **Nunca uses `checkerboard`, `transparent grid` ni `chessboard`:** El modelo pintará literalmente cuadros de cuadrícula negros, blancos o grises en los píxeles del PNG.
- **Nunca describas ningún entorno de fondo ni telón sólido** (como `on a white background`, `studio backdrop` o `minimalist room`): Describir un fondo introduce halos de color semitransparentes en los bordes del sujeto, degradando la calidad del recorte alfa.
- **No adjuntes un prompt de texto a solicitudes `task: "upscale"`:** Al reescalar recursos transparentes a 4K/8K, pasa únicamente la imagen de entrada y omite `aspect_ratio`; incluir texto provoca un error `400`. Evita también configurar `max_output_tokens`, ya que puede truncar la imagen de salida.
