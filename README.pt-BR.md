[English](./README.md) · [简体中文](./README.zh-CN.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · **Português (BR)** · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md)

# Awesome Nano Banana 3 Layers — Separar Imagens em Camadas com IA (Exemplos)

<p align="center">
  <img src="./assets/_readme/mosaic.jpg" alt="Nano Banana 3 (gemini-nano-banana-3) native image layer decomposition, RGBA Live2D rigging, editable SVG, and 3D depth showcase" width="800" />
</p>

Veja exemplos reais de como o Google Nano Banana 3 (`gemini-nano-banana-3`) permite separar imagens em camadas com IA, dividir imagem em camadas alinhadas por pixel em PNG transparente (RGBA) e gerar SVG editável. Confira fluxos de trabalho da comunidade, parâmetros de API e separação de peças para Live2D.

![Unique Cases](https://img.shields.io/badge/Unique%20Cases-38-blue) ![Open--Source Tools](https://img.shields.io/badge/Open--Source%20Tools-12-green) ![Prompt Recipes](https://img.shields.io/badge/Prompt%20Recipes-4-purple) ![Official Guides](https://img.shields.io/badge/Official%20Guides-8-orange) ![Updated](https://img.shields.io/badge/Updated-2026--12--09-lightgrey)

**Acesso rápido:** [Ferramentas e Demos](#ferramentas-open-source-para-separar-imagem-em-camadas-e-demos) · [Receitas de Prompt](#prompts-prontos-para-dividir-imagem-em-camadas) · [Personagens, Live2D e Rigging VTuber (12)](#personagens-live2d-e-rigging-vtuber) · [Pôsteres, E-commerce e Camadas de Design (3)](#pôsteres-e-commerce-e-camadas-de-design) · [Cenas 2.5D, 3D e Ambientes de Jogos (5)](#cenas-25d-3d-e-ambientes-de-jogos) · [Técnicas para Separar Camadas, Demos e Fluxos (18)](#técnicas-para-separar-camadas-demos-e-fluxos) · [FAQ](#perguntas-frequentes-faq) · [Docs Oficiais](#referências-oficiais-do-google)

> Quer transformar sua arte de anime em camadas direto em um avatar VTuber ou PNGTuber funcional? Experimente o [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) (ou o [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers)).

## Ferramentas Open-Source para Separar Imagem em Camadas e Demos

| Projeto | Categoria | Estrelas | Demo ao Vivo | O que faz |
| --- | --- | ---: | --- | --- |
| [scumble-app/scumble](https://github.com/scumble-app/scumble) | `editor_studio` | 195 | [Demo](https://scumble-app.github.io/scumble/) | Editor desktop open-source de inpainting com IA que transforma cada edição em uma camada com cores ajustadas e exportação PSD. |
| [xikhar/playbanana3](https://github.com/xikhar/playbanana3) | `3d_scene` | 113 | [Demo](https://xikhar.github.io/playbanana3/) | Reconstrutor de cenas 3D no navegador usando mapas de profundidade, normais, segmentação e fundo do Nano Banana 3. |
| [VITASID57/nanobanana3-live2d-playground](https://github.com/VITASID57/nanobanana3-live2d-playground) | `live2d_character` | 5 | [Demo](https://vitasid57.github.io/nanobanana3-live2d-playground/) | Playground WebGL Live2D sem dependências e anatomia de cristal 3D em 9 camadas movido por camadas RGBA do NB3. |
| [BAIKEMARK/happy-figure-edit](https://github.com/BAIKEMARK/happy-figure-edit) | `svg_pptx_design` | 4 | — | Desacopla diagramas científicos em camadas feitos por IA para apresentações SVG/PPTX editáveis com QA pixel-diff via resvg. |
| [MaximeRivest/spritecraftai](https://github.com/MaximeRivest/spritecraftai) | `game_sprite` | 3 | [Demo](https://ai.studio/apps/drive/12nR48PbPJvf1xlx0ienBo15UqCxRoxv5) | App do AI Studio para geração em uma única etapa de GIFs animados de sprites de jogos com Nano Banana 3. |
| [CodingCatDev/nano-banana-3-layers-starter](https://github.com/CodingCatDev/nano-banana-3-layers-starter) | `sdk_starter` | 2 | — | Kit inicial executável em TypeScript, Python e REST cobrindo camadas RGBA do NB3, SVGs, máscaras e 8K. |
| [fanhhh1103/nano-banana-3-live2d-rig](https://github.com/fanhhh1103/nano-banana-3-live2d-rig) | `live2d_character` | 1 | — | Extrator de personagens em 25 partes RGBA e visualizador de rig com malha deformável Live2D WebGL2 sem dependências. |
| [harslan/alight](https://github.com/harslan/alight) | `3d_scene` | 1 | — | App FastAPI e Three.js que transforma imagens 2D planas em cenas 2.5D reilumináveis usando mapas do NB3. |
| [machina-exm/banana-studio](https://github.com/machina-exm/banana-studio) | `editor_studio` | 1 | — | Bancada local NB3 zero-build com canvas espacial, fluxos em nós, estúdio de camadas e jogo de sprites. |
| [10291124jcjc-dotcom/interactive-ecard-studio-skill](https://github.com/10291124jcjc-dotcom/interactive-ecard-studio-skill) | `svg_pptx_design` | 0 | — | Skill do Antigravity que gera cartões digitais interativos sem backend a partir de ilustrações transparentes do NB3. |
| [KaishuShito/tactile-tech-slides](https://github.com/KaishuShito/tactile-tech-slides) | `svg_pptx_design` | 0 | — | Skill de agente que cria slides de apresentação técnica HTML 16:9 táteis com recortes em PNG transparente do NB3. |
| [dominonotesexpert/hd2d-nano-banana-3-pipeline](https://github.com/dominonotesexpert/hd2d-nano-banana-3-pipeline) | `3d_scene` | 0 | [Demo](https://dominonotesexpert.github.io/hd2d-nano-banana-3-pipeline/) | Pipeline que converte conceitos 2D únicos em cenas HD-2D de 5 planos para Godot 4 e WebGL2. |

## Prompts Prontos para Dividir Imagem em Camadas

Expanda qualquer modelo abaixo para copiar o prompt pronto para uso:

<details>
<summary><strong>1. Dividir Pôster e E-commerce em 4 Camadas (Ordem Z + Inpainting de Fundo)</strong></summary>

```text
Decompose this image into 4 separate full-canvas registered layers in strict back-to-front Z-order, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer):
(Layer 0 - Background) the clean, fully inpainted background environment with all foreground products, subjects, shadows cast by them, and typography completely removed;
(Layer 1 - Midground Prop) the secondary props or studio pedestal isolated at their exact original position and size on a transparent background;
(Layer 2 - Hero Subject) the primary product/subject isolated at its exact original position and size on a transparent background with crisp, non-fringed edges;
(Layer 3 - Foreground Typography) all headline text, badges, and callout lettering isolated at their exact original position and size on a transparent background.
```

</details>

<details>
<summary><strong>2. Separar Partes RGBA de Personagem Anime e VTuber (Pronto para Live2D)</strong></summary>

```text
From the exact same 2K character portrait, perform in-place RGBA layer splitting while keeping every anatomical landmark pixel-locked to the original coordinates:
1. Extract the bare clean face base (eggshell head + solid neck) with front bangs, side locks, eyebrows, eyes, and mouth completely removed and skin cleanly inpainted. Extend the solid opaque neck cylinder upward by ~50px behind the jawline—DO NOT fade or feather the top neck edge to semi-transparent.
2. Extract the closed-eye state layer at the exact same eye coordinates: hand-painted closed upper eyelids with slightly upturned cat-eye lashes on a transparent background (for cross-fading over open eyes).
3. Extract the front bangs and twin-tails/back hair as separate full-canvas transparent RGBA layers, cleanly inpainting the occluded shoulders and forehead behind them.
4. Keep all edges sharp and despill-clean; do not add drop shadows, glow halos, or checkerboard patterns.
```

</details>

<details>
<summary><strong>3. SVG Editável em Camadas com Texto Vivo e Trava HEX</strong></summary>

```text
Create a minimalist vector graphic poster with clean grouped SVG layers and live editable <text> elements (do not convert text to outlined paths):
- Background layer: solid #0F172A deep navy canvas with subtle geometric grid lines in #1E293B.
- Illustration layer: bold geometric centerpiece using strictly the exact HEX palette #7C3AED (primary accent), #F59E0B (highlight), and #F8FAFC (linework).
- Typography layer: render the exact quoted headline "PARIS JAZZ 2026" in clean geometric sans-serif font (e.g., Inter or Futura Bold) in #F8FAFC, and subtitle "LIVE AT LE DUC" in #94A3B8.
Ensure clean vector grouping by semantic layer with zero raster textures, zero photographic gradients, and high contrast.
```

</details>

<details>
<summary><strong>4. Recorte Limpo em PNG Transparente e Sprite 2D para Jogos</strong></summary>

```text
A crisp 2D pixel-art side-scrolling hero character in an idle stance, facing right, wearing a cyan-trimmed dark tactical coat with a glowing amber visor. Clean silhouette, sharp pixel-aligned outer edges, consistent studio lighting from upper-left, isolated subject only.
```

</details>

Parâmetros completos da API e armadilhas: [data/layering-recipes.pt-BR.md](./data/layering-recipes.pt-BR.md)

## Personagens, Live2D e Rigging VTuber

> Transforme as partes extraídas do personagem em um avatar ao vivo: experimente o [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) ou o [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers).

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/rickye55-047455.md"><img src="./assets/cases/rickye55-047455.jpg" alt="Nano Banana 3 layer decomposition: Divide um personagem em 17 camadas RGBA com 2 chamadas de API (~US$ 1, 3 min) para auto-rigg… (@rickye55)" width="100%" /></a><br />
      <strong>@rickye55</strong> · 🎬 · ❤️ 1.3K · <a href="https://x.com/i/status/2130463088210047455">Post</a> · <a href="./cases/rickye55-047455.md">Detalhes (EN)</a><br />
      Divide um personagem em 17 camadas RGBA com 2 chamadas de API (~US$ 1, 3 min) para auto-rigging 2.5D.<br />
      <sub>17 layers · rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/iamai-omni-592842.md"><img src="./assets/cases/iamai-omni-592842.jpg" alt="Nano Banana 3 layer decomposition: Ferramenta open-source KomaRig divide uma ilustração plana em 10 partes RGBA para rigging… (@iamai_omni)" width="100%" /></a><br />
      <strong>@iamai_omni</strong> · 🖼️ · ❤️ 417 · <a href="https://x.com/i/status/2130515288827592842">Post</a> · <a href="./cases/iamai-omni-592842.md">Detalhes (EN)</a><br />
      Ferramenta open-source KomaRig divide uma ilustração plana em 10 partes RGBA para rigging 2D no Live2D.<br />
      <sub>rgba-layers, background-inpaint, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/sonic0828-856208.md"><img src="./assets/cases/sonic0828-856208.jpg" alt="Nano Banana 3 layer decomposition: Divide uma ilustração de anime em partes independentes e monta um rig Live2D a 165 FPS no A… (@sonic0828)" width="100%" /></a><br />
      <strong>@sonic0828</strong> · 🎬 · ❤️ 320 · <a href="https://x.com/i/status/2130490442617856208">Post</a> · <a href="./cases/sonic0828-856208.md">Detalhes (EN)</a><br />
      Divide uma ilustração de anime em partes independentes e monta um rig Live2D a 165 FPS no Antigravity.<br />
      <sub>rgba-layers, live2d-rig</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/misakagogogo-179347.md"><img src="./assets/cases/misakagogogo-179347.jpg" alt="Nano Banana 3 layer decomposition: Separa uma folha de personagem em um rig de 47 partes para um estúdio Live2D WebGL2 sem… (@misakagogogo)" width="100%" /></a><br />
      <strong>@misakagogogo</strong> · 🎬 · ❤️ 272 · <a href="https://x.com/i/status/2130546112713179347">Post</a> · <a href="./cases/misakagogogo-179347.md">Detalhes (EN)</a><br />
      Separa uma folha de personagem em um rig de 47 partes para um estúdio Live2D WebGL2 sem SDK com rastreamento…<br />
      <sub>47-part rig · rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/momotomo1-584113.md"><img src="./assets/cases/momotomo1-584113.jpg" alt="Nano Banana 3 layer decomposition: Gera 14 partes em fundo magenta #FF00FF via API, recortadas em um PSD Live2D de 18 camadas… (@momotomo1)" width="100%" /></a><br />
      <strong>@momotomo1</strong> · 🎬 · ❤️ 260 · <a href="https://x.com/i/status/2130579862339584113">Post</a> · <a href="./cases/momotomo1-584113.md">Detalhes (EN)</a><br />
      Gera 14 partes em fundo magenta #FF00FF via API, recortadas em um PSD Live2D de 18 camadas animado em Python.<br />
      <sub>18 layers · background-inpaint, psd-export, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/tetumemo-809204.md"><img src="./assets/cases/tetumemo-809204.jpg" alt="Nano Banana 3 layer decomposition: Transforma uma ilustração de anime catgirl em um avatar estilo Live2D usando apenas o Gemini… (@tetumemo)" width="100%" /></a><br />
      <strong>@tetumemo</strong> · 🎬 · ❤️ 65 · <a href="https://x.com/i/status/2130472724711809204">Post</a> · <a href="./cases/tetumemo-809204.md">Detalhes (EN)</a><br />
      Transforma uma ilustração de anime catgirl em um avatar estilo Live2D usando apenas o Gemini Task (sem API).<br />
      <sub>rgba-layers, live2d-rig</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/kumi0708-505825.md"><img src="./assets/cases/kumi0708-505825.jpg" alt="Nano Banana 3 layer decomposition: Visualizador Live2D WebGL open-source usando separação em camadas do NB3, posicionamento FFT… (@kumi0708)" width="100%" /></a><br />
      <strong>@kumi0708</strong> · 🎬 · ❤️ 62 · <a href="https://x.com/i/status/2130554834600505825">Post</a> · <a href="./cases/kumi0708-505825.md">Detalhes (EN)</a><br />
      Visualizador Live2D WebGL open-source usando separação em camadas do NB3, posicionamento FFT e física de mola…<br />
      <sub>rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/geekcatx-843025.md"><img src="./assets/cases/geekcatx-843025.jpg" alt="Nano Banana 3 layer decomposition: Divide uma ilustração em 16 partes para um visualizador Live2D WebGL a 120 FPS com máscaras… (@GeekCatX)" width="100%" /></a><br />
      <strong>@GeekCatX</strong> · 🎬 · <a href="https://x.com/i/status/2130587677577843025">Post</a> · <a href="./cases/geekcatx-843025.md">Detalhes (EN)</a><br />
      Divide uma ilustração em 16 partes para um visualizador Live2D WebGL a 120 FPS com máscaras de estêncil nos o…<br />
      <sub>16 layers · rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/evanpunk2077-846843.md"><img src="./assets/cases/evanpunk2077-846843.jpg" alt="Nano Banana 3 layer decomposition: Pipeline Live2D zero-manual que separa e preenche automaticamente um mascote baleia em u… (@evanpunk2077)" width="100%" /></a><br />
      <strong>@evanpunk2077</strong> · 🎬 · <a href="https://x.com/i/status/2130585240984846843">Post</a> · <a href="./cases/evanpunk2077-846843.md">Detalhes (EN)</a><br />
      Pipeline Live2D zero-manual que separa e preenche automaticamente um mascote baleia em um rig interativo na w…<br />
      <sub>rgba-layers, background-inpaint, live2d-rig</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/jaciezyt-415445.md"><img src="./assets/cases/jaciezyt-415445.jpg" alt="Nano Banana 3 layer decomposition: Gera um único SVG multicamadas com 6 camadas RGBA de 1024px ordenadas em Z para rigging de r… (@Jaciezyt)" width="100%" /></a><br />
      <strong>@Jaciezyt</strong> · 🖼️ · <a href="https://x.com/i/status/2130598891368415445">Post</a> · <a href="./cases/jaciezyt-415445.md">Detalhes (EN)</a><br />
      Gera um único SVG multicamadas com 6 camadas RGBA de 1024px ordenadas em Z para rigging de rotação de cabeça…<br />
      <sub>editable-svg, rgba-layers, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/qlovedudu-988608.md"><img src="./assets/cases/qlovedudu-988608.jpg" alt="Nano Banana 3 layer decomposition: App WebGL open-source sem dependências em modo duplo: física Live2D mais visão de raio-X 3D… (@QloveDudu)" width="100%" /></a><br />
      <strong>@QloveDudu</strong> · 🎬 · <a href="https://x.com/i/status/2130541356023988608">Post</a> · <a href="./cases/qlovedudu-988608.md">Detalhes (EN)</a><br />
      App WebGL open-source sem dependências em modo duplo: física Live2D mais visão de raio-X 3D em 9 camadas.<br />
      <sub>9 layers · rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/densitylucky-828657.md"><img src="./assets/cases/densitylucky-828657.jpg" alt="Nano Banana 3 layer decomposition: Gera sprite sheets RGBA de 4 quadros em 1024x256 e atlas JSON a partir de fotos (~US$ 0,… (@Densitylucky)" width="100%" /></a><br />
      <strong>@Densitylucky</strong> · 🎬 · <a href="https://x.com/i/status/2130557809435828657">Post</a> · <a href="./cases/densitylucky-828657.md">Detalhes (EN)</a><br />
      Gera sprite sheets RGBA de 4 quadros em 1024x256 e atlas JSON a partir de fotos (~US$ 0,0336 por imagem 1K).<br />
      <sub>rgba-layers, transparent-png, background-inpaint</sub>
    </td>
  </tr>
</table>

## Pôsteres, E-commerce e Camadas de Design

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/javilopen-440205.md"><img src="./assets/cases/javilopen-440205.jpg" alt="Nano Banana 3 layer decomposition: Separa a embalagem de um produto em camadas transparentes para selecionar e girar os gráfic… (@javilopen)" width="100%" /></a><br />
      <strong>@javilopen</strong> · 🎬 · ❤️ 367 · <a href="https://x.com/i/status/2130409338678440205">Post</a> · <a href="./cases/javilopen-440205.md">Detalhes (EN)</a><br />
      Separa a embalagem de um produto em camadas transparentes para selecionar e girar os gráficos impressos.<br />
      <sub>rgba-layers, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/themattberman-187577.md"><img src="./assets/cases/themattberman-187577.jpg" alt="Nano Banana 3 layer decomposition: Divide um pôster publicitário em uma árvore de camadas arrastáveis no Figma com persona… (@TheMattBerman)" width="100%" /></a><br />
      <strong>@TheMattBerman</strong> · 🎬 · ❤️ 133 · <a href="https://x.com/i/status/2130445397961187577">Post</a> · <a href="./cases/themattberman-187577.md">Detalhes (EN)</a><br />
      Divide um pôster publicitário em uma árvore de camadas arrastáveis no Figma com personagens, objetos e fundo…<br />
      <sub>rgba-layers, background-inpaint, editable-svg</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/egao-dene-932356.md"><img src="./assets/cases/egao-dene-932356.jpg" alt="Nano Banana 3 layer decomposition: Teste de anúncio em 4 turnos: trava cores #EA580C e alinhamento de tela 1817x2272 no Figma,… (@egao_dene)" width="100%" /></a><br />
      <strong>@egao_dene</strong> · 🎬 · <a href="https://x.com/i/status/2130518469166932356">Post</a> · <a href="./cases/egao-dene-932356.md">Detalhes (EN)</a><br />
      Teste de anúncio em 4 turnos: trava cores #EA580C e alinhamento de tela 1817x2272 no Figma, mas reduz GIFs pa…<br />
      <sub>hex-font, transparent-png, rgba-layers</sub>
    </td>
  </tr>
</table>

## Cenas 2.5D, 3D e Ambientes de Jogos

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/koraykv-934543.md"><img src="./assets/cases/koraykv-934543.jpg" alt="Nano Banana 3 layer decomposition: Separa a cena de um parque em 5 camadas de profundidade para isolar arcos, reiluminar e reord… (@koraykv)" width="100%" /></a><br />
      <strong>@koraykv</strong> · 🎬 · ❤️ 701 · <a href="https://x.com/i/status/2130359160021934543">Post</a> · <a href="./cases/koraykv-934543.md">Detalhes (EN)</a><br />
      Separa a cena de um parque em 5 camadas de profundidade para isolar arcos, reiluminar e reordenar planos.<br />
      <sub>5 layers · depth-normal, rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nateherk-121108.md"><img src="./assets/cases/nateherk-121108.jpg" alt="Nano Banana 3 layer decomposition: Separa a foto de um produto em camadas, empilhadas pelo Claude em um web design com parallax… (@nateherk)" width="100%" /></a><br />
      <strong>@nateherk</strong> · 🎬 · ❤️ 218 · <a href="https://x.com/i/status/2130460840231121108">Post</a> · <a href="./cases/nateherk-121108.md">Detalhes (EN)</a><br />
      Separa a foto de um produto em camadas, empilhadas pelo Claude em um web design com parallax multi-plano no s…<br />
      <sub>rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/sunset-evm-609756.md"><img src="./assets/cases/sunset-evm-609756.jpg" alt="Nano Banana 3 layer decomposition: Gera camadas alinhadas por pixel, mapas de profundidade e normais para reiluminação ray-ma… (@sunset_evm)" width="100%" /></a><br />
      <strong>@sunset_evm</strong> · 🎬 · ❤️ 129 · <a href="https://x.com/i/status/2130439988055609756">Post</a> · <a href="./cases/sunset-evm-609756.md">Detalhes (EN)</a><br />
      Gera camadas alinhadas por pixel, mapas de profundidade e normais para reiluminação ray-marched a 60fps no na…<br />
      <sub>rgba-layers, depth-normal</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/davidpham-vh-558372.md"><img src="./assets/cases/davidpham-vh-558372.jpg" alt="Nano Banana 3 layer decomposition: Constrói uma cena parallax multicamadas onde cada plano é exportado como imagem transpar… (@davidpham_vh)" width="100%" /></a><br />
      <strong>@davidpham_vh</strong> · 🎬 · <a href="https://x.com/i/status/2130427067355558372">Post</a> · <a href="./cases/davidpham-vh-558372.md">Detalhes (EN)</a><br />
      Constrói uma cena parallax multicamadas onde cada plano é exportado como imagem transparente via NB3.<br />
      <sub>transparent-png, rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/alpha-cat-726773.md"><img src="./assets/cases/alpha-cat-726773.jpg" alt="Nano Banana 3 layer decomposition: Cria um vídeo 3D com efeito push-in em camadas e desfoque bokeh gradual no primeiro plano u… (@Alpha_Cat)" width="100%" /></a><br />
      <strong>@Alpha_Cat</strong> · 🎬 · <a href="https://x.com/i/status/2130377869402726773">Post</a> · <a href="./cases/alpha-cat-726773.md">Detalhes (EN)</a><br />
      Cria um vídeo 3D com efeito push-in em camadas e desfoque bokeh gradual no primeiro plano usando mapas de pro…<br />
      <sub>Core Case</sub>
    </td>
    <td width="33%"></td>
  </tr>
</table>

## Técnicas para Separar Camadas, Demos e Fluxos

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googledeepmind-845824.md"><img src="./assets/cases/googledeepmind-845824.jpg" alt="Nano Banana 3 layer decomposition: Demo de lançamento do GoogleDeepMind: isola objetos, divide a imagem em camadas e expo… (@GoogleDeepMind)" width="100%" /></a><br />
      <strong>@GoogleDeepMind</strong> · 🎬 · ❤️ 33.8K · <a href="https://x.com/i/status/2130347348953845824">Post</a> · <a href="./cases/googledeepmind-845824.md">Detalhes (EN)</a><br />
      Demo de lançamento do GoogleDeepMind: isola objetos, divide a imagem em camadas e exporta fundos com canal al…<br />
      <sub>rgba-layers, transparent-png, multi-turn</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googleai-088108.md"><img src="./assets/cases/googleai-088108.jpg" alt="Nano Banana 3 layer decomposition: Separa imagens planas em camadas de fundo, objeto e texto com inpainting, SVG e controle de… (@GoogleAI)" width="100%" /></a><br />
      <strong>@GoogleAI</strong> · 🎬 · ❤️ 1.6K · <a href="https://x.com/i/status/2130347339936088108">Post</a> · <a href="./cases/googleai-088108.md">Detalhes (EN)</a><br />
      Separa imagens planas em camadas de fundo, objeto e texto com inpainting, SVG e controle de HEX/fonte.<br />
      <sub>rgba-layers, background-inpaint, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googledevs-170655.md"><img src="./assets/cases/googledevs-170655.jpg" alt="Nano Banana 3 layer decomposition: Mostra como separar imagem em camadas, máscaras rígidas, SVG editável e fluxo de rascunho… (@googledevs)" width="100%" /></a><br />
      <strong>@googledevs</strong> · 🎬 · ❤️ 569 · <a href="https://x.com/i/status/2130347734054170655">Post</a> · <a href="./cases/googledevs-170655.md">Detalhes (EN)</a><br />
      Mostra como separar imagem em camadas, máscaras rígidas, SVG editável e fluxo de rascunho para luminária 3D n…<br />
      <sub>rgba-layers, background-inpaint, hard-mask</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/higgsfield-858828.md"><img src="./assets/cases/higgsfield-858828.jpg" alt="Nano Banana 3 layer decomposition: Demo integrada ao Higgsfield: separação em camadas, máscaras, transparência e edição de HE… (@higgsfield)" width="100%" /></a><br />
      <strong>@higgsfield</strong> · 🎬 · ❤️ 560 · <a href="https://x.com/i/status/2130476090015858828">Post</a> · <a href="./cases/higgsfield-858828.md">Detalhes (EN)</a><br />
      Demo integrada ao Higgsfield: separação em camadas, máscaras, transparência e edição de HEX/fontes.<br />
      <sub>rgba-layers, hard-mask, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/photonstorm-390559.md"><img src="./assets/cases/photonstorm-390559.jpg" alt="Nano Banana 3 layer decomposition: 475 testes de arte para jogos cobrindo isolamento em 20 camadas com inpainting, PNG trans… (@photonstorm)" width="100%" /></a><br />
      <strong>@photonstorm</strong> · 🎬 · ❤️ 303 · <a href="https://x.com/i/status/2130348942789390559">Post</a> · <a href="./cases/photonstorm-390559.md">Detalhes (EN)</a><br />
      475 testes de arte para jogos cobrindo isolamento em 20 camadas com inpainting, PNG transparente, SVG em cama…<br />
      <sub>20 layers · rgba-layers, background-inpaint, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/lloydhightower-540252.md"><img src="./assets/cases/lloydhightower-540252.jpg" alt="Nano Banana 3 layer decomposition: Converte uma foto plana de futebol em camadas transparentes alinhadas por pixel com re… (@lloydhightower)" width="100%" /></a><br />
      <strong>@lloydhightower</strong> · 🎬 · ❤️ 254 · <a href="https://x.com/i/status/2130355747955540252">Post</a> · <a href="./cases/lloydhightower-540252.md">Detalhes (EN)</a><br />
      Converte uma foto plana de futebol em camadas transparentes alinhadas por pixel com reconstrução limpa do fun…<br />
      <sub>transparent-png, rgba-layers, background-inpaint</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googlecloudtech-866778.md"><img src="./assets/cases/googlecloudtech-866778.jpg" alt="Nano Banana 3 layer decomposition: Guia da API do Google Cloud cobrindo SVG em 3 camadas, PNG transparente e edições bas… (@GoogleCloudTech)" width="100%" /></a><br />
      <strong>@GoogleCloudTech</strong> · 🖼️ · ❤️ 240 · <a href="https://x.com/i/status/2130346683296866778">Post</a> · <a href="./cases/googlecloudtech-866778.md">Detalhes (EN)</a><br />
      Guia da API do Google Cloud cobrindo SVG em 3 camadas, PNG transparente e edições baseadas em máscaras.<br />
      <sub>rgba-layers, transparent-png, editable-svg</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nikhilbhima-375457.md"><img src="./assets/cases/nikhilbhima-375457.jpg" alt="Nano Banana 3 layer decomposition: Divide uma cena de rua em Tóquio em camadas de objetos isolados com fundo transparente. (@nikhilbhima)" width="100%" /></a><br />
      <strong>@nikhilbhima</strong> · 🎬 · ❤️ 190 · <a href="https://x.com/i/status/2130391816323375457">Post</a> · <a href="./cases/nikhilbhima-375457.md">Detalhes (EN)</a><br />
      Divide uma cena de rua em Tóquio em camadas de objetos isolados com fundo transparente.<br />
      <sub>rgba-layers, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/kristofcreative-081189.md"><img src="./assets/cases/kristofcreative-081189.jpg" alt="Nano Banana 3 layer decomposition: Gera uma imagem e executa &quot;convert to layers&quot; dentro do editor para s… (@kristofcreative)" width="100%" /></a><br />
      <strong>@kristofcreative</strong> · 🎬 · ❤️ 182 · <a href="https://x.com/i/status/2130387448912081189">Post</a> · <a href="./cases/kristofcreative-081189.md">Detalhes (EN)</a><br />
      Gera uma imagem e executa &quot;convert to layers&quot; dentro do editor para separar em múltiplas camadas.<br />
      <sub>rgba-layers</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/chanduthota-686676.md"><img src="./assets/cases/chanduthota-686676.jpg" alt="Nano Banana 3 layer decomposition: Integra a separação em camadas do NB3 e edição de elemento único no Google Pics, Docs, Sl… (@ChanduThota)" width="100%" /></a><br />
      <strong>@ChanduThota</strong> · 🎬 · ❤️ 138 · <a href="https://x.com/i/status/2130352171971686676">Post</a> · <a href="./cases/chanduthota-686676.md">Detalhes (EN)</a><br />
      Integra a separação em camadas do NB3 e edição de elemento único no Google Pics, Docs, Slides e Drive.<br />
      <sub>rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/crlaze-979384.md"><img src="./assets/cases/crlaze-979384.jpg" alt="Nano Banana 3 layer decomposition: Vitrine de 12 recursos cobrindo 3 a 6 camadas PNG alinhadas, mapas de profundidade, máscaras r… (@crlaze)" width="100%" /></a><br />
      <strong>@crlaze</strong> · 🎬 · ❤️ 102 · <a href="https://x.com/i/status/2130365831267979384">Post</a> · <a href="./cases/crlaze-979384.md">Detalhes (EN)</a><br />
      Vitrine de 12 recursos cobrindo 3 a 6 camadas PNG alinhadas, mapas de profundidade, máscaras rígidas, recorte…<br />
      <sub>3–6 aligned PNG layers · multi-turn, hard-mask, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/direkturcrypto-638301.md"><img src="./assets/cases/direkturcrypto-638301.jpg" alt="Nano Banana 3 layer decomposition: Teste no plano gratuito: recolore uma bicicleta, preserva as fontes do pôster e export… (@direkturcrypto)" width="100%" /></a><br />
      <strong>@direkturcrypto</strong> · 🎬 · ❤️ 90 · <a href="https://x.com/i/status/2130371686025638301">Post</a> · <a href="./cases/direkturcrypto-638301.md">Detalhes (EN)</a><br />
      Teste no plano gratuito: recolore uma bicicleta, preserva as fontes do pôster e exporta camadas em PNG transp…<br />
      <sub>rgba-layers, transparent-png, hex-font</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/jackwoth98-064309.md"><img src="./assets/cases/jackwoth98-064309.jpg" alt="Nano Banana 3 layer decomposition: Demo de lançamento destacando transparência nativa, divisão em camadas, recortes, máscaras… (@JackWoth98)" width="100%" /></a><br />
      <strong>@JackWoth98</strong> · 🎬 · ❤️ 80 · <a href="https://x.com/i/status/2130349651828064309">Post</a> · <a href="./cases/jackwoth98-064309.md">Detalhes (EN)</a><br />
      Demo de lançamento destacando transparência nativa, divisão em camadas, recortes, máscaras rígidas e SVGs em…<br />
      <sub>transparent-png, rgba-layers, hard-mask</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/jangxiin-521376.md"><img src="./assets/cases/jangxiin-521376.jpg" alt="Nano Banana 3 layer decomposition: Usa rabiscos manuscritos sobre o céu de uma roda-gigante para acionar edições direcionadas e… (@JangXiin)" width="100%" /></a><br />
      <strong>@JangXiin</strong> · 🖼️ · <a href="https://x.com/i/status/2130550865463521376">Post</a> · <a href="./cases/jangxiin-521376.md">Detalhes (EN)</a><br />
      Usa rabiscos manuscritos sobre o céu de uma roda-gigante para acionar edições direcionadas em camadas.<br />
      <sub>hard-mask</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/direkturcrypto-187637.md"><img src="./assets/cases/direkturcrypto-187637.jpg" alt="Nano Banana 3 layer decomposition: Passo a passo de 2 minutos no plano gratuito do Google: recolorir objetos, trocar text… (@direkturcrypto)" width="100%" /></a><br />
      <strong>@direkturcrypto</strong> · 🎬 · <a href="https://x.com/i/status/2130443304777187637">Post</a> · <a href="./cases/direkturcrypto-187637.md">Detalhes (EN)</a><br />
      Passo a passo de 2 minutos no plano gratuito do Google: recolorir objetos, trocar textos e exportar camadas t…<br />
      <sub>rgba-layers, transparent-png, hex-font</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/yangleiocx3-987061.md"><img src="./assets/cases/yangleiocx3-987061.jpg" alt="Nano Banana 3 layer decomposition: Compara 4 modelos ao dividir A Grande Onda em 7 camadas; apenas o NB3 entrega 7 arquivos… (@yangleiocx3)" width="100%" /></a><br />
      <strong>@yangleiocx3</strong> · 🎬 · <a href="https://x.com/i/status/2130518218468987061">Post</a> · <a href="./cases/yangleiocx3-987061.md">Detalhes (EN)</a><br />
      Compara 4 modelos ao dividir A Grande Onda em 7 camadas; apenas o NB3 entrega 7 arquivos PNG transparente rea…<br />
      <sub>7 layers · transparent-png, rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/survivors492814-725915.md"><img src="./assets/cases/survivors492814-725915.jpg" alt="Nano Banana 3 layer decomposition: Demo NB3 + Neon mostrando separação em camadas com um clique, inpainting de fundo, up… (@Survivors492814)" width="100%" /></a><br />
      <strong>@Survivors492814</strong> · 🎬 · <a href="https://x.com/i/status/2130463308486725915">Post</a> · <a href="./cases/survivors492814-725915.md">Detalhes (EN)</a><br />
      Demo NB3 + Neon mostrando separação em camadas com um clique, inpainting de fundo, upscale 8K e SVG em camada…<br />
      <sub>rgba-layers, background-inpaint, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/dextune-609663.md"><img src="./assets/cases/dextune-609663.jpg" alt="Nano Banana 3 layer decomposition: Repositório inicial open-source (TS, Python, REST) para separar imagem em camadas, SVGs em ca… (@dextune)" width="100%" /></a><br />
      <strong>@dextune</strong> · 🖼️ · <a href="https://x.com/i/status/2130520313104609663">Post</a> · <a href="./cases/dextune-609663.md">Detalhes (EN)</a><br />
      Repositório inicial open-source (TS, Python, REST) para separar imagem em camadas, SVGs em camadas, máscaras…<br />
      <sub>rgba-layers, editable-svg, hard-mask</sub>
    </td>
  </tr>
</table>

## Perguntas Frequentes (FAQ)

### Como funciona separar imagens em camadas com IA no Nano Banana 3 (`gemini-nano-banana-3`)?

O modelo consegue dividir imagem em camadas gerando de 3 a 6 arquivos PNG RGBA em tela cheia, alinhados por pixel e ordenados no eixo Z de trás para frente: a Camada 0 traz o fundo sólido restaurado por inpainting, enquanto as camadas superiores isolam personagens, efeitos e textos com transparência. Recomenda-se ativar `thinking_level: "high"` para recuperar áreas ocluídas com precisão.

### Como separar um personagem de anime em camadas para Live2D / VTuber com o Nano Banana 3?

Gere em resolução 2K com separação de peças RGBA no local original (base do rosto com extensão sólida de pescoço de ~50px, camada separada para olhos fechados e franja/cabelo traseiro divididos). Demos da comunidade extraem de 10 a 25+ partes (até 47 peças) prontas para rigging Live2D em WebGL. Você pode transformar essas partes em um avatar animado com o [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) ou o [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers).

### Como gerar um PNG transparente real sem fundo quadriculado falso?

Configure os parâmetros da API `response_format.background: "transparent"` e `mime_type: "image/png"`. Nunca escreva termos como `checkerboard`, `transparent grid` ou `white background` no prompt, pois isso faz o modelo desenhar uma grade falsa no fundo ou deixar bordas brancas.

### O Nano Banana 3 exporta SVG editável em camadas ou arquivos PSD / PPTX?

Sim para SVG editável: em uma única chamada com `task: "svg_layering"`, ele gera camadas SVG agrupadas com nós `<text>` editáveis e códigos de cor `#HEX` exatos. Para arquivos PSD em camadas ou apresentações PPTX editáveis, combine as camadas RGBA do NB3 com ferramentas open-source listadas acima, como `scumble-app/scumble` (PSD) e `BAIKEMARK/happy-figure-edit` (SVG/PPTX).

### Qual resolução e custo de API esperar ao dividir imagem em camadas no Nano Banana 3?

Ele suporta geração nativa em 1K e 2K, além de upscaling para até 4K/8K via `task: "upscale"` sem prompt de texto. O Google anunciou a mesma faixa de preço 1K do Nano Banana 2.1; benchmarks da comunidade apontam cerca de ~$0.0336 por imagem 1K e aproximadamente ~$1 no total para separar um personagem 2K em 17 camadas usando múltiplas requisições.

## Referências Oficiais do Google

- [Model Card do Gemini Nano Banana 3](https://aistudio.google.com/docs/models/gemini-nano-banana-3) — Model card oficial do AI Studio documentando recursos, limites e preços do gemini-nano-banana-3.
- [Guia de Geração de Imagens da Gemini API](https://aistudio.google.com/docs/image-generation) — Documentação oficial da Gemini API cobrindo saída RGBA transparente, separação em camadas, svg_layering, máscaras rígidas e upscale.
- [Guia do Desenvolvedor para o Nano Banana 3 (Google Cloud)](https://cloud.google.com/blog/topics/developers-practitioners/devs-guide-to-nano-banana-3) — Guia para desenvolvedores do Google Cloud detalhando parâmetros da Interactions API, thinking_level para camadas e fluxos multi-turno.
- [Guia Definitivo de Prompts para o Nano Banana](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana) — Boas práticas oficiais de prompt para tipografia, travamento de cor HEX, isolamento de objetos e como evitar artefatos no fundo.
- [Anúncio do Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) — Post oficial no blog do Google anunciando o Nano Banana 3 com suporte nativo para separar imagem em camadas, percepção visual densa e 8K.
- [Google Antigravity: Nano Banana 3](https://antigravity.google/blog/nano-banana-3/) — Anúncio do Antigravity cobrindo fluxos agênticos com geração visual e separação em camadas do Nano Banana 3.
- [Google Gemini Cookbook: Primeiros Passos com o Nano Banana](https://github.com/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb) — Notebook Jupyter oficial pronto para Colab para começar a gerar e editar imagens com o Nano Banana.
- [Docs de Geração de Imagens da Gemini API (ai.google.dev)](https://ai.google.dev/gemini-api/docs/image-generation) — Ponto de entrada canônico em ai.google.dev que redireciona para a documentação de geração de imagens no AI Studio.

## Créditos e Remoção

Todos os trabalhos exibidos pertencem aos seus respectivos criadores (`@author`) e mantenedores open-source, com atribuição direta e links para a fonte em cada item. Se você é um criador e deseja atualizar ou remover seu trabalho, abra uma issue.

## Licença

Disponibilizado sob a [MIT License](./LICENSE).
