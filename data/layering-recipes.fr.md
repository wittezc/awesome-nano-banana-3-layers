[English](./layering-recipes.md) · [简体中文](./layering-recipes.zh-CN.md) · [日本語](./layering-recipes.ja.md) · [한국어](./layering-recipes.ko.md) · [Português (BR)](./layering-recipes.pt-BR.md) · [Español](./layering-recipes.es.md) · **Français** · [Deutsch](./layering-recipes.de.md)

# Recettes de prompts pour le découpage en calques Nano Banana 3

Ces 4 modèles prêts pour la production sont extraits de la documentation officielle Google Developer (`gemini-nano-banana-3` Interactions API) et de workflows éprouvés par la communauté. Copiez-les et adaptez-les directement.

---

## 1. Décomposition en 4 calques pour affiche & E-commerce (Ordre Z + Inpainting d'arrière-plan)

**Cas d'usage :** Diviser une affiche, une image hero e-commerce ou un visuel promotionnel en 4 calques RGBA alignés sur tout le canevas en une seule passe, prêts pour le remplacement d'arrière-plan (Layer 0 Swap) ou le compositing parallaxe 2.5D dans vos outils web/design.

### Paramètres API clés
- `generation_config.thinking_level` : `"high"` (la planification spatiale multi-calques exige un niveau de réflexion élevé)
- `response_format.background` : conserver la valeur par défaut ou `"auto"` (ne forcez pas la transparence totale sur l'ensemble de la requête de décomposition multi-calques, sinon l'arrière-plan Layer 0 sera perdu)
- `response_format.mime_type` : `"image/png"`

### Prompt prêt à copier

```text
Decompose this image into 4 separate full-canvas registered layers in strict back-to-front Z-order, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer):
(Layer 0 - Background) the clean, fully inpainted background environment with all foreground products, subjects, shadows cast by them, and typography completely removed;
(Layer 1 - Midground Prop) the secondary props or studio pedestal isolated at their exact original position and size on a transparent background;
(Layer 2 - Hero Subject) the primary product/subject isolated at its exact original position and size on a transparent background with crisp, non-fringed edges;
(Layer 3 - Foreground Typography) all headline text, badges, and callout lettering isolated at their exact original position and size on a transparent background.
```

### Pièges à éviter & Bonnes pratiques
- Incluez toujours `full-canvas registered` et `do not re-center, enlarge, or crop any layer`. Sans ces contraintes, le modèle a tendance à recentrer et agrandir automatiquement les sujets isolés, ce qui casse le compositing aligné au pixel près.
- Spécifiez explicitement `fully inpainted background with all foreground ... removed` pour le Layer 0 afin que les zones occultées soient reconstruites proprement.

---

## 2. Découpage RGBA de personnage Anime & VTuber (Prêt pour Live2D)

**Cas d'usage :** Diviser une illustration anime ou un portrait de personnage VTuber en parties RGBA transparentes en place, prêtes pour le rigging squelettique WebGL ou Live2D.

### Paramètres API clés
- `response_format.background` : `"transparent"` (pour le découpage en place d'une seule partie ou l'extraction multi-tours via `previous_interaction_id`)
- `response_format.image_size` : `"2K"` (préserve les mèches de cheveux fines, les cils et les détails du visage)
- `generation_config.thinking_level` : `"high"`

### Prompt prêt à copier (Extraction de parties en place)

```text
From the exact same 2K character portrait, perform in-place RGBA layer splitting while keeping every anatomical landmark pixel-locked to the original coordinates:
1. Extract the bare clean face base (eggshell head + solid neck) with front bangs, side locks, eyebrows, eyes, and mouth completely removed and skin cleanly inpainted. Extend the solid opaque neck cylinder upward by ~50px behind the jawline—DO NOT fade or feather the top neck edge to semi-transparent.
2. Extract the closed-eye state layer at the exact same eye coordinates: hand-painted closed upper eyelids with slightly upturned cat-eye lashes on a transparent background (for cross-fading over open eyes).
3. Extract the front bangs and twin-tails/back hair as separate full-canvas transparent RGBA layers, cleanly inpainting the occluded shoulders and forehead behind them.
4. Keep all edges sharp and despill-clean; do not add drop shadows, glow halos, or checkerboard patterns.
```

### Pièges à éviter & Bonnes pratiques
- **Éviter les jours au niveau du cou :** Ne rendez jamais le bord supérieur du cou semi-transparent ou dégradé. Prolongez un cylindre de cou opaque solide d'environ ~50px vers le haut derrière la mâchoire afin que la rotation de la tête ne révèle jamais de vide.
- **Calque d'yeux fermés par images-clés :** Générer un calque indépendant d'yeux fermés aux mêmes coordonnées exactes et effectuer un fondu enchaîné avec le calque d'yeux ouverts sur l'intervalle d'ouverture `[0.18, 0.56]` donne des résultats bien plus propres que la déformation de maillage seule.
- **Despill des bords :** Lors de l'extraction depuis un fond vert (ex. `#00FF00`), associez le post-traitement à un débordement de couleur RGB (edge-bleed) et un despill vert pour éliminer les franges sombres ou vertes.

---

## 3. SVG éditable en calques avec texte dynamique & Verrouillage HEX

**Cas d'usage :** Exporter des affiches vectorielles éditables, des diagrammes d'architecture SaaS ou des ressources de marque avec de véritables nœuds `<text>` et les couleurs exactes de la marque.

### Paramètres API clés
- `generation_config.image_config.task` : `"svg_layering"` (remarque : `svg_layering` nécessite une requête en **un seul tour**)
- `generation_config.thinking_level` : `"medium"` ou `"high"`
- `response_format.mime_type` : `"image/svg+xml"` ou un format d'image standard associé à `svg_layering`

### Prompt prêt à copier

```text
Create a minimalist vector graphic poster with clean grouped SVG layers and live editable <text> elements (do not convert text to outlined paths):
- Background layer: solid #0F172A deep navy canvas with subtle geometric grid lines in #1E293B.
- Illustration layer: bold geometric centerpiece using strictly the exact HEX palette #7C3AED (primary accent), #F59E0B (highlight), and #F8FAFC (linework).
- Typography layer: render the exact quoted headline "PARIS JAZZ 2026" in clean geometric sans-serif font (e.g., Inter or Futura Bold) in #F8FAFC, and subtitle "LIVE AT LE DUC" in #94A3B8.
Ensure clean vector grouping by semantic layer with zero raster textures, zero photographic gradients, and high contrast.
```

### Pièges à éviter & Bonnes pratiques
- N'enchaînez **pas** d'appels multi-tours `previous_interaction_id` lorsque vous utilisez `task: "svg_layering"`. Si vous devez itérer sur la mise en page avant de verrouiller les couleurs, terminez d'abord l'exploration de la mise en page en mode multi-tours standard, ou verrouillez les valeurs `#HEX` exactes, le texte entre guillemets et les polices nommées en un seul tour.
- Évitez de demander un éclairage photoréaliste, du grain de pellicule ou des dégradés complexes, ce qui peut dégrader la sortie en images matricielles intégrées ou en tracés vectoriels fragmentés.

---

## 4. Détourage PNG transparent propre & Sprite de jeu 2D

**Cas d'usage :** Planches de sprites de jeux 2D, icônes d'interface, autocollants et éléments de collage pour présentations/web nécessitant un canal alpha pur sans aucune frange blanche ou grise sur les bords.

### Paramètres API clés
- `response_format.background` : `"transparent"` (laissez le paramètre API contrôler la transparence ; **ne décrivez aucun** arrière-plan dans le prompt)
- `response_format.mime_type` : `"image/png"`
- `response_format.aspect_ratio` : précisez selon vos besoins (ex. `"1:1"` ou `"16:9"`) ; **n'écrivez pas** de dimensions ou de ratios d'aspect dans le prompt

### Prompt prêt à copier

```text
A crisp 2D pixel-art side-scrolling hero character in an idle stance, facing right, wearing a cyan-trimmed dark tactical coat with a glowing amber visor. Clean silhouette, sharp pixel-aligned outer edges, consistent studio lighting from upper-left, isolated subject only.
```

### Pièges à éviter & Bonnes pratiques (Liste de mots en conflit)
- **N'utilisez jamais `checkerboard`, `transparent grid` ou `chessboard` :** Le modèle va littéralement dessiner des carrés de grille noirs/blancs/gris dans les pixels du PNG.
- **Ne décrivez jamais d'environnement d'arrière-plan ni de fond uni** (comme `on a white background`, `studio backdrop` ou `minimalist room`) : Décrire un arrière-plan introduit des franges de couleur semi-transparentes le long des bords du sujet, dégradant la qualité du détourage alpha.
- **N'ajoutez pas de prompt textuel aux requêtes `task: "upscale"` :** Lors de l'upscaling de ressources transparentes en 4K/8K, passez uniquement l'image en entrée et omettez `aspect_ratio`—l'inclusion de texte déclenche une erreur `400`. Évitez également de définir `max_output_tokens`, ce qui peut tronquer l'image en sortie.
