[English](./README.md) · **简体中文** · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Português (BR)](./README.pt-BR.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md)

# Awesome Nano Banana 3 Layers — AI 图片分层与拆图层案例

<p align="center">
  <img src="./assets/_readme/mosaic.jpg" alt="Nano Banana 3 (gemini-nano-banana-3) native image layer decomposition, RGBA Live2D rigging, editable SVG, and 3D depth showcase" width="800" />
</p>

了解 Google Nano Banana 3（`gemini-nano-banana-3`）如何实现 Nano Banana 3 分层与 AI 拆图层：将单图拆分为像素对齐的透明底 PNG（RGBA）图层与可编辑 SVG。汇集社区实测的图片分层案例、Live2D 拆件工作流、API 参数配置与开源工具。

![Unique Cases](https://img.shields.io/badge/Unique%20Cases-38-blue) ![Open--Source Tools](https://img.shields.io/badge/Open--Source%20Tools-12-green) ![Prompt Recipes](https://img.shields.io/badge/Prompt%20Recipes-4-purple) ![Official Guides](https://img.shields.io/badge/Official%20Guides-8-orange) ![Updated](https://img.shields.io/badge/Updated-2026--12--09-lightgrey)

**Quick Jump:** [开源工具与演示](#开源分层工具与在线演示) · [Prompt 模板](#可复制实战分层-prompt-模板) · [角色立绘、Live2D 与 VTuber 拆件 (12)](#角色立绘live2d-与-vtuber-拆件) · [海报与电商设计拆层 (3)](#海报与电商设计拆层) · [2.5D / 3D 场景与游戏分层 (5)](#25d--3d-场景与游戏分层) · [拆图层实测、多轮编辑与工作流 (18)](#拆图层实测多轮编辑与工作流) · [常见问题](#常见问题faq) · [Google 官方文档](#google-官方参考文档)

> 想把拆好的二次元分层立绘直接变成可动的 VTuber 或 PNGTuber 形象？试试 [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers)（或 [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers)）。

## 开源分层工具与在线演示

| 项目 | 分类 | Stars | 在线演示 | 简介 |
| --- | --- | ---: | --- | --- |
| [scumble-app/scumble](https://github.com/scumble-app/scumble) | `editor_studio` | 195 | [Demo](https://scumble-app.github.io/scumble/) | 开源 AI 局部重绘编辑器，支持独立图层与 PSD 导出。 |
| [xikhar/playbanana3](https://github.com/xikhar/playbanana3) | `3d_scene` | 113 | [Demo](https://xikhar.github.io/playbanana3/) | 基于 NB3 深度与法线图在浏览器重建可交互 3D 场景。 |
| [VITASID57/nanobanana3-live2d-playground](https://github.com/VITASID57/nanobanana3-live2d-playground) | `live2d_character` | 5 | [Demo](https://vitasid57.github.io/nanobanana3-live2d-playground/) | 零依赖 WebGL Live2D 与 9 层琉璃解剖游乐场。 |
| [BAIKEMARK/happy-figure-edit](https://github.com/BAIKEMARK/happy-figure-edit) | `svg_pptx_design` | 4 | — | 多层科研图转可编辑 SVG/PPTX，含逐像素质检修补。 |
| [MaximeRivest/spritecraftai](https://github.com/MaximeRivest/spritecraftai) | `game_sprite` | 3 | [Demo](https://ai.studio/apps/drive/12nR48PbPJvf1xlx0ienBo15UqCxRoxv5) | 基于 AI Studio 的 NB3 精灵图 GIF 应用。 |
| [CodingCatDev/nano-banana-3-layers-starter](https://github.com/CodingCatDev/nano-banana-3-layers-starter) | `sdk_starter` | 2 | — | TS/Python NB3 分层、SVG 与 8K 模板。 |
| [fanhhh1103/nano-banana-3-live2d-rig](https://github.com/fanhhh1103/nano-banana-3-live2d-rig) | `live2d_character` | 1 | — | 25 部件提取与零依赖 WebGL2 Live2D 查看器。 |
| [harslan/alight](https://github.com/harslan/alight) | `3d_scene` | 1 | — | 用 NB3 法线与深度图将平面图转为可打光 2.5D 场景。 |
| [machina-exm/banana-studio](https://github.com/machina-exm/banana-studio) | `editor_studio` | 1 | — | 零构建本地 NB3 工作台，含空间画布、图层室与精灵游戏。 |
| [10291124jcjc-dotcom/interactive-ecard-studio-skill](https://github.com/10291124jcjc-dotcom/interactive-ecard-studio-skill) | `svg_pptx_design` | 0 | — | 基于 NB3 透明插画与前端物理交互的电子贺卡生成技能。 |
| [KaishuShito/tactile-tech-slides](https://github.com/KaishuShito/tactile-tech-slides) | `svg_pptx_design` | 0 | — | 用 NB3 透明图生成 16:9 HTML 幻灯片的技能。 |
| [dominonotesexpert/hd2d-nano-banana-3-pipeline](https://github.com/dominonotesexpert/hd2d-nano-banana-3-pipeline) | `3d_scene` | 0 | [Demo](https://dominonotesexpert.github.io/hd2d-nano-banana-3-pipeline/) | 单图拆 5 层生成 Godot 4/WebGL2 场景。 |

## 可复制实战分层 Prompt 模板

点击展开任意模板即可直接复制 Prompt：

<details>
<summary><strong>模板 1：Poster &amp; E-commerce 4-Layer Decomposition（Z-order + 背景自动补全）</strong></summary>

```text
Decompose this image into 4 separate full-canvas registered layers in strict back-to-front Z-order, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer):
(Layer 0 - Background) the clean, fully inpainted background environment with all foreground products, subjects, shadows cast by them, and typography completely removed;
(Layer 1 - Midground Prop) the secondary props or studio pedestal isolated at their exact original position and size on a transparent background;
(Layer 2 - Hero Subject) the primary product/subject isolated at its exact original position and size on a transparent background with crisp, non-fringed edges;
(Layer 3 - Foreground Typography) all headline text, badges, and callout lettering isolated at their exact original position and size on a transparent background.
```

</details>

<details>
<summary><strong>模板 2：Anime / VTuber Character RGBA Part Splitting（含防断脖、闭眼层、透明边缘避坑）</strong></summary>

```text
From the exact same 2K character portrait, perform in-place RGBA layer splitting while keeping every anatomical landmark pixel-locked to the original coordinates:
1. Extract the bare clean face base (eggshell head + solid neck) with front bangs, side locks, eyebrows, eyes, and mouth completely removed and skin cleanly inpainted. Extend the solid opaque neck cylinder upward by ~50px behind the jawline—DO NOT fade or feather the top neck edge to semi-transparent.
2. Extract the closed-eye state layer at the exact same eye coordinates: hand-painted closed upper eyelids with slightly upturned cat-eye lashes on a transparent background (for cross-fading over open eyes).
3. Extract the front bangs and twin-tails/back hair as separate full-canvas transparent RGBA layers, cleanly inpainting the occluded shoulders and forehead behind them.
4. Keep all edges sharp and despill-clean; do not add drop shadows, glow halos, or checkerboard patterns.
```

</details>

<details>
<summary><strong>模板 3：Layered Editable SVG with Live Text &amp; HEX Lock</strong></summary>

```text
Create a minimalist vector graphic poster with clean grouped SVG layers and live editable <text> elements (do not convert text to outlined paths):
- Background layer: solid #0F172A deep navy canvas with subtle geometric grid lines in #1E293B.
- Illustration layer: bold geometric centerpiece using strictly the exact HEX palette #7C3AED (primary accent), #F59E0B (highlight), and #F8FAFC (linework).
- Typography layer: render the exact quoted headline "PARIS JAZZ 2026" in clean geometric sans-serif font (e.g., Inter or Futura Bold) in #F8FAFC, and subtitle "LIVE AT LE DUC" in #94A3B8.
Ensure clean vector grouping by semantic layer with zero raster textures, zero photographic gradients, and high contrast.
```

</details>

<details>
<summary><strong>模板 4：Clean Transparent PNG Cutout / 2D Sprite（禁止背景冲突词）</strong></summary>

```text
A crisp 2D pixel-art side-scrolling hero character in an idle stance, facing right, wearing a cyan-trimmed dark tactical coat with a glowing amber visor. Clean silhouette, sharp pixel-aligned outer edges, consistent studio lighting from upper-left, isolated subject only.
```

</details>

完整 API 参数与避坑指南见：[data/layering-recipes.zh-CN.md](./data/layering-recipes.zh-CN.md)

## 角色立绘、Live2D 与 VTuber 拆件

> 将拆好的角色部件直接驱动起来：体验 [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) 或 [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers)。

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/rickye55-047455.md"><img src="./assets/cases/rickye55-047455.jpg" alt="Nano Banana 3 layer decomposition: 2 次 API 请求约 $1、3 分钟将人物拆为 17 个图层，用于 2.5D 自动绑骨。 (@rickye55)" width="100%" /></a><br />
      <strong>@rickye55</strong> · 🎬 · ❤️ 1.3K · <a href="https://x.com/i/status/2130463088210047455">Post</a> · <a href="./cases/rickye55-047455.md">Details (EN)</a><br />
      2 次 API 请求约 $1、3 分钟将人物拆为 17 个图层，用于 2.5D 自动绑骨。<br />
      <sub>17 layers · rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/iamai-omni-592842.md"><img src="./assets/cases/iamai-omni-592842.jpg" alt="Nano Banana 3 layer decomposition: 开源工具 KomaRig 将插画拆为 10 个透明 RGBA 部件并补全遮挡，直出 Live2D。 (@iamai_omni)" width="100%" /></a><br />
      <strong>@iamai_omni</strong> · 🖼️ · ❤️ 417 · <a href="https://x.com/i/status/2130515288827592842">Post</a> · <a href="./cases/iamai-omni-592842.md">Details (EN)</a><br />
      开源工具 KomaRig 将插画拆为 10 个透明 RGBA 部件并补全遮挡，直出 Live2D。<br />
      <sub>rgba-layers, background-inpaint, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/sonic0828-856208.md"><img src="./assets/cases/sonic0828-856208.jpg" alt="Nano Banana 3 layer decomposition: NB3 将二次元立绘拆为独立部件，在 Antigravity 中组装为 165 FPS Live2D。 (@sonic0828)" width="100%" /></a><br />
      <strong>@sonic0828</strong> · 🎬 · ❤️ 320 · <a href="https://x.com/i/status/2130490442617856208">Post</a> · <a href="./cases/sonic0828-856208.md">Details (EN)</a><br />
      NB3 将二次元立绘拆为独立部件，在 Antigravity 中组装为 165 FPS Live2D。<br />
      <sub>rgba-layers, live2d-rig</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/misakagogogo-179347.md"><img src="./assets/cases/misakagogogo-179347.jpg" alt="Nano Banana 3 layer decomposition: 从单张立绘拆出 47 个像素对齐部件，在无 SDK 的 WebGL2 工作室中驱动物理与面捕。 (@misakagogogo)" width="100%" /></a><br />
      <strong>@misakagogogo</strong> · 🎬 · ❤️ 272 · <a href="https://x.com/i/status/2130546112713179347">Post</a> · <a href="./cases/misakagogogo-179347.md">Details (EN)</a><br />
      从单张立绘拆出 47 个像素对齐部件，在无 SDK 的 WebGL2 工作室中驱动物理与面捕。<br />
      <sub>47-part rig · rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/momotomo1-584113.md"><img src="./assets/cases/momotomo1-584113.jpg" alt="Nano Banana 3 layer decomposition: API 洋红底生成 14 个零件，抠像合成 18 层 Live2D PSD 并用 Python 驱动。 (@momotomo1)" width="100%" /></a><br />
      <strong>@momotomo1</strong> · 🎬 · ❤️ 260 · <a href="https://x.com/i/status/2130579862339584113">Post</a> · <a href="./cases/momotomo1-584113.md">Details (EN)</a><br />
      API 洋红底生成 14 个零件，抠像合成 18 层 Live2D PSD 并用 Python 驱动。<br />
      <sub>18レイヤー · background-inpaint, psd-export, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/tetumemo-809204.md"><img src="./assets/cases/tetumemo-809204.jpg" alt="Nano Banana 3 layer decomposition: 免 API 与 Antigravity，仅靠 Gemini Task 拆层将猫娘立绘转为 Live2D。 (@tetumemo)" width="100%" /></a><br />
      <strong>@tetumemo</strong> · 🎬 · ❤️ 65 · <a href="https://x.com/i/status/2130472724711809204">Post</a> · <a href="./cases/tetumemo-809204.md">Details (EN)</a><br />
      免 API 与 Antigravity，仅靠 Gemini Task 拆层将猫娘立绘转为 Live2D。<br />
      <sub>rgba-layers, live2d-rig</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/kumi0708-505825.md"><img src="./assets/cases/kumi0708-505825.jpg" alt="Nano Banana 3 layer decomposition: 不用 Live2D SDK，用 NB3 拆层配合 FFT 定位、WebGL 网格变形与弹簧物理驱动立绘。 (@kumi0708)" width="100%" /></a><br />
      <strong>@kumi0708</strong> · 🎬 · ❤️ 62 · <a href="https://x.com/i/status/2130554834600505825">Post</a> · <a href="./cases/kumi0708-505825.md">Details (EN)</a><br />
      不用 Live2D SDK，用 NB3 拆层配合 FFT 定位、WebGL 网格变形与弹簧物理驱动立绘。<br />
      <sub>rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/geekcatx-843025.md"><img src="./assets/cases/geekcatx-843025.jpg" alt="Nano Banana 3 layer decomposition: 将立绘拆为 16 层零件，做出带 Stencil 眼罩与弹簧物理的 120 FPS WebGL 查看器。 (@GeekCatX)" width="100%" /></a><br />
      <strong>@GeekCatX</strong> · 🎬 · <a href="https://x.com/i/status/2130587677577843025">Post</a> · <a href="./cases/geekcatx-843025.md">Details (EN)</a><br />
      将立绘拆为 16 层零件，做出带 Stencil 眼罩与弹簧物理的 120 FPS WebGL 查看器。<br />
      <sub>16 层 · rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/evanpunk2077-846843.md"><img src="./assets/cases/evanpunk2077-846843.jpg" alt="Nano Banana 3 layer decomposition: 零手工修图，自动拆解大肥鱼立绘图层并补全遮挡，生成带视线追踪与物理晃动的网页 Live2D。 (@evanpunk2077)" width="100%" /></a><br />
      <strong>@evanpunk2077</strong> · 🎬 · <a href="https://x.com/i/status/2130585240984846843">Post</a> · <a href="./cases/evanpunk2077-846843.md">Details (EN)</a><br />
      零手工修图，自动拆解大肥鱼立绘图层并补全遮挡，生成带视线追踪与物理晃动的网页 Live2D。<br />
      <sub>rgba-layers, background-inpaint, live2d-rig</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/jaciezyt-415445.md"><img src="./assets/cases/jaciezyt-415445.jpg" alt="Nano Banana 3 layer decomposition: 单文件 SVG 含 6 张 1024px Z 轴透明 RGBA 图层，跑通 2.5D 转头与表情。 (@Jaciezyt)" width="100%" /></a><br />
      <strong>@Jaciezyt</strong> · 🖼️ · <a href="https://x.com/i/status/2130598891368415445">Post</a> · <a href="./cases/jaciezyt-415445.md">Details (EN)</a><br />
      单文件 SVG 含 6 张 1024px Z 轴透明 RGBA 图层，跑通 2.5D 转头与表情。<br />
      <sub>editable-svg, rgba-layers, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/qlovedudu-988608.md"><img src="./assets/cases/qlovedudu-988608.jpg" alt="Nano Banana 3 layer decomposition: 开源纯 WebGL 网页，用原生 RGBA 拆层实现 Live2D 互动与 9 层 3D 切片展开。 (@QloveDudu)" width="100%" /></a><br />
      <strong>@QloveDudu</strong> · 🎬 · <a href="https://x.com/i/status/2130541356023988608">Post</a> · <a href="./cases/qlovedudu-988608.md">Details (EN)</a><br />
      开源纯 WebGL 网页，用原生 RGBA 拆层实现 Live2D 互动与 9 层 3D 切片展开。<br />
      <sub>9 layers · rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/densitylucky-828657.md"><img src="./assets/cases/densitylucky-828657.jpg" alt="Nano Banana 3 layer decomposition: 照片转 1024×256 RGBA 4 帧精灵图与 JSON 图集，1K 单张约 $0.0336。 (@Densitylucky)" width="100%" /></a><br />
      <strong>@Densitylucky</strong> · 🎬 · <a href="https://x.com/i/status/2130557809435828657">Post</a> · <a href="./cases/densitylucky-828657.md">Details (EN)</a><br />
      照片转 1024×256 RGBA 4 帧精灵图与 JSON 图集，1K 单张约 $0.0336。<br />
      <sub>rgba-layers, transparent-png, background-inpaint</sub>
    </td>
  </tr>
</table>

## 海报与电商设计拆层

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/javilopen-440205.md"><img src="./assets/cases/javilopen-440205.jpg" alt="Nano Banana 3 layer decomposition: 将包装袋图像拆为带透明通道的独立图层，直接选中并旋转编辑印刷图形。 (@javilopen)" width="100%" /></a><br />
      <strong>@javilopen</strong> · 🎬 · ❤️ 367 · <a href="https://x.com/i/status/2130409338678440205">Post</a> · <a href="./cases/javilopen-440205.md">Details (EN)</a><br />
      将包装袋图像拆为带透明通道的独立图层，直接选中并旋转编辑印刷图形。<br />
      <sub>rgba-layers, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/themattberman-187577.md"><img src="./assets/cases/themattberman-187577.jpg" alt="Nano Banana 3 layer decomposition: 将广告平面图拆分为可拖拽的 Figma 图层树，含人物、气泡、商品与重建背景。 (@TheMattBerman)" width="100%" /></a><br />
      <strong>@TheMattBerman</strong> · 🎬 · ❤️ 133 · <a href="https://x.com/i/status/2130445397961187577">Post</a> · <a href="./cases/themattberman-187577.md">Details (EN)</a><br />
      将广告平面图拆分为可拖拽的 Figma 图层树，含人物、气泡、商品与重建背景。<br />
      <sub>rgba-layers, background-inpaint, editable-svg</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/egao-dene-932356.md"><img src="./assets/cases/egao-dene-932356.jpg" alt="Nano Banana 3 layer decomposition: 4 轮实测：精准锁色并守住 1817×2272 Figma 透明层坐标，但 GIF 降至 360p。 (@egao_dene)" width="100%" /></a><br />
      <strong>@egao_dene</strong> · 🎬 · <a href="https://x.com/i/status/2130518469166932356">Post</a> · <a href="./cases/egao-dene-932356.md">Details (EN)</a><br />
      4 轮实测：精准锁色并守住 1817×2272 Figma 透明层坐标，但 GIF 降至 360p。<br />
      <sub>hex-font, transparent-png, rgba-layers</sub>
    </td>
  </tr>
</table>

## 2.5D / 3D 场景与游戏分层

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/koraykv-934543.md"><img src="./assets/cases/koraykv-934543.jpg" alt="Nano Banana 3 layer decomposition: 将公园场景拆为 5 个深度图层，支持孤立拱门重打光与调整前后遮挡顺序。 (@koraykv)" width="100%" /></a><br />
      <strong>@koraykv</strong> · 🎬 · ❤️ 701 · <a href="https://x.com/i/status/2130359160021934543">Post</a> · <a href="./cases/koraykv-934543.md">Details (EN)</a><br />
      将公园场景拆为 5 个深度图层，支持孤立拱门重打光与调整前后遮挡顺序。<br />
      <sub>5 layers · depth-normal, rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nateherk-121108.md"><img src="./assets/cases/nateherk-121108.jpg" alt="Nano Banana 3 layer decomposition: 将单张产品图拆为多层并由 Claude 排布到不同景深平面，实现网页滚动视差。 (@nateherk)" width="100%" /></a><br />
      <strong>@nateherk</strong> · 🎬 · ❤️ 218 · <a href="https://x.com/i/status/2130460840231121108">Post</a> · <a href="./cases/nateherk-121108.md">Details (EN)</a><br />
      将单张产品图拆为多层并由 Claude 排布到不同景深平面，实现网页滚动视差。<br />
      <sub>rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/sunset-evm-609756.md"><img src="./assets/cases/sunset-evm-609756.jpg" alt="Nano Banana 3 layer decomposition: 生成像素对齐的图层、深度图与法线图，结合 Neon 实现浏览器 60fps 实时光追重打光。 (@sunset_evm)" width="100%" /></a><br />
      <strong>@sunset_evm</strong> · 🎬 · ❤️ 129 · <a href="https://x.com/i/status/2130439988055609756">Post</a> · <a href="./cases/sunset-evm-609756.md">Details (EN)</a><br />
      生成像素对齐的图层、深度图与法线图，结合 Neon 实现浏览器 60fps 实时光追重打光。<br />
      <sub>rgba-layers, depth-normal</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/davidpham-vh-558372.md"><img src="./assets/cases/davidpham-vh-558372.jpg" alt="Nano Banana 3 layer decomposition: 使用 NB3 视差工作流将场景拆分为多张独立透明图层，制作多层视差效果。 (@davidpham_vh)" width="100%" /></a><br />
      <strong>@davidpham_vh</strong> · 🎬 · <a href="https://x.com/i/status/2130427067355558372">Post</a> · <a href="./cases/davidpham-vh-558372.md">Details (EN)</a><br />
      使用 NB3 视差工作流将场景拆分为多张独立透明图层，制作多层视差效果。<br />
      <sub>transparent-png, rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/alpha-cat-726773.md"><img src="./assets/cases/alpha-cat-726773.jpg" alt="Nano Banana 3 layer decomposition: 制作分层 3D 推镜视频，呈现推镜过程中前景逐渐虚化的分层景深效果。 (@Alpha_Cat)" width="100%" /></a><br />
      <strong>@Alpha_Cat</strong> · 🎬 · <a href="https://x.com/i/status/2130377869402726773">Post</a> · <a href="./cases/alpha-cat-726773.md">Details (EN)</a><br />
      制作分层 3D 推镜视频，呈现推镜过程中前景逐渐虚化的分层景深效果。<br />
      <sub>Core Case</sub>
    </td>
    <td width="33%"></td>
  </tr>
</table>

## 拆图层实测、多轮编辑与工作流

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googledeepmind-845824.md"><img src="./assets/cases/googledeepmind-845824.jpg" alt="Nano Banana 3 layer decomposition: GoogleDeepMind 官方发布演示，支持点选隔离对象、场景拆层与生成透明背景。 (@GoogleDeepMind)" width="100%" /></a><br />
      <strong>@GoogleDeepMind</strong> · 🎬 · ❤️ 33.8K · <a href="https://x.com/i/status/2130347348953845824">Post</a> · <a href="./cases/googledeepmind-845824.md">Details (EN)</a><br />
      GoogleDeepMind 官方发布演示，支持点选隔离对象、场景拆层与生成透明背景。<br />
      <sub>rgba-layers, transparent-png, multi-turn</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googleai-088108.md"><img src="./assets/cases/googleai-088108.jpg" alt="Nano Banana 3 layer decomposition: 将扁平图拆为背景、物体与文字层并自动补全遮挡，支持透明底、SVG 及 HEX 字体控制。 (@GoogleAI)" width="100%" /></a><br />
      <strong>@GoogleAI</strong> · 🎬 · ❤️ 1.6K · <a href="https://x.com/i/status/2130347339936088108">Post</a> · <a href="./cases/googleai-088108.md">Details (EN)</a><br />
      将扁平图拆为背景、物体与文字层并自动补全遮挡，支持透明底、SVG 及 HEX 字体控制。<br />
      <sub>rgba-layers, background-inpaint, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googledevs-170655.md"><img src="./assets/cases/googledevs-170655.jpg" alt="Nano Banana 3 layer decomposition: 介绍图层拆解补全、空间遮罩与实时 SVG，并演示草图多轮转 Blender 3D 打印台灯。 (@googledevs)" width="100%" /></a><br />
      <strong>@googledevs</strong> · 🎬 · ❤️ 569 · <a href="https://x.com/i/status/2130347734054170655">Post</a> · <a href="./cases/googledevs-170655.md">Details (EN)</a><br />
      介绍图层拆解补全、空间遮罩与实时 SVG，并演示草图多轮转 Blender 3D 打印台灯。<br />
      <sub>rgba-layers, background-inpaint, hard-mask</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/higgsfield-858828.md"><img src="./assets/cases/higgsfield-858828.jpg" alt="Nano Banana 3 layer decomposition: Higgsfield 接入演示，支持图层拆解、遮罩透明、HEX 改色字体编辑与 8K 超分。 (@higgsfield)" width="100%" /></a><br />
      <strong>@higgsfield</strong> · 🎬 · ❤️ 560 · <a href="https://x.com/i/status/2130476090015858828">Post</a> · <a href="./cases/higgsfield-858828.md">Details (EN)</a><br />
      Higgsfield 接入演示，支持图层拆解、遮罩透明、HEX 改色字体编辑与 8K 超分。<br />
      <sub>rgba-layers, hard-mask, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/photonstorm-390559.md"><img src="./assets/cases/photonstorm-390559.jpg" alt="Nano Banana 3 layer decomposition: 475 项游戏美术实测：单次拆出 20 个补全透明图层、分层 SVG、硬遮罩及 3D 贴图重绘。 (@photonstorm)" width="100%" /></a><br />
      <strong>@photonstorm</strong> · 🎬 · ❤️ 303 · <a href="https://x.com/i/status/2130348942789390559">Post</a> · <a href="./cases/photonstorm-390559.md">Details (EN)</a><br />
      475 项游戏美术实测：单次拆出 20 个补全透明图层、分层 SVG、硬遮罩及 3D 贴图重绘。<br />
      <sub>20 layers · rgba-layers, background-inpaint, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/lloydhightower-540252.md"><img src="./assets/cases/lloydhightower-540252.jpg" alt="Nano Banana 3 layer decomposition: 将单张旧橄榄球照片拆分为像素对齐的透明 PNG 图层，并自动补全干净背景。 (@lloydhightower)" width="100%" /></a><br />
      <strong>@lloydhightower</strong> · 🎬 · ❤️ 254 · <a href="https://x.com/i/status/2130355747955540252">Post</a> · <a href="./cases/lloydhightower-540252.md">Details (EN)</a><br />
      将单张旧橄榄球照片拆分为像素对齐的透明 PNG 图层，并自动补全干净背景。<br />
      <sub>transparent-png, rgba-layers, background-inpaint</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googlecloudtech-866778.md"><img src="./assets/cases/googlecloudtech-866778.jpg" alt="Nano Banana 3 layer decomposition: Google Cloud API 开发指南，展示三层 SVG 拆解、透明背景与遮罩局部编辑。 (@GoogleCloudTech)" width="100%" /></a><br />
      <strong>@GoogleCloudTech</strong> · 🖼️ · ❤️ 240 · <a href="https://x.com/i/status/2130346683296866778">Post</a> · <a href="./cases/googlecloudtech-866778.md">Details (EN)</a><br />
      Google Cloud API 开发指南，展示三层 SVG 拆解、透明背景与遮罩局部编辑。<br />
      <sub>rgba-layers, transparent-png, editable-svg</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nikhilbhima-375457.md"><img src="./assets/cases/nikhilbhima-375457.jpg" alt="Nano Banana 3 layer decomposition: 将东京街景拆分为带透明背景的独立物体图层，可在画面中拆解整条街道。 (@nikhilbhima)" width="100%" /></a><br />
      <strong>@nikhilbhima</strong> · 🎬 · ❤️ 190 · <a href="https://x.com/i/status/2130391816323375457">Post</a> · <a href="./cases/nikhilbhima-375457.md">Details (EN)</a><br />
      将东京街景拆分为带透明背景的独立物体图层，可在画面中拆解整条街道。<br />
      <sub>rgba-layers, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/kristofcreative-081189.md"><img src="./assets/cases/kristofcreative-081189.jpg" alt="Nano Banana 3 layer decomposition: 先生成图像再执行「convert to layers」，在编辑器中拆分为可编辑多图层。 (@kristofcreative)" width="100%" /></a><br />
      <strong>@kristofcreative</strong> · 🎬 · ❤️ 182 · <a href="https://x.com/i/status/2130387448912081189">Post</a> · <a href="./cases/kristofcreative-081189.md">Details (EN)</a><br />
      先生成图像再执行「convert to layers」，在编辑器中拆分为可编辑多图层。<br />
      <sub>rgba-layers</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/chanduthota-686676.md"><img src="./assets/cases/chanduthota-686676.jpg" alt="Nano Banana 3 layer decomposition: 将图像分层与单元素编辑集成进 Google Pics、Docs、Slides 和 Drive。 (@ChanduThota)" width="100%" /></a><br />
      <strong>@ChanduThota</strong> · 🎬 · ❤️ 138 · <a href="https://x.com/i/status/2130352171971686676">Post</a> · <a href="./cases/chanduthota-686676.md">Details (EN)</a><br />
      将图像分层与单元素编辑集成进 Google Pics、Docs、Slides 和 Drive。<br />
      <sub>rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/crlaze-979384.md"><img src="./assets/cases/crlaze-979384.jpg" alt="Nano Banana 3 layer decomposition: 汇总 12 项能力：3–6 层对齐 PNG 拆层、透明抠图、硬遮罩、深度图与分层 SVG。 (@crlaze)" width="100%" /></a><br />
      <strong>@crlaze</strong> · 🎬 · ❤️ 102 · <a href="https://x.com/i/status/2130365831267979384">Post</a> · <a href="./cases/crlaze-979384.md">Details (EN)</a><br />
      汇总 12 项能力：3–6 层对齐 PNG 拆层、透明抠图、硬遮罩、深度图与分层 SVG。<br />
      <sub>3–6 aligned PNG layers · multi-turn, hard-mask, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/direkturcrypto-638301.md"><img src="./assets/cases/direkturcrypto-638301.jpg" alt="Nano Banana 3 layer decomposition: 免费版实测局部改摩托车配色、保留字体改标题，并导出镂空透明 PNG 分层海报。 (@direkturcrypto)" width="100%" /></a><br />
      <strong>@direkturcrypto</strong> · 🎬 · ❤️ 90 · <a href="https://x.com/i/status/2130371686025638301">Post</a> · <a href="./cases/direkturcrypto-638301.md">Details (EN)</a><br />
      免费版实测局部改摩托车配色、保留字体改标题，并导出镂空透明 PNG 分层海报。<br />
      <sub>rgba-layers, transparent-png, hex-font</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/jackwoth98-064309.md"><img src="./assets/cases/jackwoth98-064309.jpg" alt="Nano Banana 3 layer decomposition: 演示原生透明通道、图层拆解、物体抠图、硬遮罩编辑与可编辑分层 SVG 能力。 (@JackWoth98)" width="100%" /></a><br />
      <strong>@JackWoth98</strong> · 🎬 · ❤️ 80 · <a href="https://x.com/i/status/2130349651828064309">Post</a> · <a href="./cases/jackwoth98-064309.md">Details (EN)</a><br />
      演示原生透明通道、图层拆解、物体抠图、硬遮罩编辑与可编辑分层 SVG 能力。<br />
      <sub>transparent-png, rgba-layers, hard-mask</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/jangxiin-521376.md"><img src="./assets/cases/jangxiin-521376.jpg" alt="Nano Banana 3 layer decomposition: 在摩天轮天空手写圈画「改成雨天」草图指令，完成精准局部图层重绘。 (@JangXiin)" width="100%" /></a><br />
      <strong>@JangXiin</strong> · 🖼️ · <a href="https://x.com/i/status/2130550865463521376">Post</a> · <a href="./cases/jangxiin-521376.md">Details (EN)</a><br />
      在摩天轮天空手写圈画「改成雨天」草图指令，完成精准局部图层重绘。<br />
      <sub>hard-mask</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/direkturcrypto-187637.md"><img src="./assets/cases/direkturcrypto-187637.jpg" alt="Nano Banana 3 layer decomposition: 2 分钟教程：免费版拆解海报为透明 PNG 图层，并保持原字体改标题与局部改色。 (@direkturcrypto)" width="100%" /></a><br />
      <strong>@direkturcrypto</strong> · 🎬 · <a href="https://x.com/i/status/2130443304777187637">Post</a> · <a href="./cases/direkturcrypto-187637.md">Details (EN)</a><br />
      2 分钟教程：免费版拆解海报为透明 PNG 图层，并保持原字体改标题与局部改色。<br />
      <sub>rgba-layers, transparent-png, hex-font</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/yangleiocx3-987061.md"><img src="./assets/cases/yangleiocx3-987061.jpg" alt="Nano Banana 3 layer decomposition: 用《神奈川冲浪里》横评四款模型拆 7 层，仅 NB3 一次输出 7 张 2K 原生透明底 PNG。 (@yangleiocx3)" width="100%" /></a><br />
      <strong>@yangleiocx3</strong> · 🎬 · <a href="https://x.com/i/status/2130518218468987061">Post</a> · <a href="./cases/yangleiocx3-987061.md">Details (EN)</a><br />
      用《神奈川冲浪里》横评四款模型拆 7 层，仅 NB3 一次输出 7 张 2K 原生透明底 PNG。<br />
      <sub>7 layers · transparent-png, rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/survivors492814-725915.md"><img src="./assets/cases/survivors492814-725915.jpg" alt="Nano Banana 3 layer decomposition: NB3 搭配 Neon 演示一键拆解独立图层、补全遮挡背景、局部重绘与可编辑分层 SVG。 (@Survivors492814)" width="100%" /></a><br />
      <strong>@Survivors492814</strong> · 🎬 · <a href="https://x.com/i/status/2130463308486725915">Post</a> · <a href="./cases/survivors492814-725915.md">Details (EN)</a><br />
      NB3 搭配 Neon 演示一键拆解独立图层、补全遮挡背景、局部重绘与可编辑分层 SVG。<br />
      <sub>rgba-layers, background-inpaint, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/dextune-609663.md"><img src="./assets/cases/dextune-609663.jpg" alt="Nano Banana 3 layer decomposition: 开源入门代码库（TS/Python/REST），提供图层拆解、分层 SVG、硬遮罩与 8K 放大示例。 (@dextune)" width="100%" /></a><br />
      <strong>@dextune</strong> · 🖼️ · <a href="https://x.com/i/status/2130520313104609663">Post</a> · <a href="./cases/dextune-609663.md">Details (EN)</a><br />
      开源入门代码库（TS/Python/REST），提供图层拆解、分层 SVG、硬遮罩与 8K 放大示例。<br />
      <sub>rgba-layers, editable-svg, hard-mask</sub>
    </td>
  </tr>
</table>

## 常见问题（FAQ）

### Nano Banana 3（`gemini-nano-banana-3`）是如何实现 AI 拆图层与图片分层的？

Nano Banana 3 分层能力可将单张平面图像按从后到前的 Z-order 拆分为 3–6 个全画布像素对齐的 RGBA PNG 图层：Layer 0 为完整补全的纯色/实底背景，前景主体、装饰与文字则分别位于独立透明图层。官方与社区均建议开启 `thinking_level: "high"` 以提升遮挡区域补全精度。

### 如何用 Nano Banana 3 对二次元角色进行 Live2D / VTuber 拆件？

建议使用 2K 分辨率进行原位 RGBA 部件拆分，例如保留带约 50px 实色颈部延伸的脸部基底、独立的闭眼图层以及拆分后的前发与后发。社区实测可拆出 10–25+ 个部件（最高达 47 个部件）用于 WebGL Live2D 绑定。完成 Live2D 拆件后，可直接使用 [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) 或 [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) 制作可动虚拟形象。

### 怎样生成真正的透明底 PNG，避免出现假棋盘格背景？

请在 API 参数中设置 `response_format.background: "transparent"` 与 `mime_type: "image/png"`。切勿在提示词中写入 `checkerboard`、`transparent grid` 或 `white background` 等字样，否则模型会直接画出棋盘格图案或产生白边残留。

### Nano Banana 3 支持导出可编辑的 SVG 图层或 PSD / PPTX 文件吗？

支持直接导出可编辑 SVG：通过单轮调用 `task: "svg_layering"`，即可输出带分组图层、可编辑 `<text>` 节点与精确 `#HEX` 色值的 SVG。若需分层 PSD 或可编辑 PPTX 演示文稿，可将 NB3 输出的透明底 PNG（RGBA）图层配合上文收录的开源工具 `scumble-app/scumble`（PSD）与 `BAIKEMARK/happy-figure-edit`（SVG/PPTX）使用。

### Nano Banana 3 图片分层与 AI 拆图层的分辨率规格和 API 成本大概是多少？

支持原生 1K 与 2K 生成，并可通过无文本提示词的 `task: "upscale"` 放大至 4K/8K。Google 公布的 1K 定价档位与 Nano Banana 2.1 持平；社区 API 实测基准显示，单张 1K 图像约 $0.0336，一套多请求 17 层 2K 角色 Live2D 拆件总成本约 $1。

## Google 官方参考文档

- [Gemini Nano Banana 3 Model Card](https://aistudio.google.com/docs/models/gemini-nano-banana-3) — Official AI Studio model card documenting gemini-nano-banana-3 capabilities, limits, and pricing.
- [Gemini API Image Generation Guide](https://aistudio.google.com/docs/image-generation) — Official Gemini API documentation covering transparent RGBA output, layer decomposition, svg_layering, hard masks, and upscaling.
- [Developer's Guide to Nano Banana 3 (Google Cloud)](https://cloud.google.com/blog/topics/developers-practitioners/devs-guide-to-nano-banana-3) — Google Cloud developer guide detailing Interactions API parameters, thinking_level for layering, and multi-turn workflows.
- [Ultimate Prompting Guide for Nano Banana](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana) — Official prompting best practices for typography, HEX color locking, object isolation, and avoiding background artifacts.
- [Nano Banana 3 Announcement](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) — Official Google blog post announcing Nano Banana 3 with native layering, dense visual perception, and 8K support.
- [Google Antigravity: Nano Banana 3](https://antigravity.google/blog/nano-banana-3/) — Antigravity announcement covering agentic workflows with Nano Banana 3 visual generation and layering.
- [Google Gemini Cookbook: Get Started with Nano Banana](https://github.com/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb) — Official Colab-ready Jupyter notebook quickstart for Nano Banana image generation and editing.
- [Gemini API Image Generation Docs (ai.google.dev)](https://ai.google.dev/gemini-api/docs/image-generation) — Canonical ai.google.dev entry point redirecting to the AI Studio image generation documentation.

## 致谢与下架说明

本仓库收录的所有案例与演示均归原作者（`@author`）及对应开源项目维护者所有，每条条目均附原始出处链接。如您是原作者并希望修改署名或移除相关素材，请提交 Issue 或联系维护者处理。

## 开源协议

本仓库整理内容与构建脚本采用 [MIT License](./LICENSE) 开源。
