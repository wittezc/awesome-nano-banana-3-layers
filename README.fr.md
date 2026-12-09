[English](./README.md) · [简体中文](./README.zh-CN.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Português (BR)](./README.pt-BR.md) · [Español](./README.es.md) · **Français** · [Deutsch](./README.de.md)

# Awesome Nano Banana 3 Layers — Séparer une Image en Calques avec l’IA (Exemples)

<p align="center">
  <img src="./assets/_readme/mosaic.jpg" alt="Nano Banana 3 (gemini-nano-banana-3) native image layer decomposition, RGBA Live2D rigging, editable SVG, and 3D depth showcase" width="800" />
</p>

Découvrez comment Google Nano Banana 3 (`gemini-nano-banana-3`) permet de séparer une image en calques avec l’IA, d'extraire des calques PNG transparents RGBA alignés au pixel et d'exporter du SVG éditable. Retrouvez les workflows de découpage Live2D et paramètres API validés par la communauté.

![Unique Cases](https://img.shields.io/badge/Unique%20Cases-38-blue) ![Open--Source Tools](https://img.shields.io/badge/Open--Source%20Tools-12-green) ![Prompt Recipes](https://img.shields.io/badge/Prompt%20Recipes-4-purple) ![Official Guides](https://img.shields.io/badge/Official%20Guides-8-orange) ![Updated](https://img.shields.io/badge/Updated-2026--12--09-lightgrey)

**Accès rapide :** [Outils & Démos](#outils-open-source-de-découpage-en-calques--démos-en-direct) · [Recettes de prompts](#recettes-de-prompts-prêtes-à-copier) · [Personnages, Live2D & Rigging VTuber (12)](#personnages-live2d--rigging-vtuber) · [Affiches, E-commerce & Calques de design (3)](#affiches-e-commerce--calques-de-design) · [2.5D, Scènes 3D & Environnements de jeu (5)](#25d-scènes-3d--environnements-de-jeu) · [Techniques de calques, Démos & Workflows (18)](#techniques-de-calques-démos--workflows) · [FAQ](#foire-aux-questions-faq) · [Docs officielles](#références-officielles-google)

> Vous souhaitez transformer une illustration anime en calques directement en un avatar VTuber ou PNGTuber fonctionnel ? Essayez [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) (ou [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers)).

## Outils open-source de découpage en calques & Démos en direct

| Projet | Catégorie | Étoiles | Démo en direct | Description |
| --- | --- | ---: | --- | --- |
| [scumble-app/scumble](https://github.com/scumble-app/scumble) | `editor_studio` | 195 | [Démo](https://scumble-app.github.io/scumble/) | Éditeur d'inpainting IA de bureau open-source transformant chaque retouche en calque harmonisé avec export PSD. |
| [xikhar/playbanana3](https://github.com/xikhar/playbanana3) | `3d_scene` | 113 | [Démo](https://xikhar.github.io/playbanana3/) | Reconstructeur de scènes 3D dans le navigateur utilisant les cartes de profondeur, normales, segmentation et arrière-plan de Nano Banana 3. |
| [VITASID57/nanobanana3-live2d-playground](https://github.com/VITASID57/nanobanana3-live2d-playground) | `live2d_character` | 5 | [Démo](https://vitasid57.github.io/nanobanana3-live2d-playground/) | Terrain de jeu WebGL sans dépendance pour Live2D et anatomie cristal 3D en 9 calques propulsé par les calques RGBA NB3. |
| [BAIKEMARK/happy-figure-edit](https://github.com/BAIKEMARK/happy-figure-edit) | `svg_pptx_design` | 4 | — | Découple des diagrammes scientifiques IA en calques vers des présentations SVG/PPTX éditables avec QA pixel-diff resvg. |
| [MaximeRivest/spritecraftai](https://github.com/MaximeRivest/spritecraftai) | `game_sprite` | 3 | [Démo](https://ai.studio/apps/drive/12nR48PbPJvf1xlx0ienBo15UqCxRoxv5) | Application AI Studio pour générer en une fois des GIF de sprites de jeu animés avec Nano Banana 3. |
| [CodingCatDev/nano-banana-3-layers-starter](https://github.com/CodingCatDev/nano-banana-3-layers-starter) | `sdk_starter` | 2 | — | Projet de démarrage exécutable en TypeScript, Python et REST couvrant les calques RGBA NB3, SVG, masques et 8K. |
| [fanhhh1103/nano-banana-3-live2d-rig](https://github.com/fanhhh1103/nano-banana-3-live2d-rig) | `live2d_character` | 1 | — | Extracteur de personnages RGBA en 25 parties et visionneuse de rig à maillage déformable Live2D WebGL2 sans dépendance. |
| [harslan/alight](https://github.com/harslan/alight) | `3d_scene` | 1 | — | Application FastAPI et Three.js transformant des images 2D plates en scènes 2.5D rééclairables via les cartes NB3. |
| [machina-exm/banana-studio](https://github.com/machina-exm/banana-studio) | `editor_studio` | 1 | — | Établi NB3 local sans build avec canevas spatial, workflows par nœuds, studio de calques et jeu de sprites. |
| [10291124jcjc-dotcom/interactive-ecard-studio-skill](https://github.com/10291124jcjc-dotcom/interactive-ecard-studio-skill) | `svg_pptx_design` | 0 | — | Skill Antigravity générant des cartes électroniques interactives sans backend à partir d'illustrations transparentes NB3. |
| [KaishuShito/tactile-tech-slides](https://github.com/KaishuShito/tactile-tech-slides) | `svg_pptx_design` | 0 | — | Skill d'agent créant des diapositives de présentation tech HTML 16:9 tactiles avec des détourages PNG transparents NB3. |
| [dominonotesexpert/hd2d-nano-banana-3-pipeline](https://github.com/dominonotesexpert/hd2d-nano-banana-3-pipeline) | `3d_scene` | 0 | [Démo](https://dominonotesexpert.github.io/hd2d-nano-banana-3-pipeline/) | Pipeline convertissant un concept 2D unique en scènes HD-2D à 5 plans pour Godot 4 et WebGL2. |

## Recettes de prompts prêtes à copier

Dépliez n'importe quel modèle ci-dessous pour copier le prompt prêt à l'emploi :

<details>
<summary><strong>1. Décomposition en 4 calques pour affiche &amp; E-commerce (Ordre Z + Inpainting d&#x27;arrière-plan)</strong></summary>

```text
Decompose this image into 4 separate full-canvas registered layers in strict back-to-front Z-order, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer):
(Layer 0 - Background) the clean, fully inpainted background environment with all foreground products, subjects, shadows cast by them, and typography completely removed;
(Layer 1 - Midground Prop) the secondary props or studio pedestal isolated at their exact original position and size on a transparent background;
(Layer 2 - Hero Subject) the primary product/subject isolated at its exact original position and size on a transparent background with crisp, non-fringed edges;
(Layer 3 - Foreground Typography) all headline text, badges, and callout lettering isolated at their exact original position and size on a transparent background.
```

</details>

<details>
<summary><strong>2. Découpage RGBA de personnage Anime &amp; VTuber (Prêt pour Live2D)</strong></summary>

```text
From the exact same 2K character portrait, perform in-place RGBA layer splitting while keeping every anatomical landmark pixel-locked to the original coordinates:
1. Extract the bare clean face base (eggshell head + solid neck) with front bangs, side locks, eyebrows, eyes, and mouth completely removed and skin cleanly inpainted. Extend the solid opaque neck cylinder upward by ~50px behind the jawline—DO NOT fade or feather the top neck edge to semi-transparent.
2. Extract the closed-eye state layer at the exact same eye coordinates: hand-painted closed upper eyelids with slightly upturned cat-eye lashes on a transparent background (for cross-fading over open eyes).
3. Extract the front bangs and twin-tails/back hair as separate full-canvas transparent RGBA layers, cleanly inpainting the occluded shoulders and forehead behind them.
4. Keep all edges sharp and despill-clean; do not add drop shadows, glow halos, or checkerboard patterns.
```

</details>

<details>
<summary><strong>3. SVG éditable en calques avec texte dynamique &amp; Verrouillage HEX</strong></summary>

```text
Create a minimalist vector graphic poster with clean grouped SVG layers and live editable <text> elements (do not convert text to outlined paths):
- Background layer: solid #0F172A deep navy canvas with subtle geometric grid lines in #1E293B.
- Illustration layer: bold geometric centerpiece using strictly the exact HEX palette #7C3AED (primary accent), #F59E0B (highlight), and #F8FAFC (linework).
- Typography layer: render the exact quoted headline "PARIS JAZZ 2026" in clean geometric sans-serif font (e.g., Inter or Futura Bold) in #F8FAFC, and subtitle "LIVE AT LE DUC" in #94A3B8.
Ensure clean vector grouping by semantic layer with zero raster textures, zero photographic gradients, and high contrast.
```

</details>

<details>
<summary><strong>4. Détourage PNG transparent propre &amp; Sprite de jeu 2D</strong></summary>

```text
A crisp 2D pixel-art side-scrolling hero character in an idle stance, facing right, wearing a cyan-trimmed dark tactical coat with a glowing amber visor. Clean silhouette, sharp pixel-aligned outer edges, consistent studio lighting from upper-left, isolated subject only.
```

</details>

Paramètres API complets et pièges à éviter : [data/layering-recipes.fr.md](./data/layering-recipes.fr.md)

## Personnages, Live2D & Rigging VTuber

> Transformez les parties de personnage extraites en un avatar animé : essayez [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) ou [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers).

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/rickye55-047455.md"><img src="./assets/cases/rickye55-047455.jpg" alt="Nano Banana 3 layer decomposition: Divise un personnage en 17 calques RGBA en 2 appels API (~1 $, 3 min) pour du rigging automa… (@rickye55)" width="100%" /></a><br />
      <strong>@rickye55</strong> · 🎬 · ❤️ 1.3K · <a href="https://x.com/i/status/2130463088210047455">Publication</a> · <a href="./cases/rickye55-047455.md">Détails (EN)</a><br />
      Divise un personnage en 17 calques RGBA en 2 appels API (~1 $, 3 min) pour du rigging automatique 2.5D.<br />
      <sub>17 layers · rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/iamai-omni-592842.md"><img src="./assets/cases/iamai-omni-592842.jpg" alt="Nano Banana 3 layer decomposition: L&#x27;outil open-source KomaRig divise une illustration plate en 10 parties RGBA pour… (@iamai_omni)" width="100%" /></a><br />
      <strong>@iamai_omni</strong> · 🖼️ · ❤️ 417 · <a href="https://x.com/i/status/2130515288827592842">Publication</a> · <a href="./cases/iamai-omni-592842.md">Détails (EN)</a><br />
      L&#x27;outil open-source KomaRig divise une illustration plate en 10 parties RGBA pour le rigging Live2D 2D.<br />
      <sub>rgba-layers, background-inpaint, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/sonic0828-856208.md"><img src="./assets/cases/sonic0828-856208.jpg" alt="Nano Banana 3 layer decomposition: Divise une illustration anime en parties indépendantes et génère un rig Live2D à 165 FPS da… (@sonic0828)" width="100%" /></a><br />
      <strong>@sonic0828</strong> · 🎬 · ❤️ 320 · <a href="https://x.com/i/status/2130490442617856208">Publication</a> · <a href="./cases/sonic0828-856208.md">Détails (EN)</a><br />
      Divise une illustration anime en parties indépendantes et génère un rig Live2D à 165 FPS dans Antigravity.<br />
      <sub>rgba-layers, live2d-rig</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/misakagogogo-179347.md"><img src="./assets/cases/misakagogogo-179347.jpg" alt="Nano Banana 3 layer decomposition: Décompose une planche de personnage en un rig de 47 parties pour un studio Live2D WebGL2… (@misakagogogo)" width="100%" /></a><br />
      <strong>@misakagogogo</strong> · 🎬 · ❤️ 272 · <a href="https://x.com/i/status/2130546112713179347">Publication</a> · <a href="./cases/misakagogogo-179347.md">Détails (EN)</a><br />
      Décompose une planche de personnage en un rig de 47 parties pour un studio Live2D WebGL2 sans SDK avec suivi…<br />
      <sub>47-part rig · rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/momotomo1-584113.md"><img src="./assets/cases/momotomo1-584113.jpg" alt="Nano Banana 3 layer decomposition: Génère 14 parties sur fond magenta #FF00FF via API, détourées en un PSD Live2D de 18 calque… (@momotomo1)" width="100%" /></a><br />
      <strong>@momotomo1</strong> · 🎬 · ❤️ 260 · <a href="https://x.com/i/status/2130579862339584113">Publication</a> · <a href="./cases/momotomo1-584113.md">Détails (EN)</a><br />
      Génère 14 parties sur fond magenta #FF00FF via API, détourées en un PSD Live2D de 18 calques animé en Python.<br />
      <sub>18 layers · background-inpaint, psd-export, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/tetumemo-809204.md"><img src="./assets/cases/tetumemo-809204.jpg" alt="Nano Banana 3 layer decomposition: Transforme une illustration de fille-chat anime en avatar style Live2D en utilisant uniqueme… (@tetumemo)" width="100%" /></a><br />
      <strong>@tetumemo</strong> · 🎬 · ❤️ 65 · <a href="https://x.com/i/status/2130472724711809204">Publication</a> · <a href="./cases/tetumemo-809204.md">Détails (EN)</a><br />
      Transforme une illustration de fille-chat anime en avatar style Live2D en utilisant uniquement Gemini Task (s…<br />
      <sub>rgba-layers, live2d-rig</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/kumi0708-505825.md"><img src="./assets/cases/kumi0708-505825.jpg" alt="Nano Banana 3 layer decomposition: Visionneuse Live2D WebGL open-source utilisant le découpage NB3, le placement FFT et la phys… (@kumi0708)" width="100%" /></a><br />
      <strong>@kumi0708</strong> · 🎬 · ❤️ 62 · <a href="https://x.com/i/status/2130554834600505825">Publication</a> · <a href="./cases/kumi0708-505825.md">Détails (EN)</a><br />
      Visionneuse Live2D WebGL open-source utilisant le découpage NB3, le placement FFT et la physique à ressorts (…<br />
      <sub>rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/geekcatx-843025.md"><img src="./assets/cases/geekcatx-843025.jpg" alt="Nano Banana 3 layer decomposition: Divise une illustration en 16 parties pour une visionneuse Live2D WebGL à 120 FPS avec masqu… (@GeekCatX)" width="100%" /></a><br />
      <strong>@GeekCatX</strong> · 🎬 · <a href="https://x.com/i/status/2130587677577843025">Publication</a> · <a href="./cases/geekcatx-843025.md">Détails (EN)</a><br />
      Divise une illustration en 16 parties pour une visionneuse Live2D WebGL à 120 FPS avec masques stencil pour l…<br />
      <sub>16 layers · rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/evanpunk2077-846843.md"><img src="./assets/cases/evanpunk2077-846843.jpg" alt="Nano Banana 3 layer decomposition: Pipeline Live2D sans intervention manuelle qui découpe et inpaint automatiquement une ma… (@evanpunk2077)" width="100%" /></a><br />
      <strong>@evanpunk2077</strong> · 🎬 · <a href="https://x.com/i/status/2130585240984846843">Publication</a> · <a href="./cases/evanpunk2077-846843.md">Détails (EN)</a><br />
      Pipeline Live2D sans intervention manuelle qui découpe et inpaint automatiquement une mascotte baleine en un…<br />
      <sub>rgba-layers, background-inpaint, live2d-rig</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/jaciezyt-415445.md"><img src="./assets/cases/jaciezyt-415445.jpg" alt="Nano Banana 3 layer decomposition: Génère un unique SVG multi-calques avec 6 calques RGBA 1024px ordonnés en Z pour un rigging… (@Jaciezyt)" width="100%" /></a><br />
      <strong>@Jaciezyt</strong> · 🖼️ · <a href="https://x.com/i/status/2130598891368415445">Publication</a> · <a href="./cases/jaciezyt-415445.md">Détails (EN)</a><br />
      Génère un unique SVG multi-calques avec 6 calques RGBA 1024px ordonnés en Z pour un rigging de rotation de tê…<br />
      <sub>editable-svg, rgba-layers, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/qlovedudu-988608.md"><img src="./assets/cases/qlovedudu-988608.jpg" alt="Nano Banana 3 layer decomposition: App WebGL open-source sans dépendance à double mode : physique Live2D et vue en coupes rayo… (@QloveDudu)" width="100%" /></a><br />
      <strong>@QloveDudu</strong> · 🎬 · <a href="https://x.com/i/status/2130541356023988608">Publication</a> · <a href="./cases/qlovedudu-988608.md">Détails (EN)</a><br />
      App WebGL open-source sans dépendance à double mode : physique Live2D et vue en coupes rayons X 3D à 9 calque…<br />
      <sub>9 layers · rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/densitylucky-828657.md"><img src="./assets/cases/densitylucky-828657.jpg" alt="Nano Banana 3 layer decomposition: Génère des planches de sprites RGBA 1024x256 à 4 images et des atlas JSON à partir de ph… (@Densitylucky)" width="100%" /></a><br />
      <strong>@Densitylucky</strong> · 🎬 · <a href="https://x.com/i/status/2130557809435828657">Publication</a> · <a href="./cases/densitylucky-828657.md">Détails (EN)</a><br />
      Génère des planches de sprites RGBA 1024x256 à 4 images et des atlas JSON à partir de photos (~0,0336 $ par i…<br />
      <sub>rgba-layers, transparent-png, background-inpaint</sub>
    </td>
  </tr>
</table>

## Affiches, E-commerce & Calques de design

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/javilopen-440205.md"><img src="./assets/cases/javilopen-440205.jpg" alt="Nano Banana 3 layer decomposition: Décompose un emballage produit en calques transparents pour sélectionner et pivoter les gra… (@javilopen)" width="100%" /></a><br />
      <strong>@javilopen</strong> · 🎬 · ❤️ 367 · <a href="https://x.com/i/status/2130409338678440205">Publication</a> · <a href="./cases/javilopen-440205.md">Détails (EN)</a><br />
      Décompose un emballage produit en calques transparents pour sélectionner et pivoter les graphismes imprimés.<br />
      <sub>rgba-layers, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/themattberman-187577.md"><img src="./assets/cases/themattberman-187577.jpg" alt="Nano Banana 3 layer decomposition: Divise une affiche publicitaire en une arborescence de calques Figma déplaçables avec p… (@TheMattBerman)" width="100%" /></a><br />
      <strong>@TheMattBerman</strong> · 🎬 · ❤️ 133 · <a href="https://x.com/i/status/2130445397961187577">Publication</a> · <a href="./cases/themattberman-187577.md">Détails (EN)</a><br />
      Divise une affiche publicitaire en une arborescence de calques Figma déplaçables avec personnages, accessoire…<br />
      <sub>rgba-layers, background-inpaint, editable-svg</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/egao-dene-932356.md"><img src="./assets/cases/egao-dene-932356.jpg" alt="Nano Banana 3 layer decomposition: Test publicitaire en 4 tours : verrouille les couleurs #EA580C et l&#x27;alignement cane… (@egao_dene)" width="100%" /></a><br />
      <strong>@egao_dene</strong> · 🎬 · <a href="https://x.com/i/status/2130518469166932356">Publication</a> · <a href="./cases/egao-dene-932356.md">Détails (EN)</a><br />
      Test publicitaire en 4 tours : verrouille les couleurs #EA580C et l&#x27;alignement canevas Figma 1817x2272, mais…<br />
      <sub>hex-font, transparent-png, rgba-layers</sub>
    </td>
  </tr>
</table>

## 2.5D, Scènes 3D & Environnements de jeu

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/koraykv-934543.md"><img src="./assets/cases/koraykv-934543.jpg" alt="Nano Banana 3 layer decomposition: Sépare une scène de parc en 5 calques de profondeur pour l&#x27;isolation d&#x27;arches… (@koraykv)" width="100%" /></a><br />
      <strong>@koraykv</strong> · 🎬 · ❤️ 701 · <a href="https://x.com/i/status/2130359160021934543">Publication</a> · <a href="./cases/koraykv-934543.md">Détails (EN)</a><br />
      Sépare une scène de parc en 5 calques de profondeur pour l&#x27;isolation d&#x27;arches, le rééclairage et le réordonna…<br />
      <sub>5 layers · depth-normal, rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nateherk-121108.md"><img src="./assets/cases/nateherk-121108.jpg" alt="Nano Banana 3 layer decomposition: Divise une photo produit en calques, empilés par Claude dans un design web à parallaxe au dé… (@nateherk)" width="100%" /></a><br />
      <strong>@nateherk</strong> · 🎬 · ❤️ 218 · <a href="https://x.com/i/status/2130460840231121108">Publication</a> · <a href="./cases/nateherk-121108.md">Détails (EN)</a><br />
      Divise une photo produit en calques, empilés par Claude dans un design web à parallaxe au défilement multi-pl…<br />
      <sub>rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/sunset-evm-609756.md"><img src="./assets/cases/sunset-evm-609756.jpg" alt="Nano Banana 3 layer decomposition: Génère des calques alignés au pixel, cartes de profondeur et de normales pour un rééclaira… (@sunset_evm)" width="100%" /></a><br />
      <strong>@sunset_evm</strong> · 🎬 · ❤️ 129 · <a href="https://x.com/i/status/2130439988055609756">Publication</a> · <a href="./cases/sunset-evm-609756.md">Détails (EN)</a><br />
      Génère des calques alignés au pixel, cartes de profondeur et de normales pour un rééclairage ray-marché dans…<br />
      <sub>rgba-layers, depth-normal</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/davidpham-vh-558372.md"><img src="./assets/cases/davidpham-vh-558372.jpg" alt="Nano Banana 3 layer decomposition: Construit une scène parallaxe multi-calques où chaque plan est exporté en image transpar… (@davidpham_vh)" width="100%" /></a><br />
      <strong>@davidpham_vh</strong> · 🎬 · <a href="https://x.com/i/status/2130427067355558372">Publication</a> · <a href="./cases/davidpham-vh-558372.md">Détails (EN)</a><br />
      Construit une scène parallaxe multi-calques où chaque plan est exporté en image transparente via NB3.<br />
      <sub>transparent-png, rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/alpha-cat-726773.md"><img src="./assets/cases/alpha-cat-726773.jpg" alt="Nano Banana 3 layer decomposition: Crée une vidéo 3D en travelling avant par calques avec flou bokeh progressif au premier pla… (@Alpha_Cat)" width="100%" /></a><br />
      <strong>@Alpha_Cat</strong> · 🎬 · <a href="https://x.com/i/status/2130377869402726773">Publication</a> · <a href="./cases/alpha-cat-726773.md">Détails (EN)</a><br />
      Crée une vidéo 3D en travelling avant par calques avec flou bokeh progressif au premier plan grâce aux calque…<br />
      <sub>Core Case</sub>
    </td>
    <td width="33%"></td>
  </tr>
</table>

## Techniques de calques, Démos & Workflows

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googledeepmind-845824.md"><img src="./assets/cases/googledeepmind-845824.jpg" alt="Nano Banana 3 layer decomposition: Démo de lancement GoogleDeepMind : isoler des objets, diviser des scènes en calques et… (@GoogleDeepMind)" width="100%" /></a><br />
      <strong>@GoogleDeepMind</strong> · 🎬 · ❤️ 33.8K · <a href="https://x.com/i/status/2130347348953845824">Publication</a> · <a href="./cases/googledeepmind-845824.md">Détails (EN)</a><br />
      Démo de lancement GoogleDeepMind : isoler des objets, diviser des scènes en calques et exporter des arrière-p…<br />
      <sub>rgba-layers, transparent-png, multi-turn</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googleai-088108.md"><img src="./assets/cases/googleai-088108.jpg" alt="Nano Banana 3 layer decomposition: Divise des images plates en calques d&#x27;arrière-plan, d&#x27;objet et de texte avec… (@GoogleAI)" width="100%" /></a><br />
      <strong>@GoogleAI</strong> · 🎬 · ❤️ 1.6K · <a href="https://x.com/i/status/2130347339936088108">Publication</a> · <a href="./cases/googleai-088108.md">Détails (EN)</a><br />
      Divise des images plates en calques d&#x27;arrière-plan, d&#x27;objet et de texte avec inpainting, SVG et contrôle HEX/…<br />
      <sub>rgba-layers, background-inpaint, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googledevs-170655.md"><img src="./assets/cases/googledevs-170655.jpg" alt="Nano Banana 3 layer decomposition: Couvre la séparation en calques, les masques durs, le SVG dynamique et un workflow… (@googledevs)" width="100%" /></a><br />
      <strong>@googledevs</strong> · 🎬 · ❤️ 569 · <a href="https://x.com/i/status/2130347734054170655">Publication</a> · <a href="./cases/googledevs-170655.md">Détails (EN)</a><br />
      Couvre la séparation en calques, les masques durs, le SVG dynamique et un workflow d&#x27;esquisse vers lampe 3D B…<br />
      <sub>rgba-layers, background-inpaint, hard-mask</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/higgsfield-858828.md"><img src="./assets/cases/higgsfield-858828.jpg" alt="Nano Banana 3 layer decomposition: Démo d&#x27;intégration Higgsfield : séparation en calques, masques, transparence et éd… (@higgsfield)" width="100%" /></a><br />
      <strong>@higgsfield</strong> · 🎬 · ❤️ 560 · <a href="https://x.com/i/status/2130476090015858828">Publication</a> · <a href="./cases/higgsfield-858828.md">Détails (EN)</a><br />
      Démo d&#x27;intégration Higgsfield : séparation en calques, masques, transparence et édition HEX/police.<br />
      <sub>rgba-layers, hard-mask, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/photonstorm-390559.md"><img src="./assets/cases/photonstorm-390559.jpg" alt="Nano Banana 3 layer decomposition: 475 tests de game-art couvrant l&#x27;isolation en 20 calques avec inpainting, PNG alp… (@photonstorm)" width="100%" /></a><br />
      <strong>@photonstorm</strong> · 🎬 · ❤️ 303 · <a href="https://x.com/i/status/2130348942789390559">Publication</a> · <a href="./cases/photonstorm-390559.md">Détails (EN)</a><br />
      475 tests de game-art couvrant l&#x27;isolation en 20 calques avec inpainting, PNG alpha, SVG en calques et cartes…<br />
      <sub>20 layers · rgba-layers, background-inpaint, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/lloydhightower-540252.md"><img src="./assets/cases/lloydhightower-540252.jpg" alt="Nano Banana 3 layer decomposition: Convertit une photo de football plate en calques transparents alignés au pixel près av… (@lloydhightower)" width="100%" /></a><br />
      <strong>@lloydhightower</strong> · 🎬 · ❤️ 254 · <a href="https://x.com/i/status/2130355747955540252">Publication</a> · <a href="./cases/lloydhightower-540252.md">Détails (EN)</a><br />
      Convertit une photo de football plate en calques transparents alignés au pixel près avec remplissage propre d…<br />
      <sub>transparent-png, rgba-layers, background-inpaint</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googlecloudtech-866778.md"><img src="./assets/cases/googlecloudtech-866778.jpg" alt="Nano Banana 3 layer decomposition: Guide API Google Cloud couvrant la séparation SVG en 3 calques, les PNG transparents… (@GoogleCloudTech)" width="100%" /></a><br />
      <strong>@GoogleCloudTech</strong> · 🖼️ · ❤️ 240 · <a href="https://x.com/i/status/2130346683296866778">Publication</a> · <a href="./cases/googlecloudtech-866778.md">Détails (EN)</a><br />
      Guide API Google Cloud couvrant la séparation SVG en 3 calques, les PNG transparents et l&#x27;édition par masques.<br />
      <sub>rgba-layers, transparent-png, editable-svg</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nikhilbhima-375457.md"><img src="./assets/cases/nikhilbhima-375457.jpg" alt="Nano Banana 3 layer decomposition: Divise une scène de rue de Tokyo en calques d&#x27;objets isolés avec arrière-plans tr… (@nikhilbhima)" width="100%" /></a><br />
      <strong>@nikhilbhima</strong> · 🎬 · ❤️ 190 · <a href="https://x.com/i/status/2130391816323375457">Publication</a> · <a href="./cases/nikhilbhima-375457.md">Détails (EN)</a><br />
      Divise une scène de rue de Tokyo en calques d&#x27;objets isolés avec arrière-plans transparents.<br />
      <sub>rgba-layers, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/kristofcreative-081189.md"><img src="./assets/cases/kristofcreative-081189.jpg" alt="Nano Banana 3 layer decomposition: Génère une image et exécute « convert to layers » dans l&#x27;éditeur pour une sép… (@kristofcreative)" width="100%" /></a><br />
      <strong>@kristofcreative</strong> · 🎬 · ❤️ 182 · <a href="https://x.com/i/status/2130387448912081189">Publication</a> · <a href="./cases/kristofcreative-081189.md">Détails (EN)</a><br />
      Génère une image et exécute « convert to layers » dans l&#x27;éditeur pour une séparation multi-calques.<br />
      <sub>rgba-layers</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/chanduthota-686676.md"><img src="./assets/cases/chanduthota-686676.jpg" alt="Nano Banana 3 layer decomposition: Intègre le découpage en calques NB3 et l&#x27;édition d&#x27;élément unique dans Go… (@ChanduThota)" width="100%" /></a><br />
      <strong>@ChanduThota</strong> · 🎬 · ❤️ 138 · <a href="https://x.com/i/status/2130352171971686676">Publication</a> · <a href="./cases/chanduthota-686676.md">Détails (EN)</a><br />
      Intègre le découpage en calques NB3 et l&#x27;édition d&#x27;élément unique dans Google Pics, Docs, Slides et Drive.<br />
      <sub>rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/crlaze-979384.md"><img src="./assets/cases/crlaze-979384.jpg" alt="Nano Banana 3 layer decomposition: Vitrine de 12 fonctionnalités couvrant 3 à 6 calques PNG alignés, cartes de profondeur, masque… (@crlaze)" width="100%" /></a><br />
      <strong>@crlaze</strong> · 🎬 · ❤️ 102 · <a href="https://x.com/i/status/2130365831267979384">Publication</a> · <a href="./cases/crlaze-979384.md">Détails (EN)</a><br />
      Vitrine de 12 fonctionnalités couvrant 3 à 6 calques PNG alignés, cartes de profondeur, masques durs, détoura…<br />
      <sub>3–6 aligned PNG layers · multi-turn, hard-mask, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/direkturcrypto-638301.md"><img src="./assets/cases/direkturcrypto-638301.jpg" alt="Nano Banana 3 layer decomposition: Test en offre gratuite : recolore un vélo, conserve les polices de l&#x27;affiche e… (@direkturcrypto)" width="100%" /></a><br />
      <strong>@direkturcrypto</strong> · 🎬 · ❤️ 90 · <a href="https://x.com/i/status/2130371686025638301">Publication</a> · <a href="./cases/direkturcrypto-638301.md">Détails (EN)</a><br />
      Test en offre gratuite : recolore un vélo, conserve les polices de l&#x27;affiche et exporte des calques PNG trans…<br />
      <sub>rgba-layers, transparent-png, hex-font</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/jackwoth98-064309.md"><img src="./assets/cases/jackwoth98-064309.jpg" alt="Nano Banana 3 layer decomposition: Démo de lancement mettant en avant la transparence native, le découpage en calques, les dé… (@JackWoth98)" width="100%" /></a><br />
      <strong>@JackWoth98</strong> · 🎬 · ❤️ 80 · <a href="https://x.com/i/status/2130349651828064309">Publication</a> · <a href="./cases/jackwoth98-064309.md">Détails (EN)</a><br />
      Démo de lancement mettant en avant la transparence native, le découpage en calques, les détourages, les masqu…<br />
      <sub>transparent-png, rgba-layers, hard-mask</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/jangxiin-521376.md"><img src="./assets/cases/jangxiin-521376.jpg" alt="Nano Banana 3 layer decomposition: Utilise des annotations manuscrites griffonnées sur le ciel d&#x27;une grande roue pour d… (@JangXiin)" width="100%" /></a><br />
      <strong>@JangXiin</strong> · 🖼️ · <a href="https://x.com/i/status/2130550865463521376">Publication</a> · <a href="./cases/jangxiin-521376.md">Détails (EN)</a><br />
      Utilise des annotations manuscrites griffonnées sur le ciel d&#x27;une grande roue pour déclencher des retouches c…<br />
      <sub>hard-mask</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/direkturcrypto-187637.md"><img src="./assets/cases/direkturcrypto-187637.jpg" alt="Nano Banana 3 layer decomposition: Présentation de 2 minutes sur l&#x27;offre gratuite Google : recolorer des objets,… (@direkturcrypto)" width="100%" /></a><br />
      <strong>@direkturcrypto</strong> · 🎬 · <a href="https://x.com/i/status/2130443304777187637">Publication</a> · <a href="./cases/direkturcrypto-187637.md">Détails (EN)</a><br />
      Présentation de 2 minutes sur l&#x27;offre gratuite Google : recolorer des objets, remplacer du texte et exporter…<br />
      <sub>rgba-layers, transparent-png, hex-font</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/yangleiocx3-987061.md"><img src="./assets/cases/yangleiocx3-987061.jpg" alt="Nano Banana 3 layer decomposition: Compare 4 modèles sur le découpage en 7 calques de La Grande Vague ; seul NB3 produit 7 v… (@yangleiocx3)" width="100%" /></a><br />
      <strong>@yangleiocx3</strong> · 🎬 · <a href="https://x.com/i/status/2130518218468987061">Publication</a> · <a href="./cases/yangleiocx3-987061.md">Détails (EN)</a><br />
      Compare 4 modèles sur le découpage en 7 calques de La Grande Vague ; seul NB3 produit 7 vrais PNG alpha 2K.<br />
      <sub>7 layers · transparent-png, rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/survivors492814-725915.md"><img src="./assets/cases/survivors492814-725915.jpg" alt="Nano Banana 3 layer decomposition: Démo NB3 + Neon montrant le découpage en un clic, l&#x27;inpainting d&#x27;arri… (@Survivors492814)" width="100%" /></a><br />
      <strong>@Survivors492814</strong> · 🎬 · <a href="https://x.com/i/status/2130463308486725915">Publication</a> · <a href="./cases/survivors492814-725915.md">Détails (EN)</a><br />
      Démo NB3 + Neon montrant le découpage en un clic, l&#x27;inpainting d&#x27;arrière-plan, l&#x27;upscale 8K et le SVG en calq…<br />
      <sub>rgba-layers, background-inpaint, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/dextune-609663.md"><img src="./assets/cases/dextune-609663.jpg" alt="Nano Banana 3 layer decomposition: Dépôt de démarrage open-source (TS, Python, REST) pour la séparation en calques, les SVG en c… (@dextune)" width="100%" /></a><br />
      <strong>@dextune</strong> · 🖼️ · <a href="https://x.com/i/status/2130520313104609663">Publication</a> · <a href="./cases/dextune-609663.md">Détails (EN)</a><br />
      Dépôt de démarrage open-source (TS, Python, REST) pour la séparation en calques, les SVG en calques, les masq…<br />
      <sub>rgba-layers, editable-svg, hard-mask</sub>
    </td>
  </tr>
</table>

## Foire aux questions (FAQ)

### Comment séparer une image en calques avec l’IA grâce à Nano Banana 3 (`gemini-nano-banana-3`) ?

Il sépare une image plate en 3 à 6 calques PNG transparents RGBA plein format, alignés au pixel et ordonnés en Z de l'arrière vers l'avant : le calque 0 fournit un arrière-plan plein reconstitué par inpainting, tandis que les calques suivants isolent les sujets et textes sur fond transparent. L'option `thinking_level: "high"` est recommandée.

### Comment découper un personnage anime en calques Live2D / VTuber avec Nano Banana 3 ?

Utilisez la résolution 2K avec un découpage de pièces RGBA sur place (base du visage avec une extension de cou pleine d'environ 50px, calque séparé pour les yeux fermés, frange et cheveux arrière distincts). Les démos communautaires extraient 10 à 25+ pièces (jusqu'à 47 éléments) prêtes pour le rigging WebGL Live2D. Transformez ensuite ces calques en avatar avec [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) ou [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers).

### Comment générer de vrais calques PNG transparents sans faux damier en arrière-plan ?

Définissez les paramètres API `response_format.background: "transparent"` et `mime_type: "image/png"`. N'écrivez jamais de mots comme `checkerboard`, `transparent grid` ou `white background` dans votre prompt, sous peine de voir apparaître un damier dessiné ou des franges blanches.

### Nano Banana 3 peut-il exporter des calques SVG éditables ou des fichiers PSD / PPTX ?

Oui pour les SVG éditables via un appel unique `task: "svg_layering"` (produisant des calques SVG groupés avec des nœuds `<text>` modifiables et des couleurs `#HEX` exactes). Pour obtenir un PSD ou un PPTX éditable, associez les calques RGBA de NB3 aux outils open-source listés plus haut tels que `scumble-app/scumble` (PSD) et `BAIKEMARK/happy-figure-edit` (SVG/PPTX).

### Quelles résolutions et quel coût API prévoir pour séparer une image en calques avec Nano Banana 3 ?

Le modèle gère la génération native en 1K et 2K, avec mise à l'échelle jusqu'en 4K/8K via `task: "upscale"` sans prompt textuel. Google a annoncé la même grille tarifaire 1K que Nano Banana 2.1 ; les benchmarks communautaires relèvent environ ~$0.0336 par image 1K et ~$1 au total pour un découpage multi-requêtes en 17 calques 2K.

## Références officielles Google

- [Fiche modèle Gemini Nano Banana 3](https://aistudio.google.com/docs/models/gemini-nano-banana-3) — Fiche modèle officielle AI Studio documentant les capacités, limites et tarifs de gemini-nano-banana-3.
- [Guide de génération d'images Gemini API](https://aistudio.google.com/docs/image-generation) — Documentation officielle Gemini API couvrant la sortie RGBA transparente, la séparation en calques, svg_layering, les masques durs et l'upscaling.
- [Guide du développeur Nano Banana 3 (Google Cloud)](https://cloud.google.com/blog/topics/developers-practitioners/devs-guide-to-nano-banana-3) — Guide développeur Google Cloud détaillant les paramètres de l'API Interactions, thinking_level pour les calques et les workflows multi-tours.
- [Guide ultime de prompting pour Nano Banana](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana) — Bonnes pratiques officielles de prompting pour la typographie, le verrouillage des couleurs HEX, l'isolation d'objets et l'évitement des artefacts d'arrière-plan.
- [Annonce de Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) — Article officiel du blog Google annonçant Nano Banana 3 avec découpage en calques natif, perception visuelle dense et support 8K.
- [Google Antigravity : Nano Banana 3](https://antigravity.google/blog/nano-banana-3/) — Annonce Antigravity présentant les workflows agentiques avec génération visuelle et découpage en calques Nano Banana 3.
- [Google Gemini Cookbook : Démarrer avec Nano Banana](https://github.com/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb) — Notebook Jupyter officiel prêt pour Colab pour démarrer rapidement avec la génération et l'édition d'images Nano Banana.
- [Docs génération d'images Gemini API (ai.google.dev)](https://ai.google.dev/gemini-api/docs/image-generation) — Point d'entrée canonique ai.google.dev redirigeant vers la documentation de génération d'images d'AI Studio.

## Crédits & Retrait

Toutes les œuvres présentées appartiennent à leurs créateurs respectifs (`@author`) et aux mainteneurs open-source, avec attribution directe et liens sources sur chaque entrée. Si vous êtes créateur et souhaitez mettre à jour ou retirer votre œuvre, veuillez ouvrir une issue.

## Licence

Publié sous la [Licence MIT](./LICENSE).
