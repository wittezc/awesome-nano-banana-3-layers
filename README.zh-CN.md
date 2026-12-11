<div align="center">

🌐 [English](./README.md) · **简体中文** · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Português (BR)](./README.pt-BR.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md)

# Awesome Nano Banana 3 Layers — AI 图片分层与拆图层案例

<img src="./assets/_readme/mosaic.jpg" alt="Nano Banana 3 (gemini-nano-banana-3) native image layer decomposition, RGBA Live2D rigging, editable SVG, and 3D depth showcase" width="100%" />

了解 Google Nano Banana 3（`gemini-nano-banana-3`）如何实现 Nano Banana 3 分层与 AI 拆图层：将单图拆分为像素对齐的透明底 PNG（RGBA）图层与可编辑 SVG。汇集社区实测的图片分层案例、Live2D 拆件工作流、API 参数配置与开源工具。

[![GitHub stars](https://img.shields.io/github/stars/wittezc/awesome-nano-banana-3-layers?style=social)](https://github.com/wittezc/awesome-nano-banana-3-layers/stargazers) ![Unique Cases](https://img.shields.io/badge/Unique%20Cases-38-blue) ![Open--Source Tools](https://img.shields.io/badge/Open--Source%20Tools-12-green) ![Prompt Recipes](https://img.shields.io/badge/Prompt%20Recipes-4-purple) ![Official Guides](https://img.shields.io/badge/Official%20Guides-8-orange) ![Updated](https://img.shields.io/badge/Updated-2026--12--09-lightgrey)

**在线体验 Demo：** [🎨 Scumble](https://scumble-app.github.io/scumble/) · [🧊 PlayBanana3](https://xikhar.github.io/playbanana3/) · [🎭 Live2D Playground](https://vitasid57.github.io/nanobanana3-live2d-playground/) · [🎮 HD-2D Pipeline](https://dominonotesexpert.github.io/hd2d-nano-banana-3-pipeline/)

**快速跳转：** [精选案例 (6)](#精选高赞分层案例) · [角色立绘、Live2D 与 VTuber 拆件 (12)](#角色立绘live2d-与-vtuber-拆件) · [海报与电商设计拆层 (3)](#海报与电商设计拆层) · [2.5D / 3D 场景与游戏分层 (5)](#25d--3d-场景与游戏分层) · [拆图层实测、多轮编辑与工作流 (18)](#拆图层实测多轮编辑与工作流) · [开源工具与演示](#开源分层工具与在线演示) · [Prompt 模板](#可复制实战分层-prompt-模板) · [常见问题](#常见问题faq) · [Google 官方文档](#google-官方参考文档)

</div>

> [!TIP]
> 想把拆好的二次元分层立绘直接变成可动的 VTuber 或 PNGTuber 形象？试试 [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers)（或 [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers)）。

## 精选高赞分层案例

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googledeepmind-845824.md"><img src="./assets/thumbs/googledeepmind-845824.jpg" alt="Nano Banana 3 layer decomposition: GoogleDeepMind 官方发布演示，支持点选隔离对象、场景拆层与生成透明背景。 (@GoogleDeepMind)" width="100%" /></a><br />
      <a href="./cases/googledeepmind-845824.md"><strong>GoogleDeepMind 官方发布演示，支持点选隔离对象、场景拆层与生成透明背景。</strong></a><br />
      <sub><strong>@GoogleDeepMind</strong> · 🎬 · ❤️ 33.8K · <a href="https://x.com/i/status/2130347348953845824">原帖</a> · <a href="./cases/googledeepmind-845824.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googleai-088108.md"><img src="./assets/thumbs/googleai-088108.jpg" alt="Nano Banana 3 layer decomposition: 将扁平图拆为背景、物体与文字层并自动补全遮挡，支持透明底、SVG 及 HEX 字体控制。 (@GoogleAI)" width="100%" /></a><br />
      <a href="./cases/googleai-088108.md"><strong>将扁平图拆为背景、物体与文字层并自动补全遮挡，支持透明底、SVG 及 HEX 字体控制。</strong></a><br />
      <sub><strong>@GoogleAI</strong> · 🎬 · ❤️ 1.6K · <a href="https://x.com/i/status/2130347339936088108">原帖</a> · <a href="./cases/googleai-088108.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/rickye55-047455.md"><img src="./assets/thumbs/rickye55-047455.jpg" alt="Nano Banana 3 layer decomposition: 2 次 API 请求约 $1、3 分钟将人物拆为 17 个图层，用于 2.5D 自动绑骨。 (@rickye55)" width="100%" /></a><br />
      <a href="./cases/rickye55-047455.md"><strong>2 次 API 请求约 $1、3 分钟将人物拆为 17 个图层，用于 2.5D 自动绑骨。</strong></a><br />
      <sub><strong>@rickye55</strong> · 🎬 · ❤️ 1.3K · 17 layers · <a href="https://x.com/i/status/2130463088210047455">原帖</a> · <a href="./cases/rickye55-047455.md">详情 (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/koraykv-934543.md"><img src="./assets/thumbs/koraykv-934543.jpg" alt="Nano Banana 3 layer decomposition: 将公园场景拆为 5 个深度图层，支持孤立拱门重打光与调整前后遮挡顺序。 (@koraykv)" width="100%" /></a><br />
      <a href="./cases/koraykv-934543.md"><strong>将公园场景拆为 5 个深度图层，支持孤立拱门重打光与调整前后遮挡顺序。</strong></a><br />
      <sub><strong>@koraykv</strong> · 🎬 · ❤️ 701 · 5 layers · <a href="https://x.com/i/status/2130359160021934543">原帖</a> · <a href="./cases/koraykv-934543.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/iamai-omni-592842.md"><img src="./assets/thumbs/iamai-omni-592842.jpg" alt="Nano Banana 3 layer decomposition: 开源工具 KomaRig 将插画拆为 10 个透明 RGBA 部件并补全遮挡，直出 Live2D。 (@iamai_omni)" width="100%" /></a><br />
      <a href="./cases/iamai-omni-592842.md"><strong>开源工具 KomaRig 将插画拆为 10 个透明 RGBA 部件并补全遮挡，直出 Live2D。</strong></a><br />
      <sub><strong>@iamai_omni</strong> · 🖼️ · ❤️ 417 · <a href="https://x.com/i/status/2130515288827592842">原帖</a> · <a href="./cases/iamai-omni-592842.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/javilopen-440205.md"><img src="./assets/thumbs/javilopen-440205.jpg" alt="Nano Banana 3 layer decomposition: 将包装袋图像拆为带透明通道的独立图层，直接选中并旋转编辑印刷图形。 (@javilopen)" width="100%" /></a><br />
      <a href="./cases/javilopen-440205.md"><strong>将包装袋图像拆为带透明通道的独立图层，直接选中并旋转编辑印刷图形。</strong></a><br />
      <sub><strong>@javilopen</strong> · 🎬 · ❤️ 367 · <a href="https://x.com/i/status/2130409338678440205">原帖</a> · <a href="./cases/javilopen-440205.md">详情 (EN)</a></sub>
    </td>
  </tr>
</table>

## 角色立绘、Live2D 与 VTuber 拆件

> [!TIP]
> 将拆好的角色部件直接驱动起来：体验 [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) 或 [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers)。

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/rickye55-047455.md"><img src="./assets/thumbs/rickye55-047455.jpg" alt="Nano Banana 3 layer decomposition: 2 次 API 请求约 $1、3 分钟将人物拆为 17 个图层，用于 2.5D 自动绑骨。 (@rickye55)" width="100%" /></a><br />
      <a href="./cases/rickye55-047455.md"><strong>2 次 API 请求约 $1、3 分钟将人物拆为 17 个图层，用于 2.5D 自动绑骨。</strong></a><br />
      <sub><strong>@rickye55</strong> · 🎬 · ❤️ 1.3K · 17 layers · <a href="https://x.com/i/status/2130463088210047455">原帖</a> · <a href="./cases/rickye55-047455.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/iamai-omni-592842.md"><img src="./assets/thumbs/iamai-omni-592842.jpg" alt="Nano Banana 3 layer decomposition: 开源工具 KomaRig 将插画拆为 10 个透明 RGBA 部件并补全遮挡，直出 Live2D。 (@iamai_omni)" width="100%" /></a><br />
      <a href="./cases/iamai-omni-592842.md"><strong>开源工具 KomaRig 将插画拆为 10 个透明 RGBA 部件并补全遮挡，直出 Live2D。</strong></a><br />
      <sub><strong>@iamai_omni</strong> · 🖼️ · ❤️ 417 · <a href="https://x.com/i/status/2130515288827592842">原帖</a> · <a href="./cases/iamai-omni-592842.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/sonic0828-856208.md"><img src="./assets/thumbs/sonic0828-856208.jpg" alt="Nano Banana 3 layer decomposition: NB3 将二次元立绘拆为独立部件，在 Antigravity 中组装为 165 FPS Live2D。 (@sonic0828)" width="100%" /></a><br />
      <a href="./cases/sonic0828-856208.md"><strong>NB3 将二次元立绘拆为独立部件，在 Antigravity 中组装为 165 FPS Live2D。</strong></a><br />
      <sub><strong>@sonic0828</strong> · 🎬 · ❤️ 320 · <a href="https://x.com/i/status/2130490442617856208">原帖</a> · <a href="./cases/sonic0828-856208.md">详情 (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/misakagogogo-179347.md"><img src="./assets/thumbs/misakagogogo-179347.jpg" alt="Nano Banana 3 layer decomposition: 从单张立绘拆出 47 个像素对齐部件，在无 SDK 的 WebGL2 工作室中驱动物理与面捕。 (@misakagogogo)" width="100%" /></a><br />
      <a href="./cases/misakagogogo-179347.md"><strong>从单张立绘拆出 47 个像素对齐部件，在无 SDK 的 WebGL2 工作室中驱动物理与面捕。</strong></a><br />
      <sub><strong>@misakagogogo</strong> · 🎬 · ❤️ 272 · 47-part rig · <a href="https://x.com/i/status/2130546112713179347">原帖</a> · <a href="./cases/misakagogogo-179347.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/momotomo1-584113.md"><img src="./assets/thumbs/momotomo1-584113.jpg" alt="Nano Banana 3 layer decomposition: API 洋红底生成 14 个零件，抠像合成 18 层 Live2D PSD 并用 Python 驱动。 (@momotomo1)" width="100%" /></a><br />
      <a href="./cases/momotomo1-584113.md"><strong>API 洋红底生成 14 个零件，抠像合成 18 层 Live2D PSD 并用 Python 驱动。</strong></a><br />
      <sub><strong>@momotomo1</strong> · 🎬 · ❤️ 260 · 18レイヤー · <a href="https://x.com/i/status/2130579862339584113">原帖</a> · <a href="./cases/momotomo1-584113.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/tetumemo-809204.md"><img src="./assets/thumbs/tetumemo-809204.jpg" alt="Nano Banana 3 layer decomposition: 免 API 与 Antigravity，仅靠 Gemini Task 拆层将猫娘立绘转为 Live2D。 (@tetumemo)" width="100%" /></a><br />
      <a href="./cases/tetumemo-809204.md"><strong>免 API 与 Antigravity，仅靠 Gemini Task 拆层将猫娘立绘转为 Live2D。</strong></a><br />
      <sub><strong>@tetumemo</strong> · 🎬 · ❤️ 65 · <a href="https://x.com/i/status/2130472724711809204">原帖</a> · <a href="./cases/tetumemo-809204.md">详情 (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/kumi0708-505825.md"><img src="./assets/thumbs/kumi0708-505825.jpg" alt="Nano Banana 3 layer decomposition: 不用 Live2D SDK，用 NB3 拆层配合 FFT 定位、WebGL 网格变形与弹簧物理驱动立绘。 (@kumi0708)" width="100%" /></a><br />
      <a href="./cases/kumi0708-505825.md"><strong>不用 Live2D SDK，用 NB3 拆层配合 FFT 定位、WebGL 网格变形与弹簧物理驱动立绘。</strong></a><br />
      <sub><strong>@kumi0708</strong> · 🎬 · ❤️ 62 · <a href="https://x.com/i/status/2130554834600505825">原帖</a> · <a href="./cases/kumi0708-505825.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/geekcatx-843025.md"><img src="./assets/thumbs/geekcatx-843025.jpg" alt="Nano Banana 3 layer decomposition: 将立绘拆为 16 层零件，做出带 Stencil 眼罩与弹簧物理的 120 FPS WebGL 查看器。 (@GeekCatX)" width="100%" /></a><br />
      <a href="./cases/geekcatx-843025.md"><strong>将立绘拆为 16 层零件，做出带 Stencil 眼罩与弹簧物理的 120 FPS WebGL 查看器。</strong></a><br />
      <sub><strong>@GeekCatX</strong> · 🎬 · 16 层 · <a href="https://x.com/i/status/2130587677577843025">原帖</a> · <a href="./cases/geekcatx-843025.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/evanpunk2077-846843.md"><img src="./assets/thumbs/evanpunk2077-846843.jpg" alt="Nano Banana 3 layer decomposition: 零手工修图，自动拆解大肥鱼立绘图层并补全遮挡，生成带视线追踪与物理晃动的网页 Live2D。 (@evanpunk2077)" width="100%" /></a><br />
      <a href="./cases/evanpunk2077-846843.md"><strong>零手工修图，自动拆解大肥鱼立绘图层并补全遮挡，生成带视线追踪与物理晃动的网页 Live2D。</strong></a><br />
      <sub><strong>@evanpunk2077</strong> · 🎬 · <a href="https://x.com/i/status/2130585240984846843">原帖</a> · <a href="./cases/evanpunk2077-846843.md">详情 (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/jaciezyt-415445.md"><img src="./assets/thumbs/jaciezyt-415445.jpg" alt="Nano Banana 3 layer decomposition: 单文件 SVG 含 6 张 1024px Z 轴透明 RGBA 图层，跑通 2.5D 转头与表情。 (@Jaciezyt)" width="100%" /></a><br />
      <a href="./cases/jaciezyt-415445.md"><strong>单文件 SVG 含 6 张 1024px Z 轴透明 RGBA 图层，跑通 2.5D 转头与表情。</strong></a><br />
      <sub><strong>@Jaciezyt</strong> · 🖼️ · <a href="https://x.com/i/status/2130598891368415445">原帖</a> · <a href="./cases/jaciezyt-415445.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/qlovedudu-988608.md"><img src="./assets/thumbs/qlovedudu-988608.jpg" alt="Nano Banana 3 layer decomposition: 开源纯 WebGL 网页，用原生 RGBA 拆层实现 Live2D 互动与 9 层 3D 切片展开。 (@QloveDudu)" width="100%" /></a><br />
      <a href="./cases/qlovedudu-988608.md"><strong>开源纯 WebGL 网页，用原生 RGBA 拆层实现 Live2D 互动与 9 层 3D 切片展开。</strong></a><br />
      <sub><strong>@QloveDudu</strong> · 🎬 · 9 layers · <a href="https://x.com/i/status/2130541356023988608">原帖</a> · <a href="./cases/qlovedudu-988608.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/densitylucky-828657.md"><img src="./assets/thumbs/densitylucky-828657.jpg" alt="Nano Banana 3 layer decomposition: 照片转 1024×256 RGBA 4 帧精灵图与 JSON 图集，1K 单张约 $0.0336。 (@Densitylucky)" width="100%" /></a><br />
      <a href="./cases/densitylucky-828657.md"><strong>照片转 1024×256 RGBA 4 帧精灵图与 JSON 图集，1K 单张约 $0.0336。</strong></a><br />
      <sub><strong>@Densitylucky</strong> · 🎬 · <a href="https://x.com/i/status/2130557809435828657">原帖</a> · <a href="./cases/densitylucky-828657.md">详情 (EN)</a></sub>
    </td>
  </tr>
</table>

## 海报与电商设计拆层

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/javilopen-440205.md"><img src="./assets/thumbs/javilopen-440205.jpg" alt="Nano Banana 3 layer decomposition: 将包装袋图像拆为带透明通道的独立图层，直接选中并旋转编辑印刷图形。 (@javilopen)" width="100%" /></a><br />
      <a href="./cases/javilopen-440205.md"><strong>将包装袋图像拆为带透明通道的独立图层，直接选中并旋转编辑印刷图形。</strong></a><br />
      <sub><strong>@javilopen</strong> · 🎬 · ❤️ 367 · <a href="https://x.com/i/status/2130409338678440205">原帖</a> · <a href="./cases/javilopen-440205.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/themattberman-187577.md"><img src="./assets/thumbs/themattberman-187577.jpg" alt="Nano Banana 3 layer decomposition: 将广告平面图拆分为可拖拽的 Figma 图层树，含人物、气泡、商品与重建背景。 (@TheMattBerman)" width="100%" /></a><br />
      <a href="./cases/themattberman-187577.md"><strong>将广告平面图拆分为可拖拽的 Figma 图层树，含人物、气泡、商品与重建背景。</strong></a><br />
      <sub><strong>@TheMattBerman</strong> · 🎬 · ❤️ 133 · <a href="https://x.com/i/status/2130445397961187577">原帖</a> · <a href="./cases/themattberman-187577.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/egao-dene-932356.md"><img src="./assets/thumbs/egao-dene-932356.jpg" alt="Nano Banana 3 layer decomposition: 4 轮实测：精准锁色并守住 1817×2272 Figma 透明层坐标，但 GIF 降至 360p。 (@egao_dene)" width="100%" /></a><br />
      <a href="./cases/egao-dene-932356.md"><strong>4 轮实测：精准锁色并守住 1817×2272 Figma 透明层坐标，但 GIF 降至 360p。</strong></a><br />
      <sub><strong>@egao_dene</strong> · 🎬 · <a href="https://x.com/i/status/2130518469166932356">原帖</a> · <a href="./cases/egao-dene-932356.md">详情 (EN)</a></sub>
    </td>
  </tr>
</table>

## 2.5D / 3D 场景与游戏分层

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/koraykv-934543.md"><img src="./assets/thumbs/koraykv-934543.jpg" alt="Nano Banana 3 layer decomposition: 将公园场景拆为 5 个深度图层，支持孤立拱门重打光与调整前后遮挡顺序。 (@koraykv)" width="100%" /></a><br />
      <a href="./cases/koraykv-934543.md"><strong>将公园场景拆为 5 个深度图层，支持孤立拱门重打光与调整前后遮挡顺序。</strong></a><br />
      <sub><strong>@koraykv</strong> · 🎬 · ❤️ 701 · 5 layers · <a href="https://x.com/i/status/2130359160021934543">原帖</a> · <a href="./cases/koraykv-934543.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nateherk-121108.md"><img src="./assets/thumbs/nateherk-121108.jpg" alt="Nano Banana 3 layer decomposition: 将单张产品图拆为多层并由 Claude 排布到不同景深平面，实现网页滚动视差。 (@nateherk)" width="100%" /></a><br />
      <a href="./cases/nateherk-121108.md"><strong>将单张产品图拆为多层并由 Claude 排布到不同景深平面，实现网页滚动视差。</strong></a><br />
      <sub><strong>@nateherk</strong> · 🎬 · ❤️ 218 · <a href="https://x.com/i/status/2130460840231121108">原帖</a> · <a href="./cases/nateherk-121108.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/sunset-evm-609756.md"><img src="./assets/thumbs/sunset-evm-609756.jpg" alt="Nano Banana 3 layer decomposition: 生成像素对齐的图层、深度图与法线图，结合 Neon 实现浏览器 60fps 实时光追重打光。 (@sunset_evm)" width="100%" /></a><br />
      <a href="./cases/sunset-evm-609756.md"><strong>生成像素对齐的图层、深度图与法线图，结合 Neon 实现浏览器 60fps 实时光追重打光。</strong></a><br />
      <sub><strong>@sunset_evm</strong> · 🎬 · ❤️ 129 · <a href="https://x.com/i/status/2130439988055609756">原帖</a> · <a href="./cases/sunset-evm-609756.md">详情 (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/davidpham-vh-558372.md"><img src="./assets/thumbs/davidpham-vh-558372.jpg" alt="Nano Banana 3 layer decomposition: 使用 NB3 视差工作流将场景拆分为多张独立透明图层，制作多层视差效果。 (@davidpham_vh)" width="100%" /></a><br />
      <a href="./cases/davidpham-vh-558372.md"><strong>使用 NB3 视差工作流将场景拆分为多张独立透明图层，制作多层视差效果。</strong></a><br />
      <sub><strong>@davidpham_vh</strong> · 🎬 · <a href="https://x.com/i/status/2130427067355558372">原帖</a> · <a href="./cases/davidpham-vh-558372.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/alpha-cat-726773.md"><img src="./assets/thumbs/alpha-cat-726773.jpg" alt="Nano Banana 3 layer decomposition: 制作分层 3D 推镜视频，呈现推镜过程中前景逐渐虚化的分层景深效果。 (@Alpha_Cat)" width="100%" /></a><br />
      <a href="./cases/alpha-cat-726773.md"><strong>制作分层 3D 推镜视频，呈现推镜过程中前景逐渐虚化的分层景深效果。</strong></a><br />
      <sub><strong>@Alpha_Cat</strong> · 🎬 · <a href="https://x.com/i/status/2130377869402726773">原帖</a> · <a href="./cases/alpha-cat-726773.md">详情 (EN)</a></sub>
    </td>
    <td width="33%"></td>
  </tr>
</table>

## 拆图层实测、多轮编辑与工作流

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googledeepmind-845824.md"><img src="./assets/thumbs/googledeepmind-845824.jpg" alt="Nano Banana 3 layer decomposition: GoogleDeepMind 官方发布演示，支持点选隔离对象、场景拆层与生成透明背景。 (@GoogleDeepMind)" width="100%" /></a><br />
      <a href="./cases/googledeepmind-845824.md"><strong>GoogleDeepMind 官方发布演示，支持点选隔离对象、场景拆层与生成透明背景。</strong></a><br />
      <sub><strong>@GoogleDeepMind</strong> · 🎬 · ❤️ 33.8K · <a href="https://x.com/i/status/2130347348953845824">原帖</a> · <a href="./cases/googledeepmind-845824.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googleai-088108.md"><img src="./assets/thumbs/googleai-088108.jpg" alt="Nano Banana 3 layer decomposition: 将扁平图拆为背景、物体与文字层并自动补全遮挡，支持透明底、SVG 及 HEX 字体控制。 (@GoogleAI)" width="100%" /></a><br />
      <a href="./cases/googleai-088108.md"><strong>将扁平图拆为背景、物体与文字层并自动补全遮挡，支持透明底、SVG 及 HEX 字体控制。</strong></a><br />
      <sub><strong>@GoogleAI</strong> · 🎬 · ❤️ 1.6K · <a href="https://x.com/i/status/2130347339936088108">原帖</a> · <a href="./cases/googleai-088108.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googledevs-170655.md"><img src="./assets/thumbs/googledevs-170655.jpg" alt="Nano Banana 3 layer decomposition: 介绍图层拆解补全、空间遮罩与实时 SVG，并演示草图多轮转 Blender 3D 打印台灯。 (@googledevs)" width="100%" /></a><br />
      <a href="./cases/googledevs-170655.md"><strong>介绍图层拆解补全、空间遮罩与实时 SVG，并演示草图多轮转 Blender 3D 打印台灯。</strong></a><br />
      <sub><strong>@googledevs</strong> · 🎬 · ❤️ 569 · <a href="https://x.com/i/status/2130347734054170655">原帖</a> · <a href="./cases/googledevs-170655.md">详情 (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/higgsfield-858828.md"><img src="./assets/thumbs/higgsfield-858828.jpg" alt="Nano Banana 3 layer decomposition: Higgsfield 接入演示，支持图层拆解、遮罩透明、HEX 改色字体编辑与 8K 超分。 (@higgsfield)" width="100%" /></a><br />
      <a href="./cases/higgsfield-858828.md"><strong>Higgsfield 接入演示，支持图层拆解、遮罩透明、HEX 改色字体编辑与 8K 超分。</strong></a><br />
      <sub><strong>@higgsfield</strong> · 🎬 · ❤️ 560 · <a href="https://x.com/i/status/2130476090015858828">原帖</a> · <a href="./cases/higgsfield-858828.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/photonstorm-390559.md"><img src="./assets/thumbs/photonstorm-390559.jpg" alt="Nano Banana 3 layer decomposition: 475 项游戏美术实测：单次拆出 20 个补全透明图层、分层 SVG、硬遮罩及 3D 贴图重绘。 (@photonstorm)" width="100%" /></a><br />
      <a href="./cases/photonstorm-390559.md"><strong>475 项游戏美术实测：单次拆出 20 个补全透明图层、分层 SVG、硬遮罩及 3D 贴图重绘。</strong></a><br />
      <sub><strong>@photonstorm</strong> · 🎬 · ❤️ 303 · 20 layers · <a href="https://x.com/i/status/2130348942789390559">原帖</a> · <a href="./cases/photonstorm-390559.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/lloydhightower-540252.md"><img src="./assets/thumbs/lloydhightower-540252.jpg" alt="Nano Banana 3 layer decomposition: 将单张旧橄榄球照片拆分为像素对齐的透明 PNG 图层，并自动补全干净背景。 (@lloydhightower)" width="100%" /></a><br />
      <a href="./cases/lloydhightower-540252.md"><strong>将单张旧橄榄球照片拆分为像素对齐的透明 PNG 图层，并自动补全干净背景。</strong></a><br />
      <sub><strong>@lloydhightower</strong> · 🎬 · ❤️ 254 · <a href="https://x.com/i/status/2130355747955540252">原帖</a> · <a href="./cases/lloydhightower-540252.md">详情 (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googlecloudtech-866778.md"><img src="./assets/thumbs/googlecloudtech-866778.jpg" alt="Nano Banana 3 layer decomposition: Google Cloud API 开发指南，展示三层 SVG 拆解、透明背景与遮罩局部编辑。 (@GoogleCloudTech)" width="100%" /></a><br />
      <a href="./cases/googlecloudtech-866778.md"><strong>Google Cloud API 开发指南，展示三层 SVG 拆解、透明背景与遮罩局部编辑。</strong></a><br />
      <sub><strong>@GoogleCloudTech</strong> · 🖼️ · ❤️ 240 · <a href="https://x.com/i/status/2130346683296866778">原帖</a> · <a href="./cases/googlecloudtech-866778.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nikhilbhima-375457.md"><img src="./assets/thumbs/nikhilbhima-375457.jpg" alt="Nano Banana 3 layer decomposition: 将东京街景拆分为带透明背景的独立物体图层，可在画面中拆解整条街道。 (@nikhilbhima)" width="100%" /></a><br />
      <a href="./cases/nikhilbhima-375457.md"><strong>将东京街景拆分为带透明背景的独立物体图层，可在画面中拆解整条街道。</strong></a><br />
      <sub><strong>@nikhilbhima</strong> · 🎬 · ❤️ 190 · <a href="https://x.com/i/status/2130391816323375457">原帖</a> · <a href="./cases/nikhilbhima-375457.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/kristofcreative-081189.md"><img src="./assets/thumbs/kristofcreative-081189.jpg" alt="Nano Banana 3 layer decomposition: 先生成图像再执行「convert to layers」，在编辑器中拆分为可编辑多图层。 (@kristofcreative)" width="100%" /></a><br />
      <a href="./cases/kristofcreative-081189.md"><strong>先生成图像再执行「convert to layers」，在编辑器中拆分为可编辑多图层。</strong></a><br />
      <sub><strong>@kristofcreative</strong> · 🎬 · ❤️ 182 · <a href="https://x.com/i/status/2130387448912081189">原帖</a> · <a href="./cases/kristofcreative-081189.md">详情 (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/chanduthota-686676.md"><img src="./assets/thumbs/chanduthota-686676.jpg" alt="Nano Banana 3 layer decomposition: 将图像分层与单元素编辑集成进 Google Pics、Docs、Slides 和 Drive。 (@ChanduThota)" width="100%" /></a><br />
      <a href="./cases/chanduthota-686676.md"><strong>将图像分层与单元素编辑集成进 Google Pics、Docs、Slides 和 Drive。</strong></a><br />
      <sub><strong>@ChanduThota</strong> · 🎬 · ❤️ 138 · <a href="https://x.com/i/status/2130352171971686676">原帖</a> · <a href="./cases/chanduthota-686676.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/crlaze-979384.md"><img src="./assets/thumbs/crlaze-979384.jpg" alt="Nano Banana 3 layer decomposition: 汇总 12 项能力：3–6 层对齐 PNG 拆层、透明抠图、硬遮罩、深度图与分层 SVG。 (@crlaze)" width="100%" /></a><br />
      <a href="./cases/crlaze-979384.md"><strong>汇总 12 项能力：3–6 层对齐 PNG 拆层、透明抠图、硬遮罩、深度图与分层 SVG。</strong></a><br />
      <sub><strong>@crlaze</strong> · 🎬 · ❤️ 102 · 3–6 aligned PNG layers · <a href="https://x.com/i/status/2130365831267979384">原帖</a> · <a href="./cases/crlaze-979384.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/direkturcrypto-638301.md"><img src="./assets/thumbs/direkturcrypto-638301.jpg" alt="Nano Banana 3 layer decomposition: 免费版实测局部改摩托车配色、保留字体改标题，并导出镂空透明 PNG 分层海报。 (@direkturcrypto)" width="100%" /></a><br />
      <a href="./cases/direkturcrypto-638301.md"><strong>免费版实测局部改摩托车配色、保留字体改标题，并导出镂空透明 PNG 分层海报。</strong></a><br />
      <sub><strong>@direkturcrypto</strong> · 🎬 · ❤️ 90 · <a href="https://x.com/i/status/2130371686025638301">原帖</a> · <a href="./cases/direkturcrypto-638301.md">详情 (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/jackwoth98-064309.md"><img src="./assets/thumbs/jackwoth98-064309.jpg" alt="Nano Banana 3 layer decomposition: 演示原生透明通道、图层拆解、物体抠图、硬遮罩编辑与可编辑分层 SVG 能力。 (@JackWoth98)" width="100%" /></a><br />
      <a href="./cases/jackwoth98-064309.md"><strong>演示原生透明通道、图层拆解、物体抠图、硬遮罩编辑与可编辑分层 SVG 能力。</strong></a><br />
      <sub><strong>@JackWoth98</strong> · 🎬 · ❤️ 80 · <a href="https://x.com/i/status/2130349651828064309">原帖</a> · <a href="./cases/jackwoth98-064309.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/jangxiin-521376.md"><img src="./assets/thumbs/jangxiin-521376.jpg" alt="Nano Banana 3 layer decomposition: 在摩天轮天空手写圈画「改成雨天」草图指令，完成精准局部图层重绘。 (@JangXiin)" width="100%" /></a><br />
      <a href="./cases/jangxiin-521376.md"><strong>在摩天轮天空手写圈画「改成雨天」草图指令，完成精准局部图层重绘。</strong></a><br />
      <sub><strong>@JangXiin</strong> · 🖼️ · <a href="https://x.com/i/status/2130550865463521376">原帖</a> · <a href="./cases/jangxiin-521376.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/direkturcrypto-187637.md"><img src="./assets/thumbs/direkturcrypto-187637.jpg" alt="Nano Banana 3 layer decomposition: 2 分钟教程：免费版拆解海报为透明 PNG 图层，并保持原字体改标题与局部改色。 (@direkturcrypto)" width="100%" /></a><br />
      <a href="./cases/direkturcrypto-187637.md"><strong>2 分钟教程：免费版拆解海报为透明 PNG 图层，并保持原字体改标题与局部改色。</strong></a><br />
      <sub><strong>@direkturcrypto</strong> · 🎬 · <a href="https://x.com/i/status/2130443304777187637">原帖</a> · <a href="./cases/direkturcrypto-187637.md">详情 (EN)</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/yangleiocx3-987061.md"><img src="./assets/thumbs/yangleiocx3-987061.jpg" alt="Nano Banana 3 layer decomposition: 用《神奈川冲浪里》横评四款模型拆 7 层，仅 NB3 一次输出 7 张 2K 原生透明底 PNG。 (@yangleiocx3)" width="100%" /></a><br />
      <a href="./cases/yangleiocx3-987061.md"><strong>用《神奈川冲浪里》横评四款模型拆 7 层，仅 NB3 一次输出 7 张 2K 原生透明底 PNG。</strong></a><br />
      <sub><strong>@yangleiocx3</strong> · 🎬 · 7 layers · <a href="https://x.com/i/status/2130518218468987061">原帖</a> · <a href="./cases/yangleiocx3-987061.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/survivors492814-725915.md"><img src="./assets/thumbs/survivors492814-725915.jpg" alt="Nano Banana 3 layer decomposition: NB3 搭配 Neon 演示一键拆解独立图层、补全遮挡背景、局部重绘与可编辑分层 SVG。 (@Survivors492814)" width="100%" /></a><br />
      <a href="./cases/survivors492814-725915.md"><strong>NB3 搭配 Neon 演示一键拆解独立图层、补全遮挡背景、局部重绘与可编辑分层 SVG。</strong></a><br />
      <sub><strong>@Survivors492814</strong> · 🎬 · <a href="https://x.com/i/status/2130463308486725915">原帖</a> · <a href="./cases/survivors492814-725915.md">详情 (EN)</a></sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/dextune-609663.md"><img src="./assets/thumbs/dextune-609663.jpg" alt="Nano Banana 3 layer decomposition: 开源入门代码库（TS/Python/REST），提供图层拆解、分层 SVG、硬遮罩与 8K 放大示例。 (@dextune)" width="100%" /></a><br />
      <a href="./cases/dextune-609663.md"><strong>开源入门代码库（TS/Python/REST），提供图层拆解、分层 SVG、硬遮罩与 8K 放大示例。</strong></a><br />
      <sub><strong>@dextune</strong> · 🖼️ · <a href="https://x.com/i/status/2130520313104609663">原帖</a> · <a href="./cases/dextune-609663.md">详情 (EN)</a></sub>
    </td>
  </tr>
</table>

## 开源分层工具与在线演示

| 项目 | 分类 | Stars | 在线演示 | 简介 |
| --- | --- | ---: | --- | --- |
| [livliv-dev/player](https://github.com/livliv-dev/player) | `live2d_character` | 1717 | [演示](https://livliv-dev.github.io/player/example/import.html) | 零依赖 WebGL2 二次元角色播放器（~57 KB gz），支持口型同步、面捕与直读分层 PSD 及各大 NB3 拆件包。 |
| [scumble-app/scumble](https://github.com/scumble-app/scumble) | `editor_studio` | 195 | [演示](https://scumble-app.github.io/scumble/) | 开源 AI 局部重绘编辑器，支持独立图层与 PSD 导出。 |
| [xikhar/playbanana3](https://github.com/xikhar/playbanana3) | `3d_scene` | 113 | [演示](https://xikhar.github.io/playbanana3/) | 基于 NB3 深度与法线图在浏览器重建可交互 3D 场景。 |
| [VITASID57/nanobanana3-live2d-playground](https://github.com/VITASID57/nanobanana3-live2d-playground) | `live2d_character` | 5 | [演示](https://vitasid57.github.io/nanobanana3-live2d-playground/) | 零依赖 WebGL Live2D 与 9 层琉璃解剖游乐场。 |
| [BAIKEMARK/happy-figure-edit](https://github.com/BAIKEMARK/happy-figure-edit) | `svg_pptx_design` | 4 | — | 多层科研图转可编辑 SVG/PPTX，含逐像素质检修补。 |
| [MaximeRivest/spritecraftai](https://github.com/MaximeRivest/spritecraftai) | `game_sprite` | 3 | [演示](https://ai.studio/apps/drive/12nR48PbPJvf1xlx0ienBo15UqCxRoxv5) | 基于 AI Studio 的 NB3 精灵图 GIF 应用。 |
| [CodingCatDev/nano-banana-3-layers-starter](https://github.com/CodingCatDev/nano-banana-3-layers-starter) | `sdk_starter` | 2 | — | TS/Python NB3 分层、SVG 与 8K 模板。 |
| [fanhhh1103/nano-banana-3-live2d-rig](https://github.com/fanhhh1103/nano-banana-3-live2d-rig) | `live2d_character` | 1 | — | 25 部件提取与零依赖 WebGL2 Live2D 查看器。 |
| [harslan/alight](https://github.com/harslan/alight) | `3d_scene` | 1 | — | 用 NB3 法线与深度图将平面图转为可打光 2.5D 场景。 |
| [machina-exm/banana-studio](https://github.com/machina-exm/banana-studio) | `editor_studio` | 1 | — | 零构建本地 NB3 工作台，含空间画布、图层室与精灵游戏。 |
| [10291124jcjc-dotcom/interactive-ecard-studio-skill](https://github.com/10291124jcjc-dotcom/interactive-ecard-studio-skill) | `svg_pptx_design` | 0 | — | 基于 NB3 透明插画与前端物理交互的电子贺卡生成技能。 |
| [KaishuShito/tactile-tech-slides](https://github.com/KaishuShito/tactile-tech-slides) | `svg_pptx_design` | 0 | — | 用 NB3 透明图生成 16:9 HTML 幻灯片的技能。 |
| [dominonotesexpert/hd2d-nano-banana-3-pipeline](https://github.com/dominonotesexpert/hd2d-nano-banana-3-pipeline) | `3d_scene` | 0 | [演示](https://dominonotesexpert.github.io/hd2d-nano-banana-3-pipeline/) | 单图拆 5 层生成 Godot 4/WebGL2 场景。 |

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

完整 API 参数与避坑指南见： [data/layering-recipes.zh-CN.md](./data/layering-recipes.zh-CN.md)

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

- [Gemini Nano Banana 3 模型卡](https://aistudio.google.com/docs/models/gemini-nano-banana-3) — AI Studio 官方模型卡，介绍 gemini-nano-banana-3 的能力边界、规格限制与定价。
- [Gemini API 图像生成指南](https://aistudio.google.com/docs/image-generation) — Gemini API 官方文档，涵盖透明 RGBA 输出、图层拆解、svg_layering、硬遮罩与超分放大。
- [Nano Banana 3 开发者指南 (Google Cloud)](https://cloud.google.com/blog/topics/developers-practitioners/devs-guide-to-nano-banana-3) — Google Cloud 开发者博客，详解 Interactions API 参数、分层 thinking_level 设置与多轮工作流。
- [Nano Banana 终极提示词指南](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana) — 官方 Prompt 最佳实践，涵盖排版文字控制、HEX 锁色、主体隔离与避免背景伪影。
- [Nano Banana 3 发布公告](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) — Google 官方发布博客，介绍 Nano Banana 3 的原生分层、高密度视觉感知与 8K 支持。
- [Google Antigravity: Nano Banana 3](https://antigravity.google/blog/nano-banana-3/) — Antigravity 官方博文，介绍结合 Nano Banana 3 图像生成与分层的智能体工作流。
- [Google Gemini Cookbook: Nano Banana 快速入门](https://github.com/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb) — 可在 Colab 直接运行的官方 Jupyter Notebook 示例，快速上手 Nano Banana 生成与编辑。
- [Gemini API 图像生成文档 (ai.google.dev)](https://ai.google.dev/gemini-api/docs/image-generation) — ai.google.dev 官方标准入口，重定向至 AI Studio 图像生成文档。

## 致谢与下架说明

本仓库收录的所有案例与演示均归原作者（`@author`）及对应开源项目维护者所有，每条条目均附原始出处链接。如您是原作者并希望修改署名或移除相关素材，请提交 Issue 或联系维护者处理。

## 开源协议

本仓库整理内容与构建脚本采用 [MIT License](./LICENSE) 开源。
