<div align="center">

🌐 [English](./README.md) · [简体中文](./README.zh-CN.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Português (BR)](./README.pt-BR.md) · **Español** · [Français](./README.fr.md) · [Deutsch](./README.de.md)

# Awesome Nano Banana 3 Layers — Separar Imágenes en Capas con IA (Ejemplos)

<img src="./assets/_readme/mosaic.jpg" alt="Nano Banana 3 (gemini-nano-banana-3) native image layer decomposition, RGBA Live2D rigging, editable SVG, and 3D depth showcase" width="100%" />

Descubre cómo Google Nano Banana 3 (`gemini-nano-banana-3`) funciona como separador de capas con IA para separar imágenes en capas, extraer PNG transparente RGBA alineado al píxel y exportar SVG editable. Explora flujos de trabajo de la comunidad para rigging de personajes Live2D y parámetros de API.

[![GitHub stars](https://img.shields.io/github/stars/wittezc/awesome-nano-banana-3-layers?style=social)](https://github.com/wittezc/awesome-nano-banana-3-layers/stargazers) ![Unique Cases](https://img.shields.io/badge/Unique%20Cases-38-blue) ![Open--Source Tools](https://img.shields.io/badge/Open--Source%20Tools-12-green) ![Prompt Recipes](https://img.shields.io/badge/Prompt%20Recipes-4-purple) ![Official Guides](https://img.shields.io/badge/Official%20Guides-8-orange) ![Updated](https://img.shields.io/badge/Updated-2026--12--09-lightgrey)

**Probar Demos en Vivo:** [🎨 Scumble](https://scumble-app.github.io/scumble/) · [🧊 PlayBanana3](https://xikhar.github.io/playbanana3/) · [🎭 Live2D Playground](https://vitasid57.github.io/nanobanana3-live2d-playground/) · [🎮 HD-2D Pipeline](https://dominonotesexpert.github.io/hd2d-nano-banana-3-pipeline/)

**Acceso rápido:** [Destacados (6)](#ejemplos-destacados-en-capas-top-6) · [Personajes, Live2D y rigging VTuber (12)](#personajes-live2d-y-rigging-vtuber) · [Pósters, e-commerce y capas de diseño (3)](#pósters-e-commerce-y-capas-de-diseño) · [Escenas 2.5D, 3D y entornos de videojuegos (5)](#escenas-25d-3d-y-entornos-de-videojuegos) · [Técnicas de capas, demos y flujos de trabajo (18)](#técnicas-de-capas-demos-y-flujos-de-trabajo) · [Herramientas y demos](#herramientas-open-source-de-capas-y-demos-en-vivo) · [Recetas de prompts](#recetas-de-prompts-para-capas-listas-para-copiar) · [FAQ](#preguntas-frecuentes-faq) · [Documentación oficial](#referencias-oficiales-de-google)

</div>

> [!TIP]
> ¿Quieres convertir arte anime por capas directamente en un avatar VTuber o PNGTuber funcional? Prueba [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) (o [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers)).

## Ejemplos Destacados en Capas (Top 6)

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googledeepmind-845824.md"><img src="./assets/thumbs/googledeepmind-845824.jpg" alt="Nano Banana 3 layer decomposition: Demo de lanzamiento de GoogleDeepMind: aísla objetos, divide escenas en capas y export… (@GoogleDeepMind)" width="100%" /></a><br />
      <a href="./cases/googledeepmind-845824.md"><strong>Demo de lanzamiento de GoogleDeepMind: aísla objetos, divide escenas en capas y exporta fondos con canal alfa.</strong></a><br />
      <sub><strong>@GoogleDeepMind</strong> · 🎬 · ❤️ 33.8K · <a href="https://x.com/i/status/2130347348953845824">Publicación</a> · <a href="./cases/googledeepmind-845824.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googleai-088108.md"><img src="./assets/thumbs/googleai-088108.jpg" alt="Nano Banana 3 layer decomposition: Divide imágenes planas en capas de fondo, objetos y texto con inpainting, SVG y control de H… (@GoogleAI)" width="100%" /></a><br />
      <a href="./cases/googleai-088108.md"><strong>Divide imágenes planas en capas de fondo, objetos y texto con inpainting, SVG y control de HEX/tipografías.</strong></a><br />
      <sub><strong>@GoogleAI</strong> · 🎬 · ❤️ 1.6K · <a href="https://x.com/i/status/2130347339936088108">Publicación</a> · <a href="./cases/googleai-088108.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/rickye55-047455.md"><img src="./assets/thumbs/rickye55-047455.jpg" alt="Nano Banana 3 layer decomposition: Divide un personaje en 17 capas RGBA en 2 llamadas a la API (~$1, 3 min) para auto-rigging 2… (@rickye55)" width="100%" /></a><br />
      <a href="./cases/rickye55-047455.md"><strong>Divide un personaje en 17 capas RGBA en 2 llamadas a la API (~$1, 3 min) para auto-rigging 2.5D.</strong></a><br />
      <sub><strong>@rickye55</strong> · 🎬 · ❤️ 1.3K · 17 layers · <a href="https://x.com/i/status/2130463088210047455">Publicación</a> · <a href="./cases/rickye55-047455.md">Detalles (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/koraykv-934543.md"><img src="./assets/thumbs/koraykv-934543.jpg" alt="Nano Banana 3 layer decomposition: Separa una escena de parque en 5 capas de profundidad para aislar arcos, reiluminar y reorden… (@koraykv)" width="100%" /></a><br />
      <a href="./cases/koraykv-934543.md"><strong>Separa una escena de parque en 5 capas de profundidad para aislar arcos, reiluminar y reordenar la profundida…</strong></a><br />
      <sub><strong>@koraykv</strong> · 🎬 · ❤️ 701 · 5 layers · <a href="https://x.com/i/status/2130359160021934543">Publicación</a> · <a href="./cases/koraykv-934543.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/iamai-omni-592842.md"><img src="./assets/thumbs/iamai-omni-592842.jpg" alt="Nano Banana 3 layer decomposition: La herramienta open-source KomaRig divide una ilustración plana en 10 partes RGBA para rig… (@iamai_omni)" width="100%" /></a><br />
      <a href="./cases/iamai-omni-592842.md"><strong>La herramienta open-source KomaRig divide una ilustración plana en 10 partes RGBA para rigging 2D en Live2D.</strong></a><br />
      <sub><strong>@iamai_omni</strong> · 🖼️ · ❤️ 417 · <a href="https://x.com/i/status/2130515288827592842">Publicación</a> · <a href="./cases/iamai-omni-592842.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/javilopen-440205.md"><img src="./assets/thumbs/javilopen-440205.jpg" alt="Nano Banana 3 layer decomposition: Descompone el empaque de un producto en capas transparentes para seleccionar y rotar gráfic… (@javilopen)" width="100%" /></a><br />
      <a href="./cases/javilopen-440205.md"><strong>Descompone el empaque de un producto en capas transparentes para seleccionar y rotar gráficos impresos.</strong></a><br />
      <sub><strong>@javilopen</strong> · 🎬 · ❤️ 367 · <a href="https://x.com/i/status/2130409338678440205">Publicación</a> · <a href="./cases/javilopen-440205.md">Detalles (EN)</a></sub>
    </td>
  </tr>
</table>

## Personajes, Live2D y rigging VTuber

> [!TIP]
> Convierte las partes extraídas del personaje en un avatar en vivo: prueba [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) o [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers).

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/rickye55-047455.md"><img src="./assets/thumbs/rickye55-047455.jpg" alt="Nano Banana 3 layer decomposition: Divide un personaje en 17 capas RGBA en 2 llamadas a la API (~$1, 3 min) para auto-rigging 2… (@rickye55)" width="100%" /></a><br />
      <a href="./cases/rickye55-047455.md"><strong>Divide un personaje en 17 capas RGBA en 2 llamadas a la API (~$1, 3 min) para auto-rigging 2.5D.</strong></a><br />
      <sub><strong>@rickye55</strong> · 🎬 · ❤️ 1.3K · 17 layers · <a href="https://x.com/i/status/2130463088210047455">Publicación</a> · <a href="./cases/rickye55-047455.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/iamai-omni-592842.md"><img src="./assets/thumbs/iamai-omni-592842.jpg" alt="Nano Banana 3 layer decomposition: La herramienta open-source KomaRig divide una ilustración plana en 10 partes RGBA para rig… (@iamai_omni)" width="100%" /></a><br />
      <a href="./cases/iamai-omni-592842.md"><strong>La herramienta open-source KomaRig divide una ilustración plana en 10 partes RGBA para rigging 2D en Live2D.</strong></a><br />
      <sub><strong>@iamai_omni</strong> · 🖼️ · ❤️ 417 · <a href="https://x.com/i/status/2130515288827592842">Publicación</a> · <a href="./cases/iamai-omni-592842.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/sonic0828-856208.md"><img src="./assets/thumbs/sonic0828-856208.jpg" alt="Nano Banana 3 layer decomposition: Divide una ilustración anime en partes independientes y construye un rig Live2D a 165 FPS e… (@sonic0828)" width="100%" /></a><br />
      <a href="./cases/sonic0828-856208.md"><strong>Divide una ilustración anime en partes independientes y construye un rig Live2D a 165 FPS en Antigravity.</strong></a><br />
      <sub><strong>@sonic0828</strong> · 🎬 · ❤️ 320 · <a href="https://x.com/i/status/2130490442617856208">Publicación</a> · <a href="./cases/sonic0828-856208.md">Detalles (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/misakagogogo-179347.md"><img src="./assets/thumbs/misakagogogo-179347.jpg" alt="Nano Banana 3 layer decomposition: Descompone una hoja de personaje en un rig de 47 partes para un estudio Live2D WebGL2 si… (@misakagogogo)" width="100%" /></a><br />
      <a href="./cases/misakagogogo-179347.md"><strong>Descompone una hoja de personaje en un rig de 47 partes para un estudio Live2D WebGL2 sin SDK y con seguimien…</strong></a><br />
      <sub><strong>@misakagogogo</strong> · 🎬 · ❤️ 272 · 47-part rig · <a href="https://x.com/i/status/2130546112713179347">Publicación</a> · <a href="./cases/misakagogogo-179347.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/momotomo1-584113.md"><img src="./assets/thumbs/momotomo1-584113.jpg" alt="Nano Banana 3 layer decomposition: Genera 14 partes sobre magenta #FF00FF vía API, recortadas por croma en un PSD Live2D de 18… (@momotomo1)" width="100%" /></a><br />
      <a href="./cases/momotomo1-584113.md"><strong>Genera 14 partes sobre magenta #FF00FF vía API, recortadas por croma en un PSD Live2D de 18 capas animado en…</strong></a><br />
      <sub><strong>@momotomo1</strong> · 🎬 · ❤️ 260 · 18 layers · <a href="https://x.com/i/status/2130579862339584113">Publicación</a> · <a href="./cases/momotomo1-584113.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/tetumemo-809204.md"><img src="./assets/thumbs/tetumemo-809204.jpg" alt="Nano Banana 3 layer decomposition: Convierte una ilustración anime de chica gato en un avatar estilo Live2D usando solo Gemini… (@tetumemo)" width="100%" /></a><br />
      <a href="./cases/tetumemo-809204.md"><strong>Convierte una ilustración anime de chica gato en un avatar estilo Live2D usando solo Gemini Task (sin API).</strong></a><br />
      <sub><strong>@tetumemo</strong> · 🎬 · ❤️ 65 · <a href="https://x.com/i/status/2130472724711809204">Publicación</a> · <a href="./cases/tetumemo-809204.md">Detalles (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/kumi0708-505825.md"><img src="./assets/thumbs/kumi0708-505825.jpg" alt="Nano Banana 3 layer decomposition: Visor WebGL Live2D open-source que usa división de capas NB3, posicionamiento FFT y físicas… (@kumi0708)" width="100%" /></a><br />
      <a href="./cases/kumi0708-505825.md"><strong>Visor WebGL Live2D open-source que usa división de capas NB3, posicionamiento FFT y físicas de resorte (sin S…</strong></a><br />
      <sub><strong>@kumi0708</strong> · 🎬 · ❤️ 62 · <a href="https://x.com/i/status/2130554834600505825">Publicación</a> · <a href="./cases/kumi0708-505825.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/geekcatx-843025.md"><img src="./assets/thumbs/geekcatx-843025.jpg" alt="Nano Banana 3 layer decomposition: Divide una ilustración en 16 partes para un visor WebGL Live2D a 120 FPS con máscaras stenci… (@GeekCatX)" width="100%" /></a><br />
      <a href="./cases/geekcatx-843025.md"><strong>Divide una ilustración en 16 partes para un visor WebGL Live2D a 120 FPS con máscaras stencil para los ojos.</strong></a><br />
      <sub><strong>@GeekCatX</strong> · 🎬 · 16 layers · <a href="https://x.com/i/status/2130587677577843025">Publicación</a> · <a href="./cases/geekcatx-843025.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/evanpunk2077-846843.md"><img src="./assets/thumbs/evanpunk2077-846843.jpg" alt="Nano Banana 3 layer decomposition: Pipeline Live2D sin intervención manual que divide y rellena automáticamente una mascota… (@evanpunk2077)" width="100%" /></a><br />
      <a href="./cases/evanpunk2077-846843.md"><strong>Pipeline Live2D sin intervención manual que divide y rellena automáticamente una mascota ballena en un rig we…</strong></a><br />
      <sub><strong>@evanpunk2077</strong> · 🎬 · <a href="https://x.com/i/status/2130585240984846843">Publicación</a> · <a href="./cases/evanpunk2077-846843.md">Detalles (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/jaciezyt-415445.md"><img src="./assets/thumbs/jaciezyt-415445.jpg" alt="Nano Banana 3 layer decomposition: Genera un único SVG multicapa con 6 capas RGBA de 1024px ordenadas en Z para rigging de giro… (@Jaciezyt)" width="100%" /></a><br />
      <a href="./cases/jaciezyt-415445.md"><strong>Genera un único SVG multicapa con 6 capas RGBA de 1024px ordenadas en Z para rigging de giro de cabeza 2.5D.</strong></a><br />
      <sub><strong>@Jaciezyt</strong> · 🖼️ · <a href="https://x.com/i/status/2130598891368415445">Publicación</a> · <a href="./cases/jaciezyt-415445.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/qlovedudu-988608.md"><img src="./assets/thumbs/qlovedudu-988608.jpg" alt="Nano Banana 3 layer decomposition: App WebGL open-source sin dependencias de doble modo: físicas Live2D más vista de cortes 3D… (@QloveDudu)" width="100%" /></a><br />
      <a href="./cases/qlovedudu-988608.md"><strong>App WebGL open-source sin dependencias de doble modo: físicas Live2D más vista de cortes 3D tipo rayos X de 9…</strong></a><br />
      <sub><strong>@QloveDudu</strong> · 🎬 · 9 layers · <a href="https://x.com/i/status/2130541356023988608">Publicación</a> · <a href="./cases/qlovedudu-988608.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/densitylucky-828657.md"><img src="./assets/thumbs/densitylucky-828657.jpg" alt="Nano Banana 3 layer decomposition: Genera hojas de sprites RGBA de 4 cuadros (1024x256) más atlas JSON a partir de fotos (~… (@Densitylucky)" width="100%" /></a><br />
      <a href="./cases/densitylucky-828657.md"><strong>Genera hojas de sprites RGBA de 4 cuadros (1024x256) más atlas JSON a partir de fotos (~$0.0336 por imagen 1K…</strong></a><br />
      <sub><strong>@Densitylucky</strong> · 🎬 · <a href="https://x.com/i/status/2130557809435828657">Publicación</a> · <a href="./cases/densitylucky-828657.md">Detalles (EN)</a></sub>
    </td>
  </tr>
</table>

## Pósters, e-commerce y capas de diseño

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/javilopen-440205.md"><img src="./assets/thumbs/javilopen-440205.jpg" alt="Nano Banana 3 layer decomposition: Descompone el empaque de un producto en capas transparentes para seleccionar y rotar gráfic… (@javilopen)" width="100%" /></a><br />
      <a href="./cases/javilopen-440205.md"><strong>Descompone el empaque de un producto en capas transparentes para seleccionar y rotar gráficos impresos.</strong></a><br />
      <sub><strong>@javilopen</strong> · 🎬 · ❤️ 367 · <a href="https://x.com/i/status/2130409338678440205">Publicación</a> · <a href="./cases/javilopen-440205.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/themattberman-187577.md"><img src="./assets/thumbs/themattberman-187577.jpg" alt="Nano Banana 3 layer decomposition: Divide un póster publicitario en un árbol de capas arrastrables en Figma con personajes… (@TheMattBerman)" width="100%" /></a><br />
      <a href="./cases/themattberman-187577.md"><strong>Divide un póster publicitario en un árbol de capas arrastrables en Figma con personajes, utilería y fondo rec…</strong></a><br />
      <sub><strong>@TheMattBerman</strong> · 🎬 · ❤️ 133 · <a href="https://x.com/i/status/2130445397961187577">Publicación</a> · <a href="./cases/themattberman-187577.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/egao-dene-932356.md"><img src="./assets/thumbs/egao-dene-932356.jpg" alt="Nano Banana 3 layer decomposition: Prueba de anuncio en 4 turnos: bloquea colores #EA580C y alineación en lienzo Figma 1817x22… (@egao_dene)" width="100%" /></a><br />
      <a href="./cases/egao-dene-932356.md"><strong>Prueba de anuncio en 4 turnos: bloquea colores #EA580C y alineación en lienzo Figma 1817x2272, pero baja los…</strong></a><br />
      <sub><strong>@egao_dene</strong> · 🎬 · <a href="https://x.com/i/status/2130518469166932356">Publicación</a> · <a href="./cases/egao-dene-932356.md">Detalles (EN)</a></sub>
    </td>
  </tr>
</table>

## Escenas 2.5D, 3D y entornos de videojuegos

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/koraykv-934543.md"><img src="./assets/thumbs/koraykv-934543.jpg" alt="Nano Banana 3 layer decomposition: Separa una escena de parque en 5 capas de profundidad para aislar arcos, reiluminar y reorden… (@koraykv)" width="100%" /></a><br />
      <a href="./cases/koraykv-934543.md"><strong>Separa una escena de parque en 5 capas de profundidad para aislar arcos, reiluminar y reordenar la profundida…</strong></a><br />
      <sub><strong>@koraykv</strong> · 🎬 · ❤️ 701 · 5 layers · <a href="https://x.com/i/status/2130359160021934543">Publicación</a> · <a href="./cases/koraykv-934543.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nateherk-121108.md"><img src="./assets/thumbs/nateherk-121108.jpg" alt="Nano Banana 3 layer decomposition: Divide la foto de un producto en capas, apiladas por Claude en un diseño web con parallax de… (@nateherk)" width="100%" /></a><br />
      <a href="./cases/nateherk-121108.md"><strong>Divide la foto de un producto en capas, apiladas por Claude en un diseño web con parallax de desplazamiento m…</strong></a><br />
      <sub><strong>@nateherk</strong> · 🎬 · ❤️ 218 · <a href="https://x.com/i/status/2130460840231121108">Publicación</a> · <a href="./cases/nateherk-121108.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/sunset-evm-609756.md"><img src="./assets/thumbs/sunset-evm-609756.jpg" alt="Nano Banana 3 layer decomposition: Genera capas alineadas al píxel, mapas de profundidad y normales para reiluminación por ra… (@sunset_evm)" width="100%" /></a><br />
      <a href="./cases/sunset-evm-609756.md"><strong>Genera capas alineadas al píxel, mapas de profundidad y normales para reiluminación por ray-marching a 60 FPS…</strong></a><br />
      <sub><strong>@sunset_evm</strong> · 🎬 · ❤️ 129 · <a href="https://x.com/i/status/2130439988055609756">Publicación</a> · <a href="./cases/sunset-evm-609756.md">Detalles (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/davidpham-vh-558372.md"><img src="./assets/thumbs/davidpham-vh-558372.jpg" alt="Nano Banana 3 layer decomposition: Construye una escena parallax multicapa donde cada plano se exporta como imagen transpar… (@davidpham_vh)" width="100%" /></a><br />
      <a href="./cases/davidpham-vh-558372.md"><strong>Construye una escena parallax multicapa donde cada plano se exporta como imagen transparente mediante NB3.</strong></a><br />
      <sub><strong>@davidpham_vh</strong> · 🎬 · <a href="https://x.com/i/status/2130427067355558372">Publicación</a> · <a href="./cases/davidpham-vh-558372.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/alpha-cat-726773.md"><img src="./assets/thumbs/alpha-cat-726773.jpg" alt="Nano Banana 3 layer decomposition: Crea un video 3D por capas con acercamiento y desenfoque bokeh gradual en primer plano usan… (@Alpha_Cat)" width="100%" /></a><br />
      <a href="./cases/alpha-cat-726773.md"><strong>Crea un video 3D por capas con acercamiento y desenfoque bokeh gradual en primer plano usando capas de profun…</strong></a><br />
      <sub><strong>@Alpha_Cat</strong> · 🎬 · <a href="https://x.com/i/status/2130377869402726773">Publicación</a> · <a href="./cases/alpha-cat-726773.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%"></td>
  </tr>
</table>

## Técnicas de capas, demos y flujos de trabajo

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googledeepmind-845824.md"><img src="./assets/thumbs/googledeepmind-845824.jpg" alt="Nano Banana 3 layer decomposition: Demo de lanzamiento de GoogleDeepMind: aísla objetos, divide escenas en capas y export… (@GoogleDeepMind)" width="100%" /></a><br />
      <a href="./cases/googledeepmind-845824.md"><strong>Demo de lanzamiento de GoogleDeepMind: aísla objetos, divide escenas en capas y exporta fondos con canal alfa.</strong></a><br />
      <sub><strong>@GoogleDeepMind</strong> · 🎬 · ❤️ 33.8K · <a href="https://x.com/i/status/2130347348953845824">Publicación</a> · <a href="./cases/googledeepmind-845824.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googleai-088108.md"><img src="./assets/thumbs/googleai-088108.jpg" alt="Nano Banana 3 layer decomposition: Divide imágenes planas en capas de fondo, objetos y texto con inpainting, SVG y control de H… (@GoogleAI)" width="100%" /></a><br />
      <a href="./cases/googleai-088108.md"><strong>Divide imágenes planas en capas de fondo, objetos y texto con inpainting, SVG y control de HEX/tipografías.</strong></a><br />
      <sub><strong>@GoogleAI</strong> · 🎬 · ❤️ 1.6K · <a href="https://x.com/i/status/2130347339936088108">Publicación</a> · <a href="./cases/googleai-088108.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googledevs-170655.md"><img src="./assets/thumbs/googledevs-170655.jpg" alt="Nano Banana 3 layer decomposition: Cubre separación en capas, máscaras duras, SVG en vivo y un flujo de trabajo de boceto a l… (@googledevs)" width="100%" /></a><br />
      <a href="./cases/googledevs-170655.md"><strong>Cubre separación en capas, máscaras duras, SVG en vivo y un flujo de trabajo de boceto a lámpara 3D en Blende…</strong></a><br />
      <sub><strong>@googledevs</strong> · 🎬 · ❤️ 569 · <a href="https://x.com/i/status/2130347734054170655">Publicación</a> · <a href="./cases/googledevs-170655.md">Detalles (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/higgsfield-858828.md"><img src="./assets/thumbs/higgsfield-858828.jpg" alt="Nano Banana 3 layer decomposition: Demo de integración con Higgsfield: separación en capas, máscaras, transparencia y edición… (@higgsfield)" width="100%" /></a><br />
      <a href="./cases/higgsfield-858828.md"><strong>Demo de integración con Higgsfield: separación en capas, máscaras, transparencia y edición de HEX/tipografías.</strong></a><br />
      <sub><strong>@higgsfield</strong> · 🎬 · ❤️ 560 · <a href="https://x.com/i/status/2130476090015858828">Publicación</a> · <a href="./cases/higgsfield-858828.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/photonstorm-390559.md"><img src="./assets/thumbs/photonstorm-390559.jpg" alt="Nano Banana 3 layer decomposition: 475 pruebas de arte para videojuegos cubriendo aislamiento de 20 capas con inpainting, PN… (@photonstorm)" width="100%" /></a><br />
      <a href="./cases/photonstorm-390559.md"><strong>475 pruebas de arte para videojuegos cubriendo aislamiento de 20 capas con inpainting, PNG con alfa, SVG por…</strong></a><br />
      <sub><strong>@photonstorm</strong> · 🎬 · ❤️ 303 · 20 layers · <a href="https://x.com/i/status/2130348942789390559">Publicación</a> · <a href="./cases/photonstorm-390559.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/lloydhightower-540252.md"><img src="./assets/thumbs/lloydhightower-540252.jpg" alt="Nano Banana 3 layer decomposition: Convierte una foto plana de fútbol en capas transparentes alineadas al píxel con relle… (@lloydhightower)" width="100%" /></a><br />
      <a href="./cases/lloydhightower-540252.md"><strong>Convierte una foto plana de fútbol en capas transparentes alineadas al píxel con relleno limpio del fondo.</strong></a><br />
      <sub><strong>@lloydhightower</strong> · 🎬 · ❤️ 254 · <a href="https://x.com/i/status/2130355747955540252">Publicación</a> · <a href="./cases/lloydhightower-540252.md">Detalles (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googlecloudtech-866778.md"><img src="./assets/thumbs/googlecloudtech-866778.jpg" alt="Nano Banana 3 layer decomposition: Guía de la API de Google Cloud sobre separación SVG en 3 capas, PNG transparentes y e… (@GoogleCloudTech)" width="100%" /></a><br />
      <a href="./cases/googlecloudtech-866778.md"><strong>Guía de la API de Google Cloud sobre separación SVG en 3 capas, PNG transparentes y edición basada en máscara…</strong></a><br />
      <sub><strong>@GoogleCloudTech</strong> · 🖼️ · ❤️ 240 · <a href="https://x.com/i/status/2130346683296866778">Publicación</a> · <a href="./cases/googlecloudtech-866778.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nikhilbhima-375457.md"><img src="./assets/thumbs/nikhilbhima-375457.jpg" alt="Nano Banana 3 layer decomposition: Divide una escena callejera de Tokio en capas de objetos aislados con fondos transparente… (@nikhilbhima)" width="100%" /></a><br />
      <a href="./cases/nikhilbhima-375457.md"><strong>Divide una escena callejera de Tokio en capas de objetos aislados con fondos transparentes.</strong></a><br />
      <sub><strong>@nikhilbhima</strong> · 🎬 · ❤️ 190 · <a href="https://x.com/i/status/2130391816323375457">Publicación</a> · <a href="./cases/nikhilbhima-375457.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/kristofcreative-081189.md"><img src="./assets/thumbs/kristofcreative-081189.jpg" alt="Nano Banana 3 layer decomposition: Genera una imagen y ejecuta &quot;convert to layers&quot; dentro del editor par… (@kristofcreative)" width="100%" /></a><br />
      <a href="./cases/kristofcreative-081189.md"><strong>Genera una imagen y ejecuta &quot;convert to layers&quot; dentro del editor para lograr separación multicapa.</strong></a><br />
      <sub><strong>@kristofcreative</strong> · 🎬 · ❤️ 182 · <a href="https://x.com/i/status/2130387448912081189">Publicación</a> · <a href="./cases/kristofcreative-081189.md">Detalles (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/chanduthota-686676.md"><img src="./assets/thumbs/chanduthota-686676.jpg" alt="Nano Banana 3 layer decomposition: Integra la división en capas de NB3 y la edición de elementos individuales en Google Pics… (@ChanduThota)" width="100%" /></a><br />
      <a href="./cases/chanduthota-686676.md"><strong>Integra la división en capas de NB3 y la edición de elementos individuales en Google Pics, Docs, Slides y Dri…</strong></a><br />
      <sub><strong>@ChanduThota</strong> · 🎬 · ❤️ 138 · <a href="https://x.com/i/status/2130352171971686676">Publicación</a> · <a href="./cases/chanduthota-686676.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/crlaze-979384.md"><img src="./assets/thumbs/crlaze-979384.jpg" alt="Nano Banana 3 layer decomposition: Demostración de 12 funciones: 3-6 capas PNG alineadas, mapas de profundidad, máscaras duras, r… (@crlaze)" width="100%" /></a><br />
      <a href="./cases/crlaze-979384.md"><strong>Demostración de 12 funciones: 3-6 capas PNG alineadas, mapas de profundidad, máscaras duras, recortes y SVG p…</strong></a><br />
      <sub><strong>@crlaze</strong> · 🎬 · ❤️ 102 · 3–6 aligned PNG layers · <a href="https://x.com/i/status/2130365831267979384">Publicación</a> · <a href="./cases/crlaze-979384.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/direkturcrypto-638301.md"><img src="./assets/thumbs/direkturcrypto-638301.jpg" alt="Nano Banana 3 layer decomposition: Prueba en nivel gratuito: recolorea una bicicleta, conserva fuentes del póster y expor… (@direkturcrypto)" width="100%" /></a><br />
      <a href="./cases/direkturcrypto-638301.md"><strong>Prueba en nivel gratuito: recolorea una bicicleta, conserva fuentes del póster y exporta capas PNG transparen…</strong></a><br />
      <sub><strong>@direkturcrypto</strong> · 🎬 · ❤️ 90 · <a href="https://x.com/i/status/2130371686025638301">Publicación</a> · <a href="./cases/direkturcrypto-638301.md">Detalles (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/jackwoth98-064309.md"><img src="./assets/thumbs/jackwoth98-064309.jpg" alt="Nano Banana 3 layer decomposition: Demo de lanzamiento destacando transparencia nativa, división de capas, recortes, máscaras… (@JackWoth98)" width="100%" /></a><br />
      <a href="./cases/jackwoth98-064309.md"><strong>Demo de lanzamiento destacando transparencia nativa, división de capas, recortes, máscaras duras y SVG por ca…</strong></a><br />
      <sub><strong>@JackWoth98</strong> · 🎬 · ❤️ 80 · <a href="https://x.com/i/status/2130349651828064309">Publicación</a> · <a href="./cases/jackwoth98-064309.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/jangxiin-521376.md"><img src="./assets/thumbs/jangxiin-521376.jpg" alt="Nano Banana 3 layer decomposition: Usa anotaciones manuscritas sobre el cielo de una noria para disparar ediciones dirigidas po… (@JangXiin)" width="100%" /></a><br />
      <a href="./cases/jangxiin-521376.md"><strong>Usa anotaciones manuscritas sobre el cielo de una noria para disparar ediciones dirigidas por capas.</strong></a><br />
      <sub><strong>@JangXiin</strong> · 🖼️ · <a href="https://x.com/i/status/2130550865463521376">Publicación</a> · <a href="./cases/jangxiin-521376.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/direkturcrypto-187637.md"><img src="./assets/thumbs/direkturcrypto-187637.jpg" alt="Nano Banana 3 layer decomposition: Recorrido de 2 minutos en el nivel gratuito de Google: recolorea objetos, cambia texto… (@direkturcrypto)" width="100%" /></a><br />
      <a href="./cases/direkturcrypto-187637.md"><strong>Recorrido de 2 minutos en el nivel gratuito de Google: recolorea objetos, cambia texto y exporta capas transp…</strong></a><br />
      <sub><strong>@direkturcrypto</strong> · 🎬 · <a href="https://x.com/i/status/2130443304777187637">Publicación</a> · <a href="./cases/direkturcrypto-187637.md">Detalles (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/yangleiocx3-987061.md"><img src="./assets/thumbs/yangleiocx3-987061.jpg" alt="Nano Banana 3 layer decomposition: Compara 4 modelos dividiendo La gran ola en 7 capas; solo NB3 genera 7 PNG reales de 2K c… (@yangleiocx3)" width="100%" /></a><br />
      <a href="./cases/yangleiocx3-987061.md"><strong>Compara 4 modelos dividiendo La gran ola en 7 capas; solo NB3 genera 7 PNG reales de 2K con canal alfa.</strong></a><br />
      <sub><strong>@yangleiocx3</strong> · 🎬 · 7 layers · <a href="https://x.com/i/status/2130518218468987061">Publicación</a> · <a href="./cases/yangleiocx3-987061.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/survivors492814-725915.md"><img src="./assets/thumbs/survivors492814-725915.jpg" alt="Nano Banana 3 layer decomposition: Demo de NB3 + Neon mostrando división de capas en un clic, inpainting de fondo, reesc… (@Survivors492814)" width="100%" /></a><br />
      <a href="./cases/survivors492814-725915.md"><strong>Demo de NB3 + Neon mostrando división de capas en un clic, inpainting de fondo, reescalado 8K y SVG por capas.</strong></a><br />
      <sub><strong>@Survivors492814</strong> · 🎬 · <a href="https://x.com/i/status/2130463308486725915">Publicación</a> · <a href="./cases/survivors492814-725915.md">Detalles (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/dextune-609663.md"><img src="./assets/thumbs/dextune-609663.jpg" alt="Nano Banana 3 layer decomposition: Repositorio inicial open-source (TS, Python, REST) para separación en capas, SVG por capas, m… (@dextune)" width="100%" /></a><br />
      <a href="./cases/dextune-609663.md"><strong>Repositorio inicial open-source (TS, Python, REST) para separación en capas, SVG por capas, máscaras y 8K.</strong></a><br />
      <sub><strong>@dextune</strong> · 🖼️ · <a href="https://x.com/i/status/2130520313104609663">Publicación</a> · <a href="./cases/dextune-609663.md">Detalles (EN)</a></sub>
    </td>
  </tr>
</table>

## Herramientas open-source de capas y demos en vivo

| Proyecto | Categoría | Estrellas | Demo en vivo | Qué hace |
| --- | --- | ---: | --- | --- |
| [scumble-app/scumble](https://github.com/scumble-app/scumble) | `editor_studio` | 195 | [Demo](https://scumble-app.github.io/scumble/) | Editor de escritorio open-source con inpainting por IA que convierte cada edición en una capa con color igualado y exportación a PSD. |
| [xikhar/playbanana3](https://github.com/xikhar/playbanana3) | `3d_scene` | 113 | [Demo](https://xikhar.github.io/playbanana3/) | Reconstructor de escenas 3D en el navegador que usa mapas de profundidad, normales, segmentación y fondo de Nano Banana 3. |
| [VITASID57/nanobanana3-live2d-playground](https://github.com/VITASID57/nanobanana3-live2d-playground) | `live2d_character` | 5 | [Demo](https://vitasid57.github.io/nanobanana3-live2d-playground/) | Entorno de pruebas WebGL Live2D sin dependencias y anatomía de cristal 3D de 9 capas impulsado por capas RGBA de NB3. |
| [BAIKEMARK/happy-figure-edit](https://github.com/BAIKEMARK/happy-figure-edit) | `svg_pptx_design` | 4 | — | Desacopla diagramas científicos con IA por capas en presentaciones SVG/PPTX editables con control de calidad pixel-diff vía resvg. |
| [MaximeRivest/spritecraftai](https://github.com/MaximeRivest/spritecraftai) | `game_sprite` | 3 | [Demo](https://ai.studio/apps/drive/12nR48PbPJvf1xlx0ienBo15UqCxRoxv5) | App de AI Studio para generar en un solo paso GIFs animados de sprites para videojuegos con Nano Banana 3. |
| [CodingCatDev/nano-banana-3-layers-starter](https://github.com/CodingCatDev/nano-banana-3-layers-starter) | `sdk_starter` | 2 | — | Plantilla ejecutable en TypeScript, Python y REST que cubre capas RGBA de NB3, SVG, máscaras y 8K. |
| [fanhhh1103/nano-banana-3-live2d-rig](https://github.com/fanhhh1103/nano-banana-3-live2d-rig) | `live2d_character` | 1 | — | Extractor de personajes RGBA en 25 partes y visor de rig Live2D WebGL2 con malla deformable sin dependencias. |
| [harslan/alight](https://github.com/harslan/alight) | `3d_scene` | 1 | — | Aplicación con FastAPI y Three.js que convierte imágenes 2D planas en escenas 2.5D reiluminables mediante mapas de NB3. |
| [machina-exm/banana-studio](https://github.com/machina-exm/banana-studio) | `editor_studio` | 1 | — | Mesa de trabajo local NB3 sin compilación con lienzo espacial, flujos por nodos, estudio de capas y juego de sprites. |
| [10291124jcjc-dotcom/interactive-ecard-studio-skill](https://github.com/10291124jcjc-dotcom/interactive-ecard-studio-skill) | `svg_pptx_design` | 0 | — | Skill de Antigravity que genera tarjetas electrónicas interactivas sin backend a partir de ilustraciones transparentes de NB3. |
| [KaishuShito/tactile-tech-slides](https://github.com/KaishuShito/tactile-tech-slides) | `svg_pptx_design` | 0 | — | Skill de agente que construye diapositivas técnicas HTML 16:9 táctiles con recortes PNG transparentes de NB3. |
| [dominonotesexpert/hd2d-nano-banana-3-pipeline](https://github.com/dominonotesexpert/hd2d-nano-banana-3-pipeline) | `3d_scene` | 0 | [Demo](https://dominonotesexpert.github.io/hd2d-nano-banana-3-pipeline/) | Pipeline que convierte conceptos 2D individuales en escenas HD-2D de 5 planos para Godot 4 y WebGL2. |

## Recetas de prompts para capas listas para copiar

Despliega cualquier plantilla a continuación para copiar el prompt listo para usar:

<details>
<summary><strong>1. Descomposición de póster y e-commerce en 4 capas (Orden Z + Inpainting de fondo)</strong></summary>

```text
Decompose this image into 4 separate full-canvas registered layers in strict back-to-front Z-order, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer):
(Layer 0 - Background) the clean, fully inpainted background environment with all foreground products, subjects, shadows cast by them, and typography completely removed;
(Layer 1 - Midground Prop) the secondary props or studio pedestal isolated at their exact original position and size on a transparent background;
(Layer 2 - Hero Subject) the primary product/subject isolated at its exact original position and size on a transparent background with crisp, non-fringed edges;
(Layer 3 - Foreground Typography) all headline text, badges, and callout lettering isolated at their exact original position and size on a transparent background.
```

</details>

<details>
<summary><strong>2. División de personajes anime y VTuber en partes RGBA (Listo para Live2D)</strong></summary>

```text
From the exact same 2K character portrait, perform in-place RGBA layer splitting while keeping every anatomical landmark pixel-locked to the original coordinates:
1. Extract the bare clean face base (eggshell head + solid neck) with front bangs, side locks, eyebrows, eyes, and mouth completely removed and skin cleanly inpainted. Extend the solid opaque neck cylinder upward by ~50px behind the jawline—DO NOT fade or feather the top neck edge to semi-transparent.
2. Extract the closed-eye state layer at the exact same eye coordinates: hand-painted closed upper eyelids with slightly upturned cat-eye lashes on a transparent background (for cross-fading over open eyes).
3. Extract the front bangs and twin-tails/back hair as separate full-canvas transparent RGBA layers, cleanly inpainting the occluded shoulders and forehead behind them.
4. Keep all edges sharp and despill-clean; do not add drop shadows, glow halos, or checkerboard patterns.
```

</details>

<details>
<summary><strong>3. SVG editable por capas con texto vivo y bloqueo HEX</strong></summary>

```text
Create a minimalist vector graphic poster with clean grouped SVG layers and live editable <text> elements (do not convert text to outlined paths):
- Background layer: solid #0F172A deep navy canvas with subtle geometric grid lines in #1E293B.
- Illustration layer: bold geometric centerpiece using strictly the exact HEX palette #7C3AED (primary accent), #F59E0B (highlight), and #F8FAFC (linework).
- Typography layer: render the exact quoted headline "PARIS JAZZ 2026" in clean geometric sans-serif font (e.g., Inter or Futura Bold) in #F8FAFC, and subtitle "LIVE AT LE DUC" in #94A3B8.
Ensure clean vector grouping by semantic layer with zero raster textures, zero photographic gradients, and high contrast.
```

</details>

<details>
<summary><strong>4. Recorte PNG transparente limpio y sprite de juego 2D</strong></summary>

```text
A crisp 2D pixel-art side-scrolling hero character in an idle stance, facing right, wearing a cyan-trimmed dark tactical coat with a glowing amber visor. Clean silhouette, sharp pixel-aligned outer edges, consistent studio lighting from upper-left, isolated subject only.
```

</details>

Parámetros completos de la API y errores comunes: [data/layering-recipes.es.md](./data/layering-recipes.es.md)

## Preguntas frecuentes (FAQ)

### ¿Cómo funciona dividir imágenes en capas con IA en Nano Banana 3 (`gemini-nano-banana-3`)?

Actúa como separador de capas con IA dividiendo una imagen plana en 3 a 6 capas PNG RGBA de lienzo completo, alineadas al píxel y ordenadas en eje Z de atrás hacia adelante: la Capa 0 contiene el fondo sólido restaurado por inpainting y las capas superiores aíslan sujetos y texto con transparencia. Se recomienda activar `thinking_level: "high"` para una mejor reconstrucción de oclusiones.

### ¿Cómo puedo separar un personaje de anime en capas para Live2D / VTuber con Nano Banana 3?

Usa resolución 2K con división de piezas RGBA en su posición original (base del rostro con una extensión sólida de cuello de ~50px, capa separada de ojos cerrados y flequillo/cabello trasero divididos). Las demos de la comunidad logran entre 10 y 25+ piezas (hasta 47 partes) listas para rigging WebGL Live2D. Puedes animar esas piezas fácilmente con [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) y [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers).

### ¿Cómo genero un PNG transparente real sin un falso fondo de cuadrícula (checkerboard)?

Configura los parámetros de la API `response_format.background: "transparent"` y `mime_type: "image/png"`. Nunca incluyas términos como `checkerboard`, `transparent grid` o `white background` en el prompt, ya que provocan que el modelo dibuje cuadrículas falsas o deje halos blancos en los bordes.

### ¿Puede Nano Banana 3 exportar capas SVG editables o archivos PSD / PPTX?

Sí en el caso de SVG editables, mediante una llamada de un solo turno con `task: "svg_layering"` (genera capas SVG agrupadas con nodos `<text>` editables y colores `#HEX` exactos). Para archivos PSD o presentaciones PPTX editables, combina las capas RGBA de NB3 con herramientas open-source listadas arriba como `scumble-app/scumble` (PSD) y `BAIKEMARK/happy-figure-edit` (SVG/PPTX).

### ¿Qué resolución y costo de API debo esperar al separar imágenes en capas con IA en Nano Banana 3?

Ofrece generación nativa en 1K y 2K con escalado hasta 4K/8K mediante `task: "upscale"` sin prompt de texto. Google anunció el mismo nivel de precios en 1K que Nano Banana 2.1; las pruebas de API de la comunidad reportan ~$0.0336 por imagen 1K y alrededor de ~$1 en total para dividir un personaje 2K en 17 capas mediante múltiples peticiones.

## Referencias oficiales de Google

- [Ficha del modelo Gemini Nano Banana 3](https://aistudio.google.com/docs/models/gemini-nano-banana-3) — Ficha oficial en AI Studio que documenta las capacidades, límites y precios de gemini-nano-banana-3.
- [Guía de generación de imágenes de la API de Gemini](https://aistudio.google.com/docs/image-generation) — Documentación oficial de la API de Gemini que cubre salida RGBA transparente, separación en capas, svg_layering, máscaras duras y reescalado.
- [Guía para desarrolladores de Nano Banana 3 (Google Cloud)](https://cloud.google.com/blog/topics/developers-practitioners/devs-guide-to-nano-banana-3) — Guía para desarrolladores de Google Cloud que detalla parámetros de la Interactions API, thinking_level para capas y flujos multiturno.
- [Guía definitiva de prompting para Nano Banana](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana) — Mejores prácticas oficiales de prompting para tipografía, bloqueo de colores HEX, aislamiento de objetos y cómo evitar artefactos de fondo.
- [Anuncio de Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) — Publicación oficial del blog de Google anunciando Nano Banana 3 con capas nativas, percepción visual densa y soporte 8K.
- [Google Antigravity: Nano Banana 3](https://antigravity.google/blog/nano-banana-3/) — Anuncio de Antigravity que cubre flujos agénticos con generación visual y capas de Nano Banana 3.
- [Google Gemini Cookbook: Primeros pasos con Nano Banana](https://github.com/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb) — Cuaderno Jupyter oficial listo para Colab para comenzar con la generación y edición de imágenes en Nano Banana.
- [Documentación de generación de imágenes de la API de Gemini (ai.google.dev)](https://ai.google.dev/gemini-api/docs/image-generation) — Punto de entrada canónico en ai.google.dev que redirige a la documentación de generación de imágenes en AI Studio.

## Créditos y solicitudes de retirada

Todas las obras mostradas pertenecen a sus respectivos creadores (`@author`) y mantenedores open-source, con atribución directa y enlaces a la fuente en cada entrada. Si eres el creador y deseas actualizar o retirar tu obra, por favor abre un issue.

## Licencia

Publicado bajo la [Licencia MIT](./LICENSE).
