[English](./layering-recipes.md) · **简体中文** · [日本語](./layering-recipes.ja.md) · [한국어](./layering-recipes.ko.md) · [Português (BR)](./layering-recipes.pt-BR.md) · [Español](./layering-recipes.es.md) · [Français](./layering-recipes.fr.md) · [Deutsch](./layering-recipes.de.md)

# Nano Banana 3 分层 Prompt 实战模板（Layering Recipes）

以下 4 套模板均基于 Google 官方开发者文档（`gemini-nano-banana-3` Interactions API）及开源社区实测规律整理，可直接复制使用。

---

## 模板 1：Poster & E-commerce 4-Layer Decomposition（Z-order + 背景自动补全）

适用场景：海报、电商主图、宣传画一键拆分为「全画幅对齐的 4 个 RGBA 图层」，便于后续替换背景（Layer 0 Swap）或在前端/设计软件中做 2.5D 视差合成。

### 关键 API 参数
- `generation_config.thinking_level`: `"high"`（分层规划需要高思考深度）
- `response_format.background`: 保持默认或 `"auto"`（不要在整套多图层拆分请求里强制全透明，以免 Layer 0 背景丢失）
- `response_format.mime_type`: `"image/png"`

### 可复制 Prompt

```text
Decompose this image into 4 separate full-canvas registered layers in strict back-to-front Z-order, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer):
(Layer 0 - Background) the clean, fully inpainted background environment with all foreground products, subjects, shadows cast by them, and typography completely removed;
(Layer 1 - Midground Prop) the secondary props or studio pedestal isolated at their exact original position and size on a transparent background;
(Layer 2 - Hero Subject) the primary product/subject isolated at its exact original position and size on a transparent background with crisp, non-fringed edges;
(Layer 3 - Foreground Typography) all headline text, badges, and callout lettering isolated at their exact original position and size on a transparent background.
```

### 避坑要点
- 必须明确写 `full-canvas registered` 和 `do not re-center, enlarge, or crop any layer`，否则模型容易把孤立主体自动居中放大，导致无法直接按坐标叠加。
- Layer 0 必须显式要求 `fully inpainted background with all foreground ... removed`，确保遮挡区域自动补全。

---

## 模板 2：Anime / VTuber Character RGBA Part Splitting（含防断脖、闭眼层、透明边缘避坑）

适用场景：将二次元立绘 / 虚拟主播（VTuber）角色拆分为可用于 WebGL / Live2D 骨骼绑定的原位透明部件。

### 关键 API 参数
- `response_format.background`: `"transparent"`（单件原位拆层或配合 `previous_interaction_id` 多轮拆分）
- `response_format.image_size`: `"2K"`（保证发丝、睫毛与五官细节）
- `generation_config.thinking_level`: `"high"`

### 可复制 Prompt（分步原位拆件）

```text
From the exact same 2K character portrait, perform in-place RGBA layer splitting while keeping every anatomical landmark pixel-locked to the original coordinates:
1. Extract the bare clean face base (eggshell head + solid neck) with front bangs, side locks, eyebrows, eyes, and mouth completely removed and skin cleanly inpainted. Extend the solid opaque neck cylinder upward by ~50px behind the jawline—DO NOT fade or feather the top neck edge to semi-transparent.
2. Extract the closed-eye state layer at the exact same eye coordinates: hand-painted closed upper eyelids with slightly upturned cat-eye lashes on a transparent background (for cross-fading over open eyes).
3. Extract the front bangs and twin-tails/back hair as separate full-canvas transparent RGBA layers, cleanly inpainting the occluded shoulders and forehead behind them.
4. Keep all edges sharp and despill-clean; do not add drop shadows, glow halos, or checkerboard patterns.
```

### 避坑要点
- **防断脖铁律**：脖子顶缘切忌半透明羽化淡出，必须向上延展约 `50px` 实心不透明区域藏在下颌背后，旋转头部时才不会露馅。
- **原画级闭眼层**：直接生成同坐标独立闭眼层，在开合度 `[0.18, 0.56]` 区间与睁眼层交叉淡入淡出，质感远好于网格硬压。
- **边缘去溢色**：若从绿幕底图（如 `#00FF00`）提取，后处理需配合 RGB 边缘外扩（edge-bleed）与去绿溢色（despill），避免黑边或绿边。

---

## 模板 3：Layered Editable SVG with Live Text & HEX Lock

适用场景：需要导出可二次编辑的矢量海报、SaaS 架构图、品牌物料（包含真实 `<text>` 节点与精确品牌色）。

### 关键 API 参数
- `generation_config.image_config.task`: `"svg_layering"`（注意：使用 `svg_layering` 时必须为**单轮请求 / single-turn**）
- `generation_config.thinking_level`: `"medium"` 或 `"high"`
- `response_format.mime_type`: `"image/svg+xml"` 或标准图像格式配合 `svg_layering`

### 可复制 Prompt

```text
Create a minimalist vector graphic poster with clean grouped SVG layers and live editable <text> elements (do not convert text to outlined paths):
- Background layer: solid #0F172A deep navy canvas with subtle geometric grid lines in #1E293B.
- Illustration layer: bold geometric centerpiece using strictly the exact HEX palette #7C3AED (primary accent), #F59E0B (highlight), and #F8FAFC (linework).
- Typography layer: render the exact quoted headline "PARIS JAZZ 2026" in clean geometric sans-serif font (e.g., Inter or Futura Bold) in #F8FAFC, and subtitle "LIVE AT LE DUC" in #94A3B8.
Ensure clean vector grouping by semantic layer with zero raster textures, zero photographic gradients, and high contrast.
```

### 避坑要点
- 使用 `task: "svg_layering"` 时**不能**串联多轮 `previous_interaction_id` 对话；如需先定构图再精修颜色，应先做普通多轮或单轮直接锁定 `#HEX` 与引号内的精确文案（quoted copy）及命名字体（named typeface）。
- 避免要求写实光影、胶片颗粒或复杂渐变，以免输出退化为内嵌位图或碎裂路径。

---

## 模板 4：Clean Transparent PNG Cutout / 2D Sprite（禁止背景冲突词）

适用场景：游戏 2D 精灵图（Sprite Sheet）、UI 图标、贴纸、PPT/网页拼贴素材，要求纯净 Alpha 透明通道，零白边/灰边残留。

### 关键 API 参数
- `response_format.background`: `"transparent"`（透明通道由 API 参数控制，**不要**在 Prompt 里描述背景）
- `response_format.mime_type`: `"image/png"`
- `response_format.aspect_ratio`: 按需指定（如 `"1:1"` 或 `"16:9"`），**不要**把尺寸/比例写进 Prompt

### 可复制 Prompt

```text
A crisp 2D pixel-art side-scrolling hero character in an idle stance, facing right, wearing a cyan-trimmed dark tactical coat with a glowing amber visor. Clean silhouette, sharp pixel-aligned outer edges, consistent studio lighting from upper-left, isolated subject only.
```

### 避坑要点（反冲突词清单）
- **严禁出现 `checkerboard` / `transparent grid` / `chessboard`**：模型会真的把黑白灰棋盘格画进 PNG 像素里。
- **严禁描述任何背景环境或纯色背景**（如 `on a white background`、`studio backdrop`、`minimalist room`）：描述背景会导致主体边缘残留半透明杂色毛边（fringes），破坏 Alpha 抠图质量。
- **不要在 `task: "upscale"` 请求中附带文本 Prompt**：对透明图做 4K/8K 超分时仅传图片输入并省略 `aspect_ratio`，附带文本会触发 400 报错；同时避免设置 `max_output_tokens` 以免截断图像输出。
