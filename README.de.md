<div align="center">

🌐 [English](./README.md) · [简体中文](./README.zh-CN.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Português (BR)](./README.pt-BR.md) · [Español](./README.es.md) · [Français](./README.fr.md) · **Deutsch**

# Awesome Nano Banana 3 Layers — Bild mit KI in Ebenen zerlegen (Beispiele)

<img src="./assets/_readme/mosaic.jpg" alt="Nano Banana 3 (gemini-nano-banana-3) native image layer decomposition, RGBA Live2D rigging, editable SVG, and 3D depth showcase" width="100%" />

Erfahren Sie, wie Google Nano Banana 3 (`gemini-nano-banana-3`) dabei hilft, ein Bild mit KI in Ebenen zu zerlegen, ein Bild in Ebenen aufzuteilen, pixelgenaue transparente RGBA-PNGs zu extrahieren und editierbare SVG-Ebenen zu erzeugen. Entdecken Sie erprobte Live2D-Character-Workflows und API-Einstellungen aus der Community.

[![GitHub stars](https://img.shields.io/github/stars/wittezc/awesome-nano-banana-3-layers?style=social)](https://github.com/wittezc/awesome-nano-banana-3-layers/stargazers) ![Unique Cases](https://img.shields.io/badge/Unique%20Cases-38-blue) ![Open--Source Tools](https://img.shields.io/badge/Open--Source%20Tools-12-green) ![Prompt Recipes](https://img.shields.io/badge/Prompt%20Recipes-4-purple) ![Official Guides](https://img.shields.io/badge/Official%20Guides-8-orange) ![Updated](https://img.shields.io/badge/Updated-2026--12--09-lightgrey)

**Live-Demos testen:** [🎨 Scumble](https://scumble-app.github.io/scumble/) · [🧊 PlayBanana3](https://xikhar.github.io/playbanana3/) · [🎭 Live2D Playground](https://vitasid57.github.io/nanobanana3-live2d-playground/) · [🎮 HD-2D Pipeline](https://dominonotesexpert.github.io/hd2d-nano-banana-3-pipeline/)

**Schnellnavigation:** [Highlights (6)](#ausgewählte-ebenen-highlights-top-6) · [Charaktere, Live2D & VTuber-Rigging (12)](#charaktere-live2d--vtuber-rigging) · [Poster, E-Commerce & Design-Ebenen (3)](#poster-e-commerce--design-ebenen) · [2.5D-, 3D-Szenen & Spielumgebungen (5)](#25d--3d-szenen--spielumgebungen) · [Ebenen-Techniken, Demos & Workflows (18)](#ebenen-techniken-demos--workflows) · [Tools & Demos](#open-source-tools-für-ebenenaufteilung--live-demos) · [Prompt-Rezepte](#kopierfertige-prompt-rezepte-für-ebenen) · [FAQ](#häufig-gestellte-fragen-faq) · [Offizielle Doku](#offizielle-google-referenzen)

</div>

> [!TIP]
> Du möchtest gelayerte Anime-Artworks direkt in einen funktionsfähigen VTuber- oder PNGTuber-Avatar verwandeln? Probiere [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) (oder [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers)).

## Ausgewählte Ebenen-Highlights (Top 6)

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googledeepmind-845824.md"><img src="./assets/thumbs/googledeepmind-845824.jpg" alt="Nano Banana 3 layer decomposition: Launch-Demo von GoogleDeepMind: Objekte isolieren, Szenen in Ebenen zerlegen und Alpha… (@GoogleDeepMind)" width="100%" /></a><br />
      <a href="./cases/googledeepmind-845824.md"><strong>Launch-Demo von GoogleDeepMind: Objekte isolieren, Szenen in Ebenen zerlegen und Alpha-Hintergründe exportier…</strong></a><br />
      <sub><strong>@GoogleDeepMind</strong> · 🎬 · ❤️ 33.8K · <a href="https://x.com/i/status/2130347348953845824">Beitrag</a> · <a href="./cases/googledeepmind-845824.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googleai-088108.md"><img src="./assets/thumbs/googleai-088108.jpg" alt="Nano Banana 3 layer decomposition: Zerlegt flache Bilder in Hintergrund-, Objekt- und Textebenen mit Inpainting, SVG sowie HEX-… (@GoogleAI)" width="100%" /></a><br />
      <a href="./cases/googleai-088108.md"><strong>Zerlegt flache Bilder in Hintergrund-, Objekt- und Textebenen mit Inpainting, SVG sowie HEX-/Font-Kontrolle.</strong></a><br />
      <sub><strong>@GoogleAI</strong> · 🎬 · ❤️ 1.6K · <a href="https://x.com/i/status/2130347339936088108">Beitrag</a> · <a href="./cases/googleai-088108.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/rickye55-047455.md"><img src="./assets/thumbs/rickye55-047455.jpg" alt="Nano Banana 3 layer decomposition: Zerlegt einen Charakter in 2 API-Calls (~1 $, 3 Min.) in 17 RGBA-Ebenen für 2.5D-Auto-Riggin… (@rickye55)" width="100%" /></a><br />
      <a href="./cases/rickye55-047455.md"><strong>Zerlegt einen Charakter in 2 API-Calls (~1 $, 3 Min.) in 17 RGBA-Ebenen für 2.5D-Auto-Rigging.</strong></a><br />
      <sub><strong>@rickye55</strong> · 🎬 · ❤️ 1.3K · 17 layers · <a href="https://x.com/i/status/2130463088210047455">Beitrag</a> · <a href="./cases/rickye55-047455.md">Details (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/koraykv-934543.md"><img src="./assets/thumbs/koraykv-934543.jpg" alt="Nano Banana 3 layer decomposition: Trennt eine Parkszene in 5 Tiefenebenen für Bogen-Isolierung, Relighting und Tiefen-Neuanordn… (@koraykv)" width="100%" /></a><br />
      <a href="./cases/koraykv-934543.md"><strong>Trennt eine Parkszene in 5 Tiefenebenen für Bogen-Isolierung, Relighting und Tiefen-Neuanordnung.</strong></a><br />
      <sub><strong>@koraykv</strong> · 🎬 · ❤️ 701 · 5 layers · <a href="https://x.com/i/status/2130359160021934543">Beitrag</a> · <a href="./cases/koraykv-934543.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/iamai-omni-592842.md"><img src="./assets/thumbs/iamai-omni-592842.jpg" alt="Nano Banana 3 layer decomposition: Das Open-Source-Tool KomaRig zerlegt eine flache Illustration in 10 RGBA-Teile für 2D-Live… (@iamai_omni)" width="100%" /></a><br />
      <a href="./cases/iamai-omni-592842.md"><strong>Das Open-Source-Tool KomaRig zerlegt eine flache Illustration in 10 RGBA-Teile für 2D-Live2D-Rigging.</strong></a><br />
      <sub><strong>@iamai_omni</strong> · 🖼️ · ❤️ 417 · <a href="https://x.com/i/status/2130515288827592842">Beitrag</a> · <a href="./cases/iamai-omni-592842.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/javilopen-440205.md"><img src="./assets/thumbs/javilopen-440205.jpg" alt="Nano Banana 3 layer decomposition: Zerlegt eine Produktverpackung in transparente Ebenen, um aufgedruckte Grafiken auszuwählen… (@javilopen)" width="100%" /></a><br />
      <a href="./cases/javilopen-440205.md"><strong>Zerlegt eine Produktverpackung in transparente Ebenen, um aufgedruckte Grafiken auszuwählen und zu drehen.</strong></a><br />
      <sub><strong>@javilopen</strong> · 🎬 · ❤️ 367 · <a href="https://x.com/i/status/2130409338678440205">Beitrag</a> · <a href="./cases/javilopen-440205.md">Details (EN)</a></sub>
    </td>
  </tr>
</table>

## Charaktere, Live2D & VTuber-Rigging

> [!TIP]
> Verwandle extrahierte Charakter-Teile in einen Live-Avatar: Probiere [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) oder [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers).

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/rickye55-047455.md"><img src="./assets/thumbs/rickye55-047455.jpg" alt="Nano Banana 3 layer decomposition: Zerlegt einen Charakter in 2 API-Calls (~1 $, 3 Min.) in 17 RGBA-Ebenen für 2.5D-Auto-Riggin… (@rickye55)" width="100%" /></a><br />
      <a href="./cases/rickye55-047455.md"><strong>Zerlegt einen Charakter in 2 API-Calls (~1 $, 3 Min.) in 17 RGBA-Ebenen für 2.5D-Auto-Rigging.</strong></a><br />
      <sub><strong>@rickye55</strong> · 🎬 · ❤️ 1.3K · 17 layers · <a href="https://x.com/i/status/2130463088210047455">Beitrag</a> · <a href="./cases/rickye55-047455.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/iamai-omni-592842.md"><img src="./assets/thumbs/iamai-omni-592842.jpg" alt="Nano Banana 3 layer decomposition: Das Open-Source-Tool KomaRig zerlegt eine flache Illustration in 10 RGBA-Teile für 2D-Live… (@iamai_omni)" width="100%" /></a><br />
      <a href="./cases/iamai-omni-592842.md"><strong>Das Open-Source-Tool KomaRig zerlegt eine flache Illustration in 10 RGBA-Teile für 2D-Live2D-Rigging.</strong></a><br />
      <sub><strong>@iamai_omni</strong> · 🖼️ · ❤️ 417 · <a href="https://x.com/i/status/2130515288827592842">Beitrag</a> · <a href="./cases/iamai-omni-592842.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/sonic0828-856208.md"><img src="./assets/thumbs/sonic0828-856208.jpg" alt="Nano Banana 3 layer decomposition: Zerlegt eine Anime-Illustration in unabhängige Teile und baut daraus ein 165-FPS-Live2D-Rig… (@sonic0828)" width="100%" /></a><br />
      <a href="./cases/sonic0828-856208.md"><strong>Zerlegt eine Anime-Illustration in unabhängige Teile und baut daraus ein 165-FPS-Live2D-Rig in Antigravity.</strong></a><br />
      <sub><strong>@sonic0828</strong> · 🎬 · ❤️ 320 · <a href="https://x.com/i/status/2130490442617856208">Beitrag</a> · <a href="./cases/sonic0828-856208.md">Details (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/misakagogogo-179347.md"><img src="./assets/thumbs/misakagogogo-179347.jpg" alt="Nano Banana 3 layer decomposition: Zerlegt ein Character Sheet in ein 47-teiliges Rig für ein Zero-SDK-WebGL2-Live2D-Studio… (@misakagogogo)" width="100%" /></a><br />
      <a href="./cases/misakagogogo-179347.md"><strong>Zerlegt ein Character Sheet in ein 47-teiliges Rig für ein Zero-SDK-WebGL2-Live2D-Studio mit ARKit-Tracking.</strong></a><br />
      <sub><strong>@misakagogogo</strong> · 🎬 · ❤️ 272 · 47-part rig · <a href="https://x.com/i/status/2130546112713179347">Beitrag</a> · <a href="./cases/misakagogogo-179347.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/momotomo1-584113.md"><img src="./assets/thumbs/momotomo1-584113.jpg" alt="Nano Banana 3 layer decomposition: Generiert per API 14 Teile auf #FF00FF-Magenta, gekeyt in eine 18-Ebenen-Live2D-PSD mit Pyt… (@momotomo1)" width="100%" /></a><br />
      <a href="./cases/momotomo1-584113.md"><strong>Generiert per API 14 Teile auf #FF00FF-Magenta, gekeyt in eine 18-Ebenen-Live2D-PSD mit Python-Animation.</strong></a><br />
      <sub><strong>@momotomo1</strong> · 🎬 · ❤️ 260 · 18 layers · <a href="https://x.com/i/status/2130579862339584113">Beitrag</a> · <a href="./cases/momotomo1-584113.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/tetumemo-809204.md"><img src="./assets/thumbs/tetumemo-809204.jpg" alt="Nano Banana 3 layer decomposition: Verwandelt eine Anime-Catgirl-Illustration allein über Gemini Task (ohne API) in einen Live2… (@tetumemo)" width="100%" /></a><br />
      <a href="./cases/tetumemo-809204.md"><strong>Verwandelt eine Anime-Catgirl-Illustration allein über Gemini Task (ohne API) in einen Live2D-ähnlichen Avata…</strong></a><br />
      <sub><strong>@tetumemo</strong> · 🎬 · ❤️ 65 · <a href="https://x.com/i/status/2130472724711809204">Beitrag</a> · <a href="./cases/tetumemo-809204.md">Details (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/kumi0708-505825.md"><img src="./assets/thumbs/kumi0708-505825.jpg" alt="Nano Banana 3 layer decomposition: Open-Source-WebGL-Live2D-Viewer mit NB3-Ebenentrennung, FFT-Platzierung und Federphysik (ohn… (@kumi0708)" width="100%" /></a><br />
      <a href="./cases/kumi0708-505825.md"><strong>Open-Source-WebGL-Live2D-Viewer mit NB3-Ebenentrennung, FFT-Platzierung und Federphysik (ohne SDK).</strong></a><br />
      <sub><strong>@kumi0708</strong> · 🎬 · ❤️ 62 · <a href="https://x.com/i/status/2130554834600505825">Beitrag</a> · <a href="./cases/kumi0708-505825.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/geekcatx-843025.md"><img src="./assets/thumbs/geekcatx-843025.jpg" alt="Nano Banana 3 layer decomposition: Zerlegt eine Illustration in 16 Teile für einen 120-FPS-WebGL-Live2D-Viewer mit Stencil-Auge… (@GeekCatX)" width="100%" /></a><br />
      <a href="./cases/geekcatx-843025.md"><strong>Zerlegt eine Illustration in 16 Teile für einen 120-FPS-WebGL-Live2D-Viewer mit Stencil-Augenmasken.</strong></a><br />
      <sub><strong>@GeekCatX</strong> · 🎬 · 16 layers · <a href="https://x.com/i/status/2130587677577843025">Beitrag</a> · <a href="./cases/geekcatx-843025.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/evanpunk2077-846843.md"><img src="./assets/thumbs/evanpunk2077-846843.jpg" alt="Nano Banana 3 layer decomposition: Live2D-Pipeline ohne manuelle Arbeit: zerlegt und inpaintet ein Wal-Maskottchen automati… (@evanpunk2077)" width="100%" /></a><br />
      <a href="./cases/evanpunk2077-846843.md"><strong>Live2D-Pipeline ohne manuelle Arbeit: zerlegt und inpaintet ein Wal-Maskottchen automatisch zu einem interakt…</strong></a><br />
      <sub><strong>@evanpunk2077</strong> · 🎬 · <a href="https://x.com/i/status/2130585240984846843">Beitrag</a> · <a href="./cases/evanpunk2077-846843.md">Details (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/jaciezyt-415445.md"><img src="./assets/thumbs/jaciezyt-415445.jpg" alt="Nano Banana 3 layer decomposition: Generiert ein einzelnes Multi-Layer-SVG mit 6 Z-sortierten 1024px-RGBA-Ebenen für 2.5D-Kopfd… (@Jaciezyt)" width="100%" /></a><br />
      <a href="./cases/jaciezyt-415445.md"><strong>Generiert ein einzelnes Multi-Layer-SVG mit 6 Z-sortierten 1024px-RGBA-Ebenen für 2.5D-Kopfdreh-Rigging.</strong></a><br />
      <sub><strong>@Jaciezyt</strong> · 🖼️ · <a href="https://x.com/i/status/2130598891368415445">Beitrag</a> · <a href="./cases/jaciezyt-415445.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/qlovedudu-988608.md"><img src="./assets/thumbs/qlovedudu-988608.jpg" alt="Nano Banana 3 layer decomposition: Open-Source-WebGL-App ohne Abhängigkeiten im Dual-Modus: Live2D-Physik plus eine 9-Ebenen-3… (@QloveDudu)" width="100%" /></a><br />
      <a href="./cases/qlovedudu-988608.md"><strong>Open-Source-WebGL-App ohne Abhängigkeiten im Dual-Modus: Live2D-Physik plus eine 9-Ebenen-3D-Röntgenschnittan…</strong></a><br />
      <sub><strong>@QloveDudu</strong> · 🎬 · 9 layers · <a href="https://x.com/i/status/2130541356023988608">Beitrag</a> · <a href="./cases/qlovedudu-988608.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/densitylucky-828657.md"><img src="./assets/thumbs/densitylucky-828657.jpg" alt="Nano Banana 3 layer decomposition: Generiert 4-Frame-1024x256-RGBA-Sprite-Sheets plus JSON-Atlanten aus Fotos (~0,0336 $ pr… (@Densitylucky)" width="100%" /></a><br />
      <a href="./cases/densitylucky-828657.md"><strong>Generiert 4-Frame-1024x256-RGBA-Sprite-Sheets plus JSON-Atlanten aus Fotos (~0,0336 $ pro 1K-Bild).</strong></a><br />
      <sub><strong>@Densitylucky</strong> · 🎬 · <a href="https://x.com/i/status/2130557809435828657">Beitrag</a> · <a href="./cases/densitylucky-828657.md">Details (EN)</a></sub>
    </td>
  </tr>
</table>

## Poster, E-Commerce & Design-Ebenen

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/javilopen-440205.md"><img src="./assets/thumbs/javilopen-440205.jpg" alt="Nano Banana 3 layer decomposition: Zerlegt eine Produktverpackung in transparente Ebenen, um aufgedruckte Grafiken auszuwählen… (@javilopen)" width="100%" /></a><br />
      <a href="./cases/javilopen-440205.md"><strong>Zerlegt eine Produktverpackung in transparente Ebenen, um aufgedruckte Grafiken auszuwählen und zu drehen.</strong></a><br />
      <sub><strong>@javilopen</strong> · 🎬 · ❤️ 367 · <a href="https://x.com/i/status/2130409338678440205">Beitrag</a> · <a href="./cases/javilopen-440205.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/themattberman-187577.md"><img src="./assets/thumbs/themattberman-187577.jpg" alt="Nano Banana 3 layer decomposition: Zerlegt ein Werbeplakat in einen ziehbaren Figma-Ebenenbaum mit Figuren, Requisiten und… (@TheMattBerman)" width="100%" /></a><br />
      <a href="./cases/themattberman-187577.md"><strong>Zerlegt ein Werbeplakat in einen ziehbaren Figma-Ebenenbaum mit Figuren, Requisiten und rekonstruiertem Hinte…</strong></a><br />
      <sub><strong>@TheMattBerman</strong> · 🎬 · ❤️ 133 · <a href="https://x.com/i/status/2130445397961187577">Beitrag</a> · <a href="./cases/themattberman-187577.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/egao-dene-932356.md"><img src="./assets/thumbs/egao-dene-932356.jpg" alt="Nano Banana 3 layer decomposition: 4-Turn-Werbetest: fixiert #EA580C-Farben und 1817x2272-Figma-Canvas-Ausrichtung, stuft GIFs… (@egao_dene)" width="100%" /></a><br />
      <a href="./cases/egao-dene-932356.md"><strong>4-Turn-Werbetest: fixiert #EA580C-Farben und 1817x2272-Figma-Canvas-Ausrichtung, stuft GIFs aber auf 360p her…</strong></a><br />
      <sub><strong>@egao_dene</strong> · 🎬 · <a href="https://x.com/i/status/2130518469166932356">Beitrag</a> · <a href="./cases/egao-dene-932356.md">Details (EN)</a></sub>
    </td>
  </tr>
</table>

## 2.5D-, 3D-Szenen & Spielumgebungen

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/koraykv-934543.md"><img src="./assets/thumbs/koraykv-934543.jpg" alt="Nano Banana 3 layer decomposition: Trennt eine Parkszene in 5 Tiefenebenen für Bogen-Isolierung, Relighting und Tiefen-Neuanordn… (@koraykv)" width="100%" /></a><br />
      <a href="./cases/koraykv-934543.md"><strong>Trennt eine Parkszene in 5 Tiefenebenen für Bogen-Isolierung, Relighting und Tiefen-Neuanordnung.</strong></a><br />
      <sub><strong>@koraykv</strong> · 🎬 · ❤️ 701 · 5 layers · <a href="https://x.com/i/status/2130359160021934543">Beitrag</a> · <a href="./cases/koraykv-934543.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nateherk-121108.md"><img src="./assets/thumbs/nateherk-121108.jpg" alt="Nano Banana 3 layer decomposition: Zerlegt ein Produktfoto in Ebenen, die Claude zu einem mehrschichtigen Scroll-Parallax-Webde… (@nateherk)" width="100%" /></a><br />
      <a href="./cases/nateherk-121108.md"><strong>Zerlegt ein Produktfoto in Ebenen, die Claude zu einem mehrschichtigen Scroll-Parallax-Webdesign stapelt.</strong></a><br />
      <sub><strong>@nateherk</strong> · 🎬 · ❤️ 218 · <a href="https://x.com/i/status/2130460840231121108">Beitrag</a> · <a href="./cases/nateherk-121108.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/sunset-evm-609756.md"><img src="./assets/thumbs/sunset-evm-609756.jpg" alt="Nano Banana 3 layer decomposition: Generiert pixelgenau ausgerichtete Ebenen, Tiefen- und Normal-Maps für 60-FPS-Browser-Raym… (@sunset_evm)" width="100%" /></a><br />
      <a href="./cases/sunset-evm-609756.md"><strong>Generiert pixelgenau ausgerichtete Ebenen, Tiefen- und Normal-Maps für 60-FPS-Browser-Raymarching-Relighting.</strong></a><br />
      <sub><strong>@sunset_evm</strong> · 🎬 · ❤️ 129 · <a href="https://x.com/i/status/2130439988055609756">Beitrag</a> · <a href="./cases/sunset-evm-609756.md">Details (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/davidpham-vh-558372.md"><img src="./assets/thumbs/davidpham-vh-558372.jpg" alt="Nano Banana 3 layer decomposition: Baut eine mehrschichtige Parallax-Szene auf, bei der jede Ebene über NB3 als transparent… (@davidpham_vh)" width="100%" /></a><br />
      <a href="./cases/davidpham-vh-558372.md"><strong>Baut eine mehrschichtige Parallax-Szene auf, bei der jede Ebene über NB3 als transparentes Bild exportiert wi…</strong></a><br />
      <sub><strong>@davidpham_vh</strong> · 🎬 · <a href="https://x.com/i/status/2130427067355558372">Beitrag</a> · <a href="./cases/davidpham-vh-558372.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/alpha-cat-726773.md"><img src="./assets/thumbs/alpha-cat-726773.jpg" alt="Nano Banana 3 layer decomposition: Erstellt ein gelayertes 3D-Push-in-Video mit graduellem Vordergrund-Bokeh-Defokus mithilfe… (@Alpha_Cat)" width="100%" /></a><br />
      <a href="./cases/alpha-cat-726773.md"><strong>Erstellt ein gelayertes 3D-Push-in-Video mit graduellem Vordergrund-Bokeh-Defokus mithilfe von NB3-Tiefeneben…</strong></a><br />
      <sub><strong>@Alpha_Cat</strong> · 🎬 · <a href="https://x.com/i/status/2130377869402726773">Beitrag</a> · <a href="./cases/alpha-cat-726773.md">Details (EN)</a></sub>
    </td>
    <td width="33%"></td>
  </tr>
</table>

## Ebenen-Techniken, Demos & Workflows

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googledeepmind-845824.md"><img src="./assets/thumbs/googledeepmind-845824.jpg" alt="Nano Banana 3 layer decomposition: Launch-Demo von GoogleDeepMind: Objekte isolieren, Szenen in Ebenen zerlegen und Alpha… (@GoogleDeepMind)" width="100%" /></a><br />
      <a href="./cases/googledeepmind-845824.md"><strong>Launch-Demo von GoogleDeepMind: Objekte isolieren, Szenen in Ebenen zerlegen und Alpha-Hintergründe exportier…</strong></a><br />
      <sub><strong>@GoogleDeepMind</strong> · 🎬 · ❤️ 33.8K · <a href="https://x.com/i/status/2130347348953845824">Beitrag</a> · <a href="./cases/googledeepmind-845824.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googleai-088108.md"><img src="./assets/thumbs/googleai-088108.jpg" alt="Nano Banana 3 layer decomposition: Zerlegt flache Bilder in Hintergrund-, Objekt- und Textebenen mit Inpainting, SVG sowie HEX-… (@GoogleAI)" width="100%" /></a><br />
      <a href="./cases/googleai-088108.md"><strong>Zerlegt flache Bilder in Hintergrund-, Objekt- und Textebenen mit Inpainting, SVG sowie HEX-/Font-Kontrolle.</strong></a><br />
      <sub><strong>@GoogleAI</strong> · 🎬 · ❤️ 1.6K · <a href="https://x.com/i/status/2130347339936088108">Beitrag</a> · <a href="./cases/googleai-088108.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googledevs-170655.md"><img src="./assets/thumbs/googledevs-170655.jpg" alt="Nano Banana 3 layer decomposition: Zeigt Bild in Ebenen zerlegen, Hard Masks, Live-SVG und einen Sketch-to-Blender-3D-Lampen-… (@googledevs)" width="100%" /></a><br />
      <a href="./cases/googledevs-170655.md"><strong>Zeigt Bild in Ebenen zerlegen, Hard Masks, Live-SVG und einen Sketch-to-Blender-3D-Lampen-Workflow.</strong></a><br />
      <sub><strong>@googledevs</strong> · 🎬 · ❤️ 569 · <a href="https://x.com/i/status/2130347734054170655">Beitrag</a> · <a href="./cases/googledevs-170655.md">Details (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/higgsfield-858828.md"><img src="./assets/thumbs/higgsfield-858828.jpg" alt="Nano Banana 3 layer decomposition: Higgsfield-Integrationsdemo: Ebenenaufteilung, Masken, Transparenz und HEX-/Font-Bearbeitu… (@higgsfield)" width="100%" /></a><br />
      <a href="./cases/higgsfield-858828.md"><strong>Higgsfield-Integrationsdemo: Ebenenaufteilung, Masken, Transparenz und HEX-/Font-Bearbeitung.</strong></a><br />
      <sub><strong>@higgsfield</strong> · 🎬 · ❤️ 560 · <a href="https://x.com/i/status/2130476090015858828">Beitrag</a> · <a href="./cases/higgsfield-858828.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/photonstorm-390559.md"><img src="./assets/thumbs/photonstorm-390559.jpg" alt="Nano Banana 3 layer decomposition: 475 Game-Art-Tests zu 20-Ebenen-Isolierung mit Inpainting, Alpha-PNGs, gelayertem SVG und… (@photonstorm)" width="100%" /></a><br />
      <a href="./cases/photonstorm-390559.md"><strong>475 Game-Art-Tests zu 20-Ebenen-Isolierung mit Inpainting, Alpha-PNGs, gelayertem SVG und UV-Maps.</strong></a><br />
      <sub><strong>@photonstorm</strong> · 🎬 · ❤️ 303 · 20 layers · <a href="https://x.com/i/status/2130348942789390559">Beitrag</a> · <a href="./cases/photonstorm-390559.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/lloydhightower-540252.md"><img src="./assets/thumbs/lloydhightower-540252.jpg" alt="Nano Banana 3 layer decomposition: Wandelt ein flaches Fußballfoto in pixelgenau ausgerichtete transparente Ebenen mit sa… (@lloydhightower)" width="100%" /></a><br />
      <a href="./cases/lloydhightower-540252.md"><strong>Wandelt ein flaches Fußballfoto in pixelgenau ausgerichtete transparente Ebenen mit sauberem Hintergrund-Fill…</strong></a><br />
      <sub><strong>@lloydhightower</strong> · 🎬 · ❤️ 254 · <a href="https://x.com/i/status/2130355747955540252">Beitrag</a> · <a href="./cases/lloydhightower-540252.md">Details (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googlecloudtech-866778.md"><img src="./assets/thumbs/googlecloudtech-866778.jpg" alt="Nano Banana 3 layer decomposition: Google-Cloud-API-Guide zu 3-Ebenen-SVG-Zerlegung, transparenten PNGs und maskenbasier… (@GoogleCloudTech)" width="100%" /></a><br />
      <a href="./cases/googlecloudtech-866778.md"><strong>Google-Cloud-API-Guide zu 3-Ebenen-SVG-Zerlegung, transparenten PNGs und maskenbasierten Bearbeitungen.</strong></a><br />
      <sub><strong>@GoogleCloudTech</strong> · 🖼️ · ❤️ 240 · <a href="https://x.com/i/status/2130346683296866778">Beitrag</a> · <a href="./cases/googlecloudtech-866778.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nikhilbhima-375457.md"><img src="./assets/thumbs/nikhilbhima-375457.jpg" alt="Nano Banana 3 layer decomposition: Zerlegt eine Straßenszene in Tokio in isolierte Objektebenen mit transparentem Hintergrun… (@nikhilbhima)" width="100%" /></a><br />
      <a href="./cases/nikhilbhima-375457.md"><strong>Zerlegt eine Straßenszene in Tokio in isolierte Objektebenen mit transparentem Hintergrund.</strong></a><br />
      <sub><strong>@nikhilbhima</strong> · 🎬 · ❤️ 190 · <a href="https://x.com/i/status/2130391816323375457">Beitrag</a> · <a href="./cases/nikhilbhima-375457.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/kristofcreative-081189.md"><img src="./assets/thumbs/kristofcreative-081189.jpg" alt="Nano Banana 3 layer decomposition: Generiert ein Bild und führt im Editor direkt „convert to layers“ für eine Mehrebenen… (@kristofcreative)" width="100%" /></a><br />
      <a href="./cases/kristofcreative-081189.md"><strong>Generiert ein Bild und führt im Editor direkt „convert to layers“ für eine Mehrebenen-Trennung aus.</strong></a><br />
      <sub><strong>@kristofcreative</strong> · 🎬 · ❤️ 182 · <a href="https://x.com/i/status/2130387448912081189">Beitrag</a> · <a href="./cases/kristofcreative-081189.md">Details (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/chanduthota-686676.md"><img src="./assets/thumbs/chanduthota-686676.jpg" alt="Nano Banana 3 layer decomposition: Integriert NB3-Ebenentrennung und Einzelelement-Bearbeitung in Google Pics, Docs, Slides… (@ChanduThota)" width="100%" /></a><br />
      <a href="./cases/chanduthota-686676.md"><strong>Integriert NB3-Ebenentrennung und Einzelelement-Bearbeitung in Google Pics, Docs, Slides und Drive.</strong></a><br />
      <sub><strong>@ChanduThota</strong> · 🎬 · ❤️ 138 · <a href="https://x.com/i/status/2130352171971686676">Beitrag</a> · <a href="./cases/chanduthota-686676.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/crlaze-979384.md"><img src="./assets/thumbs/crlaze-979384.jpg" alt="Nano Banana 3 layer decomposition: 12-Feature-Showcase zu 3–6 ausgerichteten PNG-Ebenen, Tiefenkarten, Hard Masks, Cutouts und ge… (@crlaze)" width="100%" /></a><br />
      <a href="./cases/crlaze-979384.md"><strong>12-Feature-Showcase zu 3–6 ausgerichteten PNG-Ebenen, Tiefenkarten, Hard Masks, Cutouts und gelayertem SVG.</strong></a><br />
      <sub><strong>@crlaze</strong> · 🎬 · ❤️ 102 · 3–6 aligned PNG layers · <a href="https://x.com/i/status/2130365831267979384">Beitrag</a> · <a href="./cases/crlaze-979384.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/direkturcrypto-638301.md"><img src="./assets/thumbs/direkturcrypto-638301.jpg" alt="Nano Banana 3 layer decomposition: Free-Tier-Test: färbt ein Fahrrad um, behält Poster-Schriften bei und exportiert trans… (@direkturcrypto)" width="100%" /></a><br />
      <a href="./cases/direkturcrypto-638301.md"><strong>Free-Tier-Test: färbt ein Fahrrad um, behält Poster-Schriften bei und exportiert transparente PNG-Ebenen (ink…</strong></a><br />
      <sub><strong>@direkturcrypto</strong> · 🎬 · ❤️ 90 · <a href="https://x.com/i/status/2130371686025638301">Beitrag</a> · <a href="./cases/direkturcrypto-638301.md">Details (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/jackwoth98-064309.md"><img src="./assets/thumbs/jackwoth98-064309.jpg" alt="Nano Banana 3 layer decomposition: Launch-Demo mit Fokus auf native Transparenz, Ebenentrennung, Cutouts, Hard Masks und gela… (@JackWoth98)" width="100%" /></a><br />
      <a href="./cases/jackwoth98-064309.md"><strong>Launch-Demo mit Fokus auf native Transparenz, Ebenentrennung, Cutouts, Hard Masks und gelayerte SVGs.</strong></a><br />
      <sub><strong>@JackWoth98</strong> · 🎬 · ❤️ 80 · <a href="https://x.com/i/status/2130349651828064309">Beitrag</a> · <a href="./cases/jackwoth98-064309.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/jangxiin-521376.md"><img src="./assets/thumbs/jangxiin-521376.jpg" alt="Nano Banana 3 layer decomposition: Nutzt handschriftliche Kritzel-Annotationen auf dem Himmel eines Riesenrads für gezielte Ebe… (@JangXiin)" width="100%" /></a><br />
      <a href="./cases/jangxiin-521376.md"><strong>Nutzt handschriftliche Kritzel-Annotationen auf dem Himmel eines Riesenrads für gezielte Ebenenbearbeitungen.</strong></a><br />
      <sub><strong>@JangXiin</strong> · 🖼️ · <a href="https://x.com/i/status/2130550865463521376">Beitrag</a> · <a href="./cases/jangxiin-521376.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/direkturcrypto-187637.md"><img src="./assets/thumbs/direkturcrypto-187637.jpg" alt="Nano Banana 3 layer decomposition: 2-Minuten-Walkthrough im Google Free Tier: Objekte umfärben, Text tauschen und transpa… (@direkturcrypto)" width="100%" /></a><br />
      <a href="./cases/direkturcrypto-187637.md"><strong>2-Minuten-Walkthrough im Google Free Tier: Objekte umfärben, Text tauschen und transparente Ebenen exportiere…</strong></a><br />
      <sub><strong>@direkturcrypto</strong> · 🎬 · <a href="https://x.com/i/status/2130443304777187637">Beitrag</a> · <a href="./cases/direkturcrypto-187637.md">Details (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/yangleiocx3-987061.md"><img src="./assets/thumbs/yangleiocx3-987061.jpg" alt="Nano Banana 3 layer decomposition: Benchmark von 4 Modellen bei der 7-Ebenen-Zerlegung von „Die große Welle“; nur NB3 liefer… (@yangleiocx3)" width="100%" /></a><br />
      <a href="./cases/yangleiocx3-987061.md"><strong>Benchmark von 4 Modellen bei der 7-Ebenen-Zerlegung von „Die große Welle“; nur NB3 liefert 7 echte 2K-Alpha-P…</strong></a><br />
      <sub><strong>@yangleiocx3</strong> · 🎬 · 7 layers · <a href="https://x.com/i/status/2130518218468987061">Beitrag</a> · <a href="./cases/yangleiocx3-987061.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/survivors492814-725915.md"><img src="./assets/thumbs/survivors492814-725915.jpg" alt="Nano Banana 3 layer decomposition: NB3 + Neon Demo mit Ein-Klick-Ebenentrennung, Hintergrund-Inpainting, 8K-Upscale und… (@Survivors492814)" width="100%" /></a><br />
      <a href="./cases/survivors492814-725915.md"><strong>NB3 + Neon Demo mit Ein-Klick-Ebenentrennung, Hintergrund-Inpainting, 8K-Upscale und gelayertem SVG.</strong></a><br />
      <sub><strong>@Survivors492814</strong> · 🎬 · <a href="https://x.com/i/status/2130463308486725915">Beitrag</a> · <a href="./cases/survivors492814-725915.md">Details (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/dextune-609663.md"><img src="./assets/thumbs/dextune-609663.jpg" alt="Nano Banana 3 layer decomposition: Open-Source-Starter-Repo (TS, Python, REST) für Ebenenaufteilung, gelayerte SVGs, Masken und… (@dextune)" width="100%" /></a><br />
      <a href="./cases/dextune-609663.md"><strong>Open-Source-Starter-Repo (TS, Python, REST) für Ebenenaufteilung, gelayerte SVGs, Masken und 8K.</strong></a><br />
      <sub><strong>@dextune</strong> · 🖼️ · <a href="https://x.com/i/status/2130520313104609663">Beitrag</a> · <a href="./cases/dextune-609663.md">Details (EN)</a></sub>
    </td>
  </tr>
</table>

## Open-Source-Tools für Ebenenaufteilung & Live-Demos

| Projekt | Kategorie | Stars | Live-Demo | Funktion |
| --- | --- | ---: | --- | --- |
| [scumble-app/scumble](https://github.com/scumble-app/scumble) | `editor_studio` | 195 | [Demo](https://scumble-app.github.io/scumble/) | Open-Source-Desktop-KI-Inpainting-Editor, der jede Bearbeitung in eine farblich abgestimmte Ebene mit PSD-Export verwandelt. |
| [xikhar/playbanana3](https://github.com/xikhar/playbanana3) | `3d_scene` | 113 | [Demo](https://xikhar.github.io/playbanana3/) | Browserbasierter 3D-Szenen-Rekonstruktor auf Basis von Nano-Banana-3-Tiefen-, Normal-, Segment- und Hintergrund-Maps. |
| [VITASID57/nanobanana3-live2d-playground](https://github.com/VITASID57/nanobanana3-live2d-playground) | `live2d_character` | 5 | [Demo](https://vitasid57.github.io/nanobanana3-live2d-playground/) | WebGL-Live2D- und 9-Ebenen-3D-Kristallanatomie-Playground ohne Abhängigkeiten, angetrieben von NB3-RGBA-Ebenen. |
| [BAIKEMARK/happy-figure-edit](https://github.com/BAIKEMARK/happy-figure-edit) | `svg_pptx_design` | 4 | — | Entkoppelt gelayerte wissenschaftliche KI-Diagramme in editierbare SVG-/PPTX-Decks mit resvg-Pixel-Diff-QA. |
| [MaximeRivest/spritecraftai](https://github.com/MaximeRivest/spritecraftai) | `game_sprite` | 3 | [Demo](https://ai.studio/apps/drive/12nR48PbPJvf1xlx0ienBo15UqCxRoxv5) | AI-Studio-App zur One-Shot-Generierung animierter Game-Sprite-GIFs mit Nano Banana 3. |
| [CodingCatDev/nano-banana-3-layers-starter](https://github.com/CodingCatDev/nano-banana-3-layers-starter) | `sdk_starter` | 2 | — | Lauffähiger TypeScript-, Python- und REST-Starter für NB3-RGBA-Ebenen, SVGs, Masken und 8K. |
| [fanhhh1103/nano-banana-3-live2d-rig](https://github.com/fanhhh1103/nano-banana-3-live2d-rig) | `live2d_character` | 1 | — | 25-teiliger RGBA-Charakter-Extraktor und WebGL2-Live2D-Viewer mit verformbarem Mesh-Rig ohne Abhängigkeiten. |
| [harslan/alight](https://github.com/harslan/alight) | `3d_scene` | 1 | — | FastAPI- und Three.js-App, die flache 2D-Bilder über NB3-Maps in neu beleuchtbare 2.5D-Szenen verwandelt. |
| [machina-exm/banana-studio](https://github.com/machina-exm/banana-studio) | `editor_studio` | 1 | — | Lokale NB3-Workbench ohne Build-Schritt mit Spatial Canvas, Node-Workflows, Layer Studio und Sprite-Game. |
| [10291124jcjc-dotcom/interactive-ecard-studio-skill](https://github.com/10291124jcjc-dotcom/interactive-ecard-studio-skill) | `svg_pptx_design` | 0 | — | Antigravity-Skill zur Generierung interaktiver E-Cards ohne Backend aus transparenten NB3-Illustrationen. |
| [KaishuShito/tactile-tech-slides](https://github.com/KaishuShito/tactile-tech-slides) | `svg_pptx_design` | 0 | — | Agent-Skill zur Erstellung taktiler 16:9-HTML-Tech-Präsentationsfolien mit transparenten NB3-PNG-Cutouts. |
| [dominonotesexpert/hd2d-nano-banana-3-pipeline](https://github.com/dominonotesexpert/hd2d-nano-banana-3-pipeline) | `3d_scene` | 0 | [Demo](https://dominonotesexpert.github.io/hd2d-nano-banana-3-pipeline/) | Pipeline zur Umwandlung einzelner 2D-Konzepte in 5-Ebenen-HD-2D-Szenen für Godot 4 und WebGL2. |

## Kopierfertige Prompt-Rezepte für Ebenen

Klappe eine der folgenden Vorlagen auf, um den einsatzbereiten Prompt zu kopieren:

<details>
<summary><strong>1. Poster- &amp; E-Commerce-4-Ebenen-Zerlegung (Z-Order + Hintergrund-Inpainting)</strong></summary>

```text
Decompose this image into 4 separate full-canvas registered layers in strict back-to-front Z-order, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer):
(Layer 0 - Background) the clean, fully inpainted background environment with all foreground products, subjects, shadows cast by them, and typography completely removed;
(Layer 1 - Midground Prop) the secondary props or studio pedestal isolated at their exact original position and size on a transparent background;
(Layer 2 - Hero Subject) the primary product/subject isolated at its exact original position and size on a transparent background with crisp, non-fringed edges;
(Layer 3 - Foreground Typography) all headline text, badges, and callout lettering isolated at their exact original position and size on a transparent background.
```

</details>

<details>
<summary><strong>2. Anime- &amp; VTuber-Charakter RGBA-Teilezerlegung (Live2D-Ready)</strong></summary>

```text
From the exact same 2K character portrait, perform in-place RGBA layer splitting while keeping every anatomical landmark pixel-locked to the original coordinates:
1. Extract the bare clean face base (eggshell head + solid neck) with front bangs, side locks, eyebrows, eyes, and mouth completely removed and skin cleanly inpainted. Extend the solid opaque neck cylinder upward by ~50px behind the jawline—DO NOT fade or feather the top neck edge to semi-transparent.
2. Extract the closed-eye state layer at the exact same eye coordinates: hand-painted closed upper eyelids with slightly upturned cat-eye lashes on a transparent background (for cross-fading over open eyes).
3. Extract the front bangs and twin-tails/back hair as separate full-canvas transparent RGBA layers, cleanly inpainting the occluded shoulders and forehead behind them.
4. Keep all edges sharp and despill-clean; do not add drop shadows, glow halos, or checkerboard patterns.
```

</details>

<details>
<summary><strong>3. Gelayertes editierbares SVG mit Live-Text &amp; HEX-Lock</strong></summary>

```text
Create a minimalist vector graphic poster with clean grouped SVG layers and live editable <text> elements (do not convert text to outlined paths):
- Background layer: solid #0F172A deep navy canvas with subtle geometric grid lines in #1E293B.
- Illustration layer: bold geometric centerpiece using strictly the exact HEX palette #7C3AED (primary accent), #F59E0B (highlight), and #F8FAFC (linework).
- Typography layer: render the exact quoted headline "PARIS JAZZ 2026" in clean geometric sans-serif font (e.g., Inter or Futura Bold) in #F8FAFC, and subtitle "LIVE AT LE DUC" in #94A3B8.
Ensure clean vector grouping by semantic layer with zero raster textures, zero photographic gradients, and high contrast.
```

</details>

<details>
<summary><strong>4. Sauberer transparenter PNG-Cutout &amp; 2D-Game-Sprite</strong></summary>

```text
A crisp 2D pixel-art side-scrolling hero character in an idle stance, facing right, wearing a cyan-trimmed dark tactical coat with a glowing amber visor. Clean silhouette, sharp pixel-aligned outer edges, consistent studio lighting from upper-left, isolated subject only.
```

</details>

Vollständige API-Parameter und Fallstricke: [data/layering-recipes.de.md](./data/layering-recipes.de.md)

## Häufig gestellte Fragen (FAQ)

### Wie funktioniert es, ein Bild mit KI in Ebenen zu zerlegen mit Nano Banana 3 (`gemini-nano-banana-3`)?

Ein flaches Bild lässt sich in 3 bis 6 pixelgenau ausgerichtete RGBA-PNG-Ebenen in voller Leinwandgröße aufteilen, sortiert in Z-Reihenfolge von hinten nach vorn (Ebene 0 als sauber per Inpainting ergänzter Hintergrund, darüber transparente Vordergrundobjekte und Texte). Für optimale Ergebnisse empfiehlt sich `thinking_level: "high"`.

### Wie teile ich eine Anime-Figur mit Nano Banana 3 in Live2D- / VTuber-Ebenen auf?

Nutzen Sie die 2K-Auflösung mit positionsgetreuer RGBA-Teileaufteilung (Gesichtsbasis mit ~50px solider Halsverlängerung, separate Ebene für geschlossene Augen sowie getrennter Pony und Hinterkopf-Haare). Community-Demos teilen 10–25+ Teile (bis zu 47 Einzelteile) für WebGL-Live2D-Rigging auf. Ihre fertigen Teile lassen sich direkt mit [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) und [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) animieren.

### Wie erzeuge ich ein echtes transparentes PNG ohne falsches Schachbrettmuster?

Setzen Sie die API-Parameter `response_format.background: "transparent"` und `mime_type: "image/png"`. Verwenden Sie im Prompt niemals Begriffe wie `checkerboard`, `transparent grid` oder `white background`, da das Modell sonst sichtbare Raster zeichnet oder weiße Ränder hinterlässt.

### Kann Nano Banana 3 editierbare SVG-Ebenen oder PSD- / PPTX-Dateien exportieren?

Für editierbare Vektorgrafiken nutzen Sie `task: "svg_layering"` in einem Durchgang (liefert gruppierte SVG-Ebenen mit echten `<text>`-Knoten und exakten `#HEX`-Farbwerten). Für PSD- oder bearbeitbare PPTX-Dateien kombinieren Sie die RGBA-Ebenen von NB3 mit den oben genannten Open-Source-Tools wie `scumble-app/scumble` (PSD) und `BAIKEMARK/happy-figure-edit` (SVG/PPTX).

### Welche Auflösung und API-Kosten sind zu erwarten, wenn man ein Bild in Ebenen aufteilt mit Nano Banana 3?

Unterstützt werden native 1K- und 2K-Generierung sowie Upscaling auf bis zu 4K/8K über `task: "upscale"` ohne Text-Prompt. Google hat für 1K dieselbe Preisstufe wie bei Nano Banana 2.1 angekündigt; Community-API-Benchmarks nennen ~$0.0336 pro 1K-Bild und rund ~$1 gesamt für eine mehrstufige 2K-Charakteraufteilung in 17 Ebenen.

## Offizielle Google-Referenzen

- [Gemini Nano Banana 3 Model Card](https://aistudio.google.com/docs/models/gemini-nano-banana-3) — Offizielle AI-Studio-Model-Card mit Dokumentation zu Fähigkeiten, Limits und Preisen von gemini-nano-banana-3.
- [Gemini API Leitfaden zur Bildgenerierung](https://aistudio.google.com/docs/image-generation) — Offizielle Gemini-API-Dokumentation zu transparenter RGBA-Ausgabe, Ebenenaufteilung, svg_layering, Hard Masks und Upscaling.
- [Entwicklerleitfaden zu Nano Banana 3 (Google Cloud)](https://cloud.google.com/blog/topics/developers-practitioners/devs-guide-to-nano-banana-3) — Google-Cloud-Entwicklerleitfaden mit Details zu Interactions-API-Parametern, thinking_level für Layering und Multi-Turn-Workflows.
- [Ultimativer Prompting-Leitfaden für Nano Banana](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana) — Offizielle Prompting-Best-Practices für Typografie, HEX-Farbfixierung, Objektisolierung und das Vermeiden von Hintergrundartefakten.
- [Ankündigung von Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) — Offizieller Google-Blogbeitrag zur Ankündigung von Nano Banana 3 mit nativem Layering, dichter visueller Wahrnehmung und 8K-Support.
- [Google Antigravity: Nano Banana 3](https://antigravity.google/blog/nano-banana-3/) — Antigravity-Ankündigung zu agentischen Workflows mit visueller Generierung und Layering in Nano Banana 3.
- [Google Gemini Cookbook: Erste Schritte mit Nano Banana](https://github.com/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb) — Offizieller Colab-fertiger Jupyter-Notebook-Quickstart für Bildgenerierung und -bearbeitung mit Nano Banana.
- [Gemini API Bildgenerierungs-Doku (ai.google.dev)](https://ai.google.dev/gemini-api/docs/image-generation) — Kanonischer ai.google.dev-Einstiegspunkt mit Weiterleitung zur Bildgenerierungs-Dokumentation im AI Studio.

## Credits & Takedown

Alle gezeigten Werke gehören ihren jeweiligen Creatorn (`@author`) und Open-Source-Maintainern, jeweils mit direkter Namensnennung und Quelllink bei jedem Eintrag. Wenn du als Creator möchtest, dass dein Werk aktualisiert oder entfernt wird, öffne bitte ein Issue.

## Lizenz

Veröffentlicht unter der [MIT License](./LICENSE).
