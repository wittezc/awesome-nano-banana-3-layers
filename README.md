**English** · [简体中文](./README.zh-CN.md)

# Awesome Nano Banana 3 Layers

<p align="center">
  <img src="./assets/_readme/mosaic.jpg" alt="Awesome Nano Banana 3 Layers Showcase" width="800" />
</p>

A curated collection of high-signal **Google Nano Banana 3** native layering showcases (RGBA decomposition, Live2D rigging, editable SVG/PPT, depth/normal maps, and 2.5D/3D scenes), open-source tools, and copy-ready prompt recipes.

![Cases](https://img.shields.io/badge/Cases-52-blue) ![Open--Source Tools](https://img.shields.io/badge/Open--Source%20Tools-12-green) ![Official Guides](https://img.shields.io/badge/Official%20Guides-8-orange) ![Updated](https://img.shields.io/badge/Updated-2026--12--09-lightgrey)

Looking to turn layered anime art straight into a working VTuber or PNGTuber avatar? Try [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) (or [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers)).

## Contents

- [Character, Live2D & VTuber Rigging (18)](#character-live2d-vtuber-rigging)
- [Poster, E-commerce & Design Layers (4)](#poster-e-commerce-design-layers)
- [2.5D, 3D Scenes & Game Environments (5)](#25d-3d-scenes-game-environments)
- [Layering Techniques, Demos & Workflows (25)](#layering-techniques-demos-workflows)
- [Open-Source Layering Tools & Live Demos](#open-source-layering-tools--live-demos)
- [Copy-Ready Layering Prompt Recipes](#copy-ready-layering-prompt-recipes)
- [Official Google References](#official-google-references)
- [Credits & Takedown](#credits--takedown)
- [License](#license)

## Character, Live2D & VTuber Rigging

> Turn extracted character parts into a live avatar: try [MakeVTuber](https://makevtuber.com/ai-vtuber-model?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers) or [PNGTuber Maker](https://makevtuber.com/pngtuber?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-layers).

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/rickye55-047455.md"><img src="./assets/cases/rickye55-047455.jpg" alt="@rickye55" width="100%" /></a><br />
      <strong>@rickye55</strong> · <a href="https://x.com/i/status/2130463088210047455">Post</a> · <a href="./cases/rickye55-047455.md">Details</a><br />
      作者实测用 Nano Banana 3 两次请求将人物拆分为 17 个图层并用于 2.5D 自动绑定，附实测演示画面与耗时成本数据。<br />
      <sub>17 layers · rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/iamai-omni-592842.md"><img src="./assets/cases/iamai-omni-592842.jpg" alt="@iamai_omni" width="100%" /></a><br />
      <strong>@iamai_omni</strong> · <a href="https://x.com/i/status/2130515288827592842">Post</a> · <a href="./cases/iamai-omni-592842.md">Details</a><br />
      Builds open-source tool KomaRig using NB3 native transparent layers and occlusion inpainting to split an anim…<br />
      <sub>rgba-layers, background-inpaint, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/sonic0828-856208.md"><img src="./assets/cases/sonic0828-856208.jpg" alt="@sonic0828" width="100%" /></a><br />
      <strong>@sonic0828</strong> · <a href="https://x.com/i/status/2130490442617856208">Post</a> · <a href="./cases/sonic0828-856208.md">Details</a><br />
      Reports a workflow splitting an anime character illustration into independent parts with NB3 and assembling a…<br />
      <sub>rgba-layers, live2d-rig</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/misakagogogo-179347.md"><img src="./assets/cases/misakagogogo-179347.jpg" alt="@misakagogogo" width="100%" /></a><br />
      <strong>@misakagogogo</strong> · <a href="https://x.com/i/status/2130546112713179347">Post</a> · <a href="./cases/misakagogogo-179347.md">Details</a><br />
      作者使用 Nano Banana 3 从单张角色立绘拆出 47 个原生 RGBA 部件，并在自研 WebGL2 Live2D Studio 中实现实时面捕与物理驱动。<br />
      <sub>47-part rig · rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/momotomo1-584113.md"><img src="./assets/cases/momotomo1-584113.jpg" alt="@momotomo1" width="100%" /></a><br />
      <strong>@momotomo1</strong> · <a href="https://x.com/i/status/2130579862339584113">Post</a> · <a href="./cases/momotomo1-584113.md">Details</a><br />
      Uses NB3 via API to generate 14 separate character part layers with hidden-part inpainting on magenta backgro…<br />
      <sub>18レイヤー · background-inpaint, psd-export, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nayuengin-842163.md"><img src="./assets/cases/nayuengin-842163.jpg" alt="@nayuengin" width="100%" /></a><br />
      <strong>@nayuengin</strong> · <a href="https://x.com/i/status/2130515027530842163">Post</a> · <a href="./cases/nayuengin-842163.md">Details</a><br />
      Highlights a video splitting a locally generated anime illustration into parts with NB3 and assembling a para…<br />
      <sub>rgba-layers, live2d-rig</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/tetumemo-809204.md"><img src="./assets/cases/tetumemo-809204.jpg" alt="@tetumemo" width="100%" /></a><br />
      <strong>@tetumemo</strong> · <a href="https://x.com/i/status/2130472724711809204">Post</a> · <a href="./cases/tetumemo-809204.md">Details</a><br />
      First-hand test using NB3 layer separation and Gemini&#x27;s Task feature (without API or Antigravity) to convert…<br />
      <sub>rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/kumi0708-505825.md"><img src="./assets/cases/kumi0708-505825.jpg" alt="@kumi0708" width="100%" /></a><br />
      <strong>@kumi0708</strong> · <a href="https://x.com/i/status/2130554834600505825">Post</a> · <a href="./cases/kumi0708-505825.md">Details</a><br />
      First-hand demo using NB3&#x27;s layer splitting feature to animate a single anime character illustration into a L…<br />
      <sub>rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/tetumemo-208399.md"><img src="./assets/cases/tetumemo-208399.jpg" alt="@tetumemo" width="100%" /></a><br />
      <strong>@tetumemo</strong> · <a href="https://x.com/i/status/2130565634241208399">Post</a> · <a href="./cases/tetumemo-208399.md">Details</a><br />
      Summarizes AiDeNier&#x27;s 3-step workflow splitting a local illustration into parts with NB3 and assembling a bro…<br />
      <sub>rgba-layers, live2d-rig</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/geekcatx-843025.md"><img src="./assets/cases/geekcatx-843025.jpg" alt="@GeekCatX" width="100%" /></a><br />
      <strong>@GeekCatX</strong> · <a href="https://x.com/i/status/2130587677577843025">Post</a> · <a href="./cases/geekcatx-843025.md">Details</a><br />
      Splits a static character illustration into 16 independent layers using NB3 and builds a 120 FPS WebGL Live2D…<br />
      <sub>16 层 · rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/evanpunk2077-846843.md"><img src="./assets/cases/evanpunk2077-846843.jpg" alt="@evanpunk2077" width="100%" /></a><br />
      <strong>@evanpunk2077</strong> · <a href="https://x.com/i/status/2130585240984846843">Post</a> · <a href="./cases/evanpunk2077-846843.md">Details</a><br />
      作者使用 Nano Banana 3 自动拆解 DeepSeek 大肥鱼立绘图层并补全遮挡部位，结合 WebGL2 生成可互动 Live2D 模型。<br />
      <sub>rgba-layers, background-inpaint, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/jaciezyt-415445.md"><img src="./assets/cases/jaciezyt-415445.jpg" alt="@Jaciezyt" width="100%" /></a><br />
      <strong>@Jaciezyt</strong> · <a href="https://x.com/i/status/2130598891368415445">Post</a> · <a href="./cases/jaciezyt-415445.md">Details</a><br />
      实测 Nano Banana 3 生成的单文件多层 SVG，按 Z 轴包含 6 张 1024×1024 原生透明 RGBA 图层并跑通 2.5D 转头与表情驱动。<br />
      <sub>editable-svg, rgba-layers, transparent-png</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/qlovedudu-988608.md"><img src="./assets/cases/qlovedudu-988608.jpg" alt="@QloveDudu" width="100%" /></a><br />
      <strong>@QloveDudu</strong> · <a href="https://x.com/i/status/2130541356023988608">Post</a> · <a href="./cases/qlovedudu-988608.md">Details</a><br />
      作者用 Nano Banana 3 原生 RGBA 拆层与纯 WebGL 将角色设定图做成开源双幕交互网页，实现 Live2D 物理互动与 9 层 3D 切片透视。<br />
      <sub>9 layers · rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/densitylucky-995317.md"><img src="./assets/cases/densitylucky-995317.jpg" alt="@Densitylucky" width="100%" /></a><br />
      <strong>@Densitylucky</strong> · <a href="https://x.com/i/status/2130585921707995317">Post</a> · <a href="./cases/densitylucky-995317.md">Details</a><br />
      转述并展示日本开发者用 Nano Banana 3 拆件分层后结合 Antigravity 绑定物理的 158 FPS Live2D 动态皮套界面。<br />
      <sub>rgba-layers, background-inpaint, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/xulijian1994-049901.md"><img src="./assets/cases/xulijian1994-049901.jpg" alt="@xulijian1994" width="100%" /></a><br />
      <strong>@xulijian1994</strong> · <a href="https://x.com/i/status/2130540832810049901">Post</a> · <a href="./cases/xulijian1994-049901.md">Details</a><br />
      转述开发者用两次 API 请求、3 分钟约 1 美元将人物立绘拆成 17 个精细图层并自动骨骼绑定的案例，附带商业落地分析。<br />
      <sub>17 layers · rgba-layers, live2d-rig</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/densitylucky-828657.md"><img src="./assets/cases/densitylucky-828657.jpg" alt="@Densitylucky" width="100%" /></a><br />
      <strong>@Densitylucky</strong> · <a href="https://x.com/i/status/2130557809435828657">Post</a> · <a href="./cases/densitylucky-828657.md">Details</a><br />
      展示用 Nano Banana 3 搭配 Sprite Hop 工具将照片转为 1024×256 原生 RGBA 透明底 4 帧游戏精灵图与 JSON 图集，并对比 GPT Image 2.6。<br />
      <sub>rgba-layers, transparent-png, background-inpaint</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/gshota666-631013.md"><img src="./assets/cases/gshota666-631013.jpg" alt="@gshota666" width="100%" /></a><br />
      <strong>@gshota666</strong> · <a href="https://x.com/i/status/2130586750187631013">Post</a> · <a href="./cases/gshota666-631013.md">Details</a><br />
      转述视频演示：两次 API 请求将人物立绘拆为 18 个独立图层并通过 Catchlight 自动绑骨实现眨眼等动态效果。<br />
      <sub>18 layers · rgba-layers, live2d-rig</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/qlovedudu-180652.md"><img src="./assets/cases/qlovedudu-180652.jpg" alt="@QloveDudu" width="100%" /></a><br />
      <strong>@QloveDudu</strong> · <a href="https://x.com/i/status/2130542441472180652">Post</a> · <a href="./cases/qlovedudu-180652.md">Details</a><br />
      作者用 Nano Banana 3 原生 RGBA 拆层构建零依赖 WebGL 交互式 Live2D 与 9 层 3D 解剖展示项目，含实机界面截图与开源仓库<br />
      <sub>9 layers · rgba-layers, live2d-rig</sub>
    </td>
  </tr>
</table>

## Poster, E-commerce & Design Layers

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/javilopen-440205.md"><img src="./assets/cases/javilopen-440205.jpg" alt="@javilopen" width="100%" /></a><br />
      <strong>@javilopen</strong> · <a href="https://x.com/i/status/2130409338678440205">Post</a> · <a href="./cases/javilopen-440205.md">Details</a><br />
      展示 Nano Banana 3 拆解图层与透明通道、直接选中并旋转编辑包装袋印刷图形的演示视频。<br />
      <sub>rgba-layers, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/javilop-512514.md"><img src="./assets/cases/javilop-512514.jpg" alt="@javilop" width="100%" /></a><br />
      <strong>@javilop</strong> · <a href="https://x.com/i/status/2130409605205512514">Post</a> · <a href="./cases/javilop-512514.md">Details</a><br />
      西班牙语推文展示 Nano Banana 3 图层拆解与直接选中旋转包装袋印刷图形的演示视频。<br />
      <sub>rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/themattberman-187577.md"><img src="./assets/cases/themattberman-187577.jpg" alt="@TheMattBerman" width="100%" /></a><br />
      <strong>@TheMattBerman</strong> · <a href="https://x.com/i/status/2130445397961187577">Post</a> · <a href="./cases/themattberman-187577.md">Details</a><br />
      展示 NB3 将广告平面图拆分为完整可拖拽的 Figma 图层树（含气泡、人物、商品袋、重建背景等）。<br />
      <sub>rgba-layers, background-inpaint, editable-svg</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/egao-dene-932356.md"><img src="./assets/cases/egao-dene-932356.jpg" alt="@egao_dene" width="100%" /></a><br />
      <strong>@egao_dene</strong> · <a href="https://x.com/i/status/2130518469166932356">Post</a> · <a href="./cases/egao-dene-932356.md">Details</a><br />
      作者用同 Prompt 跑 4 轮商业海报改稿实测，验证 Nano Banana 3 按 #EA580C 改色锁背景并拆透明层进 Figma 可守住 1817×2272 原画布坐标。<br />
      <sub>hex-font, transparent-png, rgba-layers</sub>
    </td>
    <td width="33%"></td>
    <td width="33%"></td>
  </tr>
</table>

## 2.5D, 3D Scenes & Game Environments

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/koraykv-934543.md"><img src="./assets/cases/koraykv-934543.jpg" alt="@koraykv" width="100%" /></a><br />
      <strong>@koraykv</strong> · <a href="https://x.com/i/status/2130359160021934543">Post</a> · <a href="./cases/koraykv-934543.md">Details</a><br />
      展示团队基于 Nano Banana 3 构建的交互式演示，将华盛顿广场公园拆分为 5 个深度图层并支持重光与深度排序。<br />
      <sub>5 layers · depth-normal, rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nateherk-121108.md"><img src="./assets/cases/nateherk-121108.jpg" alt="@nateherk" width="100%" /></a><br />
      <strong>@nateherk</strong> · <a href="https://x.com/i/status/2130460840231121108">Post</a> · <a href="./cases/nateherk-121108.md">Details</a><br />
      作者用 NB3 将单张产品图拆分为多层，再结合 Claude 制作出带有滚动视差的网页设计实测演示。<br />
      <sub>rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/sunset-evm-609756.md"><img src="./assets/cases/sunset-evm-609756.jpg" alt="@sunset_evm" width="100%" /></a><br />
      <strong>@sunset_evm</strong> · <a href="https://x.com/i/status/2130439988055609756">Post</a> · <a href="./cases/sunset-evm-609756.md">Details</a><br />
      作者用 NB3 像素级生成照片、图层、深度图与法线图，并在浏览器中实现 60fps 实时光线追踪重打光演示。<br />
      <sub>rgba-layers, depth-normal</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/davidpham-vh-558372.md"><img src="./assets/cases/davidpham-vh-558372.jpg" alt="@davidpham_vh" width="100%" /></a><br />
      <strong>@davidpham_vh</strong> · <a href="https://x.com/i/status/2130427067355558372">Post</a> · <a href="./cases/davidpham-vh-558372.md">Details</a><br />
      作者使用 Nano Banana 3 parallax skill 制作多层透明图像视差场景的实测作品<br />
      <sub>transparent-png, rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/alpha-cat-726773.md"><img src="./assets/cases/alpha-cat-726773.jpg" alt="@Alpha_Cat" width="100%" /></a><br />
      <strong>@Alpha_Cat</strong> · <a href="https://x.com/i/status/2130377869402726773">Post</a> · <a href="./cases/alpha-cat-726773.md">Details</a><br />
      作者使用 Nano Banana 3 制作分层 3D 视频，画面展示推镜过程中前景逐渐虚化的分层景深效果<br />
      <sub>Core Case</sub>
    </td>
    <td width="33%"></td>
  </tr>
</table>

## Layering Techniques, Demos & Workflows

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googledeepmind-845824.md"><img src="./assets/cases/googledeepmind-845824.jpg" alt="@GoogleDeepMind" width="100%" /></a><br />
      <strong>@GoogleDeepMind</strong> · <a href="https://x.com/i/status/2130347348953845824">Post</a> · <a href="./cases/googledeepmind-845824.md">Details</a><br />
      GoogleDeepMind 官方发布 Nano Banana 3，演示视频展示点选隔离对象与场景拆层效果。<br />
      <sub>rgba-layers, transparent-png, multi-turn</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nanobanana-889653.md"><img src="./assets/cases/nanobanana-889653.jpg" alt="@NanoBanana" width="100%" /></a><br />
      <strong>@NanoBanana</strong> · <a href="https://x.com/i/status/2130347878157889653">Post</a> · <a href="./cases/nanobanana-889653.md">Details</a><br />
      NanoBanana 官方发布演示视频，展示透明背景、图层拆解、HEX 颜色与字体控制及多轮一致性能力。<br />
      <sub>transparent-png, rgba-layers, hex-font</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/google-020494.md"><img src="./assets/cases/google-020494.jpg" alt="@Google" width="100%" /></a><br />
      <strong>@Google</strong> · <a href="https://x.com/i/status/2130348006130020494">Post</a> · <a href="./cases/google-020494.md">Details</a><br />
      Google 官方发布演示视频，展示 Nano Banana 3 的图层、对象、HEX 颜色与字体控制及多轮编辑能力。<br />
      <sub>rgba-layers, hex-font, multi-turn</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/googleai-088108.md"><img src="./assets/cases/googleai-088108.jpg" alt="@GoogleAI" width="100%" /></a><br />
      <strong>@GoogleAI</strong> · <a href="https://x.com/i/status/2130347339936088108">Post</a> · <a href="./cases/googleai-088108.md">Details</a><br />
      GoogleAI 官方长推与演示视频，系统展示扁平图拆层补全、透明背景、可编辑 SVG、HEX/字体控制及多轮编辑。<br />
      <sub>rgba-layers, background-inpaint, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/vamsibatchuk-566059.md"><img src="./assets/cases/vamsibatchuk-566059.jpg" alt="@vamsibatchuk" width="100%" /></a><br />
      <strong>@vamsibatchuk</strong> · <a href="https://x.com/i/status/2130348878591566059">Post</a> · <a href="./cases/vamsibatchuk-566059.md">Details</a><br />
      转发官方演示视频，展示 Nano Banana 3 隔离对象、拆分为可编辑图层、导出 SVG 及精确 HEX 调色能力。<br />
      <sub>rgba-layers, editable-svg, hex-font</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googledevs-170655.md"><img src="./assets/cases/googledevs-170655.jpg" alt="@googledevs" width="100%" /></a><br />
      <strong>@googledevs</strong> · <a href="https://x.com/i/status/2130347734054170655">Post</a> · <a href="./cases/googledevs-170655.md">Details</a><br />
      Google Developers 官方推文与演示视频，介绍并展示图层拆解补全、空间遮罩、实时 SVG 及多轮草图转 3D 建模工作流。<br />
      <sub>rgba-layers, background-inpaint, hard-mask</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/higgsfield-858828.md"><img src="./assets/cases/higgsfield-858828.jpg" alt="@higgsfield" width="100%" /></a><br />
      <strong>@higgsfield</strong> · <a href="https://x.com/i/status/2130476090015858828">Post</a> · <a href="./cases/higgsfield-858828.md">Details</a><br />
      Higgsfield 接入 Nano Banana 3 的演示视频，展示像编辑设计文件一样拆解图层、遮罩透明与字体编辑的效果。<br />
      <sub>rgba-layers, hard-mask, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/saboo-shubham-574217.md"><img src="./assets/cases/saboo-shubham-574217.jpg" alt="@Saboo_Shubham_" width="100%" /></a><br />
      <strong>@Saboo_Shubham_</strong> · <a href="https://x.com/i/status/2130349940593574217">Post</a> · <a href="./cases/saboo-shubham-574217.md">Details</a><br />
      转发并展示 Nano Banana 3 将任意图片拆分为可编辑图层的演示视频。<br />
      <sub>rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/photonstorm-390559.md"><img src="./assets/cases/photonstorm-390559.jpg" alt="@photonstorm" width="100%" /></a><br />
      <strong>@photonstorm</strong> · <a href="https://x.com/i/status/2130348942789390559">Post</a> · <a href="./cases/photonstorm-390559.md">Details</a><br />
      First-hand evaluation across 475 game art tests demonstrating NB3 alpha-channel PNGs, 20-layer object isolati…<br />
      <sub>20 layers · rgba-layers, background-inpaint, transparent-png</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/lloydhightower-540252.md"><img src="./assets/cases/lloydhightower-540252.jpg" alt="@lloydhightower" width="100%" /></a><br />
      <strong>@lloydhightower</strong> · <a href="https://x.com/i/status/2130355747955540252">Post</a> · <a href="./cases/lloydhightower-540252.md">Details</a><br />
      作者用个人旧橄榄球照片实测 Nano Banana 3 透明 PNG 与图层拆解，输出像素对齐透明层与干净背景补全。<br />
      <sub>transparent-png, rgba-layers, background-inpaint</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/googlecloudtech-866778.md"><img src="./assets/cases/googlecloudtech-866778.jpg" alt="@GoogleCloudTech" width="100%" /></a><br />
      <strong>@GoogleCloudTech</strong> · <a href="https://x.com/i/status/2130346683296866778">Post</a> · <a href="./cases/googlecloudtech-866778.md">Details</a><br />
      Google Cloud 官方开发者指南，配图展示 NB3 的 svg_layering 三层拆解、transparent 背景与 mask 局部编辑效果。<br />
      <sub>rgba-layers, transparent-png, editable-svg</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/nikhilbhima-375457.md"><img src="./assets/cases/nikhilbhima-375457.jpg" alt="@nikhilbhima" width="100%" /></a><br />
      <strong>@nikhilbhima</strong> · <a href="https://x.com/i/status/2130391816323375457">Post</a> · <a href="./cases/nikhilbhima-375457.md">Details</a><br />
      作者实测用 NB3 生成东京街景并拆分成带透明背景的独立物体图层，在演示视频中将整条街道拆开。<br />
      <sub>rgba-layers, transparent-png</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/kristofcreative-081189.md"><img src="./assets/cases/kristofcreative-081189.jpg" alt="@kristofcreative" width="100%" /></a><br />
      <strong>@kristofcreative</strong> · <a href="https://x.com/i/status/2130387448912081189">Post</a> · <a href="./cases/kristofcreative-081189.md">Details</a><br />
      作者实测用 NB3 生成图像后执行 convert to layers，并在图像编辑界面展示分层演示。<br />
      <sub>rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/chanduthota-686676.md"><img src="./assets/cases/chanduthota-686676.jpg" alt="@ChanduThota" width="100%" /></a><br />
      <strong>@ChanduThota</strong> · <a href="https://x.com/i/status/2130352171971686676">Post</a> · <a href="./cases/chanduthota-686676.md">Details</a><br />
      Google 官方团队展示将 NB3 图像分层与单元素编辑能力集成到 Google Pics 编辑器中的真实界面演示。<br />
      <sub>rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/op7418-482899.md"><img src="./assets/cases/op7418-482899.jpg" alt="@op7418" width="100%" /></a><br />
      <strong>@op7418</strong> · <a href="https://x.com/i/status/2130349507137482899">Post</a> · <a href="./cases/op7418-482899.md">Details</a><br />
      Introduces NB3 release with a demo of interactive object isolation, transparent PNG output, editable SVG laye…<br />
      <sub>rgba-layers, transparent-png, editable-svg</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/crlaze-979384.md"><img src="./assets/cases/crlaze-979384.jpg" alt="@crlaze" width="100%" /></a><br />
      <strong>@crlaze</strong> · <a href="https://x.com/i/status/2130365831267979384">Post</a> · <a href="./cases/crlaze-979384.md">Details</a><br />
      整理并附带演示视频展示 NB3 的 12 项核心能力，包含原生透明通道、物体抠图、3-6 层对齐 PNG 拆层、深度图与分层 SVG。<br />
      <sub>3–6 aligned PNG layers · multi-turn, hard-mask, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/direkturcrypto-638301.md"><img src="./assets/cases/direkturcrypto-638301.jpg" alt="@direkturcrypto" width="100%" /></a><br />
      <strong>@direkturcrypto</strong> · <a href="https://x.com/i/status/2130371686025638301">Post</a> · <a href="./cases/direkturcrypto-638301.md">Details</a><br />
      作者用免费 Gemini 账号实测 NB3 局部改摩托车颜色、保持字体改标题及导出透明 PNG 分层海报，并附分层效果图。<br />
      <sub>rgba-layers, transparent-png, hex-font</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/jackwoth98-064309.md"><img src="./assets/cases/jackwoth98-064309.jpg" alt="@JackWoth98" width="100%" /></a><br />
      <strong>@JackWoth98</strong> · <a href="https://x.com/i/status/2130349651828064309">Post</a> · <a href="./cases/jackwoth98-064309.md">Details</a><br />
      NB3 发布演示视频，介绍并展示原生透明背景、图层拆解、物体抠图、硬遮罩编辑与可编辑分层 SVG 能力。<br />
      <sub>transparent-png, rgba-layers, hard-mask</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/jangxiin-521376.md"><img src="./assets/cases/jangxiin-521376.jpg" alt="@JangXiin" width="100%" /></a><br />
      <strong>@JangXiin</strong> · <a href="https://x.com/i/status/2130550865463521376">Post</a> · <a href="./cases/jangxiin-521376.md">Details</a><br />
      Demonstrates NB3 scribble-guided layered image editing by circling the sky around a Ferris wheel with handwri…<br />
      <sub>hard-mask</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/sonic0828-280650.md"><img src="./assets/cases/sonic0828-280650.jpg" alt="@sonic0828" width="100%" /></a><br />
      <strong>@sonic0828</strong> · <a href="https://x.com/i/status/2130566114493280650">Post</a> · <a href="./cases/sonic0828-280650.md">Details</a><br />
      Summarizes photonstorm&#x27;s 475 NB3 game art tests covering alpha-channel PNGs, 20-layer asset splitting with oc…<br />
      <sub>20 层 · rgba-layers, background-inpaint, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/direkturcrypto-187637.md"><img src="./assets/cases/direkturcrypto-187637.jpg" alt="@direkturcrypto" width="100%" /></a><br />
      <strong>@direkturcrypto</strong> · <a href="https://x.com/i/status/2130443304777187637">Post</a> · <a href="./cases/direkturcrypto-187637.md">Details</a><br />
      作者发布 2 分钟视频教程，演示从打开 Google 到用 NB3 将海报拆解为多层及透明 PNG 的全过程。<br />
      <sub>rgba-layers, transparent-png, hex-font</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/yangleiocx3-987061.md"><img src="./assets/cases/yangleiocx3-987061.jpg" alt="@yangleiocx3" width="100%" /></a><br />
      <strong>@yangleiocx3</strong> · <a href="https://x.com/i/status/2130518218468987061">Post</a> · <a href="./cases/yangleiocx3-987061.md">Details</a><br />
      用《神奈川冲浪里》横评四个模型拆 7 层效果，实测仅 Nano Banana 3 成功输出 7 张 2K 原生透明底 PNG 图层。<br />
      <sub>7 layers · transparent-png, rgba-layers</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/survivors492814-725915.md"><img src="./assets/cases/survivors492814-725915.jpg" alt="@Survivors492814" width="100%" /></a><br />
      <strong>@Survivors492814</strong> · <a href="https://x.com/i/status/2130463308486725915">Post</a> · <a href="./cases/survivors492814-725915.md">Details</a><br />
      转述创作者 Angel 发布的 Nano Banana 3 + Neon 实测演示，展示一键拆解图层、遮挡背景补全、局部重绘与可编辑 SVG 工作流。<br />
      <sub>rgba-layers, background-inpaint, transparent-png</sub>
    </td>
    <td width="33%" valign="top">
      <a href="./cases/dextune-609663.md"><img src="./assets/cases/dextune-609663.jpg" alt="@dextune" width="100%" /></a><br />
      <strong>@dextune</strong> · <a href="https://x.com/i/status/2130520313104609663">Post</a> · <a href="./cases/dextune-609663.md">Details</a><br />
      提供 Nano Banana 3 图层拆解、可编辑 SVG、硬遮罩与 8K 放大的开源入门代码库（TS/Python/REST）及流程示意图<br />
      <sub>rgba-layers, editable-svg, hard-mask</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="./cases/shimis-88-661362.md"><img src="./assets/cases/shimis-88-661362.jpg" alt="@shimis_88" width="100%" /></a><br />
      <strong>@shimis_88</strong> · <a href="https://x.com/i/status/2130400203446661362">Post</a> · <a href="./cases/shimis-88-661362.md">Details</a><br />
      介绍 Nano Banana 3 的 5 层拆图、透明 PNG、分层 SVG 与局部重绘等能力，并附带官方交互式图层选中演示画面<br />
      <sub>5 层 · rgba-layers, transparent-png, editable-svg</sub>
    </td>
    <td width="33%"></td>
    <td width="33%"></td>
  </tr>
</table>

## Open-Source Layering Tools & Live Demos

| Project | Category | Stars | Live Demo | What it does |
| --- | --- | ---: | --- | --- |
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

See [data/layering-recipes.md](./data/layering-recipes.md) for full API parameters and pitfalls:

- [Poster & E-commerce 4-Layer Decomposition](./data/layering-recipes.md#模板-1poster-e-commerce-4-layer-decompositionz-order-背景自动补全)
- [Anime / VTuber Character RGBA Part Splitting](./data/layering-recipes.md#模板-2anime-vtuber-character-rgba-part-splitting含防断脖闭眼层透明边缘避坑)
- [Layered Editable SVG with Live Text & HEX Lock](./data/layering-recipes.md#模板-3layered-editable-svg-with-live-text-hex-lock)
- [Clean Transparent PNG Cutout / 2D Sprite](./data/layering-recipes.md#模板-4clean-transparent-png-cutout-2d-sprite禁止背景冲突词)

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
