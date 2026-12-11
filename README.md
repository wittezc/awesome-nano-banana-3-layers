<div align="center">

🌐 **English** · [简体中文](./README.zh-CN.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Português (BR)](./README.pt-BR.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md)

# Awesome Nano Banana 3 Layers — AI Image Layer Separation Examples

<img src="./assets/_readme/mosaic.jpg" alt="Nano Banana 3 (gemini-nano-banana-3) native image layer decomposition, RGBA Live2D rigging, editable SVG, and 3D depth showcase" width="100%" />

Explore curated examples of how Google Nano Banana 3 (`gemini-nano-banana-3`) lets you split an image into layers with AI—turning any flat image to layers with pixel-aligned transparent RGBA PNG extraction and editable SVG output. Browse community workflows, API parameters, and Live2D character rigging breakdowns.

[![GitHub stars](https://img.shields.io/github/stars/wittezc/awesome-nano-banana-3-layers?style=social)](https://github.com/wittezc/awesome-nano-banana-3-layers/stargazers) ![Unique Cases](https://img.shields.io/badge/Unique%20Cases-38-blue) ![Open--Source Tools](https://img.shields.io/badge/Open--Source%20Tools-12-green) ![Prompt Recipes](https://img.shields.io/badge/Prompt%20Recipes-4-purple) ![Official Guides](https://img.shields.io/badge/Official%20Guides-8-orange) ![Updated](https://img.shields.io/badge/Updated-2026--12--09-lightgrey)

**Try Live Demos:** [🎨 Scumble](https://scumble-app.github.io/scumble/) · [🧊 PlayBanana3](https://xikhar.github.io/playbanana3/) · [🎭 Live2D Playground](https://vitasid57.github.io/nanobanana3-live2d-playground/) · [🎮 HD-2D Pipeline](https://dominonotesexpert.github.io/hd2d-nano-banana-3-pipeline/)

**Quick Jump:** [Featured (6)](#featured-layering-highlights) · [Character, Live2D & VTuber Rigging (12)](#character-live2d--vtuber-rigging) · [Poster, E-commerce & Design Layers (3)](#poster-e-commerce--design-layers) · [2.5D, 3D Scenes & Game Environments (5)](#25d-3d-scenes--game-environments) · [Layering Techniques, Demos & Workflows (18)](#layering-techniques-demos--workflows) · [Tools & Demos](#open-source-layering-tools--live-demos) · [Prompt Recipes](#copy-ready-layering-prompt-recipes) · [FAQ](#frequently-asked-questions-faq) · [Official Docs](#official-google-references)

</div>

> [!TIP]
> Looking to turn layered anime art straight into a working VTuber or PNGTuber avatar? Try [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) (or [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers)).

## Featured Layering Highlights

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googledeepmind-845824.md"><img src="./assets/thumbs/googledeepmind-845824.jpg" alt="Nano Banana 3 layer decomposition: GoogleDeepMind launch demo: isolate objects, split scenes into layers, and export alph… (@GoogleDeepMind)" width="100%" /></a><br />
      <a href="./cases/googledeepmind-845824.md"><strong>GoogleDeepMind launch demo: isolate objects, split scenes into layers, and export alpha backgrounds.</strong></a><br />
      <sub><strong>@GoogleDeepMind</strong> · 🎬 · ❤️ 33.8K · <a href="https://x.com/i/status/2130347348953845824">Post</a> · <a href="./cases/googledeepmind-845824.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googleai-088108.md"><img src="./assets/thumbs/googleai-088108.jpg" alt="Nano Banana 3 layer decomposition: Splits flat images into background, object, and text layers with inpainting, SVG, and HEX/fo… (@GoogleAI)" width="100%" /></a><br />
      <a href="./cases/googleai-088108.md"><strong>Splits flat images into background, object, and text layers with inpainting, SVG, and HEX/font control.</strong></a><br />
      <sub><strong>@GoogleAI</strong> · 🎬 · ❤️ 1.6K · <a href="https://x.com/i/status/2130347339936088108">Post</a> · <a href="./cases/googleai-088108.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/rickye55-047455.md"><img src="./assets/thumbs/rickye55-047455.jpg" alt="Nano Banana 3 layer decomposition: Splits a character into 17 RGBA layers in 2 API calls (~$1, 3 min) for 2.5D auto-rigging. (@rickye55)" width="100%" /></a><br />
      <a href="./cases/rickye55-047455.md"><strong>Splits a character into 17 RGBA layers in 2 API calls (~$1, 3 min) for 2.5D auto-rigging.</strong></a><br />
      <sub><strong>@rickye55</strong> · 🎬 · ❤️ 1.3K · 17 layers · <a href="https://x.com/i/status/2130463088210047455">Post</a> · <a href="./cases/rickye55-047455.md">Details</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/koraykv-934543.md"><img src="./assets/thumbs/koraykv-934543.jpg" alt="Nano Banana 3 layer decomposition: Separates a park scene into 5 depth layers for arch isolation, relighting, and depth reorderi… (@koraykv)" width="100%" /></a><br />
      <a href="./cases/koraykv-934543.md"><strong>Separates a park scene into 5 depth layers for arch isolation, relighting, and depth reordering.</strong></a><br />
      <sub><strong>@koraykv</strong> · 🎬 · ❤️ 701 · 5 layers · <a href="https://x.com/i/status/2130359160021934543">Post</a> · <a href="./cases/koraykv-934543.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/iamai-omni-592842.md"><img src="./assets/thumbs/iamai-omni-592842.jpg" alt="Nano Banana 3 layer decomposition: KomaRig open-source tool splits a flat illustration into 10 RGBA parts for 2D Live2D riggi… (@iamai_omni)" width="100%" /></a><br />
      <a href="./cases/iamai-omni-592842.md"><strong>KomaRig open-source tool splits a flat illustration into 10 RGBA parts for 2D Live2D rigging.</strong></a><br />
      <sub><strong>@iamai_omni</strong> · 🖼️ · ❤️ 417 · <a href="https://x.com/i/status/2130515288827592842">Post</a> · <a href="./cases/iamai-omni-592842.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/javilopen-440205.md"><img src="./assets/thumbs/javilopen-440205.jpg" alt="Nano Banana 3 layer decomposition: Decomposes a product package into transparent layers to select and rotate printed graphics. (@javilopen)" width="100%" /></a><br />
      <a href="./cases/javilopen-440205.md"><strong>Decomposes a product package into transparent layers to select and rotate printed graphics.</strong></a><br />
      <sub><strong>@javilopen</strong> · 🎬 · ❤️ 367 · <a href="https://x.com/i/status/2130409338678440205">Post</a> · <a href="./cases/javilopen-440205.md">Details</a></sub>
    </td>
  </tr>
</table>

## Character, Live2D & VTuber Rigging

> [!TIP]
> Turn extracted character parts into a live avatar: try [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) or [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers).

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/rickye55-047455.md"><img src="./assets/thumbs/rickye55-047455.jpg" alt="Nano Banana 3 layer decomposition: Splits a character into 17 RGBA layers in 2 API calls (~$1, 3 min) for 2.5D auto-rigging. (@rickye55)" width="100%" /></a><br />
      <a href="./cases/rickye55-047455.md"><strong>Splits a character into 17 RGBA layers in 2 API calls (~$1, 3 min) for 2.5D auto-rigging.</strong></a><br />
      <sub><strong>@rickye55</strong> · 🎬 · ❤️ 1.3K · 17 layers · <a href="https://x.com/i/status/2130463088210047455">Post</a> · <a href="./cases/rickye55-047455.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/iamai-omni-592842.md"><img src="./assets/thumbs/iamai-omni-592842.jpg" alt="Nano Banana 3 layer decomposition: KomaRig open-source tool splits a flat illustration into 10 RGBA parts for 2D Live2D riggi… (@iamai_omni)" width="100%" /></a><br />
      <a href="./cases/iamai-omni-592842.md"><strong>KomaRig open-source tool splits a flat illustration into 10 RGBA parts for 2D Live2D rigging.</strong></a><br />
      <sub><strong>@iamai_omni</strong> · 🖼️ · ❤️ 417 · <a href="https://x.com/i/status/2130515288827592842">Post</a> · <a href="./cases/iamai-omni-592842.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/sonic0828-856208.md"><img src="./assets/thumbs/sonic0828-856208.jpg" alt="Nano Banana 3 layer decomposition: Splits an anime illustration into independent parts and builds a 165 FPS Live2D rig in Anti… (@sonic0828)" width="100%" /></a><br />
      <a href="./cases/sonic0828-856208.md"><strong>Splits an anime illustration into independent parts and builds a 165 FPS Live2D rig in Antigravity.</strong></a><br />
      <sub><strong>@sonic0828</strong> · 🎬 · ❤️ 320 · <a href="https://x.com/i/status/2130490442617856208">Post</a> · <a href="./cases/sonic0828-856208.md">Details</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/misakagogogo-179347.md"><img src="./assets/thumbs/misakagogogo-179347.jpg" alt="Nano Banana 3 layer decomposition: Decomposes a character sheet into a 47-part rig for a zero-SDK WebGL2 Live2D studio with… (@misakagogogo)" width="100%" /></a><br />
      <a href="./cases/misakagogogo-179347.md"><strong>Decomposes a character sheet into a 47-part rig for a zero-SDK WebGL2 Live2D studio with ARKit tracking.</strong></a><br />
      <sub><strong>@misakagogogo</strong> · 🎬 · ❤️ 272 · 47-part rig · <a href="https://x.com/i/status/2130546112713179347">Post</a> · <a href="./cases/misakagogogo-179347.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/momotomo1-584113.md"><img src="./assets/thumbs/momotomo1-584113.jpg" alt="Nano Banana 3 layer decomposition: Generates 14 parts on #FF00FF magenta via API, keyed into an 18-layer Live2D PSD animated i… (@momotomo1)" width="100%" /></a><br />
      <a href="./cases/momotomo1-584113.md"><strong>Generates 14 parts on #FF00FF magenta via API, keyed into an 18-layer Live2D PSD animated in Python.</strong></a><br />
      <sub><strong>@momotomo1</strong> · 🎬 · ❤️ 260 · 18 layers · <a href="https://x.com/i/status/2130579862339584113">Post</a> · <a href="./cases/momotomo1-584113.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/tetumemo-809204.md"><img src="./assets/thumbs/tetumemo-809204.jpg" alt="Nano Banana 3 layer decomposition: Turns an anime catgirl illustration into a Live2D-style avatar using only Gemini Task (no AP… (@tetumemo)" width="100%" /></a><br />
      <a href="./cases/tetumemo-809204.md"><strong>Turns an anime catgirl illustration into a Live2D-style avatar using only Gemini Task (no API).</strong></a><br />
      <sub><strong>@tetumemo</strong> · 🎬 · ❤️ 65 · <a href="https://x.com/i/status/2130472724711809204">Post</a> · <a href="./cases/tetumemo-809204.md">Details</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/kumi0708-505825.md"><img src="./assets/thumbs/kumi0708-505825.jpg" alt="Nano Banana 3 layer decomposition: Open-source WebGL Live2D viewer using NB3 layer splitting, FFT placement, and spring physics… (@kumi0708)" width="100%" /></a><br />
      <a href="./cases/kumi0708-505825.md"><strong>Open-source WebGL Live2D viewer using NB3 layer splitting, FFT placement, and spring physics (no SDK).</strong></a><br />
      <sub><strong>@kumi0708</strong> · 🎬 · ❤️ 62 · <a href="https://x.com/i/status/2130554834600505825">Post</a> · <a href="./cases/kumi0708-505825.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/geekcatx-843025.md"><img src="./assets/thumbs/geekcatx-843025.jpg" alt="Nano Banana 3 layer decomposition: Splits an illustration into 16 parts for a 120 FPS WebGL Live2D viewer with stencil eye mask… (@GeekCatX)" width="100%" /></a><br />
      <a href="./cases/geekcatx-843025.md"><strong>Splits an illustration into 16 parts for a 120 FPS WebGL Live2D viewer with stencil eye masks.</strong></a><br />
      <sub><strong>@GeekCatX</strong> · 🎬 · 16 layers · <a href="https://x.com/i/status/2130587677577843025">Post</a> · <a href="./cases/geekcatx-843025.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/evanpunk2077-846843.md"><img src="./assets/thumbs/evanpunk2077-846843.jpg" alt="Nano Banana 3 layer decomposition: Zero-manual Live2D pipeline auto-splitting and inpainting a whale mascot into an interac… (@evanpunk2077)" width="100%" /></a><br />
      <a href="./cases/evanpunk2077-846843.md"><strong>Zero-manual Live2D pipeline auto-splitting and inpainting a whale mascot into an interactive web rig.</strong></a><br />
      <sub><strong>@evanpunk2077</strong> · 🎬 · <a href="https://x.com/i/status/2130585240984846843">Post</a> · <a href="./cases/evanpunk2077-846843.md">Details</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/jaciezyt-415445.md"><img src="./assets/thumbs/jaciezyt-415445.jpg" alt="Nano Banana 3 layer decomposition: Generates a single multi-layer SVG with 6 Z-ordered 1024px RGBA layers for 2.5D head-turn ri… (@Jaciezyt)" width="100%" /></a><br />
      <a href="./cases/jaciezyt-415445.md"><strong>Generates a single multi-layer SVG with 6 Z-ordered 1024px RGBA layers for 2.5D head-turn rigging.</strong></a><br />
      <sub><strong>@Jaciezyt</strong> · 🖼️ · <a href="https://x.com/i/status/2130598891368415445">Post</a> · <a href="./cases/jaciezyt-415445.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/qlovedudu-988608.md"><img src="./assets/thumbs/qlovedudu-988608.jpg" alt="Nano Banana 3 layer decomposition: Open-source zero-dependency WebGL dual-mode app: Live2D physics plus a 9-layer 3D X-ray sli… (@QloveDudu)" width="100%" /></a><br />
      <a href="./cases/qlovedudu-988608.md"><strong>Open-source zero-dependency WebGL dual-mode app: Live2D physics plus a 9-layer 3D X-ray slice view.</strong></a><br />
      <sub><strong>@QloveDudu</strong> · 🎬 · 9 layers · <a href="https://x.com/i/status/2130541356023988608">Post</a> · <a href="./cases/qlovedudu-988608.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/densitylucky-828657.md"><img src="./assets/thumbs/densitylucky-828657.jpg" alt="Nano Banana 3 layer decomposition: Generates 4-frame 1024x256 RGBA sprite sheets plus JSON atlases from photos (~$0.0336 pe… (@Densitylucky)" width="100%" /></a><br />
      <a href="./cases/densitylucky-828657.md"><strong>Generates 4-frame 1024x256 RGBA sprite sheets plus JSON atlases from photos (~$0.0336 per 1K image).</strong></a><br />
      <sub><strong>@Densitylucky</strong> · 🎬 · <a href="https://x.com/i/status/2130557809435828657">Post</a> · <a href="./cases/densitylucky-828657.md">Details</a></sub>
    </td>
  </tr>
</table>

## Poster, E-commerce & Design Layers

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/javilopen-440205.md"><img src="./assets/thumbs/javilopen-440205.jpg" alt="Nano Banana 3 layer decomposition: Decomposes a product package into transparent layers to select and rotate printed graphics. (@javilopen)" width="100%" /></a><br />
      <a href="./cases/javilopen-440205.md"><strong>Decomposes a product package into transparent layers to select and rotate printed graphics.</strong></a><br />
      <sub><strong>@javilopen</strong> · 🎬 · ❤️ 367 · <a href="https://x.com/i/status/2130409338678440205">Post</a> · <a href="./cases/javilopen-440205.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/themattberman-187577.md"><img src="./assets/thumbs/themattberman-187577.jpg" alt="Nano Banana 3 layer decomposition: Splits an ad poster into a draggable Figma layer tree with characters, props, and rebui… (@TheMattBerman)" width="100%" /></a><br />
      <a href="./cases/themattberman-187577.md"><strong>Splits an ad poster into a draggable Figma layer tree with characters, props, and rebuilt backdrop.</strong></a><br />
      <sub><strong>@TheMattBerman</strong> · 🎬 · ❤️ 133 · <a href="https://x.com/i/status/2130445397961187577">Post</a> · <a href="./cases/themattberman-187577.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/egao-dene-932356.md"><img src="./assets/thumbs/egao-dene-932356.jpg" alt="Nano Banana 3 layer decomposition: 4-turn ad test: locks #EA580C colors and 1817x2272 Figma canvas alignment, but drops GIFs t… (@egao_dene)" width="100%" /></a><br />
      <a href="./cases/egao-dene-932356.md"><strong>4-turn ad test: locks #EA580C colors and 1817x2272 Figma canvas alignment, but drops GIFs to 360p.</strong></a><br />
      <sub><strong>@egao_dene</strong> · 🎬 · <a href="https://x.com/i/status/2130518469166932356">Post</a> · <a href="./cases/egao-dene-932356.md">Details</a></sub>
    </td>
  </tr>
</table>

## 2.5D, 3D Scenes & Game Environments

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/koraykv-934543.md"><img src="./assets/thumbs/koraykv-934543.jpg" alt="Nano Banana 3 layer decomposition: Separates a park scene into 5 depth layers for arch isolation, relighting, and depth reorderi… (@koraykv)" width="100%" /></a><br />
      <a href="./cases/koraykv-934543.md"><strong>Separates a park scene into 5 depth layers for arch isolation, relighting, and depth reordering.</strong></a><br />
      <sub><strong>@koraykv</strong> · 🎬 · ❤️ 701 · 5 layers · <a href="https://x.com/i/status/2130359160021934543">Post</a> · <a href="./cases/koraykv-934543.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nateherk-121108.md"><img src="./assets/thumbs/nateherk-121108.jpg" alt="Nano Banana 3 layer decomposition: Splits a product photo into layers, stacked by Claude into a multi-plane scroll-parallax web… (@nateherk)" width="100%" /></a><br />
      <a href="./cases/nateherk-121108.md"><strong>Splits a product photo into layers, stacked by Claude into a multi-plane scroll-parallax web design.</strong></a><br />
      <sub><strong>@nateherk</strong> · 🎬 · ❤️ 218 · <a href="https://x.com/i/status/2130460840231121108">Post</a> · <a href="./cases/nateherk-121108.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/sunset-evm-609756.md"><img src="./assets/thumbs/sunset-evm-609756.jpg" alt="Nano Banana 3 layer decomposition: Generates pixel-aligned layers, depth, and normal maps for 60fps browser ray-marched relig… (@sunset_evm)" width="100%" /></a><br />
      <a href="./cases/sunset-evm-609756.md"><strong>Generates pixel-aligned layers, depth, and normal maps for 60fps browser ray-marched relighting.</strong></a><br />
      <sub><strong>@sunset_evm</strong> · 🎬 · ❤️ 129 · <a href="https://x.com/i/status/2130439988055609756">Post</a> · <a href="./cases/sunset-evm-609756.md">Details</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/davidpham-vh-558372.md"><img src="./assets/thumbs/davidpham-vh-558372.jpg" alt="Nano Banana 3 layer decomposition: Builds a multi-layer parallax scene where every plane is exported as a transparent image… (@davidpham_vh)" width="100%" /></a><br />
      <a href="./cases/davidpham-vh-558372.md"><strong>Builds a multi-layer parallax scene where every plane is exported as a transparent image via NB3.</strong></a><br />
      <sub><strong>@davidpham_vh</strong> · 🎬 · <a href="https://x.com/i/status/2130427067355558372">Post</a> · <a href="./cases/davidpham-vh-558372.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/alpha-cat-726773.md"><img src="./assets/thumbs/alpha-cat-726773.jpg" alt="Nano Banana 3 layer decomposition: Builds a layered 3D push-in video with gradual foreground bokeh defocus using NB3 depth lay… (@Alpha_Cat)" width="100%" /></a><br />
      <a href="./cases/alpha-cat-726773.md"><strong>Builds a layered 3D push-in video with gradual foreground bokeh defocus using NB3 depth layers.</strong></a><br />
      <sub><strong>@Alpha_Cat</strong> · 🎬 · <a href="https://x.com/i/status/2130377869402726773">Post</a> · <a href="./cases/alpha-cat-726773.md">Details</a></sub>
    </td>
    <td width="33%"></td>
  </tr>
</table>

## Layering Techniques, Demos & Workflows

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googledeepmind-845824.md"><img src="./assets/thumbs/googledeepmind-845824.jpg" alt="Nano Banana 3 layer decomposition: GoogleDeepMind launch demo: isolate objects, split scenes into layers, and export alph… (@GoogleDeepMind)" width="100%" /></a><br />
      <a href="./cases/googledeepmind-845824.md"><strong>GoogleDeepMind launch demo: isolate objects, split scenes into layers, and export alpha backgrounds.</strong></a><br />
      <sub><strong>@GoogleDeepMind</strong> · 🎬 · ❤️ 33.8K · <a href="https://x.com/i/status/2130347348953845824">Post</a> · <a href="./cases/googledeepmind-845824.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googleai-088108.md"><img src="./assets/thumbs/googleai-088108.jpg" alt="Nano Banana 3 layer decomposition: Splits flat images into background, object, and text layers with inpainting, SVG, and HEX/fo… (@GoogleAI)" width="100%" /></a><br />
      <a href="./cases/googleai-088108.md"><strong>Splits flat images into background, object, and text layers with inpainting, SVG, and HEX/font control.</strong></a><br />
      <sub><strong>@GoogleAI</strong> · 🎬 · ❤️ 1.6K · <a href="https://x.com/i/status/2130347339936088108">Post</a> · <a href="./cases/googleai-088108.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googledevs-170655.md"><img src="./assets/thumbs/googledevs-170655.jpg" alt="Nano Banana 3 layer decomposition: Covers layer decomposition, hard masks, live SVG, and a sketch-to-Blender 3D lamp workflow. (@googledevs)" width="100%" /></a><br />
      <a href="./cases/googledevs-170655.md"><strong>Covers layer decomposition, hard masks, live SVG, and a sketch-to-Blender 3D lamp workflow.</strong></a><br />
      <sub><strong>@googledevs</strong> · 🎬 · ❤️ 569 · <a href="https://x.com/i/status/2130347734054170655">Post</a> · <a href="./cases/googledevs-170655.md">Details</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/higgsfield-858828.md"><img src="./assets/thumbs/higgsfield-858828.jpg" alt="Nano Banana 3 layer decomposition: Higgsfield integration demo: layer decomposition, masks, transparency, and HEX/font editin… (@higgsfield)" width="100%" /></a><br />
      <a href="./cases/higgsfield-858828.md"><strong>Higgsfield integration demo: layer decomposition, masks, transparency, and HEX/font editing.</strong></a><br />
      <sub><strong>@higgsfield</strong> · 🎬 · ❤️ 560 · <a href="https://x.com/i/status/2130476090015858828">Post</a> · <a href="./cases/higgsfield-858828.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/photonstorm-390559.md"><img src="./assets/thumbs/photonstorm-390559.jpg" alt="Nano Banana 3 layer decomposition: 475 game-art tests covering 20-layer isolation with inpainting, alpha PNGs, layered SVG,… (@photonstorm)" width="100%" /></a><br />
      <a href="./cases/photonstorm-390559.md"><strong>475 game-art tests covering 20-layer isolation with inpainting, alpha PNGs, layered SVG, and UV maps.</strong></a><br />
      <sub><strong>@photonstorm</strong> · 🎬 · ❤️ 303 · 20 layers · <a href="https://x.com/i/status/2130348942789390559">Post</a> · <a href="./cases/photonstorm-390559.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/lloydhightower-540252.md"><img src="./assets/thumbs/lloydhightower-540252.jpg" alt="Nano Banana 3 layer decomposition: Converts a flat football photo into pixel-aligned transparent layers with clean backgr… (@lloydhightower)" width="100%" /></a><br />
      <a href="./cases/lloydhightower-540252.md"><strong>Converts a flat football photo into pixel-aligned transparent layers with clean background fill.</strong></a><br />
      <sub><strong>@lloydhightower</strong> · 🎬 · ❤️ 254 · <a href="https://x.com/i/status/2130355747955540252">Post</a> · <a href="./cases/lloydhightower-540252.md">Details</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googlecloudtech-866778.md"><img src="./assets/thumbs/googlecloudtech-866778.jpg" alt="Nano Banana 3 layer decomposition: Google Cloud API guide covering 3-layer SVG decomposition, transparent PNGs, and mask… (@GoogleCloudTech)" width="100%" /></a><br />
      <a href="./cases/googlecloudtech-866778.md"><strong>Google Cloud API guide covering 3-layer SVG decomposition, transparent PNGs, and mask-based edits.</strong></a><br />
      <sub><strong>@GoogleCloudTech</strong> · 🖼️ · ❤️ 240 · <a href="https://x.com/i/status/2130346683296866778">Post</a> · <a href="./cases/googlecloudtech-866778.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nikhilbhima-375457.md"><img src="./assets/thumbs/nikhilbhima-375457.jpg" alt="Nano Banana 3 layer decomposition: Splits a Tokyo street scene into isolated object layers with transparent backgrounds. (@nikhilbhima)" width="100%" /></a><br />
      <a href="./cases/nikhilbhima-375457.md"><strong>Splits a Tokyo street scene into isolated object layers with transparent backgrounds.</strong></a><br />
      <sub><strong>@nikhilbhima</strong> · 🎬 · ❤️ 190 · <a href="https://x.com/i/status/2130391816323375457">Post</a> · <a href="./cases/nikhilbhima-375457.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/kristofcreative-081189.md"><img src="./assets/thumbs/kristofcreative-081189.jpg" alt="Nano Banana 3 layer decomposition: Generates an image and runs &quot;convert to layers&quot; inside the editor for… (@kristofcreative)" width="100%" /></a><br />
      <a href="./cases/kristofcreative-081189.md"><strong>Generates an image and runs &quot;convert to layers&quot; inside the editor for multi-layer separation.</strong></a><br />
      <sub><strong>@kristofcreative</strong> · 🎬 · ❤️ 182 · <a href="https://x.com/i/status/2130387448912081189">Post</a> · <a href="./cases/kristofcreative-081189.md">Details</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/chanduthota-686676.md"><img src="./assets/thumbs/chanduthota-686676.jpg" alt="Nano Banana 3 layer decomposition: Integrates NB3 layer splitting and single-element editing into Google Pics, Docs, Slides,… (@ChanduThota)" width="100%" /></a><br />
      <a href="./cases/chanduthota-686676.md"><strong>Integrates NB3 layer splitting and single-element editing into Google Pics, Docs, Slides, and Drive.</strong></a><br />
      <sub><strong>@ChanduThota</strong> · 🎬 · ❤️ 138 · <a href="https://x.com/i/status/2130352171971686676">Post</a> · <a href="./cases/chanduthota-686676.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/crlaze-979384.md"><img src="./assets/thumbs/crlaze-979384.jpg" alt="Nano Banana 3 layer decomposition: 12-feature showcase covering 3-6 aligned PNG layers, depth maps, hard masks, cutouts, and laye… (@crlaze)" width="100%" /></a><br />
      <a href="./cases/crlaze-979384.md"><strong>12-feature showcase covering 3-6 aligned PNG layers, depth maps, hard masks, cutouts, and layered SVG.</strong></a><br />
      <sub><strong>@crlaze</strong> · 🎬 · ❤️ 102 · 3–6 aligned PNG layers · <a href="https://x.com/i/status/2130365831267979384">Post</a> · <a href="./cases/crlaze-979384.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/direkturcrypto-638301.md"><img src="./assets/thumbs/direkturcrypto-638301.jpg" alt="Nano Banana 3 layer decomposition: Free-tier test: recolors a bike, keeps poster fonts, and exports transparent PNG layer… (@direkturcrypto)" width="100%" /></a><br />
      <a href="./cases/direkturcrypto-638301.md"><strong>Free-tier test: recolors a bike, keeps poster fonts, and exports transparent PNG layers (spokes too).</strong></a><br />
      <sub><strong>@direkturcrypto</strong> · 🎬 · ❤️ 90 · <a href="https://x.com/i/status/2130371686025638301">Post</a> · <a href="./cases/direkturcrypto-638301.md">Details</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/jackwoth98-064309.md"><img src="./assets/thumbs/jackwoth98-064309.jpg" alt="Nano Banana 3 layer decomposition: Launch demo highlighting native transparency, layer splitting, cutouts, hard masks, and la… (@JackWoth98)" width="100%" /></a><br />
      <a href="./cases/jackwoth98-064309.md"><strong>Launch demo highlighting native transparency, layer splitting, cutouts, hard masks, and layered SVGs.</strong></a><br />
      <sub><strong>@JackWoth98</strong> · 🎬 · ❤️ 80 · <a href="https://x.com/i/status/2130349651828064309">Post</a> · <a href="./cases/jackwoth98-064309.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/jangxiin-521376.md"><img src="./assets/thumbs/jangxiin-521376.jpg" alt="Nano Banana 3 layer decomposition: Uses handwritten scribble annotations on a Ferris wheel sky to trigger targeted layered edit… (@JangXiin)" width="100%" /></a><br />
      <a href="./cases/jangxiin-521376.md"><strong>Uses handwritten scribble annotations on a Ferris wheel sky to trigger targeted layered edits.</strong></a><br />
      <sub><strong>@JangXiin</strong> · 🖼️ · <a href="https://x.com/i/status/2130550865463521376">Post</a> · <a href="./cases/jangxiin-521376.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/direkturcrypto-187637.md"><img src="./assets/thumbs/direkturcrypto-187637.jpg" alt="Nano Banana 3 layer decomposition: 2-minute walkthrough on Google&#x27;s free tier: recolor objects, swap text, and ex… (@direkturcrypto)" width="100%" /></a><br />
      <a href="./cases/direkturcrypto-187637.md"><strong>2-minute walkthrough on Google&#x27;s free tier: recolor objects, swap text, and export transparent layers.</strong></a><br />
      <sub><strong>@direkturcrypto</strong> · 🎬 · <a href="https://x.com/i/status/2130443304777187637">Post</a> · <a href="./cases/direkturcrypto-187637.md">Details</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/yangleiocx3-987061.md"><img src="./assets/thumbs/yangleiocx3-987061.jpg" alt="Nano Banana 3 layer decomposition: Benchmarks 4 models on 7-layer splitting of The Great Wave; only NB3 outputs 7 real 2K al… (@yangleiocx3)" width="100%" /></a><br />
      <a href="./cases/yangleiocx3-987061.md"><strong>Benchmarks 4 models on 7-layer splitting of The Great Wave; only NB3 outputs 7 real 2K alpha PNGs.</strong></a><br />
      <sub><strong>@yangleiocx3</strong> · 🎬 · 7 layers · <a href="https://x.com/i/status/2130518218468987061">Post</a> · <a href="./cases/yangleiocx3-987061.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/survivors492814-725915.md"><img src="./assets/thumbs/survivors492814-725915.jpg" alt="Nano Banana 3 layer decomposition: NB3 + Neon demo showing one-click layer splitting, background inpainting, 8K upscale,… (@Survivors492814)" width="100%" /></a><br />
      <a href="./cases/survivors492814-725915.md"><strong>NB3 + Neon demo showing one-click layer splitting, background inpainting, 8K upscale, and layered SVG.</strong></a><br />
      <sub><strong>@Survivors492814</strong> · 🎬 · <a href="https://x.com/i/status/2130463308486725915">Post</a> · <a href="./cases/survivors492814-725915.md">Details</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/dextune-609663.md"><img src="./assets/thumbs/dextune-609663.jpg" alt="Nano Banana 3 layer decomposition: Open-source starter repo (TS, Python, REST) for layer decomposition, layered SVGs, masks, and… (@dextune)" width="100%" /></a><br />
      <a href="./cases/dextune-609663.md"><strong>Open-source starter repo (TS, Python, REST) for layer decomposition, layered SVGs, masks, and 8K.</strong></a><br />
      <sub><strong>@dextune</strong> · 🖼️ · <a href="https://x.com/i/status/2130520313104609663">Post</a> · <a href="./cases/dextune-609663.md">Details</a></sub>
    </td>
  </tr>
</table>

## Open-Source Layering Tools & Live Demos

| Project | Category | Stars | Live Demo | What it does |
| --- | --- | ---: | --- | --- |
| [livliv-dev/player](https://github.com/livliv-dev/player) | `live2d_character` | 1717 | [Demo](https://livliv-dev.github.io/player/example/import.html) | Zero-dependency WebGL2 2.5D character player (~57 KB gz) with lip sync, face tracking, and direct browser import for layered PSDs and NB3 rig packages. |
| [scumble-app/scumble](https://github.com/scumble-app/scumble) | `editor_studio` | 195 | [Demo](https://scumble-app.github.io/scumble/) | Open-source desktop AI inpainting editor turning every edit into a color-matched layer with PSD export. |
| [xikhar/playbanana3](https://github.com/xikhar/playbanana3) | `3d_scene` | 113 | [Demo](https://xikhar.github.io/playbanana3/) | Browser-based 3D scene reconstructor using Nano Banana 3 depth, normal, segment, and background maps. |
| [VITASID57/nanobanana3-live2d-playground](https://github.com/VITASID57/nanobanana3-live2d-playground) | `live2d_character` | 5 | [Demo](https://vitasid57.github.io/nanobanana3-live2d-playground/) | Zero-dependency WebGL Live2D and 9-layer 3D crystal anatomy playground powered by NB3 RGBA layers. |
| [BAIKEMARK/happy-figure-edit](https://github.com/BAIKEMARK/happy-figure-edit) | `svg_pptx_design` | 4 | — | Decouples layered AI scientific diagrams into editable SVG/PPTX decks with resvg pixel-diff QA. |
| [MaximeRivest/spritecraftai](https://github.com/MaximeRivest/spritecraftai) | `game_sprite` | 3 | [Demo](https://ai.studio/apps/drive/12nR48PbPJvf1xlx0ienBo15UqCxRoxv5) | AI Studio app for one-shot animated game sprite GIF generation with Nano Banana 3. |
| [CodingCatDev/nano-banana-3-layers-starter](https://github.com/CodingCatDev/nano-banana-3-layers-starter) | `sdk_starter` | 2 | — | Runnable TypeScript, Python, and REST starter covering NB3 RGBA layers, SVGs, masks, and 8K. |
| [fanhhh1103/nano-banana-3-live2d-rig](https://github.com/fanhhh1103/nano-banana-3-live2d-rig) | `live2d_character` | 1 | — | 25-part RGBA character extractor and zero-dependency WebGL2 Live2D deformable mesh rig viewer. |
| [harslan/alight](https://github.com/harslan/alight) | `3d_scene` | 1 | — | FastAPI and Three.js app turning flat 2D images into relightable 2.5D scenes via NB3 maps. |
| [machina-exm/banana-studio](https://github.com/machina-exm/banana-studio) | `editor_studio` | 1 | — | Zero-build local NB3 workbench with spatial canvas, node workflows, layer studio, and sprite game. |
| [10291124jcjc-dotcom/interactive-ecard-studio-skill](https://github.com/10291124jcjc-dotcom/interactive-ecard-studio-skill) | `svg_pptx_design` | 0 | — | Antigravity skill generating zero-backend interactive e-cards from NB3 transparent illustrations. |
| [KaishuShito/tactile-tech-slides](https://github.com/KaishuShito/tactile-tech-slides) | `svg_pptx_design` | 0 | — | Agent skill building tactile 16:9 HTML tech presentation slides with NB3 transparent PNG cutouts. |
| [dominonotesexpert/hd2d-nano-banana-3-pipeline](https://github.com/dominonotesexpert/hd2d-nano-banana-3-pipeline) | `3d_scene` | 0 | [Demo](https://dominonotesexpert.github.io/hd2d-nano-banana-3-pipeline/) | Pipeline converting single 2D concepts into 5-plane HD-2D scenes for Godot 4 and WebGL2. |

## Copy-Ready Layering Prompt Recipes

Expand any template below to copy the ready-to-use prompt:

<details>
<summary><strong>1. Poster &amp; E-commerce 4-Layer Decomposition (Z-Order + Background Inpainting)</strong></summary>

```text
Decompose this image into 4 separate full-canvas registered layers in strict back-to-front Z-order, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer):
(Layer 0 - Background) the clean, fully inpainted background environment with all foreground products, subjects, shadows cast by them, and typography completely removed;
(Layer 1 - Midground Prop) the secondary props or studio pedestal isolated at their exact original position and size on a transparent background;
(Layer 2 - Hero Subject) the primary product/subject isolated at its exact original position and size on a transparent background with crisp, non-fringed edges;
(Layer 3 - Foreground Typography) all headline text, badges, and callout lettering isolated at their exact original position and size on a transparent background.
```

</details>

<details>
<summary><strong>2. Anime &amp; VTuber Character RGBA Part Splitting (Live2D-Ready)</strong></summary>

```text
From the exact same 2K character portrait, perform in-place RGBA layer splitting while keeping every anatomical landmark pixel-locked to the original coordinates:
1. Extract the bare clean face base (eggshell head + solid neck) with front bangs, side locks, eyebrows, eyes, and mouth completely removed and skin cleanly inpainted. Extend the solid opaque neck cylinder upward by ~50px behind the jawline—DO NOT fade or feather the top neck edge to semi-transparent.
2. Extract the closed-eye state layer at the exact same eye coordinates: hand-painted closed upper eyelids with slightly upturned cat-eye lashes on a transparent background (for cross-fading over open eyes).
3. Extract the front bangs and twin-tails/back hair as separate full-canvas transparent RGBA layers, cleanly inpainting the occluded shoulders and forehead behind them.
4. Keep all edges sharp and despill-clean; do not add drop shadows, glow halos, or checkerboard patterns.
```

</details>

<details>
<summary><strong>3. Layered Editable SVG with Live Text &amp; HEX Lock</strong></summary>

```text
Create a minimalist vector graphic poster with clean grouped SVG layers and live editable <text> elements (do not convert text to outlined paths):
- Background layer: solid #0F172A deep navy canvas with subtle geometric grid lines in #1E293B.
- Illustration layer: bold geometric centerpiece using strictly the exact HEX palette #7C3AED (primary accent), #F59E0B (highlight), and #F8FAFC (linework).
- Typography layer: render the exact quoted headline "PARIS JAZZ 2026" in clean geometric sans-serif font (e.g., Inter or Futura Bold) in #F8FAFC, and subtitle "LIVE AT LE DUC" in #94A3B8.
Ensure clean vector grouping by semantic layer with zero raster textures, zero photographic gradients, and high contrast.
```

</details>

<details>
<summary><strong>4. Clean Transparent PNG Cutout &amp; 2D Game Sprite</strong></summary>

```text
A crisp 2D pixel-art side-scrolling hero character in an idle stance, facing right, wearing a cyan-trimmed dark tactical coat with a glowing amber visor. Clean silhouette, sharp pixel-aligned outer edges, consistent studio lighting from upper-left, isolated subject only.
```

</details>

Full API parameters and pitfalls: [data/layering-recipes.md](./data/layering-recipes.md)

## Frequently Asked Questions (FAQ)

### How does Nano Banana 3 (`gemini-nano-banana-3`) split an image into layers with AI?

Nano Banana 3 converts a flat image to layers—outputting 3–6 full-canvas, pixel-aligned RGBA PNG layers ordered back-to-front in Z-order. Layer 0 provides a clean, solid inpainted background, while subsequent layers isolate transparent foreground subjects, effects, or text; setting `thinking_level: "high"` is recommended for accurate occlusion recovery.

### How do I split an anime character into Live2D / VTuber layers with Nano Banana 3?

Generate at 2K resolution with in-place RGBA part splitting—keeping a face base with an ~50px solid neck extension, a separate closed-eye layer, and split bangs/back hair. Community demos extract 10–25+ parts (up to 47 parts) ready for WebGL Live2D rigging. You can turn those split parts into a live avatar with [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) or [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers).

### How do I generate a true transparent PNG without a fake checkerboard background?

Set the API parameters `response_format.background: "transparent"` and `mime_type: "image/png"`. Never include phrases such as `checkerboard`, `transparent grid`, or `white background` in your prompt, as they cause the model to draw literal grid patterns or leave white edge fringes.

### Can Nano Banana 3 export editable SVG layers or PSD / PPTX files?

Yes—for editable vector graphics, use single-turn `task: "svg_layering"`, which outputs grouped SVG layers with live `<text>` nodes and exact `#HEX` color values. For layered PSD or editable PPTX decks, combine Nano Banana 3 RGBA layers with open-source tools listed above such as `scumble-app/scumble` (PSD) and `BAIKEMARK/happy-figure-edit` (SVG/PPTX).

### What resolution and API cost should I expect when converting an image to layers with Nano Banana 3?

Nano Banana 3 supports native 1K and 2K generation, plus upscaling up to 4K/8K via `task: "upscale"` without a text prompt. Google announced the same 1K pricing tier as Nano Banana 2.1, while community API benchmarks report ~$0.0336 per 1K image and roughly ~$1 total for a multi-request 17-layer 2K character breakdown.

## Official Google References

- [Gemini Nano Banana 3 Model Card](https://aistudio.google.com/docs/models/gemini-nano-banana-3) — Official AI Studio model card documenting gemini-nano-banana-3 capabilities, limits, and pricing.
- [Gemini API Image Generation Guide](https://aistudio.google.com/docs/image-generation) — Official Gemini API documentation covering transparent RGBA output, layer decomposition, svg_layering, hard masks, and upscaling.
- [Developer's Guide to Nano Banana 3 (Google Cloud)](https://cloud.google.com/blog/topics/developers-practitioners/devs-guide-to-nano-banana-3) — Google Cloud developer guide detailing Interactions API parameters, thinking_level for layering, and multi-turn workflows.
- [Ultimate Prompting Guide for Nano Banana](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana) — Official prompting best practices for typography, HEX color locking, object isolation, and avoiding background artifacts.
- [Nano Banana 3 Announcement](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) — Official Google blog post announcing Nano Banana 3 with native layering, dense visual perception, and 8K support.
- [Google Antigravity: Nano Banana 3](https://antigravity.google/blog/nano-banana-3/) — Antigravity announcement covering agentic workflows with Nano Banana 3 visual generation and layering.
- [Google Gemini Cookbook: Get Started with Nano Banana](https://github.com/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb) — Official Colab-ready Jupyter notebook quickstart for Nano Banana image generation and editing.
- [Gemini API Image Generation Docs (ai.google.dev)](https://ai.google.dev/gemini-api/docs/image-generation) — Canonical ai.google.dev entry point redirecting to the AI Studio image generation documentation.

## Credits & Takedown

All showcased works belong to their respective creators (`@author`) and open-source maintainers, with direct attribution and source links on every entry. If you are a creator and would like your work updated or removed, please open an issue.

## License

Released under the [MIT License](./LICENSE).
